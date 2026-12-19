//! A snapshot of the game state for graphical clients: what to draw and
//! which buttons to offer. The text output says what happened; the view
//! says where things stand now.

use serde::Serialize;

use crate::{ask_choices, Game, Phase};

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
    /// True once every moment of the scene has played.
    pub watched: bool,
    /// What sets off the next moment, until the scene is watched.
    pub next: Option<NextView>,
    /// Details whose line has been shown, so they can be marked.
    pub marks: Vec<MarkView>,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct NextView {
    pub id: String,
    /// `watch`, `rest`, `ask`, `near` or `go`.
    pub kind: &'static str,
    /// For `near` and `go`: the actor, spot or place id.
    pub target: Option<String>,
    pub hint: Option<String>,
    pub ask: Option<AskView>,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct AskView {
    pub prompt: String,
    /// In display order; answer with a 1-based number.
    pub choices: Vec<ChoiceView>,
}

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct ChoiceView {
    pub text: String,
    pub picture: Option<String>,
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
    /// Optional picture names, in the same order as `choices`.
    pub pictures: Vec<Option<String>>,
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
                    pictures: round.pictures().iter().map(|p| p.map(str::to_string)).collect(),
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
        let marks = scene
            .marks
            .iter()
            .enumerate()
            .filter(|(_, m)| self.shown.contains(&m.line))
            .map(|(i, m)| MarkView { number: i + 1, label: m.label.clone(), marked: self.marked.contains(&m.line) })
            .collect();
        let next = self.next_step().map(|step| NextView {
            id: step.id.to_string(),
            kind: step.trigger.kind(),
            target: step.trigger.target().map(str::to_string),
            hint: step.hint.map(str::to_string),
            ask: step.ask.map(|ask| AskView {
                prompt: ask.prompt.clone(),
                choices: ask_choices(&step)
                    .into_iter()
                    .map(|o| ChoiceView { text: o.text.clone(), picture: o.picture.clone() })
                    .collect(),
            }),
        });
        SceneView {
            id: scene.id.clone(),
            title: scene.title.clone(),
            number: self.scene + 1,
            count: self.chapter.scenes.len(),
            place: self.place.map(|i| scene.places[i].id.clone()),
            places: scene.places.iter().map(|p| PlaceView { id: p.id.clone(), name: p.name.clone() }).collect(),
            tasks: scene.tasks.iter().map(|t| t.verb.clone()).collect(),
            watched: self.watched(),
            next,
            marks,
        }
    }
}
