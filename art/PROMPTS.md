# Art prompts

Prompts for generating the game's art with an image model. Raw output goes through `tools/prepare_art.py`, which keys out the magenta background and writes game-ready files to `web/assets/`.

Paste the **shared style** block first in every new session, then one asset prompt.

## Shared style

```text
You are creating 2D game art for "The Witnesses," an educational game that teaches the Hebrew Bible through the eyes of ordinary witnesses. Chapter 1 is the Garden of Eden (Genesis 1–3), seen by a lion.

STYLE: top-down 3/4 view like a classic 2D adventure game. Soft painterly style with gentle shading and light from the upper left. Calm, warm, peaceful. Not photoreal, not pixel art, not cartoonish. Match the attached reference images exactly in brushwork, outline softness and color.
PALETTE: grass #8fb866 to #6f9a4c, water #4a86b8, trunks #6b4a2b, leaves #4f8a3c.
LIGHT: neutral midday. The game adds morning, evening and night tints itself.
BACKGROUND: every sprite on solid flat #FF00FF magenta, with no gradient. Paint each sprite's own ground shadow in dark green-gray, never magenta.
NEVER: text, letters, symbols, halos, glowing outlines, or any depiction of God.
SCALE: a standing lion is about a quarter as tall as an orchard tree.
```

Attach `tree_of_life.png` and `grass.png` from `web/assets/` as style references.

## 1. Tree of knowledge (replace)

```text
Asset: tree_of_knowledge, a single tree sprite, about 940x1060.
Genesis never names its fruit, so it must NOT look like an apple: no stems with leaves on top, no apple shape, no shine. Use small oval fruits in deep red-orange (#c9654a), hanging in loose clusters of two or three. Taller and slightly narrower than the reference tree, with deeper green leaves (#3f6b47) and a straight trunk. It must not look sinister, holy, glowing, or marked in any way. It is simply a different tree.
```

## 2. Orchard tree variants

```text
Assets: orchard_tree_b and orchard_tree_c, two separate tree sprites, each about 930x1080, same scale as the reference tree.
- orchard_tree_b: a fig tree. Broad lobed fig leaves, a low spreading shape, and small purple-green figs. (Fig leaves appear in Genesis 3:7, so fig trees fit the garden.)
- orchard_tree_c: a slender tree with small round golden-yellow fruit in clusters. No apples.
Each tree has its own soft ground shadow.
```

## 3. The lion

```text
Asset: lion sprite sheet. One row of 8 frames on magenta, each frame 256x256, facing RIGHT, same lion in every frame:
1-4: walk cycle; 5: standing still; 6: lying down resting, head up; 7: head lowered to drink; 8: mouth open in a roar, but calm, not aggressive.
An adult male lion with a full golden-brown mane, gentle expression, soft painterly style. Seen from the same 3/4 top-down angle as the trees. A small ground shadow under each frame. No blood, no prey, no aggression: this lion lives in peace with the other animals (Genesis 1:30).
```

## 4. Other animals

```text
Asset: animal sprite sheet on magenta. Each frame 192x192, all facing RIGHT:
Row 1: cattle, an ancient Near Eastern breed (lean, reddish-brown, curved horns, NOT a black-and-white dairy cow): standing, walk frame A, walk frame B, head down grazing.
Row 2: a lamb (cream-white wool): standing, walk A, walk B, lying down.
Row 3: a goat (brown and white): standing, walk A, walk B, grazing.
Row 4: a small songbird seen from above at 96x96, wings up, wings down, perched.
Peaceful, no predators and prey interacting.
```

## 5. People seen from a distance

```text
Asset: figure sprite sheet on magenta, each frame 128x192, for the man and the woman of Genesis 2–3.
RULES: these are distant, faceless silhouettes in soft dark umber (#4a4038), with no face, no hair detail, no anatomy and no skin rendering. They read only as a person shape, the way someone looks far off at dusk. The man is slightly taller and broader; the woman has a softer outline and longer hair as a silhouette shape only.
Frames for EACH of the two figures:
1: standing; 2: walking A; 3: walking B; 4: lying asleep on the ground (side view of the silhouette).
Then the same 4 frames again with an apron of green fig leaves at the waist (Genesis 3:7), and again wearing simple brown coats of animal skins from shoulder to knee (Genesis 3:21).
```

## 6. The serpent

```text
Asset: serpent_trail sprite strip on magenta, 4 frames, each 256x128.
Genesis does not describe the serpent's form before Genesis 3:14, so do NOT draw a snake or any creature. Draw only a line of tall grass parting and bending as something unseen moves low through it, left to right, in 4 animation frames.
```

## 7. The campfire camp

```text
Assets for the night campfire scene, on magenta unless noted:
- camp_background: 1920x1200, NOT on magenta. A night scene from slightly above: dark starry sky in the upper half (leave the top center fairly empty, since the game paints a story vision there), low dark hills, and two or three ancient goat-hair tents (dark, rectangular, low-pitched, with wooden poles), lit warmly from below by an unseen fire at bottom center. Leave the bottom center clear for the fire and the people.
- fire: 4 animation frames, each 256x256, a small wood fire on a ring of stones.
- old_woman: 256x256, an elderly woman seen from behind at a slight angle, seated on the ground wrapped in a dark shawl, as a silhouette lit at the edges by firelight. No face.
- child: 192x192, a small child seen from behind, seated with knees up, the same lighting. No face.
```

