// Canvas drawing. Every function draws in world units (960 x 600).
// People are faceless silhouettes; God is never drawn; angels are light.

import { WORLD } from './world.js';
import { CARRIED } from './kit/carried.js';
import { visionLayer } from './cues.js';

const TAU = Math.PI * 2;

// Images from web/assets, set once they load. Drawing falls back to shapes
// for any image that is missing, so the game never depends on art to run.
let art = {};
const patterns = new WeakMap();

/** The loaded image for a name, if any. */
export function image(name) {
  return art[name];
}

export function setArt(images) {
  art = images;
}

export function pattern(ctx, name) {
  const img = art[name];
  if (!img) return null;
  let cache = patterns.get(ctx);
  if (!cache) patterns.set(ctx, (cache = {}));
  return (cache[name] ??= ctx.createPattern(img, 'repeat'));
}

const GROUND = {
  day: ['#8fb866', '#6f9a4c'],
  morning: ['#a9c68a', '#7fa35e'],
  evening: ['#b49a5e', '#7d7a43'],
  night: ['#33453a', '#1f2c26'],
};

/** Draws a named image standing on (x, y), scaled by k. Returns false if missing. */
export function blit(ctx, name, x, y, k, flip = false, alpha = 1, filter = null) {
  const img = art[name];
  if (!img) return false;
  const w = img.width * k;
  const h = img.height * k;
  ctx.save();
  ctx.globalAlpha = alpha;
  if (filter) ctx.filter = filter;
  ctx.translate(x, y);
  if (flip) ctx.scale(-1, 1);
  ctx.drawImage(img, -w / 2, -h, w, h);
  ctx.restore();
  return true;
}

/** Draws a named image centred on (x, y). */
function blitCentered(ctx, name, x, y, k) {
  const img = art[name];
  if (!img) return false;
  ctx.drawImage(img, x - (img.width * k) / 2, y - (img.height * k) / 2, img.width * k, img.height * k);
  return true;
}

/** Scale that makes `name` the given width in world units. */
export function fit(name, width) {
  return art[name] ? width / art[name].width : 0;
}

/** Scale that makes `name` the given height in world units. */
export function fitHeight(name, height) {
  return art[name] ? height / art[name].height : 0;
}

// ---------------------------------------------------------------- garden

export function drawGarden(ctx, t, state) {
  const light = state.light ?? 'day';
  const [top, bottom] = GROUND[light] ?? GROUND.day;
  const g = ctx.createLinearGradient(0, 0, 0, WORLD.height);
  g.addColorStop(0, top);
  g.addColorStop(1, bottom);
  ctx.fillStyle = pattern(ctx, 'grass') ?? g;
  ctx.fillRect(0, 0, WORLD.width, WORLD.height);

  drawMeadow(ctx);
  drawRiver(ctx, t);
  drawClearing(ctx);
  drawDetails(ctx);
}

const DETAILS = [
  ['flowers_0', 700, 450, 30], ['flowers_1', 765, 545, 30], ['flowers_2', 875, 470, 30],
  ['flowers_0', 905, 565, 28], ['flowers_2', 690, 570, 28], ['flowers_1', 410, 560, 26],
  ['tuft_0', 385, 205, 26], ['tuft_1', 430, 470, 26], ['tuft_2', 605, 520, 26],
  ['tuft_0', 255, 575, 24], ['tuft_2', 565, 190, 24], ['tuft_1', 830, 330, 26],
  ['stones_0', 205, 116, 30], ['stones_1', 545, 120, 28], ['stones_0', 660, 114, 26],
  ['reeds_small', 385, 110, 20], ['reeds_small', 255, 106, 18],
];

function drawDetails(ctx) {
  for (const [name, x, y, w] of DETAILS) blit(ctx, name, x, y, fit(name, w));
}

const ORCHARD = [
  { name: 'orchard_tree', w: 84 },
  { name: 'orchard_fig', w: 88 },
  { name: 'orchard_gold', w: 60 },
];

/** Trees and reeds, as sprites to sort with the creatures by depth. */
export function scenery(state) {
  const items = [];
  for (let row = 0; row < 4; row++) {
    for (let col = 0; col < 3; col++) {
      const kind = ORCHARD[(row * 3 + col) % ORCHARD.length];
      items.push({ kind: kind.name, x: 60 + col * 95 + (row % 2) * 40, y: 235 + row * 100, w: kind.w, flip: (row + col) % 2 === 1 });
    }
  }
  // The two trees in the midst of the garden (Genesis 2:9), apart from the rest.
  items.push({ kind: 'tree_of_life', x: 478, y: 350, w: 98 });
  items.push({ kind: 'tree_of_knowledge', x: 566, y: 362, w: 72 });
  for (const x of [120, 300, 470, 610]) items.push({ kind: 'reeds', x, y: 104, w: 26 });
  if (state.eastTrees) {
    for (const [x, y] of [[700, 205], [760, 225], [830, 215], [720, 295], [860, 285], [800, 345]]) {
      items.push({ kind: 'shade_tree', x, y, w: 76 });
    }
  }
  return items;
}

