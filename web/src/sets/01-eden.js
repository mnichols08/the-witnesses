// Chapter 1, the garden: how each scene looks and changes as lines play.
// Art direction only; every word comes from chapters/01-eden.toml.

import { EDEN_REGIONS } from '../world.js';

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

export default {
  id: '01-eden',
  player: 'lion',
  titleArt: true,
  regions: EDEN_REGIONS,
  spots: { east: { x: 880, y: 300 } },
  scenes: SCENES,
  cues: CUES,
  lineSounds: {
    'ft-1-2': 'soft_wind_over_waters', 'ft-1-3': 'soft_light_burst', 'ft-1-9': 'land_rising',
    'ft-1-14': 'celestial_appearance', 'ft-1-20': 'soft_water_creatures', 'ft-1-24': 'soft_beasts',
    'gp-2-4': 'mist_rising', 'gp-2-8': 'plants_rustle', 'gp-2-10': 'gentle_river', 'gp-turn': 'soft_lion',
    'nm-2-19': 'soft_beasts', 'sp-3-1': 'plants_rustle', 'cd-3-8': 'soft_wind_over_waters', 'gt-3-24': 'flaming_sword_whoosh',
  },
  loops: { garden: [['soft_ambient_garden', 0.45], ['gentle_river', 'river']] },
  intro: [
    'You are a lion. You have no words of your own. You wander, you watch, and you remember.',
  ],
};
