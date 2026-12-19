# The Witnesses

A single-player educational game that teaches the Hebrew Bible (Old Testament) from Genesis to the return from exile. You never play a prophet or a leader. You are a bystander: an animal, a child, a servant, a neighbor. At the end of every chapter you tell the story back at a campfire.

**Play chapter 1 in the browser:** https://mnichols08.github.io/the-witnesses/

The Rust engine runs in the browser as WebAssembly; the page draws the world on a canvas. A Godot client comes later and reads the same chapter files.

## Run it

```sh
cargo run -p witness-cli -- check chapters/01-eden.toml   # accuracy checks
cargo run -p witness-cli -- play chapters/01-eden.toml    # play in the terminal
cargo test --workspace                                    # all tests, including a full playthrough of every chapter
```

In the terminal game, type `help`. Type `layers` to label every line as scripture, retelling, or invented.

To run the browser version locally (needs the `wasm32-unknown-unknown` target and `wasm-bindgen-cli` 0.2.130):

```sh
cargo build --release --target wasm32-unknown-unknown -p witness-wasm
wasm-bindgen --target web --no-typescript --out-dir web/pkg target/wasm32-unknown-unknown/release/witness_wasm.wasm
cd web && python3 -m http.server 8000      # then open http://localhost:8000
npm test                                   # the web client's own tests
```

Every push to `main` runs the tests and accuracy checks, then deploys to GitHub Pages.

## How it plays

The scene takes the whole screen. Story lines appear one at a time as captions, and the full text is always in the **Scroll**. The story waits for the player: each scene's event is split into **beats**, and each beat has a trigger in the chapter file:

| Trigger | The player |
| --- | --- |
| `watch` | taps Watch or Listen |
| `rest` | lies down (Rest) |
| `near <actor or spot>` | walks the lion close to someone or somewhere; a marker shows where |
| `go <place>` | walks into a place in the garden |
| `ask` | guesses what the text says next, from pictures, before hearing it |

After each beat, small lights appear for details worth remembering; tapping one keeps it for the campfire. The checker makes sure beats cover every event line exactly once and in order, and that every guess's right answer cites the text.

On a phone held upright, the camera follows the lion so the figures stay large.

## How accuracy is enforced

Every line of a chapter is in one of three layers:

| Layer | What it is | Rules the checker enforces |
| --- | --- | --- |
| `scripture` | Quoted text | Needs a verse reference; must match the source text word for word; no ellipses |
| `retelling` | Plain description of what the verses say | Needs a verse reference; no quotation marks, so no one speaks words the text does not give |
| `daily_life` | Invented detail for the witness | May not carry a verse reference; no quotation marks |

The checker also fails a chapter when:

- a reference is outside the chapter's passages, or names a verse the source does not have;
- a retell answer rests on a `daily_life` line instead of the text;
- a pick card does not have exactly one correct option, or a wrong option cites a line;
- any id is used twice.

It warns when a verse in the chapter's passages is not covered, and when a Hebrew word has not been checked by a scholar (`reviewed = true`).

The checker cannot judge whether a retelling's meaning is faithful. That is what human review is for.

## Adding a chapter

Write the chapter as a script in `tools/authoring/` using `tools/chapter_writer.py`, which copies scripture straight from the source so quotes can't drift. Run it to make the TOML, then `cargo run -p witness-cli -- check chapters/<id>.toml`. Add a scene set in `web/src/sets/<id>.js` (what each scene looks like and what changes on each line) and list it in `web/src/sets/index.js`. `npm test` in `web/` checks that the set only points at scenes, lines and targets the chapter really has.

## Layout

| Path | What |
| --- | --- |
| `crates/witness-chapter` | Chapter data format, verse references, and the accuracy checks |
| `crates/witness-source` | Loads source texts from JSON |
| `crates/witness-retell` | Campfire retell scoring and hints |
| `crates/witness-text` | The text game engine: commands in, structured output out |
| `crates/witness-cli` | The `witness` command: `check` and `play` |
| `crates/witness-wasm` | WebAssembly bindings: the engine as JSON in and out |
| `web/` | Browser client: canvas world, story panel, campfire retell (`@witness/web`) |
| `chapters/` | One TOML file per chapter |
| `sources/` | Public-domain scripture text, see `sources/SOURCES.md` |

Every crate except `witness-cli` does no file or OS access, so they compile to wasm.

## Art rules

The browser client draws everything in code. It follows the design rules: God is never shown (the voice in the cool of the day is wind and light), cherubims are light, and people are faceless silhouettes seen from a distance. Visual cues live in `web/src/cues.js`, keyed by chapter line ids, so the words always come from the checked chapter file.

Sound effects live in `web/assets/sound/`, prepared by `tools/prepare_sound.py` (even loudness, seamless loops); which story line plays which sound is in `web/src/sounds.js`. God's voice is never voiced: in the cool of the day it is only wind.

Painted art lives in `web/assets/`, listed in `manifest.json`; any image that is missing falls back to shapes drawn in code. `tools/prepare_art.py` keys out the magenta background of generated sprites, slices sprite sheets into frames, and writes the manifest. The prompts used are in `art/PROMPTS.md`.

The art follows the text where the text is specific: the tree of knowledge has no apples (Genesis never names the fruit), the serpent is shown only as grass moving (its form before Genesis 3:14 is not described), and the man and woman are faceless silhouettes that change to fig-leaf aprons (3:7) and coats of skins (3:21).

## Status

- Act 1, Beginnings, is playable in the browser and the terminal:
  - Chapter 1, The Garden (Genesis 1–3): you are a lion. 80 of 80 verses.
  - Chapter 2, The Two Brothers (Genesis 4): you are a lamb in Abel's flock. 26 of 26 verses.
  - Chapter 3, The Flood (Genesis 6:5–9:17): you are the dove. 81 of 81 verses. Genesis 6:1–4 and 9:18–29 are not yet covered.
  - Chapter 4, Babel (Genesis 11:1–9): you are a brickmaker's child. 9 of 9 verses.
- All quotes are checked word for word against the KJV. The source text for all 39 Old Testament books is in `sources/kjv/`; about 146 verses where two copies disagree are listed in `sources/kjv/disputed.json`, and quoting one of them is an error (retell it instead).
- Chapters 2–4 use scenes drawn in code (`web/src/land.js`); only Eden uses painted art so far.
- The Hebrew words and every chapter still need review by a Hebrew scholar and by readers from the Jewish, Christian, and Muslim traditions.