/** Draws one scenery item standing on (x, y). */
export function drawScenery(ctx, item, t) {
  const img = art[item.kind];
  if (!img) {
    if (item.kind === 'reeds') return;
    const colors = {
      orchard_tree: ['#4f8a3c', '#d9534f'],
      orchard_fig: ['#4f8a3c', '#6b4a6b'],
      orchard_gold: ['#5a9447', '#e8b04b'],
      tree_of_life: ['#5f9e45', '#e8c45a'],
      tree_of_knowledge: ['#3f6b47', '#c9654a'],
      shade_tree: ['#4a7f3a', null],
    }[item.kind];
    drawTree(ctx, item.x, item.y - 26, item.w / 3, colors[0], colors[1], t);
    return;
  }
  const h = (img.height / img.width) * item.w;
  ctx.save();
  ctx.translate(item.x, item.y);
  if (item.flip) ctx.scale(-1, 1);
  ctx.drawImage(img, -item.w / 2, -h * 0.94, item.w, h);
  ctx.restore();
}

function drawMeadow(ctx) {
  const meadow = pattern(ctx, 'meadow');
  if (meadow) {
    ctx.save();
    ctx.filter = 'blur(6px)';
    ctx.fillStyle = meadow;
    ctx.beginPath();
    ctx.ellipse(800, 490, 200, 120, 0, 0, TAU);
    ctx.fill();
    ctx.restore();
    return;
  }
  ctx.fillStyle = 'rgba(214, 230, 150, 0.25)';
  ctx.beginPath();
  ctx.ellipse(800, 490, 190, 110, 0, 0, TAU);
  ctx.fill();
  ctx.strokeStyle = 'rgba(60, 100, 40, 0.35)';
  ctx.lineWidth = 1.5;
  for (let i = 0; i < 60; i++) {
    const x = 660 + ((i * 53) % 290);
    const y = 400 + ((i * 37) % 180);
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x - 2, y - 7);
    ctx.moveTo(x + 3, y);
    ctx.lineTo(x + 4, y - 6);
    ctx.stroke();
  }
}

function riverPath(ctx, t, offset) {
  ctx.beginPath();
  ctx.moveTo(-10, 60 + offset);
  for (let x = 0; x <= 690; x += 30) {
    ctx.lineTo(x, 62 + offset + Math.sin(x / 70 + t * 0.6) * 6);
  }
}

function drawRiver(ctx, t) {
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  // The river out of Eden, then its four heads (Genesis 2:10).
  const heads = [
    [[690, 62], [770, 30], [830, -10]],
    [[690, 62], [800, 55], [970, 20]],
    [[690, 62], [820, 95], [970, 120]],
    [[690, 62], [760, 120], [860, 140], [970, 175]],
  ];
  const water = pattern(ctx, 'water');
  if (water) water.setTransform(new DOMMatrix().translateSelf(t * 14, 0).scaleSelf(0.5, 0.5));
  const layers = water ? [[50, '#6b7f45'], [38, water]] : [[46, '#4a86b8'], [30, '#6aa8d8']];
  for (const [width, color] of layers) {
    ctx.strokeStyle = color;
    ctx.lineWidth = width;
    riverPath(ctx, t, 0);
    ctx.stroke();
    ctx.lineWidth = width * 0.55;
    for (const head of heads) {
      ctx.beginPath();
      ctx.moveTo(head[0][0], head[0][1]);
      for (const [x, y] of head.slice(1)) ctx.lineTo(x, y);
      ctx.stroke();
    }
  }
  ctx.strokeStyle = 'rgba(255,255,255,0.35)';
  ctx.lineWidth = 2;
  for (let i = 0; i < 9; i++) {
    const x = ((i * 83 + t * 28) % 700) - 10;
    ctx.beginPath();
    ctx.moveTo(x, 58 + Math.sin(i) * 6);
    ctx.lineTo(x + 18, 58 + Math.sin(i) * 6);
    ctx.stroke();
  }
}

function drawClearing(ctx) {
  if (art.clearing) {
    ctx.drawImage(art.clearing, 520 - 130, 340 - 130, 260, 260);
    return;
  }
  ctx.fillStyle = 'rgba(240, 230, 170, 0.28)';
  ctx.beginPath();
  ctx.arc(520, 330, 95, 0, TAU);
  ctx.fill();
}

export function drawTree(ctx, x, y, r, leaf, fruit, sway = 0) {
  ctx.fillStyle = 'rgba(0,0,0,0.18)';
  ctx.beginPath();
  ctx.ellipse(x + 6, y + r * 0.9, r * 0.9, r * 0.35, 0, 0, TAU);
  ctx.fill();
  ctx.fillStyle = '#6b4a2b';
  ctx.fillRect(x - 4, y, 8, r * 0.8);
  ctx.fillStyle = leaf;
  ctx.beginPath();
  ctx.arc(x, y - r * 0.2, r, 0, TAU);
  ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,0.12)';
  ctx.beginPath();
  ctx.arc(x - r * 0.3, y - r * 0.5, r * 0.45, 0, TAU);
  ctx.fill();
  if (fruit) {
    ctx.fillStyle = fruit;
    for (let i = 0; i < 5; i++) {
      const a = i * 1.3 + Math.sin(sway) * 0.02;
      ctx.beginPath();
      ctx.arc(x + Math.cos(a) * r * 0.6, y - r * 0.2 + Math.sin(a) * r * 0.6, 3.2, 0, TAU);
      ctx.fill();
    }
  }
}

