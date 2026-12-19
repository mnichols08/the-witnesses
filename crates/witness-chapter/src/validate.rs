//! Accuracy checks. A chapter with any error must not ship.

use std::collections::{BTreeSet, HashSet};

use crate::model::{Card, CardKind, Chapter, Layer, Line, PickOption, Scene, Trigger};
use crate::reference::{Reference, Verse, VerseSource};

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Severity {
    Error,
    Warning,
}

#[derive(Debug, Clone)]
pub struct Finding {
    pub severity: Severity,
    pub at: String,
    pub message: String,
}

#[derive(Debug, Default)]
pub struct Report {
    pub findings: Vec<Finding>,
    /// Verses the chapter's passages require.
    pub expected: BTreeSet<Verse>,
    /// Verses cited by scripture or retelling lines.
    pub covered: BTreeSet<Verse>,
}

impl Report {
    pub fn errors(&self) -> impl Iterator<Item = &Finding> {
        self.findings.iter().filter(|f| f.severity == Severity::Error)
    }

    pub fn warnings(&self) -> impl Iterator<Item = &Finding> {
        self.findings.iter().filter(|f| f.severity == Severity::Warning)
    }

    pub fn is_ok(&self) -> bool {
        self.errors().next().is_none()
    }

    pub fn uncovered(&self) -> Vec<&Verse> {
        self.expected.difference(&self.covered).collect()
    }

    fn error(&mut self, at: &str, message: impl Into<String>) {
        self.push(Severity::Error, at, message);
    }

    fn warn(&mut self, at: &str, message: impl Into<String>) {
        self.push(Severity::Warning, at, message);
    }

    fn push(&mut self, severity: Severity, at: &str, message: impl Into<String>) {
        self.findings.push(Finding { severity, at: at.to_string(), message: message.into() });
    }
}

/// Runs every check on a chapter against a source text.
pub fn validate(chapter: &Chapter, source: &dyn VerseSource) -> Report {
    let mut report = Report::default();
    check_translation(chapter, source, &mut report);
    report.expected = expected_verses(chapter, source, &mut report);
    check_unique_ids(chapter, &mut report);
    for at in chapter.lines() {
        check_line(at.line, source, &mut report);
    }
    check_marks(chapter, &mut report);
    for scene in &chapter.scenes {
        check_beats(chapter, scene, &mut report);
    }
    for card in &chapter.retell.cards {
        check_card(chapter, card, &mut report);
    }
    check_words(chapter, source, &mut report);
    check_notes(chapter, &mut report);
    check_coverage(&mut report);
    report
}

fn check_translation(chapter: &Chapter, source: &dyn VerseSource, report: &mut Report) {
    if chapter.translation != source.name() {
        report.error(
            &chapter.id,
            format!("chapter quotes {} but was checked against {}", chapter.translation, source.name()),
        );
    }
}

fn expected_verses(chapter: &Chapter, source: &dyn VerseSource, report: &mut Report) -> BTreeSet<Verse> {
    let mut set = BTreeSet::new();
    for passage in &chapter.passages {
        match Reference::parse(passage).and_then(|r| r.verses(source)) {
            Ok(verses) => set.extend(verses),
            Err(e) => report.error(&chapter.id, format!("passage: {e}")),
        }
    }
    set
}

fn check_unique_ids(chapter: &Chapter, report: &mut Report) {
    let mut seen = HashSet::new();
    let mut ids: Vec<&str> = chapter.lines().iter().map(|l| l.line.id.as_str()).collect();
    for scene in &chapter.scenes {
        ids.push(&scene.id);
        ids.extend(scene.places.iter().map(|p| p.id.as_str()));
        ids.extend(scene.tasks.iter().map(|t| t.id.as_str()));
        ids.extend(scene.marks.iter().map(|m| m.id.as_str()));
        ids.extend(scene.beats.iter().map(|b| b.id.as_str()));
    }
    ids.extend(chapter.retell.cards.iter().map(|c| c.id.as_str()));
    for id in ids {
        if !seen.insert(id) {
            report.error(id, "id is used more than once");
        }
    }
}

const QUOTE_MARKS: [char; 3] = ['"', '\u{201C}', '\u{201D}'];

