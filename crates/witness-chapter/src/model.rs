//! The chapter data format. Chapters are written in TOML by authors and
//! loaded here; nothing in this module touches the file system.

use serde::{Deserialize, Serialize};

/// Which kind of text a line is. Every line belongs to exactly one layer.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Deserialize, Serialize)]
#[serde(rename_all = "snake_case")]
pub enum Layer {
    /// Quoted word for word from the chapter's translation.
    Scripture,
    /// A plain description of what the passage says happened.
    Retelling,
    /// Invented background for the witness: senses, chores, setting.
    DailyLife,
}

impl Layer {
    /// True for layers that come from the text and may carry answers.
    pub fn is_from_text(self) -> bool {
        matches!(self, Layer::Scripture | Layer::Retelling)
    }

    pub fn label(self) -> &'static str {
        match self {
            Layer::Scripture => "scripture",
            Layer::Retelling => "retelling",
            Layer::DailyLife => "daily life",
        }
    }
}

/// One line of text the player reads.
#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct Line {
    pub id: String,
    pub layer: Layer,
    pub text: String,
    /// Verse reference. Required for scripture and retelling, forbidden
    /// for daily life.
    #[serde(rename = "ref", default)]
    pub reference: Option<String>,
    /// Historical or archaeological source for a daily-life line.
    #[serde(default)]
    pub source: Option<String>,
}

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct Chapter {
    pub id: String,
    pub number: u32,
    pub title: String,
    /// Who the player is, for example `A lion`.
    pub witness: String,
    /// The passages this chapter must cover, for example `Genesis 1:1-3:24`.
    pub passages: Vec<String>,
    /// Short name of the translation quoted, for example `KJV`.
    pub translation: String,
    #[serde(default)]
    pub words: Vec<Word>,
    pub scenes: Vec<Scene>,
    pub retell: Retell,
}

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct Scene {
    pub id: String,
    pub title: String,
    /// Shown when the scene begins.
    #[serde(default)]
    pub intro: Vec<Line>,
    /// Places the player can `go` to and `look` at.
    #[serde(default)]
    pub places: Vec<Place>,
    /// Small actions the player can `do`.
    #[serde(default)]
    pub tasks: Vec<Task>,
    /// The story event, shown when the player chooses to `watch`.
    #[serde(default)]
    pub event: Vec<Line>,
    /// Details the player can `mark` after watching.
    #[serde(default)]
    pub marks: Vec<Mark>,
}

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct Place {
    pub id: String,
    pub name: String,
    pub lines: Vec<Line>,
}

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct Task {
    pub id: String,
    /// The word the player types after `do`, for example `drink`.
    pub verb: String,
    pub lines: Vec<Line>,
}

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct Mark {
    pub id: String,
    pub label: String,
    /// The line this detail comes from.
    pub line: String,
}

/// A Hebrew word taught in the chapter.
#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct Word {
    pub hebrew: String,
    pub translit: String,
    pub meaning: String,
    #[serde(rename = "ref")]
    pub reference: String,
    /// Set to true only after a Hebrew scholar has checked the entry.
    #[serde(default)]
    pub reviewed: bool,
}

/// The campfire at the end of the chapter.
#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct Retell {
    pub teller: String,
    pub listener: String,
    #[serde(default)]
    pub intro: Vec<Line>,
    pub cards: Vec<Card>,
}

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct Card {
    pub id: String,
    pub prompt: String,
    /// The listener's gentle question after a wrong answer.
    pub hint: String,
    #[serde(flatten)]
    pub kind: CardKind,
}

#[derive(Debug, Clone, Deserialize, Serialize)]
#[serde(tag = "kind", rename_all = "snake_case")]
pub enum CardKind {
    /// Choose the one true detail.
    Pick { options: Vec<PickOption> },
    /// Put events in order. Items are written in the correct order.
    Order { items: Vec<OrderItem> },
}

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct PickOption {
    pub text: String,
    #[serde(default)]
    pub correct: bool,
    /// The line that proves a correct option. Wrong options have none.
    #[serde(default)]
    pub line: Option<String>,
}

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct OrderItem {
    pub text: String,
    pub line: String,
}

/// Where a line sits in the chapter, for error messages and replays.
#[derive(Debug, Clone, Copy)]
pub struct LineAt<'a> {
    pub scene: Option<&'a str>,
    pub line: &'a Line,
}

impl Chapter {
    pub fn from_toml(source: &str) -> Result<Self, toml::de::Error> {
        toml::from_str(source)
    }

    /// Every line in the chapter, in reading order.
    pub fn lines(&self) -> Vec<LineAt<'_>> {
        let mut out = Vec::new();
        for scene in &self.scenes {
            let at = |line| LineAt { scene: Some(scene.id.as_str()), line };
            out.extend(scene.intro.iter().map(at));
            for place in &scene.places {
                out.extend(place.lines.iter().map(at));
            }
            for task in &scene.tasks {
                out.extend(task.lines.iter().map(at));
            }
            out.extend(scene.event.iter().map(at));
        }
        out.extend(self.retell.intro.iter().map(|line| LineAt { scene: None, line }));
        out
    }

    pub fn line(&self, id: &str) -> Option<LineAt<'_>> {
        self.lines().into_iter().find(|l| l.line.id == id)
    }
}
