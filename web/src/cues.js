// How a scene looks, and how it changes as story lines play.
//
// Each chapter has a "set" in ./sets/: its scenes (mode, light, actors,
// props) and cues keyed by line id. Art direction only: the words always
// come from the checked chapter file. Rules from the design doc: God is
// never shown (a voice is wind and light), angels are light, and people
// are distant silhouettes with no faces.

const clone = (v) => JSON.parse(JSON.stringify(v));

/** The look of a scene after the lines in `seen` have played. Pure. */
export function sceneState(set, sceneId, seen = new Set()) {
  const base = set?.scenes?.[sceneId];
  if (!base) return { mode: 'blank' };
  const state = {
    ...clone(base),
    sky: clone(base.sky ?? []),
    actors: clone(base.actors ?? []),
    props: clone(base.props ?? []),
  };
  state.effects = clone(base.effects ?? {});
  for (const id of seen) {
    const cue = set.cues?.[id];
    if (cue) applyCue(state, cue);
  }
  return state;
}

function applyCue(state, cue) {
  if (cue.sky) state.sky.push(...cue.sky);
  for (const actor of [].concat(cue.add ?? [])) {
    if (!state.actors.some((a) => a.id === actor.id)) state.actors.push({ ...actor });
  }
  for (const id of [].concat(cue.remove ?? [])) state.actors = state.actors.filter((a) => a.id !== id);
  if (cue.set) {
    for (const [id, change] of Object.entries(cue.set)) {
      const actor = state.actors.find((a) => a.id === id);
      if (actor) Object.assign(actor, change);
    }
  }
  for (const prop of [].concat(cue.props ?? [])) {
    const have = state.props.find((p) => p.id === prop.id);
    if (have) Object.assign(have, prop);
    else state.props.push({ ...prop });
  }
  for (const id of [].concat(cue.removeProps ?? [])) state.props = state.props.filter((p) => p.id !== id);
  for (const key of ['light', 'lionTo', 'biome', 'water', 'leaf', 'waterTint', 'herd', 'backdrop']) if (key in cue) state[key] = cue[key];
  if (cue.effects) Object.assign(state.effects, clone(cue.effects));
  for (const key of ['gather', 'glow', 'serpent', 'fruit', 'wind', 'flame', 'rain', 'bow', 'babble', 'board', 'scatter', 'raven', 'smoke', 'dim']) {
    if (key in cue) state.effects[key] = cue[key];
  }
}

export function isCampfire(set, sceneId) {
  return set?.scenes?.[sceneId]?.mode === 'campfire';
}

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

/**
 * Where the next beat wants the player to go, if anywhere: an actor on
 * screen, a named spot in the set, or the middle of a place.
 */
export function targetPoint(set, next, actors = []) {
  if (!next?.target) return null;
  if (next.kind === 'near') {
    const actor = actors.find((a) => a.id === next.target);
    if (actor) return { x: actor.x, y: actor.y };
    return set?.spots?.[next.target] ?? null;
  }
  if (next.kind === 'go') {
    const r = (set?.regions ?? []).find((g) => g.id === next.target);
    if (!r) return null;
    return r.shape === 'circle' ? { x: r.x, y: r.y } : { x: r.x + r.w / 2, y: r.y + r.h / 2 };
  }
  return null;
}

/** How close the player must come for a `near` beat to play, in world units. */
export const NEAR_DISTANCE = 70;
