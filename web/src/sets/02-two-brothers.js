// Chapter 2, two brothers: the lamb's pasture, the offerings, the field.
// Genesis names no altar and no fire for the offerings, so none is drawn:
// only what each brother brings. The killing is seen from far off and dim.

const SCENES = {
  'tb-telling': { mode: 'campfire', sky: [] },
  'tb-pasture': {
    mode: 'land',
    biome: 'pasture',
    field: { x: 600, y: 120, w: 330, h: 300 },
    player: { x: 230, y: 420 },
    actors: [
      { id: 'abel', kind: 'person', figure: 'man', x: 320, y: 330 },
      { id: 'cain', kind: 'person', figure: 'man', x: 760, y: 260 },
    ],
    animals: 'flock',
  },
  'tb-field': {
    mode: 'land',
    biome: 'pasture',
    light: 'evening',
    field: { x: 560, y: 100, w: 380, h: 330 },
    player: { x: 260, y: 440 },
    actors: [
      { id: 'abel', kind: 'person', figure: 'man', x: 760, y: 230 },
      { id: 'cain', kind: 'person', figure: 'man', x: 800, y: 240 },
    ],
    animals: 'flock',
  },
  'tb-generations': { mode: 'campfire', sky: [] },
};

const CUES = {
  'tb-4-1': { sky: ['people'] },
  'tb-4-2': { sky: ['beasts'] },
  'tb-follow': { set: { abel: { x: 380, y: 300 } } },
  'tb-4-3': { set: { cain: { x: 560, y: 210, carry: 'basket' } } },
  'tb-4-4': { set: { abel: { x: 470, y: 205, carry: 'lamb' } } },
  'tb-4-5': { set: { cain: { carry: null }, abel: { carry: null } }, props: [{ id: 'basket', kind: 'basket', x: 545, y: 215 }] },
  'tb-4-6': { wind: true },
  'tb-far': { set: { abel: { x: 830, y: 200 }, cain: { x: 860, y: 215 } } },
  'tb-4-8': { dim: 0.35, remove: 'abel' },
  'tb-4-9': { wind: true },
  'tb-4-16': { set: { cain: { x: 1020, y: 200 } } },
  'tb-4-17': { sky: ['garden'] },
  'tb-4-25': { sky: ['man'] },
};

export default {
  id: '02-two-brothers',
  player: 'lamb',
  spots: { field: { x: 520, y: 300 } },
  scenes: SCENES,
  cues: CUES,
  lineSounds: { 'tb-4-4': 'soft_beasts', 'tb-4-6': 'soft_wind_over_waters', 'tb-4-9': 'soft_wind_over_waters' },
  loops: { land: [['soft_ambient_garden', 0.4]] },
  intro: ['You are a lamb in Abel\u2019s flock. You graze, you follow the shepherd, and you see what happens in the field.'],
};
