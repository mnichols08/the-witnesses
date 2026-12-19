// Chapter 4, Babel: a brickmaker's child on the plain of Shinar.

const builders = [
  { id: 'b1', kind: 'person', figure: 'man', x: 300, y: 430 },
  { id: 'b2', kind: 'person', figure: 'woman', x: 360, y: 460 },
  { id: 'b3', kind: 'person', figure: 'man', x: 620, y: 420, carry: 'brick' },
  { id: 'b4', kind: 'person', figure: 'man', x: 700, y: 470 },
  { id: 'b5', kind: 'person', figure: 'woman', x: 560, y: 500 },
];
const tower = (stage, extra = {}) => ({ id: 'tower', kind: 'tower', x: 480, y: 330, stage, ...extra });

const SCENES = {
  'bb-plain': {
    mode: 'land', biome: 'plain', player: { x: 480, y: 520 }, river: { y: 575, width: 34 },
    props: [
      { id: 'pit', kind: 'claypit', x: 220, y: 470 },
      { id: 'bricks1', kind: 'bricks', x: 560, y: 360, rows: 2, cols: 8 },
      { id: 'bricks2', kind: 'bricks', x: 740, y: 300, rows: 3, cols: 6 },
      { id: 'tent1', kind: 'tent', x: 120, y: 180 },
      { id: 'tent2', kind: 'tent', x: 260, y: 150 },
    ],
    actors: builders,
  },
  'bb-tower': {
    mode: 'land', biome: 'plain', player: { x: 820, y: 520 },
    props: [
      tower(2),
      { id: 'h1', kind: 'house', x: 140, y: 470 }, { id: 'h2', kind: 'house', x: 200, y: 520 },
      { id: 'h3', kind: 'house', x: 780, y: 220 }, { id: 'h4', kind: 'house', x: 850, y: 270 },
      { id: 'bricks', kind: 'bricks', x: 760, y: 440, rows: 3, cols: 5 },
    ],
    actors: builders.map((a, i) => ({ ...a, x: 300 + i * 90, y: 380 + (i % 2) * 40 })),
  },
  'bb-scatter': {
    mode: 'land', biome: 'plain', player: { x: 480, y: 450 },
    props: [tower(4, { unfinished: true }), { id: 'h1', kind: 'house', x: 140, y: 470 }, { id: 'h3', kind: 'house', x: 780, y: 220 }],
    actors: [
      ...builders,
      { id: 'mother', kind: 'person', figure: 'woman', x: 440, y: 470 },
      { id: 'father', kind: 'person', figure: 'man', x: 410, y: 455 },
    ],
  },
};

const CUES = {
  'bb-11-3': { props: { id: 'bricks1', kind: 'bricks', x: 560, y: 360, rows: 3, cols: 8 } },
  'bb-ramp': { props: tower(3) },
  'bb-11-4': { props: tower(4) },
  'bb-11-7': { wind: true },
  'bb-confused': { babble: true },
  'bb-11-8': {
    set: {
      b1: { x: -60, y: 300 }, b2: { x: 1020, y: 520 }, b3: { x: 1020, y: 160 },
      b4: { x: 500, y: 660 }, b5: { x: -60, y: 560 }, mother: { x: 80, y: 520 }, father: { x: 60, y: 505 },
    },
  },
};

export default {
  id: '04-babel',
  player: 'child',
  spots: { clay: { x: 220, y: 450 }, tower: { x: 610, y: 320 }, road: { x: 90, y: 520 } },
  scenes: SCENES,
  cues: CUES,
  lineSounds: { 'bb-11-7': 'soft_wind_over_waters', 'bb-11-8': 'soft_wind_over_waters', 'bb-11-4': 'land_rising' },
  loops: { land: [['soft_ambient_garden', 0.25]] },
  intro: ['You are a brickmaker\u2019s child on the plain of Shinar. Help with the bricks, climb the tower, and stay with your family.'],
};
