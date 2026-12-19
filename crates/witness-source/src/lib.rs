//! Scripture text loaded from JSON, one file per book.
//!
//! The JSON shape is `{ "book": "Genesis", "chapters": [ { "chapter": "1",
//! "verses": [ { "verse": "1", "text": "..." } ] } ] }`. Loading takes a
//! string, not a path, so this crate also compiles to wasm.

use std::collections::{HashMap, HashSet};

use serde::Deserialize;
use witness_chapter::VerseSource;

#[derive(Deserialize)]
struct BookJson {
    book: String,
    chapters: Vec<ChapterJson>,
}

#[derive(Deserialize)]
struct ChapterJson {
    verses: Vec<VerseJson>,
}

#[derive(Deserialize)]
struct VerseJson {
    verse: String,
    text: String,
}

/// An in-memory translation built from one or more book files.
#[derive(Debug, Default)]
pub struct Translation {
    name: String,
    /// book -> chapters -> verses, all 1-based through index + 1.
    books: HashMap<String, Vec<Vec<String>>>,
    /// Verses where independent copies disagree: (book, chapter, verse).
    disputed: HashSet<(String, u32, u32)>,
}

#[derive(Debug)]
pub enum LoadError {
    Json(serde_json::Error),
    VerseOutOfOrder { book: String, chapter: usize, found: String },
}

impl std::fmt::Display for LoadError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match self {
            LoadError::Json(e) => write!(f, "invalid book JSON: {e}"),
            LoadError::VerseOutOfOrder { book, chapter, found } => {
                write!(f, "{book} {chapter}: verse `{found}` is out of order")
            }
        }
    }
}

impl std::error::Error for LoadError {}

impl Translation {
    pub fn new(name: impl Into<String>) -> Self {
        Translation { name: name.into(), books: HashMap::new(), disputed: HashSet::new() }
    }

    /// Adds one book. Verses must be numbered 1, 2, 3 and so on, so a
    /// missing or shuffled verse is caught at load time.
    /// Returns the book's name.
    pub fn add_book_json(&mut self, json: &str) -> Result<String, LoadError> {
        let book: BookJson = serde_json::from_str(json).map_err(LoadError::Json)?;
        let mut chapters = Vec::with_capacity(book.chapters.len());
        for (ci, chapter) in book.chapters.into_iter().enumerate() {
            let mut verses = Vec::with_capacity(chapter.verses.len());
            for (vi, verse) in chapter.verses.into_iter().enumerate() {
                if verse.verse.trim() != (vi + 1).to_string() {
                    return Err(LoadError::VerseOutOfOrder { book: book.book, chapter: ci + 1, found: verse.verse });
                }
                verses.push(verse.text.trim().to_string());
            }
            chapters.push(verses);
        }
        self.books.insert(book.book.clone(), chapters);
        Ok(book.book)
    }

    /// Loads the disputed-verse list: `{ "Genesis": ["11:3", ...], ... }`.
    pub fn add_disputed_json(&mut self, json: &str) -> Result<(), LoadError> {
        let list: HashMap<String, Vec<String>> = serde_json::from_str(json).map_err(LoadError::Json)?;
        for (book, refs) in list {
            for r in refs {
                if let Some((c, v)) = r.split_once(':') {
                    if let (Ok(c), Ok(v)) = (c.parse(), v.parse()) {
                        self.disputed.insert((book.clone(), c, v));
                    }
                }
            }
        }
        Ok(())
    }

    fn chapter(&self, book: &str, chapter: u32) -> Option<&Vec<String>> {
        self.books.get(book)?.get((chapter as usize).checked_sub(1)?)
    }
}

impl VerseSource for Translation {
    fn name(&self) -> &str {
        &self.name
    }

    fn verse(&self, book: &str, chapter: u32, verse: u32) -> Option<&str> {
        self.chapter(book, chapter)?.get((verse as usize).checked_sub(1)?).map(String::as_str)
    }

    fn verse_count(&self, book: &str, chapter: u32) -> Option<u32> {
        self.chapter(book, chapter).map(|v| v.len() as u32)
    }

    fn is_disputed(&self, book: &str, chapter: u32, verse: u32) -> bool {
        self.disputed.contains(&(book.to_string(), chapter, verse))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    const BOOK: &str = r#"{"book":"Genesis","chapters":[
        {"chapter":"1","verses":[{"verse":"1","text":"In the beginning."},{"verse":"2","text":"And the earth."}]}
    ]}"#;

    #[test]
    fn loads_and_looks_up_verses() {
        let mut t = Translation::new("KJV");
        assert_eq!(t.add_book_json(BOOK).unwrap(), "Genesis");
        assert_eq!(t.verse("Genesis", 1, 2), Some("And the earth."));
        assert_eq!(t.verse_count("Genesis", 1), Some(2));
        assert_eq!(t.verse("Genesis", 1, 3), None);
        assert_eq!(t.verse("Genesis", 0, 1), None);
        assert_eq!(t.verse("Exodus", 1, 1), None);
    }

    #[test]
    fn knows_disputed_verses() {
        let mut t = Translation::new("KJV");
        t.add_book_json(BOOK).unwrap();
        t.add_disputed_json(r#"{"Genesis": ["1:2"]}"#).unwrap();
        assert!(t.is_disputed("Genesis", 1, 2));
        assert!(!t.is_disputed("Genesis", 1, 1));
    }

    #[test]
    fn rejects_out_of_order_verses() {
        let mut t = Translation::new("KJV");
        let bad = BOOK.replace(r#""verse":"2""#, r#""verse":"3""#);
        assert!(matches!(t.add_book_json(&bad), Err(LoadError::VerseOutOfOrder { .. })));
    }
}