export function drawLightOverlay(ctx, light) {
  const tints = {
    evening: 'rgba(255, 140, 50, 0.18)',
    night: 'rgba(10, 20, 50, 0.55)',
    morning: 'rgba(255, 250, 220, 0.12)',
  };
  if (!tints[light]) return;
  ctx.fillStyle = tints[light];
  ctx.fillRect(0, 0, WORLD.width, WORLD.height);
}

// ------------------------------------------------------------- creatures

/** The lion. `pose` is walk, rest, drink or roar. */
export function drawLion(ctx, lion, t) {
  const { x, y, facing = 1, pose = 'walk', moving } = lion;
  if (art.lion_idle) {
    const heading = lion.heading ?? 'side';
    let frame = 'lion_idle';
    let k = fit('lion_idle', 56);
    let flip = facing < 0;
    if (pose === 'rest') frame = 'lion_rest';
    else if (pose === 'drink') frame = `lion_drink_${Math.floor(t * 2) % 2}`;
    else if (pose === 'roar' && art.lion_roar_0) {
      frame = `lion_roar_${Math.floor(t * 3) % 2}`;
      k = fit('lion_roar_0', 58);
    } else if (moving && heading === 'up' && art.lion_up_0) {
      frame = `lion_up_${Math.floor(t * 6) % 2}`;
      k = fitHeight('lion_up_0', 50);
      flip = false;
    } else if (moving && heading === 'down' && art.lion_down_0) {
      frame = `lion_down_${Math.floor(t * 8) % 4}`;
      k = fitHeight('lion_down_0', 50);
      flip = false;
    } else if (moving) frame = `lion_walk_${Math.floor(t * 12) % 10}`;
    blit(ctx, frame, x, y + 14, k, flip);
    if (pose === 'roar') drawRoar(ctx, x, y, facing, t);
    return;
  }
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(facing, 1);
  const bob = moving ? Math.sin(t * 12) * 1.5 : 0;

  ctx.fillStyle = 'rgba(0,0,0,0.2)';
  ctx.beginPath();
  ctx.ellipse(0, 12, 26, 7, 0, 0, TAU);
  ctx.fill();

  if (pose === 'rest') {
    ctx.fillStyle = '#d9a441';
    ctx.beginPath();
    ctx.ellipse(-2, 4, 26, 11, 0, 0, TAU);
    ctx.fill();
    drawLionHead(ctx, 20, 0, 0);
  } else {
    // legs
    ctx.strokeStyle = '#b8862f';
    ctx.lineWidth = 5;
    ctx.lineCap = 'round';
    const step = moving ? Math.sin(t * 12) * 4 : 0;
    for (const [lx, s] of [[-14, step], [-6, -step], [8, -step], [15, step]]) {
      ctx.beginPath();
      ctx.moveTo(lx, 0 + bob);
      ctx.lineTo(lx + s, 12);
      ctx.stroke();
    }
    ctx.fillStyle = '#d9a441';
    ctx.beginPath();
    ctx.ellipse(0, -4 + bob, 22, 11, 0, 0, TAU);
    ctx.fill();
    const headDrop = pose === 'drink' ? 10 : 0;
    drawLionHead(ctx, 20, -12 + bob + headDrop, headDrop);
  }
  // tail
  ctx.strokeStyle = '#b8862f';
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(-20, -6 + bob);
  ctx.quadraticCurveTo(-34, -10 + Math.sin(t * 3) * 6, -32, -20);
  ctx.stroke();
  ctx.fillStyle = '#8a5a22';
  ctx.beginPath();
  ctx.arc(-32, -21, 3.5, 0, TAU);
  ctx.fill();
  ctx.restore();

  if (pose === 'roar') drawRoar(ctx, x, y, facing, t);
}

function drawRoar(ctx, x, y, facing, t) {
  ctx.save();
  ctx.strokeStyle = 'rgba(255,255,255,0.6)';
  ctx.lineWidth = 2;
  for (let i = 0; i < 3; i++) {
    const r = 20 + ((t * 60 + i * 18) % 54);
    ctx.globalAlpha = 1 - r / 74;
    ctx.beginPath();
    if (facing < 0) ctx.arc(x - 26, y - 14, r, Math.PI - 0.6, Math.PI + 0.6);
    else ctx.arc(x + 26, y - 14, r, -0.6, 0.6);
    ctx.stroke();
  }
  ctx.restore();
}

function drawLionHead(ctx, x, y) {
  ctx.fillStyle = '#a8682a';
  ctx.beginPath();
  ctx.arc(x, y, 13, 0, TAU);
  ctx.fill();
  ctx.fillStyle = '#e0b04f';
  ctx.beginPath();
  ctx.arc(x + 3, y + 1, 8, 0, TAU);
  ctx.fill();
  ctx.fillStyle = '#3a2410';
  ctx.beginPath();
  ctx.arc(x + 6, y - 2, 1.4, 0, TAU);
  ctx.fill();
}

// Width of each animal's standing frame, in world units.
const ANIMAL_WIDTH = { cow: 56, lamb: 32, goat: 36, deer: 42, bird: 16 };
const WALK_FRAMES = { cow: 2, lamb: 2, goat: 2, deer: 6 };

