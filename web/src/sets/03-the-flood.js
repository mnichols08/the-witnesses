// Chapter 3, the flood: the dove watches the ark built, the animals go in,
// the waters rise and fall, and is sent out twice. Deaths are told, not shown.

const ark = (extra = {}) => ({ id: 'ark', kind: 'ark', x: 480, y: 360, w: 340, ...extra });
const family = [
  { id: 'noah', kind: 'person', figure: 'man', x: 320, y: 420 },
  { id: 'shem', kind: 'person', figure: 'man', x: 650, y: 410 },
  { id: 'ham', kind: 'person', figure: 'man', x: 700, y: 440 },
  { id: 'japheth', kind: 'person', figure: 'man', x: 260, y: 470 },
];

const SCENES = {
  'fl-telling': { mode: 'campfire', sky: [] },
  'fl-building': {
    mode: 'land', biome: 'plain', player: { x: 160, y: 150 },
    props: [ark({ stage: 1 }), { id: 'timber', kind: 'timber', x: 760, y: 470 }, { id: 'timber2', kind: 'timber', x: 200, y: 520 }],
    actors: family,
  },
  'fl-boarding': {
    mode: 'land', biome: 'plain', player: { x: 140, y: 160 },
    props: [ark({ stage: 3, door: 'open' })],
    actors: family.map((a) => ({ ...a, x: a.x - 40 })),
    animals: 'pairs',
  },
  'fl-waters': {
    mode: 'land', biome: 'flood', player: { x: 500, y: 270 }, effects: { rain: true },
    props: [ark({ stage: 3, door: 'shut', floating: true, y: 340 })],
  },
  'fl-sent': {
    mode: 'land', biome: 'flood', player: { x: 500, y: 250 },
    props: [
      { id: 'peak', kind: 'peak', x: 480, y: 420, w: 380, h: 110 },
      ark({ stage: 3, door: 'shut', y: 330, w: 300, window: true }),
    ],
  },
  'fl-bow': {
    mode: 'land', biome: 'dry', player: { x: 320, y: 160 },
    props: [
      { id: 'peak', kind: 'peak', x: 300, y: 300, w: 520, h: 170, green: true },
      ark({ stage: 3, door: 'open', x: 300, y: 230, w: 260 }),
      { id: 'altar', kind: 'altar', x: 640, y: 420 },
    ],
    actors: family.map((a, i) => ({ ...a, x: 300 + i * 30, y: 270 })),
    animals: 'few',
  },
};

const CUES = {
  'fl-6-5': { sky: ['deep'] },
  'fl-6-8': { sky: ['man'] },
  'fl-6-14': { props: ark({ stage: 2 }) },
  'fl-6-22': { props: ark({ stage: 3, door: 'open' }) },
  'fl-7-9': { board: true },
  'fl-7-10': { rain: true },
  'fl-7-16': { props: ark({ stage: 3, door: 'shut' }), remove: ['noah', 'shem', 'ham', 'japheth'] },
  'fl-8-1': { rain: false, wind: true },
  'fl-8-4': { props: [{ id: 'peaks', kind: 'peak', x: 480, y: 470, w: 420, h: 70 }] },
  'fl-8-7': { raven: true },
  'fl-8-10': { props: [{ id: 'olive', kind: 'olive', x: 830, y: 200, w: 70 }, { id: 'olive-peak', kind: 'peak', x: 830, y: 230, w: 150, h: 45 }] },
  'fl-tree': { leaf: true },
  'fl-8-12': { raven: false },
  'fl-8-20': { props: { id: 'altar', kind: 'altar', x: 640, y: 420, smoke: true }, set: { noah: { x: 600, y: 410 } } },
  'fl-9-13': { bow: true },
};

export default {
  id: '03-the-flood',
  player: 'dove',
  spots: { ark: { x: 480, y: 300 }, west: { x: 90, y: 300 }, olive: { x: 830, y: 170 }, altar: { x: 640, y: 380 } },
  scenes: SCENES,
  cues: CUES,
  lineSounds: {
    'fl-7-12': 'soft_wind_over_waters', 'fl-7-17': 'soft_water_creatures', 'fl-8-1': 'soft_wind_over_waters',
    'fl-8-4': 'land_rising', 'fl-8-11': 'plants_rustle', 'fl-9-13': 'celestial_appearance',
  },
  loops: { land: [['soft_ambient_garden', 0.3]], flood: [['gentle_river', 0.55]] },
  intro: ['You are a dove. You can fly anywhere. Watch the ark rise, go in with the others, and wait for the waters to fall.'],
};
