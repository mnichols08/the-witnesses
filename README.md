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

Each chapter is one script in `tools/authoring/`, built on `tools/chapter_writer.py`. The script holds the words (scripture is copied straight from the source by reference, so quotes cannot drift, and a disputed verse refuses to be quoted) and the look of each scene. Running it writes `chapters/<id>.toml`, `web/src/sets/<id>.js` and the picker's catalog (from `tools/plan.py`). Then run `cargo run -p witness-cli -- check chapters/<id>.toml`. `npm test` in `web/` checks that the set only points at scenes, lines and targets the chapter really has, and that every `near` target is on screen when its beat comes.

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

The browser client follows the design rules: God is never shown (the voice in the cool of the day is wind and light), cherubims are light, and people are faceless silhouettes seen from a distance. Visual cues live in `web/src/cues.js`, keyed by chapter line ids, so the words always come from the checked chapter file.

Sound effects live in `web/assets/sound/`, prepared by `tools/prepare_sound.py` (even loudness, seamless loops); which story line plays which sound is in `web/src/sounds.js`. God's voice is never voiced: in the cool of the day it is only wind.

Painted art lives in `web/assets/`, listed in `manifest.json`; any image that is missing falls back to shapes drawn in code. `tools/prepare_art.py` keys out the magenta background of generated sprites, slices sprite sheets into frames, and writes the manifest. The prompts used are in `art/PROMPTS.md`.

After the first chapter the scenes use painted art too. Each land scene has a painted backdrop in `web/assets/scenes/<scene id>.webp` (prompts in `art/scene_prompts.json`, made by `tools/art_prompts.py`). Props, beasts and people use painted sprites in `web/assets/sprites/` (prompts in `art/sprite_prompts.json`), cut out with `tools/key_sprite.py`. A sprite replaces a drawn prop when there is a painting for the prop's state (the ark, Babel and the temple each have one per building stage) and is fitted into the box the drawn version would fill (`web/src/kit/sprites.js`). The story's moments have paintings too: the parted sea, the pillar of cloud and of fire, the cloud on Sinai, fire falling at Carmel, smoke, and Jacob's stairway, shown as light with no figures (`web/src/kit/effects.js`). People are hooded figures with their faces in shadow. Hills and peaks are left out where a painted backdrop already shows them.

The art follows the text where the text is specific: the tree of knowledge has no apples (Genesis never names the fruit), the serpent is shown only as grass moving (its form before Genesis 3:14 is not described), and the man and woman are faceless silhouettes that change to fig-leaf aprons (3:7) and coats of skins (3:21).

## Status

All 55 chapters in 7 acts are playable in the browser and the terminal. Every chapter passes `witness check` with every verse it lists covered.

**Act 1: Beginnings**

- 1. The Garden (Genesis 1–3): a lion
- 2. Two Brothers (Genesis 4): a lamb
- 3. The Flood (Genesis 6–9): a dove
- 4. The Tower (Genesis 11): a brickmaker's child

**Act 2: Patriarchs**

- 5. The Call (Genesis 12–15): a servant child in Abram's camp
- 6. The Visitors (Genesis 17–19): the servant child, older
- 7. The Well (Genesis 21): a water carrier
- 8. The Mountain (Genesis 22): a young servant left at the foot of the mountain
- 9. The Camels (Genesis 24): a camel handler in a caravan
- 10. The Twins (Genesis 25–27): a servant in Rebekah's tent
- 11. Laban's Wells (Genesis 28–31): a young shepherd at Laban's wells
- 12. The River (Genesis 32–33): a servant in Jacob's camp
- 13. The Coat (Genesis 37): a herd boy at Dothan
- 14. The Dreams (Genesis 39–41): a prison keeper's child in Egypt
- 15. The Grain (Genesis 42–50): a grain-house worker

**Act 3: Exodus and the wilderness**

