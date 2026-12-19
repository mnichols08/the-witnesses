//! Chapter data format and accuracy checks for The Witnesses.
//!
//! This crate does no file or network access, so it compiles to wasm.

mod model;
mod reference;
mod validate;

pub use model::{
    Ask, Beat, Card, CardKind, Chapter, Layer, Line, LineAt, Mark, OrderItem, PickOption, Place, Retell, Scene, Step,
    Task, Trigger, Word,
};
pub use reference::{RefError, Reference, Verse, VerseSource};
pub use validate::{validate, Finding, Report, Severity};