fn check_line(line: &Line, source: &dyn VerseSource, report: &mut Report) {
    match line.layer {
        Layer::Scripture => {
            if let Some(reference) = require_reference(line, source, report) {
                check_quote(line, &reference, source, report);
            }
        }
        Layer::Retelling => {
            require_reference(line, source, report);
            forbid_speech(line, report);
        }
        Layer::DailyLife => {
            if line.reference.is_some() {
                report.error(&line.id, "daily-life lines are invented and may not carry a verse reference");
            }
            forbid_speech(line, report);
        }
    }
}

/// Checks the reference exists, is in the chapter's passages, and records coverage.
fn require_reference(line: &Line, source: &dyn VerseSource, report: &mut Report) -> Option<Reference> {
    let Some(raw) = &line.reference else {
        report.error(&line.id, format!("{} line has no verse reference", line.layer.label()));
        return None;
    };
    let reference = match Reference::parse(raw) {
        Ok(r) => r,
        Err(e) => {
            report.error(&line.id, e.to_string());
            return None;
        }
    };
    match reference.verses(source) {
        Ok(verses) => {
            for v in verses {
                if !report.expected.contains(&v) {
                    report.error(&line.id, format!("{v} is outside the chapter's passages"));
                }
                report.covered.insert(v);
            }
            Some(reference)
        }
        Err(e) => {
            report.error(&line.id, e.to_string());
            None
        }
    }
}

fn check_quote(line: &Line, reference: &Reference, source: &dyn VerseSource, report: &mut Report) {
    if line.text.contains("...") || line.text.contains('\u{2026}') {
        report.error(&line.id, "scripture quotes may not use ellipses to join separate words");
        return;
    }
    if let Ok(verses) = reference.verses(source) {
        for v in verses.iter().filter(|v| source.is_disputed(&v.book, v.chapter, v.verse)) {
            report.error(
                &line.id,
                format!("copies of the {} disagree on {v}; check a printed edition, or retell it instead of quoting", source.name()),
            );
        }
    }
    let Ok(text) = reference.text(source) else { return };
    if !normalize(&text).contains(&normalize(&line.text)) {
        report.error(
            &line.id,
            format!("quote does not match {} {reference} word for word", source.name()),
        );
    }
}

/// Only scripture may hold spoken words, so no one says what the text does not.
fn forbid_speech(line: &Line, report: &mut Report) {
    if line.text.contains(QUOTE_MARKS) {
        report.error(
            &line.id,
            format!("{} lines may not contain quotation marks; put speech in a scripture line", line.layer.label()),
        );
    }
}

fn check_notes(chapter: &Chapter, report: &mut Report) {
    for (i, note) in chapter.notes.iter().enumerate() {
        if note.contains(QUOTE_MARKS) {
            report.error(&format!("note {}", i + 1), "notes may not contain quotation marks".to_string());
        }
    }
}

fn normalize(s: &str) -> String {
    s.split_whitespace().collect::<Vec<_>>().join(" ")
}

fn check_marks(chapter: &Chapter, report: &mut Report) {
    for scene in &chapter.scenes {
        for mark in &scene.marks {
            let in_scene = scene.event.iter().chain(&scene.intro).any(|l| l.id == mark.line);
            if !in_scene {
                report.error(&mark.id, format!("mark points to `{}`, which is not in this scene's intro or event", mark.line));
            }
        }
    }
}

fn check_card(chapter: &Chapter, card: &Card, report: &mut Report) {
    match &card.kind {
        CardKind::Pick { options } => check_options(chapter, &card.id, options, report),
        CardKind::Order { items } => {
            if items.len() < 3 {
                report.error(&card.id, "an order card needs at least three items");
            }
            for item in items {
                check_answer_line(chapter, &card.id, &item.line, report);
            }
        }
    }
}

/// One correct option, citing the text; wrong options cite nothing.
fn check_options(chapter: &Chapter, at: &str, options: &[PickOption], report: &mut Report) {
    if options.len() < 2 {
        report.error(at, "a choice needs at least two options");
    }
    if options.iter().filter(|o| o.correct).count() != 1 {
        report.error(at, "a choice needs exactly one correct option");
    }
    for option in options {
        match (&option.line, option.correct) {
            (Some(id), true) => check_answer_line(chapter, at, id, report),
            (None, true) => report.error(at, "the correct option must cite the line that proves it"),
            (Some(_), false) => report.error(at, "a wrong option may not cite a line"),
            (None, false) => {}
        }
    }
}

