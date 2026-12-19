use super::*;

const CHAPTER: &str = r#"
id = "t"
number = 1
title = "Test"
witness = "A lion"
passages = ["Genesis 1:1"]
translation = "TEST"

[[scenes]]
id = "garden"
title = "The garden"
intro = [{ id = "i1", layer = "daily_life", text = "Warm grass." }]
places = [{ id = "river", name = "The river", lines = [{ id = "p1", layer = "daily_life", text = "Cold water." }] }]
tasks = [{ id = "drink", verb = "drink", lines = [{ id = "t1", layer = "daily_life", text = "You drink." }] }]
event = [{ id = "e1", layer = "scripture", ref = "Genesis 1:1", text = "In the beginning." }]
marks = [{ id = "m1", label = "The beginning", line = "e1" }]

[[scenes]]
id = "gate"
title = "The gate"
event = [{ id = "e2", layer = "retelling", ref = "Genesis 1:1", text = "It began." }]

[retell]
teller = "Old woman"
listener = "Child"

[[retell.cards]]
id = "c1"
prompt = "What came first?"
hint = "Think of the start."
kind = "pick"
options = [{ text = "The beginning", correct = true, line = "e1" }, { text = "The end" }]
"#;

fn system_text(out: &[Out]) -> String {
    out.iter()
        .map(|o| match o {
            Out::System(s) | Out::Feedback(s) | Out::Heading(s) | Out::Prompt(s) => s.clone(),
            Out::Text { text, .. } => text.clone(),
            Out::Word { translit, .. } => translit.clone(),
        })
        .collect::<Vec<_>>()
        .join("\n")
}

fn number_of(out: &[Out], text: &str) -> String {
    out.iter()
        .find_map(|o| match o {
            Out::System(s) if s.ends_with(text) => s.trim().split('.').next().map(str::to_string),
            _ => None,
        })
        .expect("choice is shown")
}

#[test]
fn plays_through_a_chapter() {
    let chapter = Chapter::from_toml(CHAPTER).unwrap();
    let mut game = Game::new(&chapter);
    assert!(system_text(&game.start()).contains("Warm grass."));
    assert!(system_text(&game.input("go river")).contains("Cold water."));
    assert!(system_text(&game.input("do drink")).contains("You drink."));
    assert!(system_text(&game.input("next")).contains("Type `watch`"));
    assert!(system_text(&game.input("watch")).contains("In the beginning."));
    assert!(system_text(&game.input("mark 1")).contains("You will remember"));
    assert!(system_text(&game.input("next")).contains("The gate"));
    let out = game.input("next");
    assert!(system_text(&out).contains("Type `watch`"));
    game.input("watch");
    let out = game.input("next");
    assert!(system_text(&out).contains("What came first?"));
    let wrong = number_of(&out, "The end");
    assert!(system_text(&game.input(&wrong)).contains("Think of the start."));
    let right = number_of(&out, "The beginning");
    let out = game.input(&right);
    assert!(system_text(&out).contains("Codex unlocked"));
    assert!(game.is_done());
}

#[test]
fn scripture_always_shows_its_reference() {
    let chapter = Chapter::from_toml(CHAPTER).unwrap();
    let mut game = Game::new(&chapter);
    game.start();
    let out = game.input("watch");
    assert!(out.contains(&Out::Text {
        id: "e1".into(),
        text: "In the beginning.".into(),
        layer: None,
        reference: Some("Genesis 1:1".into()),
    }));
}

#[test]
fn layer_labels_toggle() {
    let chapter = Chapter::from_toml(CHAPTER).unwrap();
    let mut game = Game::new(&chapter);
    game.start();
    game.input("layers");
    let out = game.input("look");
    assert!(out.contains(&Out::Text { id: "i1".into(), text: "Warm grass.".into(), layer: Some(Layer::DailyLife), reference: None }));
}

#[test]
fn view_tracks_scene_marks_and_cards() {
    let chapter = Chapter::from_toml(CHAPTER).unwrap();
    let mut game = Game::new(&chapter);
    game.start();
    let v = game.view();
    assert_eq!(v.phase, "scene");
    let scene = v.scene.unwrap();
    assert_eq!((scene.id.as_str(), scene.number, scene.count), ("garden", 1, 2));
    assert_eq!(scene.places[0].id, "river");
    assert_eq!(scene.tasks, vec!["drink".to_string()]);
    assert!(!scene.watched && scene.marks.is_empty());

    game.input("go river");
    game.input("watch");
    game.input("mark 1");
    let scene = game.view().scene.unwrap();
    assert_eq!(scene.place.as_deref(), Some("river"));
    assert!(scene.watched);
    assert!(scene.marks[0].marked);

    game.input("next");
    game.input("watch");
    game.input("next");
    let v = game.view();
    assert_eq!(v.phase, "retell");
    assert!(v.scene.is_none());
    let card = v.card.unwrap();
    assert_eq!((card.number, card.count, card.order), (1, 1, false));
    assert_eq!(card.choices.len(), 2);
}