function animalFrame(a, t) {
  if (a.kind === 'bird') return a.moving ? `bird_fly_${Math.floor(t * 8 + a.seed) % 2}` : a.seed % 2 ? 'bird_peck' : 'bird_perch';
  if (a.moving) return `${a.kind}_walk_${Math.floor(t * (a.kind === 'deer' ? 8 : 4) + a.seed) % WALK_FRAMES[a.kind]}`;
  if (a.rest === 'down') return a.kind === 'lamb' ? 'lamb_lie' : a.kind === 'deer' ? 'deer_lie' : `${a.kind}_graze`;
  return a.rest === 'graze' && a.kind !== 'lamb' ? `${a.kind}_graze` : `${a.kind}_stand`;
}

export function drawAnimal(ctx, a, t) {
  const stand = a.kind === 'bird' ? 'bird_perch' : `${a.kind}_stand`;
  if (art[stand]) {
    ctx.save();
    if (a.dark) ctx.filter = 'brightness(0.25)';
    blit(ctx, animalFrame(a, t), a.x, a.y + 10, fit(stand, ANIMAL_WIDTH[a.kind] ?? 30), (a.facing ?? 1) < 0);
    ctx.restore();
    return;
  }
  if (a.kind === 'deer' || a.kind === 'goat') a = { ...a, kind: 'lamb' };
  const bob = a.moving ? Math.sin(t * 9 + a.seed) * 1 : 0;
  ctx.save();
  ctx.translate(a.x, a.y);
  ctx.scale(a.facing ?? 1, 1);
  if (a.kind === 'bird') {
    ctx.strokeStyle = '#3d3d3d';
    ctx.lineWidth = 2;
    const flap = Math.sin(t * 10 + a.seed) * 4;
    ctx.beginPath();
    ctx.moveTo(-7, -flap);
    ctx.quadraticCurveTo(-3, 0, 0, 0);
    ctx.quadraticCurveTo(3, 0, 7, -flap);
    ctx.stroke();
  } else {
    const big = a.kind === 'cow';
    const body = big ? '#8a5a3c' : '#f1ede2';
    const w = big ? 20 : 12;
    ctx.fillStyle = 'rgba(0,0,0,0.18)';
    ctx.beginPath();
    ctx.ellipse(0, 9, w, 4, 0, 0, TAU);
    ctx.fill();
    ctx.strokeStyle = big ? '#5e3c27' : '#8b8577';
    ctx.lineWidth = big ? 4 : 3;
    for (const lx of [-w * 0.6, w * 0.5]) {
      ctx.beginPath();
      ctx.moveTo(lx, 0);
      ctx.lineTo(lx, 9);
      ctx.stroke();
    }
    ctx.fillStyle = body;
    ctx.beginPath();
    ctx.ellipse(0, -2 + bob, w, w * 0.55, 0, 0, TAU);
    ctx.fill();
    ctx.beginPath();
    ctx.arc(w * 0.95, -6 + bob, big ? 7 : 5, 0, TAU);
    ctx.fill();
  }
  ctx.restore();
}

let peopleStyle = 'eden';

/** 'eden' draws the first people as bare silhouettes; 'robes' dresses everyone after. */
export function setPeopleStyle(style) {
  peopleStyle = style;
}

/** Small changes of cloth so a crowd isn't all one robe. Kept to earthy tones. */
const ROBE_FILTERS = [null, 'brightness(0.75)', 'brightness(1.15) saturate(0.6)', 'sepia(0.5) brightness(0.95)', 'saturate(1.4) brightness(0.85)', 'hue-rotate(-18deg) saturate(0.9)'];

/** Which painted figure to use for a person, or null to draw the old way. */
function robeFor(p, figure) {
  if (peopleStyle !== 'robes') return null;
  let base = figure === 'woman' ? 'robe-woman' : figure === 'child' ? 'robe-child' : figure === 'soldier' ? 'soldier' : figure === 'elder' ? 'robe-elder' : 'robe-man';
  const seed = Math.abs(Math.round(p.seed ?? hashId(p.id)));
  if (base === 'robe-man' && seed % 5 === 3) base = 'robe-elder';
  if (!art[`sprite_${base}_stand`]) return null;
  const filter = base === 'soldier' ? null : ROBE_FILTERS[seed % ROBE_FILTERS.length];
  return { base, filter };
}

function hashId(id = '') {
  let h = 0;
  for (const c of String(id)) h = (h * 31 + c.charCodeAt(0)) | 0;
  return h;
}