/// Beats must cover the scene's event exactly once, in order, with
/// triggers the engine understands.
fn check_beats(chapter: &Chapter, scene: &Scene, report: &mut Report) {
    if scene.beats.is_empty() {
        return;
    }
    let event: Vec<&str> = scene.event.iter().map(|l| l.id.as_str()).collect();
    let beats: Vec<&str> = scene.beats.iter().flat_map(|b| b.lines.iter().map(String::as_str)).collect();
    if event != beats {
        report.error(&scene.id, "beats must list every event line exactly once, in the event's order");
    }
    for beat in &scene.beats {
        if beat.lines.is_empty() {
            report.error(&beat.id, "a beat needs at least one line");
        }
        match Trigger::parse(&beat.when) {
            None => report.error(&beat.id, format!("unknown trigger `{}`", beat.when)),
            Some(Trigger::Go(place)) if !scene.places.iter().any(|p| p.id == place) => {
                report.error(&beat.id, format!("`go {place}` names no place in this scene"))
            }
            Some(Trigger::Ask) => match &beat.ask {
                Some(ask) => check_options(chapter, &beat.id, &ask.options, report),
                None => report.error(&beat.id, "an `ask` beat needs an ask"),
            },
            Some(_) if beat.ask.is_some() => report.error(&beat.id, "only `ask` beats may have an ask"),
            Some(_) => {}
        }
        if let Some(hint) = &beat.hint {
            if hint.contains(QUOTE_MARKS) {
                report.error(&beat.id, "hints are instructions and may not contain quotation marks");
            }
        }
    }
}

/// Answers must rest on the text, never on invented detail.
fn check_answer_line(chapter: &Chapter, card: &str, id: &str, report: &mut Report) {
    match chapter.line(id) {
        None => report.error(card, format!("answer cites `{id}`, which does not exist")),
        Some(at) if !at.line.layer.is_from_text() => {
            report.error(card, format!("answer cites `{id}`, a daily-life line; answers must come from the text"))
        }
        Some(_) => {}
    }
}

fn check_words(chapter: &Chapter, source: &dyn VerseSource, report: &mut Report) {
    for word in &chapter.words {
        let at = format!("word {}", word.translit);
        match Reference::parse(&word.reference).and_then(|r| r.verses(source)) {
            Ok(verses) if verses.iter().all(|v| report.expected.contains(v)) => {}
            Ok(_) => report.error(&at, "reference is outside the chapter's passages"),
            Err(e) => report.error(&at, e.to_string()),
        }
        if !word.reviewed {
            report.warn(&at, "not yet checked by a Hebrew scholar");
        }
    }
}