- 16. The Brickyards (Exodus 1–4): a child in the brickyards of Goshen
- 17. The Plagues (Exodus 5–12): a Hebrew child in Goshen
- 18. The Sea (Exodus 13–15): a child in the crowd
- 19. Manna (Exodus 15–17): a child in the camp
- 20. Sinai (Exodus 19–24): a child at the foot of Sinai
- 21. The Tabernacle (Exodus 25–40): a helper to the craftsmen
- 22. The Spies (Numbers 13–14): a child who grows up in the desert
- 23. The Donkey (Numbers 22–24): Balaam's donkey
- 24. Nebo (Deuteronomy 31–34): a young guide at the edge of the land

**Act 4: The land**

- 25. Jericho (Joshua 1–6): a child of Rahab's household
- 26. Gibeon (Joshua 9–10, 24): a Gibeonite water carrier
- 27. Deborah (Judges 4–5): a water carrier at Deborah's palm
- 28. The Jars (Judges 6–8): a jar maker's child
- 29. Samson (Judges 13–16): a child in Zorah
- 30. Ruth (Ruth 1–4): a gleaner beside Ruth

**Act 5: The kingdom**

- 31. Shiloh (1 Samuel 1–3): a temple child at Shiloh
- 32. The Cart (1 Samuel 4–6): a cow harnessed to a cart
- 33. A King (1 Samuel 8–11): a donkey herder at Gibeah
- 34. The Sling (1 Samuel 16–17): a water boy in Saul's camp
- 35. The Cave (1 Samuel 18–24): a harpist's attendant
- 36. The Procession (2 Samuel 5–7): a Levite's child in a procession
- 37. The Parable (2 Samuel 11–18): a scribe's apprentice
- 38. The Temple (1 Kings 3–10): a stonemason's helper
- 39. The Split (1 Kings 11–12): a conscripted laborer

**Act 6: The prophets**

- 40. Zarephath (1 Kings 17): a widow's child at Zarephath
- 41. Carmel (1 Kings 18–19): a crowd member at Mount Carmel
- 42. The Jordan (2 Kings 5): a chariot driver for Naaman
- 43. Jonah (Jonah 1–4): a sailor on Jonah's ship
- 44. The Market (Amos, Hosea): a market child in northern Israel
- 45. The Tunnel (2 Kings 18–20): a child in the tunnel crew
- 46. The Scroll (2 Kings 22–23): a temple repair worker's child
- 47. The Potter (Jeremiah 18–38): a scribe's helper to Baruch
- 48. The Siege (2 Kings 25, Lamentations): a child in the besieged city

**Act 7: Exile and return**

- 49. By the River (Psalm 137, Ezekiel): a captive child by the river
- 50. The Furnace (Daniel 3): a metalworker's child at Dura
- 51. The Den (Daniel 6): a lion in the den
- 52. Esther (Esther 1–10): a palace maid in Susa
- 53. The Foundation (Ezra 1–6): a returning child
- 54. The Wall (Nehemiah 1–8): a wall builder's child
- 55. What Next? (Malachi): a child at the rebuilt temple

- Each chapter covers chosen passages, listed in its file and its script's notes; some passages are left for the codex on purpose (for example Genesis 6:1–4, 19:4–14, Judges 19–21, and violent endings that are told in one line rather than shown). The poetry and wisdom books (Job, Psalms, Proverbs, Ecclesiastes, Song of Songs) do not yet have their campfire interludes.
- All quotes are checked word for word against the KJV. The source text for all 39 Old Testament books is in `sources/kjv/`; about 146 verses where two copies disagree are listed in `sources/kjv/disputed.json`, and quoting one of them is an error (retell it instead).
- Chapters 2–55 use scenes drawn in code (`web/src/land.js` and `web/src/kit/`); only Eden uses painted art so far.
- The Hebrew and Aramaic words, every retelling, and the codex notes on other traditions still need review by a Hebrew scholar and by readers from the Jewish, Christian, and Muslim traditions.