/** A faceless figure seen from a distance. */
export function drawPerson(ctx, p, t) {
  const figure = p.figure ?? (p.id === 'woman' ? 'woman' : 'man');
  const who = figure === 'woman' ? 'woman' : 'man';
  const height = (figure === 'child' ? 34 : who === 'man' ? 50 : 46) * (p.size ?? 1);
  const dress = p.tint === 'fig' || p.tint === 'skins' ? p.tint : 'base';
  const robe = robeFor(p, figure);
  if (robe) {
    const pose = p.pose === 'lying' ? null : p.moving ? `walk_${Math.floor(t * 4 + (p.seed ?? 0)) % 2}` : 'stand';
    if (pose) {
      ctx.save();
      if (p.alpha != null) ctx.globalAlpha = p.alpha;
      ctx.fillStyle = 'rgba(0,0,0,0.2)';
      ctx.beginPath();
      ctx.ellipse(p.x, p.y + 22, height * 0.22, 4, 0, 0, TAU);
      ctx.fill();
      ctx.restore();
      blit(ctx, `sprite_${robe.base}_${pose}`, p.x, p.y + 22, fitHeight(`sprite_${robe.base}_stand`, height * 1.08), (p.facing ?? 1) < 0, p.alpha ?? 1, robe.filter);
      if (p.carry) drawCarried(ctx, p.carry, p.x + (p.facing ?? 1) * 8, p.y + 2 - (50 - height) * 0.4, t);
      return;
    }
  }
  const stand = `person_${who}_${dress}_stand`;
  if (art[stand]) {
    let pose = 'stand';
    if (p.pose === 'lying') pose = 'lie';
    else if (p.moving) pose = `walk_${Math.floor(t * 4) % 2}`;
    blit(ctx, `person_${who}_${dress}_${pose}`, p.x, p.y + 22, fitHeight(stand, height), (p.facing ?? 1) < 0, p.alpha ?? 1);
    if (p.carry) drawCarried(ctx, p.carry, p.x + (p.facing ?? 1) * 8, p.y + 2 - (50 - height) * 0.4, t);
    return;
  }
  const alpha = p.alpha ?? 0.9;
  ctx.save();
  ctx.globalAlpha = alpha;
  ctx.translate(p.x, p.y);
  const body = p.tint === 'skins' ? '#7a5636' : '#4a4038';
  ctx.fillStyle = 'rgba(0,0,0,0.2)';
  ctx.beginPath();
  ctx.ellipse(0, 22, 12, 4, 0, 0, TAU);
  ctx.fill();
  if (p.pose === 'lying') {
    ctx.fillStyle = body;
    ctx.beginPath();
    ctx.ellipse(0, 14, 24, 7, 0, 0, TAU);
    ctx.fill();
    ctx.beginPath();
    ctx.arc(-26, 12, 7, 0, TAU);
    ctx.fill();
  } else {
    const sway = Math.sin(t * 2 + p.x) * 0.6;
    ctx.fillStyle = body;
    ctx.beginPath();
    ctx.moveTo(-8, 22);
    ctx.lineTo(-6 + sway, -6);
    ctx.lineTo(6 + sway, -6);
    ctx.lineTo(8, 22);
    ctx.closePath();
    ctx.fill();
    ctx.beginPath();
    ctx.arc(sway, -14, 7, 0, TAU);
    ctx.fill();
    if (p.tint === 'fig') {
      ctx.fillStyle = '#4f7d3a';
      ctx.fillRect(-8, 6, 16, 8);
    }
  }
  ctx.restore();
}

// --------------------------------------------------------------- effects

export function drawEffects(ctx, t, effects, actors) {
  if (effects.glow) {
    const { x, y } = effects.glow;
    const g = ctx.createRadialGradient(x, y, 4, x, y, 70);
    g.addColorStop(0, 'rgba(255,255,240,0.65)');
    g.addColorStop(1, 'rgba(255,255,240,0)');
    ctx.fillStyle = g;
    ctx.fillRect(x - 70, y - 70, 140, 140);
  }
  if (effects.serpent) drawSerpent(ctx, t, effects.serpent);
  if (effects.fruit) {
    const holder = actors.find((a) => a.id === 'man') ?? actors[0];
    if (holder) {
      ctx.fillStyle = '#e07a3a';
      ctx.beginPath();
      ctx.arc(holder.x + 9, holder.y + 2, 3.5, 0, TAU);
      ctx.fill();
    }
  }
  if (effects.wind) drawWind(ctx, t);
  if (effects.flame) drawFlame(ctx, t, effects.flame);
}

