//! A game session that speaks JSON, so the browser needs no Rust types.
//! Kept free of wasm-bindgen so it can be tested natively.

use witness_chapter::Chapter;
use witness_text::{Game, Out};

pub struct Session {
    game: Game<'static>,
}

impl Session {
    /// Parses a chapter and starts a game. The chapter is leaked on
    /// purpose: it lives as long as the page that plays it.
    pub fn new(chapter_toml: &str) -> Result<Session, String> {
        let chapter = Chapter::from_toml(chapter_toml).map_err(|e| e.to_string())?;
        let chapter: &'static Chapter = Box::leak(Box::new(chapter));
        Ok(Session { game: Game::new(chapter) })
    }

    /// The opening output, as a JSON array.
    pub fn start(&mut self) -> String {
        to_json(&self.game.start())
    }

    /// One command's output, as a JSON array.
    pub fn input(&mut self, line: &str) -> String {
        to_json(&self.game.input(line))
    }

    /// The current state, as a JSON object.
    pub fn view(&self) -> String {
        serde_json::to_string(&self.game.view()).expect("view serializes")
    }
}

fn to_json(out: &[Out]) -> String {
    serde_json::to_string(out).expect("output serializes")
}

#[cfg(test)]
mod tests {
    use super::*;

    const EDEN: &str = include_str!("../../../chapters/01-eden.toml");

    #[test]
    fn speaks_json() {
        let mut s = Session::new(EDEN).unwrap();
        let start: serde_json::Value = serde_json::from_str(&s.start()).unwrap();
        assert_eq!(start[0]["type"], "heading");
        let view: serde_json::Value = serde_json::from_str(&s.view()).unwrap();
        assert_eq!(view["phase"], "scene");
        assert_eq!(view["scene"]["id"], "first-telling");
        let out: serde_json::Value = serde_json::from_str(&s.input("watch")).unwrap();
        let first = &out[0];
        assert_eq!(first["type"], "text");
        assert_eq!(first["value"]["id"], "ft-1-1");
        assert_eq!(first["value"]["reference"], "Genesis 1:1");
    }

    #[test]
    fn bad_chapter_is_an_error() {
        assert!(Session::new("not = [valid").is_err());
    }
}
