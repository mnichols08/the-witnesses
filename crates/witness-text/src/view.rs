//! A snapshot of the game state for graphical clients: what to draw and
//! which buttons to offer. The text output says what happened; the view
//! says where things stand now.

use serde::Serialize;

use crate::{Game, Phase};

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct View {
    /// `scene`, `retell` or `done`.
    pub phase: &'static str,
    pub scene: Option<SceneView>,
    pub card: Option<CardView>,
    pub show_layers: bool,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct SceneView {
    pub id: String,
    pub title: String,
    /// 1-based position of this scene in the chapter.
    pub number: usize,
    pub count: usize,
    /// The id of the place the player is at, if any.
    pub place: Option<String>,
    pub places: Vec<PlaceView>,
    /// Verbs for `do`.
    pub tasks: Vec<String>,
    /// True once the event has been watched, or when there is none.
    pub watched: bool,
    /// Shown only after watching.
    pub marks: Vec<MarkView>,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct PlaceView {
    pub id: String,
    pub name: String,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct MarkView {
    /// The number to send with `mark`.
    pub number: usize,
    pub label: String,
    pub marked: bool,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct CardView {
    pub id: String,
    /// 1-based position of this card in the retell.
    pub number: usize,
    pub count: usize,
    pub prompt: String,
    /// In display order; answer with 1-based numbers.
    pub choices: Vec<String>,
    /// True when the answer is every number in order.
    pub order: bool,
}

impl Game<'_> {
    pub fn view(&self) -> View {
        let (phase, card) = match &self.phase {
            Phase::Scene => ("scene", None),
            Phase::Retell { index, round } => (
                "retell",
                Some(CardView {
                    id: round.card.id.clone(),
                    number: index + 1,
                    count: self.chapter.retell.cards.len(),
                    prompt: round.card.prompt.clone(),
                    choices: round.choices().iter().map(|c| c.to_string()).collect(),
                    order: round.is_order(),
                }),
            ),
            Phase::Done => ("done", None),
        };
        let scene = matches!(self.phase, Phase::Scene).then(|| self.scene_view());
        View { phase, scene, card, show_layers: self.show_layers }
    }

    fn scene_view(&self) -> SceneView {
        let scene = &self.chapter.scenes[self.scene];
        let marks = if self.watched {
            scene
                .marks
                .iter()
                .enumerate()
                .map(|(i, m)| MarkView { number: i + 1, label: m.label.clone(), marked: self.marked.contains(&m.line) })
                .collect()
        } else {
            Vec::new()
        };
        SceneView {
            id: scene.id.clone(),
            title: scene.title.clone(),
            number: self.scene + 1,
            count: self.chapter.scenes.len(),
            place: self.place.map(|i| scene.places[i].id.clone()),
            places: scene.places.iter().map(|p| PlaceView { id: p.id.clone(), name: p.name.clone() }).collect(),
            tasks: scene.tasks.iter().map(|t| t.verb.clone()).collect(),
            watched: self.watched,
            marks,
        }
    }
}