/** Genesis does not describe the serpent's form before 3:14, so only the grass moves. */
function drawSerpent(ctx, t, { x, y }) {
  const frame = `serpent_trail_${Math.floor(t * 4) % 4}`;
  if (art[frame]) {
    blit(ctx, frame, x - 20, y + 44, fit('serpent_trail_0', 64));
    return;
  }
  ctx.strokeStyle = '#5a6b2a';
  ctx.lineWidth = 5;
  ctx.lineCap = 'round';
  ctx.beginPath();
  for (let i = 0; i <= 20; i++) {
    const px = x - 40 + i * 3;
    const py = y + 30 + Math.sin(i * 0.7 + t * 3) * 5;
    if (i === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  }
  ctx.stroke();
}

/** The voice in the cool of the day (Genesis 3:8): moving wind and light, no figure. */
function drawWind(ctx, t) {
  ctx.strokeStyle = 'rgba(255, 245, 210, 0.45)';
  ctx.lineWidth = 2;
  for (let i = 0; i < 12; i++) {
    const x = ((t * 90 + i * 97) % 1100) - 70;
    const y = 120 + ((i * 61) % 420);
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.bezierCurveTo(x + 20, y - 8, x + 40, y + 8, x + 70, y);
    ctx.stroke();
  }
}

/** Cherubims and a flaming sword which turned every way (Genesis 3:24): light only. */
function drawFlame(ctx, t, { x, y }) {
  for (const dy of [-70, 70]) {
    const g = ctx.createRadialGradient(x, y + dy, 2, x, y + dy, 34);
    g.addColorStop(0, 'rgba(255,255,255,0.9)');
    g.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = g;
    ctx.fillRect(x - 34, y + dy - 34, 68, 68);
  }
  if (art.sword_0) {
    blitCentered(ctx, `sword_${Math.floor(t * 10) % 8}`, x, y, fit('sword_0', 120));
    return;
  }
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(t * 2.5);
  for (let i = 0; i < 2; i++) {
    ctx.rotate(Math.PI);
    const g = ctx.createLinearGradient(0, 0, 48, 0);
    g.addColorStop(0, 'rgba(255,240,180,0.95)');
    g.addColorStop(1, 'rgba(255,120,30,0)');
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.moveTo(0, -5);
    ctx.lineTo(48, 0);
    ctx.lineTo(0, 5);
    ctx.fill();
  }
  ctx.restore();
}

// -------------------------------------------------------------- campfire

const STARS = Array.from({ length: 70 }, (_, i) => ({
  x: (i * 137.5) % WORLD.width,
  y: (i * 71.3) % 300,
  r: 0.6 + ((i * 7) % 3) * 0.5,
}));

export function drawCampfire(ctx, t, state) {
  if (art.camp_background) {
    ctx.drawImage(art.camp_background, 0, 0, WORLD.width, WORLD.height);
    ctx.fillStyle = 'rgba(5, 8, 20, 0.25)';
    ctx.fillRect(0, 0, WORLD.width, WORLD.height);
    drawVision(ctx, t, state.sky ?? [], 480, 175, 140);
    drawFireGlow(ctx, t, 480, 455);
    blit(ctx, `fire_${Math.floor(t * 8) % 4}`, 480, 475, fit('fire_0', 92));
    blit(ctx, 'old_woman', 380, 590, fitHeight('old_woman', 150));
    blit(ctx, 'child', 590, 590, fitHeight('child', 104));
    return;
  }
  const sky = ctx.createLinearGradient(0, 0, 0, WORLD.height);
  sky.addColorStop(0, '#0c1224');
  sky.addColorStop(0.7, '#1c2238');
  sky.addColorStop(1, '#2a2218');
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, WORLD.width, WORLD.height);
  for (const s of STARS) {
    ctx.fillStyle = `rgba(255,255,255,${0.4 + 0.4 * Math.sin(t + s.x)})`;
    ctx.beginPath();
    ctx.arc(s.x, s.y, s.r, 0, TAU);
    ctx.fill();
  }
  ctx.fillStyle = '#1a140e';
  ctx.fillRect(0, 500, WORLD.width, 100);
  // tents
  ctx.fillStyle = '#2b2219';
  for (const [x, w] of [[90, 150], [760, 170]]) {
    ctx.beginPath();
    ctx.moveTo(x, 505);
    ctx.lineTo(x + w / 2, 420);
    ctx.lineTo(x + w, 505);
    ctx.fill();
  }
  drawVision(ctx, t, state.sky ?? [], 480, 230, 175);
  drawFire(ctx, t, 480, 500);
  drawSitting(ctx, 395, 500, 1.0, true);
  drawSitting(ctx, 565, 505, 0.72, false);
}

function drawFireGlow(ctx, t, x, y) {
  const r = 220 + Math.sin(t * 6) * 8;
  const glow = ctx.createRadialGradient(x, y, 10, x, y, r);
  glow.addColorStop(0, 'rgba(255,160,60,0.35)');
  glow.addColorStop(1, 'rgba(255,160,60,0)');
  ctx.fillStyle = glow;
  ctx.fillRect(x - r, y - r, r * 2, r * 2);
}

function drawFire(ctx, t, x, y) {
  const glow = ctx.createRadialGradient(x, y, 5, x, y, 180);
  glow.addColorStop(0, 'rgba(255,160,60,0.45)');
  glow.addColorStop(1, 'rgba(255,160,60,0)');
  ctx.fillStyle = glow;
  ctx.fillRect(x - 180, y - 180, 360, 360);
  for (let i = 0; i < 3; i++) {
    const h = 34 + Math.sin(t * 9 + i * 2) * 8 - i * 8;
    ctx.fillStyle = ['#ff8a2a', '#ffb347', '#ffe08a'][i];
    ctx.beginPath();
    ctx.moveTo(x - 16 + i * 5, y);
    ctx.quadraticCurveTo(x + Math.sin(t * 7 + i) * 6, y - h * 1.4, x + 16 - i * 5, y);
    ctx.fill();
  }
  ctx.strokeStyle = '#3b2615';
  ctx.lineWidth = 6;
  ctx.beginPath();
  ctx.moveTo(x - 24, y + 6);
  ctx.lineTo(x + 24, y - 2);
  ctx.moveTo(x - 22, y - 2);
  ctx.lineTo(x + 22, y + 6);
  ctx.stroke();
}

function drawSitting(ctx, x, y, s, bent) {
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(s, s);
  ctx.fillStyle = '#0d0a08';
  ctx.beginPath();
  ctx.moveTo(-26, 0);
  ctx.quadraticCurveTo(-24, -44, bent ? -4 : 0, -52);
  ctx.quadraticCurveTo(22, -40, 24, 0);
  ctx.fill();
  ctx.beginPath();
  ctx.arc(bent ? 4 : 0, -62, 12, 0, TAU);
  ctx.fill();
  ctx.restore();
}

/** The picture that forms in the smoke as the old woman speaks. */
// The painted picture fades from one layer to the next as she speaks.
const vision = { current: null, previous: null, since: 0 };

