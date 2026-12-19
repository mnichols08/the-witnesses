//! The text game engine. It takes typed commands and returns structured
//! output, so a terminal, a web page, or later Godot can each render it
//! their own way. It does no input or output itself.

mod output;
mod view;

pub use output::Out;
pub use view::{AskView, CardView, ChoiceView, MarkView, NextView, PlaceView, SceneView, View};

use witness_chapter::{Chapter, Layer, Line, PickOption, Scene, Step, Trigger};
use witness_retell::{CardRound, Feedback};

pub(crate) enum Phase<'a> {
    Scene,
    Retell { index: usize, round: CardRound<'a> },
    Done,
}

pub struct Game<'a> {
    pub(crate) chapter: &'a Chapter,
    pub(crate) scene: usize,
    pub(crate) place: Option<usize>,
    /// How many of the scene's steps have played.
    pub(crate) beat: usize,
    /// Ids of event lines shown so far in this scene.
    pub(crate) shown: Vec<String>,
    pub(crate) marked: Vec<String>,
    pub(crate) show_layers: bool,
    pub(crate) phase: Phase<'a>,
}

impl<'a> Game<'a> {
    pub fn new(chapter: &'a Chapter) -> Self {
        Game {
            chapter,
            scene: 0,
            place: None,
            beat: 0,
            shown: Vec::new(),
            marked: Vec::new(),
            show_layers: false,
            phase: Phase::Scene,
        }
    }

    pub fn is_done(&self) -> bool {
        matches!(self.phase, Phase::Done)
    }

    /// The opening output: chapter title and the first scene.
    pub fn start(&mut self) -> Vec<Out> {
        let mut out = vec![
            Out::Heading(format!("Chapter {}: {}", self.chapter.number, self.chapter.title)),
            Out::System(format!("You are {}. Type `help` for commands.", self.chapter.witness.to_lowercase())),
        ];
        out.extend(self.enter_scene());
        out
    }

    /// Handles one line of player input.
    pub fn input(&mut self, raw: &str) -> Vec<Out> {
        let input = raw.trim().to_lowercase();
        let (command, rest) = input.split_once(' ').unwrap_or((input.as_str(), ""));
        match command {
            "help" => return self.help(),
            "layers" => return self.toggle_layers(),
            "words" => return self.words(),
            _ => {}
        }
        match self.phase {
            Phase::Scene => self.scene_command(command, rest.trim()),
            Phase::Retell { .. } => self.retell_answer(&input),
            Phase::Done => vec![Out::System("The chapter is finished.".into())],
        }
    }