## 8. Ground details

```text
Small ground details on magenta, each 128x128, same style and scale:
- grass_tuft_1, grass_tuft_2, grass_tuft_3: low clumps of grass
- flowers_1, flowers_2, flowers_3: small low clusters of wildflowers in white, yellow and pale pink
- stones_1, stones_2: smooth river stones
- reeds_2: a second, smaller clump of river reeds
```

## After generating

1. Save each image with the asset name above (`.jpg` or `.png`) in one folder.
2. Add new names to `ART` in `tools/prepare_art.py` and `ART_NAMES` in `web/src/assets.js`.
3. Run `python3 tools/prepare_art.py <folder>`.

## Round 3: what is still drawn in code

These replace the last shapes the game draws itself. Use the shared style block first, as before.

### 9. Garden ground

Status: still needed. The first try came back as a small portrait GIF (380x508); the game needs a still landscape image at 1920x1200. Add this line to the prompt: "Output a single still PNG, landscape, exactly 1920 pixels wide and 1200 pixels tall. Not a GIF, not portrait."

```text
Asset: garden_ground, 1920x1200, NOT on magenta. The whole garden floor seen from above, as one painting, with NO trees, animals, people, paths or large rocks (the game places those as sprites). Positions are given as percent of width (x) and height (y):
- A river enters at the left edge at y=10% and flows right in a gentle wave between y=8% and y=16%. At x=72%, y=10% it splits into four heads: one runs to the top edge at x=86%; one to the right edge at y=3%; one to the right edge at y=20%; one to the right edge at y=29%. Grassy banks with a thin line of damp earth; no reeds (the game adds them).
- A circle of pale sunlit earth and short grass centred at x=54%, y=57%, radius about 13% of the width, with soft edges.
- A lighter meadow with tiny wildflowers as a soft ellipse centred at x=83%, y=82%, about 21% wide and 20% tall (as radii).
- Everything else is plain garden grass matching the reference grass tile.
```

### 10. The flaming sword

```text
Asset: flaming_sword, 8 frames on magenta, each 256x256. A single long blade made of flame, with no hilt, no hand and no figure, centred in the frame and turning: frame 1 points up, and each next frame rotates it 45 degrees clockwise, so the 8 frames make one full turn ("a flaming sword which turned every way", Genesis 3:24). White-gold core, orange edges, soft glow fading into the magenta. The cherubims are shown separately as plain light, so do not draw any angel, wings or face.
```

### 11. More lion poses

```text
Asset: lion_extra sprite sheet on magenta, each frame 256x256, the same lion as the reference sheet:
Row 1: 2 frames facing right, head raised, mouth open in a calm roar (not aggressive, no teeth bared at anything).
Row 2: 6-frame walk cycle seen from behind, walking up-screen (away from the viewer).
Row 3: 6-frame walk cycle seen from the front, walking down-screen (toward the viewer).
```

### 12. The picture in the firelight

The old woman's telling forms a picture in the night sky. Each layer is drawn alone, in the same place, so the game can add them one by one as she speaks.

```text
Asset: vision layers, each 800x800 on magenta. Every layer uses the same circular frame: a circle 760 pixels across, centred. Paint as if formed from smoke lit by a fire: soft, warm grey-gold, gentle, slightly dreamlike. Each layer contains ONLY its own element in its own place, so the layers stack cleanly in this order:
- vision_deep: dark rolling waters across the lower half, with wind moving over them (Genesis 1:2). No figure and no face anywhere.
- vision_light: a soft burst of light, upper centre.
- vision_firmament: a band of sky blue dividing faint waters above from the waters below.
- vision_land: dry land rising from the water in the lower third.
- vision_plants: grass, seed plants and fruit trees on that land.
- vision_lights: a large sun upper left, a smaller moon upper right, scattered stars.
- vision_creatures: fish and one great whale in the water, birds in the sky.
- vision_beasts: cattle, a creeping thing and wild beasts standing on the land.
- vision_people: two tiny faceless silhouettes standing together on the land.
Then a second set for the next telling, same frame:
- vision_mist: white mist rising from bare ground (Genesis 2:6).
- vision_man: one tiny faceless silhouette standing on the ground.
- vision_garden: a small garden of trees.
- vision_two_trees: two distinct trees at the centre, one broad with gold fruit, one taller with red-orange oval fruit.
- vision_rivers: one river from the centre parting into four heads.
- vision_lion: a small lion standing in the garden.
```

### 13. Title, sharing and icons

```text
Assets:
- title_art, 1600x900, NOT on magenta: the garden at dawn seen from a distance, a river, scattered trees, and a lion resting in the grass. No people. Keep the left third calm and simple, because the game sets the title text there. No text in the image.
- social_preview, 1200x630, NOT on magenta: the same scene, cropped for a link preview. No text.
- app_icon, 1024x1024, NOT on magenta: a lion's head in profile facing right, on a warm amber circle, simple enough to read at 32x32.
- heirloom_lamp, 512x512 on magenta: a small ancient clay oil lamp, as used in the ancient Near East (a shallow bowl pinched into a spout), with a few small scratched tally marks on its side. Later chapters add a mark for each teller.
- parchment, 512x512, NOT on magenta, seamless tile: warm old parchment for the retell cards and the codex.
```
