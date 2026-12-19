//! Scripture references such as `Genesis 2:7` or `Genesis 1:1-3:24`.

use std::fmt;

/// A single verse, ordered by book, then chapter, then verse.
#[derive(Debug, Clone, PartialEq, Eq, Hash, PartialOrd, Ord)]
pub struct Verse {
    pub book: String,
    pub chapter: u32,
    pub verse: u32,
}

impl fmt::Display for Verse {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{} {}:{}", self.book, self.chapter, self.verse)
    }
}

/// Where verse text comes from. Implemented by `witness-source`, and by
/// small in-memory sources in tests.
pub trait VerseSource {
    /// The translation's short name, for example `KJV`.
    fn name(&self) -> &str;
    /// The text of one verse, if the source has it.
    fn verse(&self, book: &str, chapter: u32, verse: u32) -> Option<&str>;
    /// How many verses a chapter has, if the source has the chapter.
    fn verse_count(&self, book: &str, chapter: u32) -> Option<u32>;
    /// True when independent copies of the translation disagree on this verse,
    /// so a quote from it needs checking against a printed edition.
    fn is_disputed(&self, _book: &str, _chapter: u32, _verse: u32) -> bool {
        false
    }
}

/// A contiguous range of verses within one book.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Reference {
    pub book: String,
    pub start: (u32, u32),
    pub end: (u32, u32),
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum RefError {
    Malformed(String),
    Backwards(String),
    NotInSource(String),
}

impl fmt::Display for RefError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            RefError::Malformed(s) => write!(f, "malformed reference `{s}`"),
            RefError::Backwards(s) => write!(f, "reference `{s}` ends before it starts"),
            RefError::NotInSource(s) => write!(f, "`{s}` is not in the source text"),
        }
    }
}

impl Reference {
    /// Parses `Book C:V`, `Book C:V-V` or `Book C:V-C:V`.
    pub fn parse(input: &str) -> Result<Self, RefError> {
        let malformed = || RefError::Malformed(input.to_string());
        let (book, range) = input.trim().rsplit_once(' ').ok_or_else(malformed)?;
        let (start, end) = match range.split_once('-') {
            Some((a, b)) => (a, Some(b)),
            None => (range, None),
        };
        let start = parse_chapter_verse(start).ok_or_else(malformed)?;
        let end = match end {
            None => start,
            Some(b) if b.contains(':') => parse_chapter_verse(b).ok_or_else(malformed)?,
            Some(b) => (start.0, b.parse().map_err(|_| malformed())?),
        };
        if end < start {
            return Err(RefError::Backwards(input.to_string()));
        }
        Ok(Reference { book: book.trim().to_string(), start, end })
    }

    /// Every verse in the range, checked against the source.
    pub fn verses(&self, source: &dyn VerseSource) -> Result<Vec<Verse>, RefError> {
        let mut out = Vec::new();
        for chapter in self.start.0..=self.end.0 {
            let first = if chapter == self.start.0 { self.start.1 } else { 1 };
            let last = if chapter == self.end.0 {
                self.end.1
            } else {
                source
                    .verse_count(&self.book, chapter)
                    .ok_or_else(|| RefError::NotInSource(format!("{} {chapter}", self.book)))?
            };
            for verse in first..=last {
                let v = Verse { book: self.book.clone(), chapter, verse };
                if source.verse(&v.book, chapter, verse).is_none() {
                    return Err(RefError::NotInSource(v.to_string()));
                }
                out.push(v);
            }
        }
        Ok(out)
    }

    /// The range's text, verses joined by single spaces.
    pub fn text(&self, source: &dyn VerseSource) -> Result<String, RefError> {
        let verses = self.verses(source)?;
        let parts: Vec<&str> = verses
            .iter()
            .filter_map(|v| source.verse(&v.book, v.chapter, v.verse))
            .collect();
        Ok(parts.join(" "))
    }
}

impl fmt::Display for Reference {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let (sc, sv) = self.start;
        let (ec, ev) = self.end;
        if self.start == self.end {
            write!(f, "{} {sc}:{sv}", self.book)
        } else if sc == ec {
            write!(f, "{} {sc}:{sv}-{ev}", self.book)
        } else {
            write!(f, "{} {sc}:{sv}-{ec}:{ev}", self.book)
        }
    }
}

fn parse_chapter_verse(s: &str) -> Option<(u32, u32)> {
    let (c, v) = s.split_once(':')?;
    Some((c.trim().parse().ok()?, v.trim().parse().ok()?))
}

#[cfg(test)]
pub(crate) mod tests {
    use super::*;

    /// A three-chapter book with two verses per chapter, for tests.
    pub struct TinySource;

    impl VerseSource for TinySource {
        fn name(&self) -> &str {
            "TEST"
        }
        fn verse(&self, book: &str, chapter: u32, verse: u32) -> Option<&str> {
            match (book, chapter, verse) {
                ("Genesis", 1, 1) => Some("In the beginning God created the heaven and the earth."),
                ("Genesis", 1, 2) => Some("And the earth was without form, and void."),
                ("Genesis", 2, 1) => Some("Thus the heavens and the earth were finished."),
                ("Genesis", 2, 2) => Some("And on the seventh day God ended his work."),
                ("Genesis", 3, 1) => Some("Now the serpent was more subtil than any beast."),
                ("Genesis", 3, 2) => Some("And the woman said unto the serpent."),
                _ => None,
            }
        }
        fn verse_count(&self, book: &str, chapter: u32) -> Option<u32> {
            (book == "Genesis" && (1..=3).contains(&chapter)).then_some(2)
        }
    }

    #[test]
    fn parses_single_verse() {
        let r = Reference::parse("Genesis 2:7").unwrap();
        assert_eq!((r.book.as_str(), r.start, r.end), ("Genesis", (2, 7), (2, 7)));
    }

    #[test]
    fn parses_ranges_and_numbered_books() {
        assert_eq!(Reference::parse("Genesis 2:16-17").unwrap().end, (2, 17));
        assert_eq!(Reference::parse("Genesis 1:1-3:24").unwrap().end, (3, 24));
        assert_eq!(Reference::parse("1 Samuel 3:4").unwrap().book, "1 Samuel");
    }

    #[test]
    fn rejects_bad_references() {
        assert!(matches!(Reference::parse("Genesis"), Err(RefError::Malformed(_))));
        assert!(matches!(Reference::parse("Genesis 2:9-3"), Err(RefError::Backwards(_))));
    }

    #[test]
    fn expands_across_chapters() {
        let r = Reference::parse("Genesis 1:2-3:1").unwrap();
        let v: Vec<String> = r.verses(&TinySource).unwrap().iter().map(|v| v.to_string()).collect();
        assert_eq!(v, ["Genesis 1:2", "Genesis 2:1", "Genesis 2:2", "Genesis 3:1"]);
    }

    #[test]
    fn missing_verse_is_an_error() {
        let r = Reference::parse("Genesis 1:1-5").unwrap();
        assert!(matches!(r.verses(&TinySource), Err(RefError::NotInSource(_))));
    }

    #[test]
    fn displays_compactly() {
        for s in ["Genesis 2:7", "Genesis 2:16-17", "Genesis 1:1-3:24"] {
            assert_eq!(Reference::parse(s).unwrap().to_string(), s);
        }
    }
}