fn check_coverage(report: &mut Report) {
    let missing: Vec<String> = report.uncovered().iter().map(|v| v.to_string()).collect();
    if !missing.is_empty() {
        let message = format!("{} verses not covered: {}", missing.len(), missing.join(", "));
        report.warn("coverage", message);
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::reference::tests::TinySource;

    const BASE: &str = r#"
id = "test"
number = 1
title = "Test"
witness = "A lion"
passages = ["Genesis 1:1-2"]
translation = "TEST"

[[scenes]]
id = "s1"
title = "Scene"

[[scenes.event]]
id = "l1"
layer = "scripture"
ref = "Genesis 1:1"
text = "In the beginning God created the heaven and the earth."

[[scenes.event]]
id = "l2"
layer = "retelling"
ref = "Genesis 1:2"
text = "The earth had no shape and was empty."

[[scenes.marks]]
id = "m1"
label = "The beginning"
line = "l1"

[retell]
teller = "Old woman"
listener = "Child"

[[retell.cards]]
id = "c1"
prompt = "What came first?"
hint = "What did the story say at the very start?"
kind = "pick"
options = [
  { text = "The heaven and the earth", correct = true, line = "l1" },
  { text = "The sea" },
]
"#;

    fn check(toml: &str) -> Report {
        validate(&Chapter::from_toml(toml).expect("test chapter parses"), &TinySource)
    }

    fn messages(report: &Report) -> Vec<String> {
        report.errors().map(|f| format!("{}: {}", f.at, f.message)).collect()
    }

    #[test]
    fn a_correct_chapter_passes_with_full_coverage() {
        let report = check(BASE);
        assert!(report.is_ok(), "{:?}", messages(&report));
        assert!(report.uncovered().is_empty());
    }

    #[test]
    fn misquoted_scripture_fails() {
        let report = check(&BASE.replace("created the heaven", "made the heaven"));
        assert!(messages(&report).iter().any(|m| m.contains("word for word")));
    }

    #[test]
    fn ellipses_fail() {
        let report = check(&BASE.replace("God created the heaven", "God ... heaven"));
        assert!(messages(&report).iter().any(|m| m.contains("ellipses")));
    }

    #[test]
    fn retelling_needs_a_reference() {
        let report = check(&BASE.replace("ref = \"Genesis 1:2\"\n", ""));
        assert!(messages(&report).iter().any(|m| m.contains("no verse reference")));
    }

    #[test]
    fn retelling_may_not_hold_speech() {
        let report = check(&BASE.replace("had no shape", "said \\\"no shape\\\""));
        assert!(messages(&report).iter().any(|m| m.contains("quotation marks")));
    }

    #[test]
    fn verses_outside_the_passage_fail() {
        let report = check(&BASE.replace("ref = \"Genesis 1:2\"", "ref = \"Genesis 2:1\""));
        assert!(messages(&report).iter().any(|m| m.contains("outside the chapter")));
    }

    #[test]
    fn daily_life_may_not_carry_a_reference() {
        let report = check(&BASE.replace("layer = \"retelling\"", "layer = \"daily_life\""));
        assert!(messages(&report).iter().any(|m| m.contains("invented")));
    }

    #[test]
    fn answers_may_not_rest_on_daily_life() {
        let toml = BASE.replace(
            "[[scenes.marks]]",
            "[[scenes.event]]\nid = \"l3\"\nlayer = \"daily_life\"\ntext = \"Warm sun.\"\n\n[[scenes.marks]]",
        );
        let report = check(&toml.replace("correct = true, line = \"l1\"", "correct = true, line = \"l3\""));
        assert!(messages(&report).iter().any(|m| m.contains("daily-life line")));
    }

    #[test]
    fn duplicate_ids_fail() {
        let report = check(&BASE.replace("id = \"l2\"", "id = \"l1\""));
        assert!(messages(&report).iter().any(|m| m.contains("more than once")));
    }

    #[test]
    fn uncovered_verses_are_warned() {
        let report = check(&BASE.replace("Genesis 1:1-2\"]", "Genesis 1:1-2:1\"]"));
        assert!(report.is_ok());
        assert_eq!(report.uncovered().len(), 1);
    }

    const BEATS: &str = r#"
[[scenes.beats]]
id = "b1"
when = "watch"
lines = ["l1"]

[[scenes.beats]]
id = "b2"
when = "ask"
lines = ["l2"]
ask = { prompt = "What next?", options = [{ text = "Empty", correct = true, line = "l2" }, { text = "Full" }] }
"#;

    fn with_beats(beats: &str) -> String {
        BASE.replace("[[scenes.marks]]", &format!("{beats}\n[[scenes.marks]]"))
    }

    #[test]
    fn beats_that_cover_the_event_pass() {
        let report = check(&with_beats(BEATS));
        assert!(report.is_ok(), "{:?}", messages(&report));
    }

    #[test]
    fn beats_must_cover_the_event_in_order() {
        let report = check(&with_beats(&BEATS.replace("lines = [\"l2\"]", "lines = [\"l1\"]")));
        assert!(messages(&report).iter().any(|m| m.contains("exactly once")));
    }

    #[test]
    fn unknown_triggers_and_places_fail() {
        let report = check(&with_beats(&BEATS.replace("when = \"watch\"", "when = \"dance\"")));
        assert!(messages(&report).iter().any(|m| m.contains("unknown trigger")));
        let report = check(&with_beats(&BEATS.replace("when = \"watch\"", "when = \"go river\"")));
        assert!(messages(&report).iter().any(|m| m.contains("names no place")));
    }

    #[test]
    fn ask_answers_must_rest_on_the_text() {
        let report = check(&with_beats(&BEATS.replace("correct = true, line = \"l2\"", "correct = true")));
        assert!(messages(&report).iter().any(|m| m.contains("must cite")));
    }

    #[test]
    fn wrong_translation_fails() {
        let report = check(&BASE.replace("translation = \"TEST\"", "translation = \"KJV\""));
        assert!(messages(&report).iter().any(|m| m.contains("checked against")));
    }
}