const BEATS: &str = r#"
id = "b"
number = 1
title = "Beats"
witness = "A lion"
passages = ["Genesis 1:1"]
translation = "TEST"

[[scenes]]
id = "s"
title = "Scene"
places = [{ id = "river", name = "The river", lines = [{ id = "p1", layer = "daily_life", text = "Water." }] }]
tasks = [{ id = "t", verb = "rest", lines = [{ id = "t1", layer = "daily_life", text = "You lie down." }] }]
event = [
  { id = "e1", layer = "retelling", ref = "Genesis 1:1", text = "One." },
  { id = "e2", layer = "retelling", ref = "Genesis 1:1", text = "Two." },
  { id = "e3", layer = "retelling", ref = "Genesis 1:1", text = "Three." },
  { id = "e4", layer = "retelling", ref = "Genesis 1:1", text = "Four." },
]
marks = [{ id = "m3", label = "Three", line = "e3" }]

[[scenes.beats]]
id = "b-near"
when = "near man"
hint = "Walk to the man."
lines = ["e1"]

[[scenes.beats]]
id = "b-go"
when = "go river"
lines = ["e2"]

[[scenes.beats]]
id = "b-rest"
when = "rest"
lines = ["e3"]

[[scenes.beats]]
id = "b-ask"
when = "ask"
lines = ["e4"]
ask = { prompt = "What comes next?", options = [{ text = "Four", correct = true, line = "e4" }, { text = "Five" }] }

[retell]
teller = "Old woman"
listener = "Child"

[[retell.cards]]
id = "c1"
prompt = "Q?"
hint = "H."
kind = "pick"
options = [{ text = "One", correct = true, line = "e1" }, { text = "Zero" }]
"#;

#[test]
fn beats_wait_for_their_triggers() {
    let chapter = Chapter::from_toml(BEATS).unwrap();
    let mut game = Game::new(&chapter);
    assert!(system_text(&game.start()).contains("Walk to the man."));
    let next = game.view().scene.unwrap().next.unwrap();
    assert_eq!((next.kind, next.target.as_deref()), ("near", Some("man")));

    // The wrong action does nothing; the right one plays the beat.
    assert!(!system_text(&game.input("watch")).contains("One."));
    assert!(system_text(&game.input("near woman")).contains("Nothing happens"));
    assert!(system_text(&game.input("near man")).contains("One."));

    assert!(system_text(&game.input("go river")).contains("Two."));
    assert!(system_text(&game.input("mark 1")).contains("not seen"));
    let out = system_text(&game.input("do rest"));
    assert!(out.contains("You lie down.") && out.contains("Three."));
    assert!(system_text(&game.input("mark 1")).contains("You will remember"));

    let ask = game.view().scene.unwrap().next.unwrap().ask.unwrap();
    assert_eq!(ask.choices.len(), 2);
    let wrong = ask.choices.iter().position(|c| c.text == "Five").unwrap() + 1;
    let out = system_text(&game.input(&wrong.to_string()));
    assert!(out.contains("Not quite") && out.contains("Four."));
    let scene = game.view().scene.unwrap();
    assert!(scene.watched && scene.next.is_none());
    assert!(system_text(&game.input("next")).contains("Q?"));
}

#[test]
fn a_chapter_without_cards_ends_after_its_scenes_with_its_notes() {
    let text = CHAPTER.split("\n[[retell.cards]]").next().unwrap().replace(
        "translation = \"TEST\"",
        "translation = \"TEST\"\nnotes = [\"A note for the end.\"]",
    );
    let chapter = Chapter::from_toml(&text).unwrap();
    let mut game = Game::new(&chapter);
    game.start();
    game.input("watch");
    game.input("next");
    game.input("watch");
    let out = game.input("next");
    assert!(system_text(&out).contains("Codex unlocked"));
    assert!(system_text(&out).contains("A note for the end."));
    assert!(game.is_done());
}
