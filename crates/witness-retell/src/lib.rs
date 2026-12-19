//! Scores the campfire retell. Wrong answers never fail the player: the
//! first earns the listener's gentle question, and after that the line
//! from the story is shown again.

use witness_chapter::{Card, CardKind};

/// What happens after an answer.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Feedback {
    Correct,
    /// Show the card's hint and let the player try again.
    Hint,
    /// Show these story lines again, then let the player try again.
    Reveal(Vec<String>),
    /// The answer could not be read, for example a number out of range.
    Unreadable,
}

/// One card being answered, with its options in display order.
#[derive(Debug, Clone)]
pub struct CardRound<'a> {
    pub card: &'a Card,
    /// `shown[i]` is the authored index of the option displayed at i.
    shown: Vec<usize>,
    wrong: u32,
}

impl<'a> CardRound<'a> {
    pub fn new(card: &'a Card) -> Self {
        CardRound { card, shown: display_order(&card.id, choice_count(card)), wrong: 0 }
    }

    /// The choices' texts, in the order the player sees them.
    pub fn choices(&self) -> Vec<&'a str> {
        let texts: Vec<&str> = match &self.card.kind {
            CardKind::Pick { options } => options.iter().map(|o| o.text.as_str()).collect(),
            CardKind::Order { items } => items.iter().map(|i| i.text.as_str()).collect(),
        };
        self.shown.iter().map(|&i| texts[i]).collect()
    }

    /// Optional picture names, in the same order as `choices`.
    pub fn pictures(&self) -> Vec<Option<&'a str>> {
        let pics: Vec<Option<&str>> = match &self.card.kind {
            CardKind::Pick { options } => options.iter().map(|o| o.picture.as_deref()).collect(),
            CardKind::Order { items } => items.iter().map(|i| i.picture.as_deref()).collect(),
        };
        self.shown.iter().map(|&i| pics[i]).collect()
    }

    pub fn is_order(&self) -> bool {
        matches!(self.card.kind, CardKind::Order { .. })
    }

    /// Takes the player's typed answer, for example `2` or `3 1 4 2`.
    pub fn answer(&mut self, input: &str) -> Feedback {
        let Some(picked) = parse_choices(input, self.shown.len()) else {
            return Feedback::Unreadable;
        };
        let authored: Vec<usize> = picked.iter().map(|&n| self.shown[n - 1]).collect();
        let correct = match &self.card.kind {
            CardKind::Pick { options } => authored.len() == 1 && options[authored[0]].correct,
            CardKind::Order { .. } => {
                authored.len() == self.shown.len() && authored.iter().enumerate().all(|(i, &a)| i == a)
            }
        };
        if correct {
            return Feedback::Correct;
        }
        if self.is_order() && authored.len() != self.shown.len() {
            return Feedback::Unreadable;
        }
        self.wrong += 1;
        if self.wrong == 1 {
            Feedback::Hint
        } else {
            Feedback::Reveal(answer_lines(self.card))
        }
    }
}

fn choice_count(card: &Card) -> usize {
    match &card.kind {
        CardKind::Pick { options } => options.len(),
        CardKind::Order { items } => items.len(),
    }
}

/// The lines that prove the right answer, in story order.
fn answer_lines(card: &Card) -> Vec<String> {
    match &card.kind {
        CardKind::Pick { options } => options.iter().filter(|o| o.correct).filter_map(|o| o.line.clone()).collect(),
        CardKind::Order { items } => items.iter().map(|i| i.line.clone()).collect(),
    }
}

/// Reads 1-based choice numbers separated by spaces or commas. Each
/// number must be in range and used at most once.
pub fn parse_choices(input: &str, count: usize) -> Option<Vec<usize>> {
    let mut out = Vec::new();
    for part in input.split(|c: char| c.is_whitespace() || c == ',').filter(|p| !p.is_empty()) {
        let n: usize = part.parse().ok()?;
        if n == 0 || n > count || out.contains(&n) {
            return None;
        }
        out.push(n);
    }
    (!out.is_empty()).then_some(out)
}