function drawPaintedVision(ctx, t, items, cx, cy, r) {
  const name = visionLayer(items);
  if (!name || !art[name]) return false;
  if (name !== vision.current) {
    vision.previous = vision.current;
    vision.current = name;
    vision.since = t;
  }
  const fade = Math.min(1, (t - vision.since) / 1.2);
  const draw = (layer, alpha) => {
    const img = art[layer];
    if (!img || alpha <= 0) return;
    const k = (r * 2) / Math.max(img.width, img.height);
    ctx.save();
    ctx.globalAlpha = alpha * 0.92;
    ctx.drawImage(img, cx - (img.width * k) / 2, cy - (img.height * k) / 2, img.width * k, img.height * k);
    ctx.restore();
  };
  if (fade < 1) draw(vision.previous, 1 - fade);
  draw(name, fade);
  if (items.at(-1) === 'one-tree') {
    ctx.strokeStyle = 'rgba(255,230,180,0.8)';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(cx + r * 0.22, cy, r * 0.32, 0, TAU);
    ctx.stroke();
  }
  return true;
}

function drawVision(ctx, t, items, cx, cy, r) {
  if (!items.length) return;
  if (drawPaintedVision(ctx, t, items, cx, cy, r)) return;
  const has = (k) => items.includes(k);
  const s = r / 175;
  ctx.save();
  ctx.translate(cx, cy);
  ctx.scale(s, s);
  ctx.translate(-480, -230);
  drawVisionAt(ctx, t, has, 480, 230, 175);
  ctx.restore();
}

function drawVisionAt(ctx, t, has, cx, cy, r) {
  ctx.save();
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, TAU);
  ctx.clip();
  const haze = ctx.createRadialGradient(cx, cy, 20, cx, cy, r);
  haze.addColorStop(0, 'rgba(200,190,170,0.22)');
  haze.addColorStop(1, 'rgba(200,190,170,0)');
  ctx.fillStyle = haze;
  ctx.fillRect(cx - r, cy - r, r * 2, r * 2);

  if (has('light') || has('firmament')) {
    const g = ctx.createRadialGradient(cx, cy - 40, 10, cx, cy - 40, r);
    g.addColorStop(0, has('firmament') ? 'rgba(150,190,230,0.55)' : 'rgba(255,250,220,0.6)');
    g.addColorStop(1, 'rgba(255,250,220,0)');
    ctx.fillStyle = g;
    ctx.fillRect(cx - r, cy - r, r * 2, r * 2);
  }
  if (has('deep') || has('fish')) {
    ctx.strokeStyle = 'rgba(120,160,200,0.6)';
    ctx.lineWidth = 3;
    for (let i = 0; i < 4; i++) {
      ctx.beginPath();
      for (let x = cx - r; x <= cx + r; x += 12) {
        const y = cy + 70 + i * 14 + Math.sin(x / 20 + t + i) * 4;
        if (x === cx - r) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
    }
  }
  if (has('land') || has('garden') || has('mist')) {
    ctx.fillStyle = 'rgba(110,130,70,0.75)';
    ctx.beginPath();
    ctx.moveTo(cx - r, cy + 70);
    ctx.quadraticCurveTo(cx - 40, cy + 10, cx + 60, cy + 50);
    ctx.quadraticCurveTo(cx + 120, cy + 70, cx + r, cy + 60);
    ctx.lineTo(cx + r, cy + r);
    ctx.lineTo(cx - r, cy + r);
    ctx.fill();
  }
  if (has('plants') || has('garden')) {
    for (let i = 0; i < 7; i++) drawTree(ctx, cx - 120 + i * 40, cy + 45 - (i % 2) * 10, 9, 'rgba(70,120,60,0.85)', null);
  }
  if (has('mist')) {
    ctx.fillStyle = 'rgba(235,235,235,0.25)';
    ctx.fillRect(cx - r, cy + 20, r * 2, 70);
  }
  if (has('sun')) {
    ctx.fillStyle = 'rgba(255,210,90,0.9)';
    ctx.beginPath();
    ctx.arc(cx - 90, cy - 80, 22, 0, TAU);
    ctx.fill();
  }
  if (has('moon')) {
    ctx.fillStyle = 'rgba(235,235,220,0.85)';
    ctx.beginPath();
    ctx.arc(cx + 95, cy - 85, 13, 0, TAU);
    ctx.fill();
  }
  if (has('stars')) {
    ctx.fillStyle = 'rgba(255,255,255,0.8)';
    for (let i = 0; i < 14; i++) {
      ctx.beginPath();
      ctx.arc(cx - 140 + ((i * 47) % 280), cy - 130 + ((i * 29) % 60), 1.4, 0, TAU);
      ctx.fill();
    }
  }
  if (has('birds')) {
    ctx.strokeStyle = 'rgba(30,30,30,0.7)';
    ctx.lineWidth = 2;
    for (let i = 0; i < 5; i++) {
      const x = cx - 60 + i * 30 + Math.sin(t + i) * 5;
      const y = cy - 30 - (i % 2) * 15;
      ctx.beginPath();
      ctx.moveTo(x - 6, y - 3);
      ctx.lineTo(x, y);
      ctx.lineTo(x + 6, y - 3);
      ctx.stroke();
    }
  }
  if (has('fish')) {
    ctx.fillStyle = 'rgba(200,220,240,0.7)';
    for (let i = 0; i < 4; i++) {
      ctx.beginPath();
      ctx.ellipse(cx - 100 + i * 70 + Math.sin(t + i) * 8, cy + 100, 8, 3.5, 0, 0, TAU);
      ctx.fill();
    }
  }
  if (has('beasts')) {
    for (let i = 0; i < 3; i++) {
      drawAnimal(ctx, { x: cx - 80 + i * 60, y: cy + 52, kind: i === 1 ? 'lamb' : 'cow', facing: 1, seed: i }, t);
    }
  }
  if (has('people') || has('man')) {
    drawPerson(ctx, { x: cx + 90, y: cy + 30, alpha: 0.85 }, t);
    if (has('people')) drawPerson(ctx, { x: cx + 115, y: cy + 32, alpha: 0.85 }, t);
  }
  if (has('two-trees')) {
    drawTree(ctx, cx - 25, cy + 5, 22, '#5f9e45', '#e8c45a');
    drawTree(ctx, cx + 25, cy + 10, 22, '#3f6b47', '#c9654a');
  }
  if (has('one-tree')) {
    ctx.strokeStyle = 'rgba(255,230,180,0.8)';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(cx + 25, cy + 4, 32, 0, TAU);
    ctx.stroke();
  }
  if (has('four-rivers')) {
    ctx.strokeStyle = 'rgba(110,170,220,0.85)';
    ctx.lineWidth = 4;
    for (const a of [0.3, 1.2, 2.0, 2.9]) {
      ctx.beginPath();
      ctx.moveTo(cx, cy + 40);
      ctx.lineTo(cx + Math.cos(a) * 150, cy + 40 + Math.sin(a) * 80);
      ctx.stroke();
    }
  }
  if (has('lion')) drawLion(ctx, { x: cx - 60, y: cy + 60, facing: 1, pose: 'walk' }, t);
  if (has('rest')) {
    ctx.fillStyle = 'rgba(255,230,180,0.12)';
    ctx.fillRect(cx - r, cy - r, r * 2, r * 2);
  }
  ctx.restore();
}

