//! `witness check <chapter.toml>...` runs the accuracy checks.
//! `witness play <chapter.toml>` plays a chapter in the terminal.
//!
//! Source texts are read from `sources/<translation>/<Book>.json`.

use std::io::{self, BufRead, Write};
use std::path::{Path, PathBuf};
use std::process::ExitCode;

use witness_chapter::{validate, Chapter, Reference};
use witness_source::Translation;
use witness_text::{Game, Out};

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let result = match args.split_first() {
        Some((cmd, files)) if cmd == "check" && !files.is_empty() => check(files),
        Some((cmd, files)) if cmd == "play" && files.len() == 1 => play(&files[0]),
        _ => Err("usage: witness check <chapter.toml>... | witness play <chapter.toml>".into()),
    };
    match result {
        Ok(code) => code,
        Err(message) => {
            eprintln!("{message}");
            ExitCode::FAILURE
        }
    }
}

fn load_chapter(path: &str) -> Result<Chapter, String> {
    let text = std::fs::read_to_string(path).map_err(|e| format!("{path}: {e}"))?;
    Chapter::from_toml(&text).map_err(|e| format!("{path}: {e}"))
}

/// Loads every book the chapter's passages name from `sources/`.
fn load_source(chapter: &Chapter, root: &Path) -> Result<Translation, String> {
    let mut translation = Translation::new(&chapter.translation);
    let mut books: Vec<String> = Vec::new();
    for passage in &chapter.passages {
        let book = Reference::parse(passage).map_err(|e| e.to_string())?.book;
        if !books.contains(&book) {
            books.push(book);
        }
    }
    for book in books {
        let path = root.join(chapter.translation.to_lowercase()).join(format!("{book}.json"));
        let json = std::fs::read_to_string(&path).map_err(|e| format!("{}: {e}", path.display()))?;
        translation.add_book_json(&json).map_err(|e| format!("{}: {e}", path.display()))?;
    }
    let disputed = root.join(chapter.translation.to_lowercase()).join("disputed.json");
    if let Ok(json) = std::fs::read_to_string(&disputed) {
        translation.add_disputed_json(&json).map_err(|e| format!("{}: {e}", disputed.display()))?;
    }
    Ok(translation)
}

/// Finds `sources/` next to the chapter file's folder, or in the current folder.
fn sources_root(chapter_path: &str) -> PathBuf {
    let beside = Path::new(chapter_path).parent().and_then(Path::parent).map(|p| p.join("sources"));
    match beside {
        Some(p) if p.is_dir() => p,
        _ => PathBuf::from("sources"),
    }
}

fn check(files: &[String]) -> Result<ExitCode, String> {
    let mut failed = false;
    for path in files {
        let chapter = load_chapter(path)?;
        let source = load_source(&chapter, &sources_root(path))?;
        let report = validate(&chapter, &source);
        for f in report.errors() {
            println!("error   {path} [{}] {}", f.at, f.message);
        }
        for f in report.warnings() {
            println!("warning {path} [{}] {}", f.at, f.message);
        }
        let errors = report.errors().count();
        println!(
            "{path}: {} errors, {} warnings, {} of {} verses covered",
            errors,
            report.warnings().count(),
            report.covered.len(),
            report.expected.len()
        );
        failed |= errors > 0;
    }
    Ok(if failed { ExitCode::FAILURE } else { ExitCode::SUCCESS })
}

fn play(path: &str) -> Result<ExitCode, String> {
    let chapter = load_chapter(path)?;
    let source = load_source(&chapter, &sources_root(path))?;
    let report = validate(&chapter, &source);
    if !report.is_ok() {
        return Err(format!("{path} fails its accuracy checks; run `witness check {path}`"));
    }
    let mut game = Game::new(&chapter);
    render(&game.start());
    let stdin = io::stdin();
    let mut lines = stdin.lock().lines();
    while !game.is_done() {
        print!("> ");
        io::stdout().flush().ok();
        let Some(Ok(line)) = lines.next() else { break };
        if line.trim() == "quit" {
            break;
        }
        render(&game.input(&line));
    }
    Ok(ExitCode::SUCCESS)
}

fn render(out: &[Out]) {
    for item in out {
        match item {
            Out::Heading(h) => println!("\n== {h} =="),
            Out::Prompt(p) => println!("\n{p}"),
            Out::System(s) => println!("{s}"),
            Out::Feedback(s) => println!("* {s}"),
            Out::Text { text, layer, reference, .. } => {
                let tag = layer.map(|l| format!("[{}] ", l.label())).unwrap_or_default();
                let cite = reference.as_ref().map(|r| format!("  ({r})")).unwrap_or_default();
                println!("{tag}{text}{cite}");
            }
            Out::Word { hebrew, translit, meaning, reference } => {
                println!("{hebrew}  {translit}: {meaning}  ({reference})");
            }
        }
    }
}
