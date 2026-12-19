//! WebAssembly bindings. Every method returns JSON strings; see
//! `witness_text::Out` and `witness_text::View` for their shapes.

mod session;

pub use session::Session;

use wasm_bindgen::prelude::*;

/// Chapter 1, embedded at build time. CI checks this file for accuracy
/// before every deploy.
const EDEN: &str = include_str!("../../../chapters/01-eden.toml");

#[wasm_bindgen]
pub struct WitnessGame {
    session: Session,
}

#[wasm_bindgen]
impl WitnessGame {
    /// Starts a game from a chapter's TOML text.
    #[wasm_bindgen(constructor)]
    pub fn new(chapter_toml: &str) -> Result<WitnessGame, JsError> {
        Session::new(chapter_toml).map(|session| WitnessGame { session }).map_err(|e| JsError::new(&e))
    }

    /// Starts a game of chapter 1.
    pub fn eden() -> WitnessGame {
        WitnessGame { session: Session::new(EDEN).expect("chapter 1 parses") }
    }

    pub fn start(&mut self) -> String {
        self.session.start()
    }

    pub fn input(&mut self, line: &str) -> String {
        self.session.input(line)
    }

    pub fn view(&self) -> String {
        self.session.view()
    }
}