/** A remembered detail waiting to be picked up: a small glowing light. */
export function drawMote(ctx, mote, t) {
  const y = mote.y + Math.sin(t * 2.4 + mote.number) * 4;
  const pulse = 0.75 + Math.sin(t * 4 + mote.number) * 0.25;
  const g = ctx.createRadialGradient(mote.x, y, 1, mote.x, y, 22);
  g.addColorStop(0, `rgba(255, 244, 200, ${0.95 * pulse})`);
  g.addColorStop(0.35, `rgba(255, 200, 90, ${0.55 * pulse})`);
  g.addColorStop(1, 'rgba(255, 200, 90, 0)');
  ctx.fillStyle = g;
  ctx.fillRect(mote.x - 22, y - 22, 44, 44);
  ctx.fillStyle = 'rgba(255, 255, 240, 0.95)';
  ctx.beginPath();
  ctx.arc(mote.x, y, 3.2, 0, TAU);
  ctx.fill();
}

/** Marks where the next beat wants the player to go. */
export function drawMarker(ctx, point, t) {
  const r = 26 + Math.sin(t * 3) * 4;
  ctx.save();
  ctx.strokeStyle = 'rgba(255, 230, 160, 0.85)';
  ctx.lineWidth = 2.5;
  ctx.setLineDash([6, 6]);
  ctx.lineDashOffset = -t * 20;
  ctx.beginPath();
  ctx.ellipse(point.x, point.y + 18, r, r * 0.45, 0, 0, TAU);
  ctx.stroke();
  ctx.setLineDash([]);
  const bob = Math.sin(t * 4) * 4;
  ctx.fillStyle = 'rgba(255, 230, 160, 0.95)';
  ctx.beginPath();
  ctx.moveTo(point.x, point.y - 34 + bob);
  ctx.lineTo(point.x - 8, point.y - 48 + bob);
  ctx.lineTo(point.x + 8, point.y - 48 + bob);
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}

/** Small things people carry: a basket of fruit, a lamb, a brick, and the kit's others. */
export function drawCarried(ctx, item, x, y, t = 0) {
  ctx.save();
  if (CARRIED[item]) {
    CARRIED[item](ctx, x, y, t);
  } else if (item === 'basket') {
    ctx.fillStyle = '#9a7240';
    ctx.beginPath();
    ctx.ellipse(x, y, 9, 6, 0, 0, TAU);
    ctx.fill();
    for (const [dx, c] of [[-4, '#d9534f'], [1, '#e8b04b'], [5, '#7fae4f']]) {
      ctx.fillStyle = c;
      ctx.beginPath();
      ctx.arc(x + dx, y - 4, 3, 0, TAU);
      ctx.fill();
    }
  } else if (item === 'lamb') {
    ctx.fillStyle = '#f1ede2';
    ctx.beginPath();
    ctx.ellipse(x, y - 2, 8, 5, 0, 0, TAU);
    ctx.fill();
  } else if (item === 'brick') {
    ctx.fillStyle = '#b5653b';
    ctx.fillRect(x - 7, y - 6, 14, 8);
    ctx.strokeStyle = 'rgba(0,0,0,0.25)';
    ctx.strokeRect(x - 7, y - 6, 14, 8);
  }
  ctx.restore();
}
