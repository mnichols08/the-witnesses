use serde::Serialize;
use witness_chapter::{Layer, Line};

/// One piece of output for a renderer to show.
#[derive(Debug, Clone, PartialEq, Serialize)]
#[serde(tag = "type", content = "value", rename_all = "snake_case")]
pub enum Out {
    Heading(String),
    /// Story text. `layer` and `reference` are set only when the player
    /// has layer labels on; scripture always carries its reference.
    Text {
        id: String,
        text: String,
        layer: Option<Layer>,
        reference: Option<String>,
    },
    /// A retell question.
    Prompt(String),
    /// Command help and options, mostly for the terminal.
    System(String),
    /// A response to the player: a remembered detail, the listener's
    /// question or nod.
    Feedback(String),
    Word {
        hebrew: String,
        translit: String,
        meaning: String,
        reference: String,
    },
}

impl Out {
    pub(crate) fn text(line: &Line, show_layers: bool) -> Out {
        let cite = show_layers || line.layer == Layer::Scripture;
        Out::Text {
            id: line.id.clone(),
            text: line.text.clone(),
            layer: show_layers.then_some(line.layer),
            reference: if cite { line.reference.clone() } else { None },
        }
    }
}
