//! Every chapter in `chapters/` must pass its accuracy checks and be
//! playable from start to finish.

use std::path::{Path, PathBuf};

use witness_chapter::{validate, CardKind, Chapter, Reference};
use witness_source::Translation;
use witness_text::{Game, Out};

fn root() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("../..")
}

fn chapters() -> Vec<(PathBuf, Chapter)> {
    let mut paths: Vec<PathBuf> = std::fs::read_dir(root().join("chapters"))
        .expect("chapters folder")
        .map(|e| e.expect("entry").path())
        .filter(|p| p.extension().is_some_and(|x| x == "toml"))
        .collect();
    paths.sort();
    assert!(!paths.is_empty(), "no chapters found");
    paths
        .into_iter()
        .map(|p| {
            let text = std::fs::read_to_string(&p).expect("read chapter");
            let chapter = Chapter::from_toml(&text).unwrap_or_else(|e| panic!("{}: {e}", p.display()));
            (p, chapter)
        })
        .collect()
}

fn source_for(chapter: &Chapter) -> Translation {
    let mut t = Translation::new(&chapter.translation);
    for passage in &chapter.passages {
        let book = Reference::parse(passage).expect("passage").book;
        let path = root().join("sources").join(chapter.translation.to_lowercase()).join(format!("{book}.json"));
        t.add_book_json(&std::fs::read_to_string(path).expect("source book")).expect("valid source");
    }
    let disputed = root().join("sources").join(chapter.translation.to_lowercase()).join("disputed.json");
    if let Ok(json) = std::fs::read_to_string(disputed) {
        t.add_disputed_json(&json).expect("valid disputed list");
    }
    t
}

#[test]
fn every_chapter_passes_accuracy_checks() {
    for (path, chapter) in chapters() {
        let report = validate(&chapter, &source_for(&chapter));
        let errors: Vec<String> = report.errors().map(|f| format!("[{}] {}", f.at, f.message)).collect();
        assert!(errors.is_empty(), "{}:\n{}", path.display(), errors.join("\n"));
    }
}

/// The numbered choices currently shown, as (number, text).
fn shown_choices(out: &[Out]) -> Vec<(usize, String)> {
    out.iter()
        .filter_map(|o| match o {
            Out::System(s) => {
                let (n, text) = s.trim().split_once(". ")?;
                Some((n.parse().ok()?, text.to_string()))
            }
            _ => None,
        })
        .collect()
}

fn number_of(choices: &[(usize, String)], text: &str) -> usize {
    choices.iter().find(|(_, t)| t == text).unwrap_or_else(|| panic!("choice `{text}` not shown")).0
}

/// The command that sets off the scene's next beat, answering asks correctly.
fn command_for(chapter: &Chapter, game: &Game) -> Option<String> {
    let scene = game.view().scene?;
    let next = scene.next?;
    Some(match next.kind {
        "watch" => "watch".into(),
        "rest" => "rest".into(),
        "near" => format!("near {}", next.target.unwrap()),
        "go" => format!("go {}", next.target.unwrap()),
        "ask" => {
            let beat = chapter.scenes.iter().flat_map(|s| &s.beats).find(|b| b.id == next.id).unwrap();
            let right = beat.ask.as_ref().unwrap().options.iter().find(|o| o.correct).unwrap();
            let choices = next.ask.unwrap().choices;
            (choices.iter().position(|c| c.text == right.text).unwrap() + 1).to_string()
        }
        other => panic!("unknown trigger {other}"),
    })
}

#[test]
fn every_chapter_plays_to_the_end() {
    for (path, chapter) in chapters() {
        let mut game = Game::new(&chapter);
        game.start();
        for _ in &chapter.scenes {
            let mut guard = 0;
            while let Some(command) = command_for(&chapter, &game) {
                game.input(&command);
                guard += 1;
                assert!(guard < 100, "{}: a beat never played", path.display());
            }
            for mark in game.view().scene.unwrap().marks {
                game.input(&format!("mark {}", mark.number));
            }
            game.input("next");
        }
        // The last `next` opened the campfire and showed the first card.
        for (i, card) in chapter.retell.cards.iter().enumerate() {
            let out = if i == 0 { game.input("look") } else { game.input("?") };
            let choices = shown_choices(&out);
            let answer: Vec<String> = match &card.kind {
                CardKind::Pick { options } => {
                    let right = options.iter().find(|o| o.correct).expect("one correct");
                    vec![number_of(&choices, &right.text).to_string()]
                }
                CardKind::Order { items } => items.iter().map(|it| number_of(&choices, &it.text).to_string()).collect(),
            };
            game.input(&answer.join(" "));
        }
        assert!(game.is_done(), "{} did not finish", path.display());
    }
}