/// A fixed shuffle seeded by the card id, so every player and every
/// platform sees the same order, and the authored order is never shown
/// as-is.
pub fn display_order(seed: &str, count: usize) -> Vec<usize> {
    let mut order: Vec<usize> = (0..count).collect();
    let mut state = fnv1a(seed);
    for i in (1..count).rev() {
        state = state.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
        let j = (state >> 33) as usize % (i + 1);
        order.swap(i, j);
    }
    if count > 1 && order.iter().enumerate().all(|(i, &v)| i == v) {
        order.rotate_left(1);
    }
    order
}

fn fnv1a(s: &str) -> u64 {
    s.bytes().fold(0xcbf29ce484222325, |h, b| (h ^ b as u64).wrapping_mul(0x100000001b3))
}

#[cfg(test)]
mod tests {
    use super::*;
    use witness_chapter::{OrderItem, PickOption};

    fn pick_card() -> Card {
        let opt = |text: &str, correct: bool| PickOption {
            text: text.into(),
            correct,
            line: correct.then(|| "l-fig".to_string()),
            picture: None,
        };
        Card {
            id: "what-sewn".into(),
            prompt: "What did they sew together?".into(),
            hint: "What tree's leaves did they use?".into(),
            kind: CardKind::Pick { options: vec![opt("Fig leaves", true), opt("Palm leaves", false), opt("Skins", false)] },
        }
    }

    fn order_card() -> Card {
        let item = |t: &str| OrderItem { text: t.into(), line: format!("l-{t}"), picture: None };
        Card {
            id: "events".into(),
            prompt: "Put these in order.".into(),
            hint: "What happened first?".into(),
            kind: CardKind::Order { items: vec![item("a"), item("b"), item("c"), item("d")] },
        }
    }

    fn shown_number(round: &CardRound, text: &str) -> usize {
        round.choices().iter().position(|c| *c == text).unwrap() + 1
    }

    #[test]
    fn display_order_is_stable_and_never_identity() {
        assert_eq!(display_order("x", 5), display_order("x", 5));
        for seed in ["a", "b", "c", "events", "what-sewn"] {
            let o = display_order(seed, 4);
            assert_ne!(o, vec![0, 1, 2, 3]);
            let mut sorted = o.clone();
            sorted.sort();
            assert_eq!(sorted, vec![0, 1, 2, 3]);
        }
    }

    #[test]
    fn parses_choices() {
        assert_eq!(parse_choices("3 1, 2", 3), Some(vec![3, 1, 2]));
        assert_eq!(parse_choices("4", 3), None);
        assert_eq!(parse_choices("1 1", 3), None);
        assert_eq!(parse_choices("", 3), None);
        assert_eq!(parse_choices("x", 3), None);
    }

    #[test]
    fn pick_hint_then_reveal_then_correct() {
        let card = pick_card();
        let mut round = CardRound::new(&card);
        let wrong = shown_number(&round, "Skins").to_string();
        assert_eq!(round.answer(&wrong), Feedback::Hint);
        assert_eq!(round.answer(&wrong), Feedback::Reveal(vec!["l-fig".into()]));
        let right = shown_number(&round, "Fig leaves").to_string();
        assert_eq!(round.answer(&right), Feedback::Correct);
    }

    #[test]
    fn order_must_be_complete_and_correct() {
        let card = order_card();
        let mut round = CardRound::new(&card);
        let n = |t| shown_number(&round, t);
        let right = format!("{} {} {} {}", n("a"), n("b"), n("c"), n("d"));
        let wrong = format!("{} {} {} {}", n("b"), n("a"), n("c"), n("d"));
        let partial = format!("{} {}", n("a"), n("b"));
        assert_eq!(round.answer(&partial), Feedback::Unreadable);
        assert_eq!(round.answer(&wrong), Feedback::Hint);
        assert_eq!(round.answer(&right), Feedback::Correct);
    }
}
