// What each scene looks like, and how it changes as story lines play.
// Art direction only: the words come from the chapter file. Rules from the
// design doc: God is never shown (a voice is wind and light), angels are
// light, and people are distant silhouettes with no faces.
//
// sceneState(sceneId, seen) is pure: `seen` is the set of line ids shown so far.

const SCENES = {
  'first-telling': { mode: 'campfire', sky: [] },
  'garden-planted': { mode: 'campfire', sky: [] },
  naming: {
    mode: 'garden',
    light: 'day',
    lion: { x: 760, y: 470 },
    actors: [{ id: 'man', kind: 'person', x: 430, y: 250 }],
    animals: 'many',
  },
  'deep-sleep': {
    mode: 'garden',
    light: 'day',
    lion: { x: 360, y: 420 },
    actors: [{ id: 'man', kind: 'person', x: 470, y: 405, pose: 'lying' }],
    animals: 'few',
  },
  serpent: {
    mode: 'garden',
    light: 'day',
    lion: { x: 650, y: 420 },
    actors: [
      { id: 'woman', kind: 'person', x: 500, y: 400 },
      { id: 'man', kind: 'person', x: 570, y: 410 },
    ],
    animals: 'few',
  },
  'cool-of-day': {
    mode: 'garden',
    light: 'evening',
    lion: { x: 380, y: 450 },
    actors: [
      { id: 'woman', kind: 'person', x: 480, y: 405, tint: 'fig' },
      { id: 'man', kind: 'person', x: 550, y: 410, tint: 'fig' },
    ],
    animals: 'none',
  },
  gate: {
    mode: 'garden',
    light: 'morning',
    lion: { x: 780, y: 250 },
    actors: [{ id: 'man', kind: 'person', x: 520, y: 410, tint: 'skins' }],
    animals: 'none',
    eastTrees: true,
  },
};

// Changes keyed by line id, applied in the order the lines were seen.
const CUES = {
  // The old woman's telling: a picture forms in the smoke above the fire.
  'ft-1-1': { sky: ['earth'] },
  'ft-1-2': { sky: ['deep'] },
  'ft-1-3': { sky: ['light'] },
  'ft-1-6': { sky: ['firmament'] },
  'ft-1-9': { sky: ['land', 'plants'] },
  'ft-1-14': { sky: ['sun', 'moon', 'stars'] },
  'ft-1-20': { sky: ['fish', 'birds'] },
  'ft-1-24': { sky: ['beasts'] },
  'ft-1-27': { sky: ['people'] },
  'ft-2-1': { sky: ['rest'] },
  'gp-2-4': { sky: ['mist'] },
  'gp-2-7': { sky: ['man'] },
  'gp-2-8': { sky: ['garden'] },
  'gp-2-9': { sky: ['two-trees'] },
  'gp-2-10': { sky: ['four-rivers'] },
  'gp-2-16': { sky: ['one-tree'] },
  'gp-turn': { sky: ['lion'] },

  // The garden, through the lion's eyes.
  'nm-2-19': { gather: true },
  'nm-walk': { lionTo: { x: 470, y: 290 } },
  'ds-2-21': { glow: { x: 470, y: 405 } },
  'ds-2-22': { add: { id: 'woman', kind: 'person', x: 525, y: 395 }, glow: null },
  'ds-2-23': { set: { man: { pose: 'standing', y: 400 } } },
  'sp-3-1': { serpent: { x: 455, y: 380 } },
  'sp-3-6': { fruit: true },
  'sp-3-7': { set: { man: { tint: 'fig' }, woman: { tint: 'fig' } } },
  'cd-3-8': { wind: true, set: { man: { x: 150, y: 330 }, woman: { x: 185, y: 360 } } },
  'cd-3-21': { set: { man: { tint: 'skins' }, woman: { tint: 'skins' } } },
  'gt-3-23': { set: { man: { x: 1010, y: 300 } } },
  'gt-3-24': { flame: { x: 925, y: 300 } },
  'gt-night': { light: 'night' },
};

const clone = (v) => JSON.parse(JSON.stringify(v));

export function sceneState(sceneId, seen = new Set()) {
  const base = SCENES[sceneId];
  if (!base) return { mode: 'blank' };
  const state = { ...clone(base), sky: clone(base.sky ?? []), actors: clone(base.actors ?? []) };
  state.effects = {};
  for (const id of seen) {
    const cue = CUES[id];
    if (cue) applyCue(state, cue);
  }
  return state;
}

function applyCue(state, cue) {
  if (cue.sky) state.sky.push(...cue.sky);
  if (cue.add && !state.actors.some((a) => a.id === cue.add.id)) state.actors.push({ ...cue.add });
  if (cue.set) {
    for (const [id, change] of Object.entries(cue.set)) {
      const actor = state.actors.find((a) => a.id === id);
      if (actor) Object.assign(actor, change);
    }
  }
  if (cue.light) state.light = cue.light;
  if (cue.lionTo) state.lionTo = cue.lionTo;
  for (const key of ['gather', 'glow', 'serpent', 'fruit', 'wind', 'flame']) {
    if (key in cue) state.effects[key] = cue[key];
  }
}

/** Scenes with a story told at the fire instead of a garden to roam. */
export function isCampfire(sceneId) {
  return SCENES[sceneId]?.mode === 'campfire';
}

export const SCENE_IDS = Object.keys(SCENES);
export const CUE_IDS = Object.keys(CUES);

// The painted picture for each part of the telling. When several have been
// told, the newest one shows.
const VISION_LAYERS = {
  earth: 'vision_deep',
  deep: 'vision_deep',
  light: 'vision_light',
  firmament: 'vision_firmament',
  land: 'vision_land',
  plants: 'vision_plants',
  sun: 'vision_lights',
  moon: 'vision_lights',
  stars: 'vision_lights',
  fish: 'vision_creatures',
  birds: 'vision_creatures',
  beasts: 'vision_beasts',
  people: 'vision_people',
  mist: 'vision_mist',
  man: 'vision_man',
  garden: 'vision_garden',
  'two-trees': 'vision_two_trees',
  'four-rivers': 'vision_rivers',
  'one-tree': 'vision_two_trees',
  lion: 'vision_lion',
};

export function visionLayer(sky) {
  for (let i = sky.length - 1; i >= 0; i--) {
    const layer = VISION_LAYERS[sky[i]];
    if (layer) return layer;
  }
  return null;
}

export const VISION_LAYER_NAMES = [...new Set(Object.values(VISION_LAYERS))];

// Named spots a beat can ask the lion to walk to (`near <spot>`).
export const SPOTS = {
  east: { x: 880, y: 300 },
};

/**
 * Where the next beat wants the player to go, if anywhere.
 * `next` is the engine's view of the next beat; `actors` are the people on screen.
 */
export function targetPoint(next, actors = [], regions = []) {
  if (!next?.target) return null;
  if (next.kind === 'near') {
    const actor = actors.find((a) => a.id === next.target);
    if (actor) return { x: actor.x, y: actor.y };
    return SPOTS[next.target] ?? null;
  }
  if (next.kind === 'go') {
    const r = regions.find((g) => g.id === next.target);
    if (!r) return null;
    return r.shape === 'circle' ? { x: r.x, y: r.y } : { x: r.x + r.w / 2, y: r.y + r.h / 2 };
  }
  return null;
}

/** How close the lion must come for a `near` beat to play, in world units. */
export const NEAR_DISTANCE = 70;