    fn current(&self) -> &'a Scene {
        &self.chapter.scenes[self.scene]
    }

    pub(crate) fn steps(&self) -> Vec<Step<'a>> {
        self.current().steps()
    }

    /// The step waiting to be set off, if any.
    pub(crate) fn next_step(&self) -> Option<Step<'a>> {
        self.steps().into_iter().nth(self.beat)
    }

    /// True once every step of the scene has played.
    pub(crate) fn watched(&self) -> bool {
        self.beat >= self.steps().len()
    }

    fn text(&self, line: &Line) -> Out {
        Out::text(line, self.show_layers)
    }

    fn texts(&self, lines: &[Line]) -> Vec<Out> {
        lines.iter().map(|l| self.text(l)).collect()
    }

    fn enter_scene(&mut self) -> Vec<Out> {
        let scene = self.current();
        self.place = None;
        self.beat = 0;
        self.shown.clear();
        let mut out = vec![Out::Heading(scene.title.clone())];
        out.extend(self.texts(&scene.intro));
        out.extend(self.options());
        out
    }

    /// What the player can do now, ending with what sets off the next moment.
    fn options(&self) -> Vec<Out> {
        let scene = self.current();
        let mut parts = Vec::new();
        if !scene.places.is_empty() {
            let names: Vec<&str> = scene.places.iter().map(|p| p.name.as_str()).collect();
            parts.push(format!("Places: {}.", names.join(", ")));
        }
        if !scene.tasks.is_empty() {
            let verbs: Vec<String> = scene.tasks.iter().map(|t| format!("`do {}`", t.verb)).collect();
            parts.push(format!("You can {}.", verbs.join(", ")));
        }
        let mut out = Vec::new();
        match self.next_step() {
            None => parts.push("Type `next` to move on.".to_string()),
            Some(step) => {
                let how = match step.trigger {
                    Trigger::Watch => "Type `watch`.".to_string(),
                    Trigger::Rest => "Type `rest`.".to_string(),
                    Trigger::Near(t) => format!("Type `near {t}`."),
                    Trigger::Go(p) => format!("Type `go {p}`."),
                    Trigger::Ask => String::new(),
                };
                let hint = step.hint.unwrap_or("Something is about to happen.");
                parts.push(format!("{hint} {how}").trim().to_string());
                out.push(Out::System(parts.join(" ")));
                out.extend(self.present_ask(&step));
                return out;
            }
        }
        out.push(Out::System(parts.join(" ")));
        out
    }

    fn present_ask(&self, step: &Step<'a>) -> Vec<Out> {
        let Some(ask) = step.ask else { return Vec::new() };
        let mut out = vec![Out::Prompt(ask.prompt.clone())];
        for (i, choice) in ask_choices(step).iter().enumerate() {
            out.push(Out::System(format!("  {}. {}", i + 1, choice.text)));
        }
        out.push(Out::System("Type the number of your guess.".into()));
        out
    }

    fn scene_command(&mut self, command: &str, rest: &str) -> Vec<Out> {
        if let Some(step) = self.next_step() {
            if step.trigger == Trigger::Ask && command.parse::<usize>().is_ok() {
                return self.answer_ask(&step, command);
            }
        }
        match command {
            "look" | "l" => self.look(),
            "go" => self.go(rest),
            "do" if rest == "rest" => self.rest(),
            "do" => self.do_task(rest),
            "rest" => self.rest(),
            "near" => self.near(rest),
            "watch" | "w" => self.watch(),
            "mark" | "m" => self.mark(rest),
            "notes" => self.notes(),
            "next" | "n" => self.next(),
            _ => vec![Out::System("Nothing happens. Type `help` for commands.".into())],
        }
    }

    /// Plays the next step if this action is the one it waits for.
    fn trigger(&mut self, action: Trigger) -> Vec<Out> {
        match self.next_step() {
            Some(step) if step.trigger == action => self.play(&step),
            _ => Vec::new(),
        }
    }

    fn play(&mut self, step: &Step<'a>) -> Vec<Out> {
        self.beat += 1;
        let mut out: Vec<Out> = step.lines.iter().map(|l| self.text(l)).collect();
        self.shown.extend(step.lines.iter().map(|l| l.id.clone()));
        let scene = self.current();
        let new_marks: Vec<String> = scene
            .marks
            .iter()
            .enumerate()
            .filter(|(_, m)| step.lines.iter().any(|l| l.id == m.line))
            .map(|(i, m)| format!("  {}. {}", i + 1, m.label))
            .collect();
        if !new_marks.is_empty() {
            out.push(Out::System("Details you could remember (`mark` and a number):".into()));
            out.extend(new_marks.into_iter().map(Out::System));
        }
        out.extend(self.options());
        out
    }

    fn answer_ask(&mut self, step: &Step<'a>, input: &str) -> Vec<Out> {
        let choices = ask_choices(step);
        let picked = witness_retell::parse_choices(input, choices.len()).filter(|p| p.len() == 1);
        let Some(picked) = picked else { return self.present_ask(step) };
        let right = choices[picked[0] - 1].correct;
        let mut out = vec![Out::Feedback(if right {
            "Yes. Listen.".to_string()
        } else {
            "Not quite. Listen to what comes next.".to_string()
        })];
        out.extend(self.play(step));
        out
    }

    fn look(&self) -> Vec<Out> {
        let scene = self.current();
        let mut out = match self.place {
            Some(i) => self.texts(&scene.places[i].lines),
            None => self.texts(&scene.intro),
        };
        out.extend(self.options());
        out
    }

    fn go(&mut self, target: &str) -> Vec<Out> {
        let scene = self.current();
        let found = scene.places.iter().position(|p| {
            p.id.to_lowercase().starts_with(target) || p.name.to_lowercase().contains(target)
        });
        match (target.is_empty(), found) {
            (false, Some(i)) => {
                self.place = Some(i);
                let mut out = vec![Out::Heading(scene.places[i].name.clone())];
                out.extend(self.texts(&scene.places[i].lines));
                out.extend(self.trigger(Trigger::Go(&scene.places[i].id)));
                out
            }
            _ => vec![Out::System("You cannot go there. Type `look` to see the places.".into())],
        }
    }

    fn near(&mut self, target: &str) -> Vec<Out> {
        let out = self.trigger(Trigger::Near(target));
        if out.is_empty() {
            vec![Out::System("Nothing happens there yet.".into())]
        } else {
            out
        }
    }

    fn rest(&mut self) -> Vec<Out> {
        let mut out = self.current().tasks.iter().find(|t| t.verb == "rest").map(|t| self.texts(&t.lines)).unwrap_or_default();
        out.extend(self.trigger(Trigger::Rest));
        if out.is_empty() {
            out.push(Out::System("You lie down for a while.".into()));
        }
        out
    }

    fn do_task(&self, verb: &str) -> Vec<Out> {
        match self.current().tasks.iter().find(|t| t.verb == verb) {
            Some(task) => self.texts(&task.lines),
            None => vec![Out::System("That is not something you can do here.".into())],
        }
    }

    fn watch(&mut self) -> Vec<Out> {
        match self.next_step() {
            None => vec![Out::System("Nothing more happens here. Type `next`.".into())],
            Some(step) if step.trigger == Trigger::Watch => self.play(&step),
            Some(_) => self.options(),
        }
    }

    fn mark(&mut self, which: &str) -> Vec<Out> {
        let scene = self.current();
        let index = which.parse::<usize>().ok().and_then(|n| n.checked_sub(1));
        match index.and_then(|i| scene.marks.get(i)) {
            Some(mark) if !self.shown.contains(&mark.line) => {
                vec![Out::System("You have not seen that yet.".into())]
            }
            Some(mark) if self.marked.contains(&mark.line) => {
                vec![Out::Feedback(format!("You already remember: {}.", mark.label))]
            }
            Some(mark) => {
                self.marked.push(mark.line.clone());
                vec![Out::Feedback(format!("You will remember: {}.", mark.label))]
            }
            None => vec![Out::System("Type `mark` and the number of a detail.".into())],
        }
    }

    fn notes(&self) -> Vec<Out> {
        if self.marked.is_empty() {
            return vec![Out::System("You have not marked anything yet.".into())];
        }
        let labels = self.chapter.scenes.iter().flat_map(|s| &s.marks).filter(|m| self.marked.contains(&m.line));
        labels.map(|m| Out::System(format!("- {}", m.label))).collect()
    }

    fn next(&mut self) -> Vec<Out> {
        if !self.watched() {
            return self.options();
        }
        if self.scene + 1 < self.chapter.scenes.len() {
            self.scene += 1;
            return self.enter_scene();
        }
        self.start_retell()
    }

    fn start_retell(&mut self) -> Vec<Out> {
        let retell = &self.chapter.retell;
        // A chapter may end without a retelling (the last one ends on a question).
        if retell.cards.is_empty() {
            self.phase = Phase::Done;
            return self.finish();
        }
        let mut out = vec![Out::Heading("The campfire".into())];
        out.extend(self.texts(&retell.intro));
        out.push(Out::System(format!("{} tells the story to {}.", retell.teller, lower_first(&retell.listener))));
        self.phase = Phase::Retell { index: 0, round: CardRound::new(&retell.cards[0]) };
        out.extend(self.present_card());
        out
    }

    fn present_card(&self) -> Vec<Out> {
        let Phase::Retell { round, .. } = &self.phase else { return vec![] };
        let mut out = vec![Out::Prompt(round.card.prompt.clone())];
        for (i, choice) in round.choices().iter().enumerate() {
            out.push(Out::System(format!("  {}. {}", i + 1, choice)));
        }
        out.push(Out::System(if round.is_order() {
            "Type the numbers in order, for example `2 4 1 3`.".into()
        } else {
            "Type the number of your answer.".into()
        }));
        out
    }

    fn retell_answer(&mut self, input: &str) -> Vec<Out> {
        let Phase::Retell { index, round } = &mut self.phase else { return vec![] };
        let index = *index;
        let listener = self.chapter.retell.listener.clone();
        match round.answer(input) {
            Feedback::Correct => self.after_correct(index),
            Feedback::Hint => vec![Out::Feedback(format!("{listener} asks: {}", round.card.hint))],
            Feedback::Reveal(ids) => {
                let mut out = vec![Out::Feedback("You think back to what you saw:".into())];
                out.extend(ids.iter().filter_map(|id| self.chapter.line(id)).map(|at| self.text(at.line)));
                out.extend(self.present_card());
                out
            }
            Feedback::Unreadable => self.present_card(),
        }
    }

    fn after_correct(&mut self, index: usize) -> Vec<Out> {
        let cards = &self.chapter.retell.cards;
        let mut out = vec![Out::Feedback(format!("{} nods.", self.chapter.retell.listener))];
        if index + 1 < cards.len() {
            self.phase = Phase::Retell { index: index + 1, round: CardRound::new(&cards[index + 1]) };
            out.extend(self.present_card());
        } else {
            self.phase = Phase::Done;
            out.extend(self.finish());
        }
        out
    }

    fn finish(&self) -> Vec<Out> {
        let mut out = vec![
            Out::Heading("Codex unlocked".into()),
            Out::System(format!("Passages: {}.", self.chapter.passages.join(", "))),
        ];
        out.extend(self.chapter.notes.iter().map(|n| Out::System(n.clone())));
        out.extend(self.words());
        out
    }

    fn words(&self) -> Vec<Out> {
        self.chapter
            .words
            .iter()
            .map(|w| Out::Word {
                hebrew: w.hebrew.clone(),
                translit: w.translit.clone(),
                meaning: w.meaning.clone(),
                reference: w.reference.clone(),
            })
            .collect()
    }

    fn toggle_layers(&mut self) -> Vec<Out> {
        self.show_layers = !self.show_layers;
        let state = if self.show_layers { "on" } else { "off" };
        vec![Out::System(format!(
            "Layer labels {state}. [{}] is quoted, [{}] is described from the text, [{}] is invented.",
            Layer::Scripture.label(),
            Layer::Retelling.label(),
            Layer::DailyLife.label()
        ))]
    }

    fn help(&self) -> Vec<Out> {
        let lines = [
            "look: see where you are",
            "go <place>: walk somewhere",
            "do <action>: do a small task",
            "watch: watch what happens",
            "mark <number>: remember a detail",
            "notes: what you remember",
            "next: move on",
            "layers: show which lines are scripture, retelling, or invented",
            "words: the Hebrew words of this chapter",
        ];
        lines.iter().map(|l| Out::System(l.to_string())).collect()
    }
}

/// An ask's options in display order: a fixed shuffle seeded by the beat id.
pub(crate) fn ask_choices<'a>(step: &Step<'a>) -> Vec<&'a PickOption> {
    let Some(ask) = step.ask else { return Vec::new() };
    witness_retell::display_order(step.id, ask.options.len()).into_iter().map(|i| &ask.options[i]).collect()
}

/// `The child` becomes `the child`, for use mid-sentence.
fn lower_first(s: &str) -> String {
    let mut chars = s.chars();
    match chars.next() {
        Some(c) => c.to_lowercase().chain(chars).collect(),
        None => String::new(),
    }
}

#[cfg(test)]
mod tests;
