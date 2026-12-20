// Open landscapes for chapters beyond the garden, drawn in code: pasture,
// field, plain, flood and dry land, with props (the ark, an altar, the
// tower, tents, clay pits) and weather (rain, the bow in the cloud).
// Each scene's set says which biome, props and effects to use.

import { WORLD } from './world.js';
import { pattern, image, blit, fit, fitHeight, drawAnimal, drawPerson, drawLion, drawTree } from './draw.js';
import { GROUNDS } from './kit/ground.js';
import { BUILDINGS } from './kit/buildings.js';
import { OBJECTS } from './kit/objects.js';
import { drawBeast } from './kit/creatures.js';
import { drawPropSprite } from './kit/sprites.js';
import { drawKitEffects } from './kit/effects.js';

const TAU = Math.PI * 2;
const W = WORLD.width;
const H = WORLD.height;

// ---------------------------------------------------------------- ground

export function drawLand(ctx, t, state) {
  const biome = state.biome ?? 'pasture';
  if (biome === 'flood') return drawFloodGround(ctx, t);
  if (GROUNDS[biome]) {
    GROUNDS[biome](ctx, t, state);
    if (state.field) drawField(ctx, state.field);
    if (state.river) drawStream(ctx, t, state.river);
    return;
  }
  if (biome === 'plain') drawPlain(ctx);
  else if (biome === 'dry') drawDry(ctx);
  else drawPasture(ctx);
  if (state.field) drawField(ctx, state.field);
  if (state.river) drawStream(ctx, t, state.river);
}

function drawPasture(ctx) {
  ctx.fillStyle = pattern(ctx, 'grass') ?? '#7fa65a';
  ctx.fillRect(0, 0, W, H);
  const m = pattern(ctx, 'meadow');
  if (m) {
    ctx.save();
    ctx.globalAlpha = 0.6;
    ctx.filter = 'blur(8px)';
    ctx.fillStyle = m;
    ctx.beginPath();
    ctx.ellipse(260, 380, 260, 170, 0, 0, TAU);
    ctx.fill();
    ctx.restore();
  }
}

function drawPlain(ctx) {
  const g = ctx.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#d8c08c');
  g.addColorStop(1, '#bf9f66');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = 'rgba(120, 90, 50, 0.12)';
  for (let i = 0; i < 220; i++) {
    const x = (i * 97.3) % W;
    const y = (i * 53.7) % H;
    ctx.fillRect(x, y, 2 + (i % 3), 1.5);
  }
  ctx.fillStyle = 'rgba(110, 140, 70, 0.35)';
  for (let i = 0; i < 40; i++) {
    const x = (i * 211.7) % W;
    const y = (i * 137.1) % H;
    ctx.beginPath();
    ctx.ellipse(x, y, 10 + (i % 4) * 3, 4, 0, 0, TAU);
    ctx.fill();
  }
}

function drawDry(ctx) {
  drawPasture(ctx);
  ctx.fillStyle = 'rgba(150, 120, 80, 0.35)';
  ctx.fillRect(0, 0, W, H);
}

function drawField(ctx, f) {
  ctx.save();
  ctx.fillStyle = '#8b6a43';
  ctx.beginPath();
  ctx.roundRect(f.x, f.y, f.w, f.h, 18);
  ctx.fill();
  ctx.clip();
  ctx.strokeStyle = 'rgba(60, 40, 20, 0.45)';
  ctx.lineWidth = 3;
  for (let x = f.x + 8; x < f.x + f.w; x += 16) {
    ctx.beginPath();
    ctx.moveTo(x, f.y);
    ctx.lineTo(x + 14, f.y + f.h);
    ctx.stroke();
  }
  ctx.fillStyle = 'rgba(160, 190, 90, 0.55)';
  for (let x = f.x + 14; x < f.x + f.w; x += 32) {
    for (let y = f.y + 12; y < f.y + f.h; y += 26) {
      ctx.fillRect(x + ((y / 26) % 2) * 8, y, 4, 7);
    }
  }
  ctx.restore();
}

function drawStream(ctx, t, river) {
  ctx.save();
  ctx.lineCap = 'round';
  const water = pattern(ctx, 'water');
  if (water) water.setTransform(new DOMMatrix().translateSelf(t * 14, 0).scaleSelf(0.5, 0.5));
  for (const [w, c] of [[river.width + 12, '#6b7f45'], [river.width, water ?? '#5b9bd5']]) {
    ctx.strokeStyle = c;
    ctx.lineWidth = w;
    ctx.beginPath();
    ctx.moveTo(-20, river.y);
    for (let x = 0; x <= W + 20; x += 40) ctx.lineTo(x, river.y + Math.sin(x / 90) * 10);
    ctx.stroke();
  }
  ctx.restore();
}

function drawFloodGround(ctx, t) {
  const water = pattern(ctx, 'water');
  if (water) water.setTransform(new DOMMatrix().translateSelf(t * 10, Math.sin(t) * 4).scaleSelf(0.7, 0.7));
  ctx.fillStyle = water ?? '#3f6f9a';
  ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = 'rgba(20, 40, 70, 0.35)';
  ctx.fillRect(0, 0, W, H);
  ctx.strokeStyle = 'rgba(255,255,255,0.25)';
  ctx.lineWidth = 2;
  for (let i = 0; i < 26; i++) {
    const x = ((i * 137 + t * 30) % (W + 80)) - 40;
    const y = (i * 61) % H;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.quadraticCurveTo(x + 12, y - 5, x + 24, y);
    ctx.stroke();
  }
}

// ----------------------------------------------------------------- props

/** Props as sprites to sort by depth with the creatures. */
export function propSprites(ctx, state, t) {
  return (state.props ?? []).map((p) => ({ y: p.y + (p.depth ?? BACKDROP[p.kind] ?? 0), draw: () => drawProp(ctx, p, t) }));
}

/** Kinds that are scenery behind everything else, whatever their y. */
const BACKDROP = { hilltop: -2000, peak: -2000, cave: -1000 };

export function drawProp(ctx, p, t) {
  const fn = PROPS[p.kind];
  if (fn && !drawPropSprite(ctx, p, t, fn)) fn(ctx, p, t);
}

const PROPS = {
  ark: drawArk,
  timber: drawTimber,
  altar: drawAltar,
  peak: drawPeak,
  olive: (ctx, p, t) => drawTreeSprite(ctx, 'shade_tree', p, 'saturate(0.55) brightness(1.08)', t),
  tree: (ctx, p, t) => drawTreeSprite(ctx, p.sprite ?? 'shade_tree', p, null, t),
  claypit: drawClayPit,
  bricks: drawBricks,
  tower: drawTower,
  tent: drawTent,
  house: drawHouse,
  basket: (ctx, p) => drawBasketProp(ctx, p),
  lamb: (ctx, p, t) => drawAnimal(ctx, { kind: 'lamb', x: p.x, y: p.y, rest: 'down', seed: 1 }, t),
  beast: (ctx, p, t) => drawBeast(ctx, { ...p, kind: p.beast, seed: p.seed ?? 1 }, t),
  ...BUILDINGS,
  ...OBJECTS,
};

function drawTreeSprite(ctx, name, p, filter, t) {
  if (!image(name)) {
    drawTree(ctx, p.x, p.y - 26, (p.w ?? 76) / 3, '#6a8f55', null, t);
    return;
  }
  ctx.save();
  if (filter) ctx.filter = filter;
  blit(ctx, name, p.x, p.y, fit(name, p.w ?? 76), p.flip);
  ctx.restore();
}

function shadow(ctx, x, y, rx, ry) {
  ctx.fillStyle = 'rgba(0,0,0,0.22)';
  ctx.beginPath();
  ctx.ellipse(x, y, rx, ry, 0, 0, TAU);
  ctx.fill();
}

/** The ark, three stories high, seen from the side and a little above. */
function drawArk(ctx, p, t) {
  const w = p.w ?? 320;
  const h = w * 0.22;
  const x = p.x - w / 2;
  const bob = p.floating ? Math.sin(t * 1.2) * 3 : 0;
  const y = p.y - h + bob;
  ctx.save();
  if (!p.floating) shadow(ctx, p.x, p.y + 6, w * 0.55, 14);
  if (p.stage === 1) {
    // Only the frame: a keel and ribs of new wood.
    ctx.strokeStyle = '#8b6a43';
    ctx.lineWidth = 5;
    ctx.beginPath();
    ctx.moveTo(x, p.y);
    ctx.lineTo(x + w, p.y);
    ctx.stroke();
    ctx.lineWidth = 3;
    for (let i = 0; i <= 12; i++) {
      const rx = x + (w / 12) * i;
      ctx.beginPath();
      ctx.moveTo(rx, p.y);
      ctx.lineTo(rx + (i < 6 ? -6 : 6), p.y - h * 1.4);
      ctx.stroke();
    }
    ctx.restore();
    return;
  }
  // Hull.
  ctx.fillStyle = '#6b4a2b';
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.lineTo(x + w, y);
  ctx.lineTo(x + w - 18, y + h * 1.25);
  ctx.lineTo(x + 18, y + h * 1.25);
  ctx.closePath();
  ctx.fill();
  ctx.strokeStyle = 'rgba(0,0,0,0.25)';
  ctx.lineWidth = 1.5;
  for (let i = 1; i < 5; i++) {
    ctx.beginPath();
    ctx.moveTo(x + 4 + i * 3, y + (h * 1.25 * i) / 5);
    ctx.lineTo(x + w - 4 - i * 3, y + (h * 1.25 * i) / 5);
    ctx.stroke();
  }
  // House on deck, with a window near the top (Genesis 6:16).
  ctx.fillStyle = '#7d5a35';
  ctx.fillRect(x + w * 0.12, y - h * 0.9, w * 0.76, h * 0.9);
  ctx.fillStyle = '#9a7246';
  ctx.beginPath();
  ctx.moveTo(x + w * 0.08, y - h * 0.9);
  ctx.lineTo(x + w * 0.5, y - h * 1.5);
  ctx.lineTo(x + w * 0.92, y - h * 0.9);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = p.window ? '#f2e2b0' : '#3b2615';
  ctx.fillRect(x + w * 0.46, y - h * 0.82, w * 0.08, h * 0.18);
  // Door in the side.
  ctx.fillStyle = p.door === 'shut' ? '#5a3c22' : '#1d140c';
  ctx.fillRect(x + w * 0.22, y - h * 0.62, w * 0.09, h * 0.62);
  if (p.door === 'shut') {
    ctx.strokeStyle = '#3b2615';
    ctx.strokeRect(x + w * 0.22, y - h * 0.62, w * 0.09, h * 0.62);
  }
  ctx.restore();
}

function drawTimber(ctx, p) {
  shadow(ctx, p.x, p.y + 4, 34, 8);
  for (let i = 0; i < 4; i++) {
    ctx.fillStyle = i % 2 ? '#8b6a43' : '#9a7652';
    ctx.fillRect(p.x - 32 + (i % 2) * 6, p.y - 8 - i * 7, 60, 7);
    ctx.fillStyle = '#c9a77a';
    ctx.beginPath();
    ctx.arc(p.x - 32 + (i % 2) * 6, p.y - 4.5 - i * 7, 3.5, 0, TAU);
    ctx.fill();
  }
}

/** A heap of field stones (Genesis 8:20 names an altar); smoke if offered on. */
function drawAltar(ctx, p, t) {
  shadow(ctx, p.x, p.y + 4, 28, 8);
  const stones = [[-16, 0], [0, 2], [16, 0], [-8, -10], [8, -10], [0, -19]];
  for (const [dx, dy] of stones) {
    ctx.fillStyle = '#8f8a80';
    ctx.beginPath();
    ctx.ellipse(p.x + dx, p.y + dy - 6, 10, 7, 0, 0, TAU);
    ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.15)';
    ctx.beginPath();
    ctx.ellipse(p.x + dx - 3, p.y + dy - 8, 4, 2.5, 0, 0, TAU);
    ctx.fill();
  }
  if (p.smoke) {
    for (let i = 0; i < 6; i++) {
      const k = ((t * 0.4 + i / 6) % 1);
      ctx.fillStyle = `rgba(220, 220, 220, ${0.45 * (1 - k)})`;
      ctx.beginPath();
      ctx.arc(p.x + Math.sin(k * 6 + i) * 10, p.y - 30 - k * 120, 8 + k * 18, 0, TAU);
      ctx.fill();
    }
  }
}

/** A mountain top above the water, or a slope once the waters are gone. */
function drawPeak(ctx, p) {
  const w = p.w ?? 220;
  const h = p.h ?? 90;
  ctx.fillStyle = '#7a6a55';
  ctx.beginPath();
  ctx.moveTo(p.x - w / 2, p.y);
  ctx.quadraticCurveTo(p.x - w * 0.2, p.y - h, p.x, p.y - h);
  ctx.quadraticCurveTo(p.x + w * 0.25, p.y - h * 0.95, p.x + w / 2, p.y);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,0.12)';
  ctx.beginPath();
  ctx.moveTo(p.x - w * 0.15, p.y - h * 0.8);
  ctx.quadraticCurveTo(p.x, p.y - h * 1.02, p.x + w * 0.12, p.y - h * 0.82);
  ctx.lineTo(p.x, p.y - h * 0.6);
  ctx.closePath();
  ctx.fill();
  if (p.green) {
    ctx.fillStyle = 'rgba(110, 150, 80, 0.7)';
    ctx.beginPath();
    ctx.ellipse(p.x, p.y - h * 0.35, w * 0.32, h * 0.25, 0, 0, TAU);
    ctx.fill();
  }
}

function drawClayPit(ctx, p) {
  ctx.fillStyle = '#6e4b2e';
  ctx.beginPath();
  ctx.ellipse(p.x, p.y, 70, 34, 0, 0, TAU);
  ctx.fill();
  ctx.fillStyle = '#4f3520';
  ctx.beginPath();
  ctx.ellipse(p.x, p.y + 4, 50, 22, 0, 0, TAU);
  ctx.fill();
  ctx.fillStyle = 'rgba(120, 160, 190, 0.5)';
  ctx.beginPath();
  ctx.ellipse(p.x + 10, p.y + 8, 22, 8, 0, 0, TAU);
  ctx.fill();
}

function brick(ctx, x, y, burnt) {
  ctx.fillStyle = burnt ? '#a9562f' : '#c08a5a';
  ctx.fillRect(x, y, 16, 9);
  ctx.strokeStyle = 'rgba(0,0,0,0.22)';
  ctx.strokeRect(x, y, 16, 9);
}

function drawBricks(ctx, p) {
  const rows = p.rows ?? 3;
  const cols = p.cols ?? 6;
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < cols; c++) brick(ctx, p.x - (cols * 18) / 2 + c * 18, p.y - r * 12, r < rows - 1);
  }
}

/** A tower of brick rising in tiers, with a ramp. `stage` is how many tiers stand. */
function drawTower(ctx, p) {
  const stage = p.stage ?? 2;
  shadow(ctx, p.x, p.y + 6, 150, 26);
  for (let i = 0; i < stage; i++) {
    const w = 260 - i * 46;
    const h = 46;
    const y = p.y - i * h;
    ctx.fillStyle = i % 2 ? '#b06a3e' : '#bf774a';
    ctx.fillRect(p.x - w / 2, y - h, w, h);
    ctx.strokeStyle = 'rgba(60, 30, 15, 0.35)';
    ctx.lineWidth = 1;
    for (let by = y - h + 9; by < y; by += 9) {
      ctx.beginPath();
      ctx.moveTo(p.x - w / 2, by);
      ctx.lineTo(p.x + w / 2, by);
      ctx.stroke();
    }
    ctx.fillStyle = 'rgba(255, 230, 190, 0.18)';
    ctx.fillRect(p.x - w / 2, y - h, w, 5);
  }
  // Ramp.
  ctx.fillStyle = '#c78b5c';
  ctx.beginPath();
  ctx.moveTo(p.x + 130, p.y);
  ctx.lineTo(p.x + 150, p.y);
  ctx.lineTo(p.x + 130 - stage * 20, p.y - stage * 46);
  ctx.lineTo(p.x + 116 - stage * 20, p.y - stage * 46);
  ctx.closePath();
  ctx.fill();
  if (p.unfinished) {
    ctx.fillStyle = '#8b6a43';
    for (let i = 0; i < 5; i++) ctx.fillRect(p.x - 40 + i * 20, p.y - stage * 46 - 14, 3, 14);
  }
}

function drawTent(ctx, p) {
  const w = p.w ?? 110;
  shadow(ctx, p.x, p.y + 4, w * 0.55, 10);
  ctx.fillStyle = '#4a3726';
  ctx.beginPath();
  ctx.moveTo(p.x - w / 2, p.y);
  ctx.lineTo(p.x - w * 0.35, p.y - w * 0.42);
  ctx.lineTo(p.x + w * 0.35, p.y - w * 0.42);
  ctx.lineTo(p.x + w / 2, p.y);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = '#2b2018';
  ctx.fillRect(p.x - 10, p.y - w * 0.26, 20, w * 0.26);
}

function drawHouse(ctx, p) {
  const w = p.w ?? 54;
  shadow(ctx, p.x, p.y + 3, w * 0.6, 8);
  ctx.fillStyle = '#c9a477';
  ctx.fillRect(p.x - w / 2, p.y - w * 0.6, w, w * 0.6);
  ctx.fillStyle = '#b08a5e';
  ctx.fillRect(p.x - w / 2, p.y - w * 0.66, w, 7);
  ctx.fillStyle = '#3b2a1a';
  ctx.fillRect(p.x - 6, p.y - 16, 12, 16);
}

function drawBasketProp(ctx, p) {
  ctx.fillStyle = '#9a7240';
  ctx.beginPath();
  ctx.ellipse(p.x, p.y - 6, 14, 9, 0, 0, TAU);
  ctx.fill();
  for (const [dx, c] of [[-6, '#d9534f'], [0, '#e8b04b'], [6, '#7fae4f'], [-2, '#c9654a']]) {
    ctx.fillStyle = c;
    ctx.beginPath();
    ctx.arc(p.x + dx, p.y - 12, 4, 0, TAU);
    ctx.fill();
  }
}

// --------------------------------------------------------------- effects

export function drawWeather(ctx, t, effects = {}, actors = []) {
  drawKitEffects(ctx, t, effects);
  if (effects.dim) {
    ctx.fillStyle = `rgba(10, 12, 25, ${effects.dim})`;
    ctx.fillRect(0, 0, W, H);
  }
  if (effects.rain) {
    ctx.fillStyle = 'rgba(30, 40, 60, 0.35)';
    ctx.fillRect(0, 0, W, H);
    ctx.strokeStyle = 'rgba(200, 215, 235, 0.55)';
    ctx.lineWidth = 1.3;
    for (let i = 0; i < 160; i++) {
      const x = (i * 61.7 + t * 40) % W;
      const y = (i * 37.3 + t * 520) % H;
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x - 4, y + 14);
      ctx.stroke();
    }
  }
  if (effects.bow) drawBow(ctx, t);
  if (effects.babble) drawBabble(ctx, t, actors);
  if (effects.raven) {
    const a = t * 0.8;
    const x = 480 + Math.cos(a) * 320;
    const y = 160 + Math.sin(a * 1.3) * 70;
    drawAnimal(ctx, { kind: 'bird', x, y, moving: true, seed: 3, facing: -Math.sign(Math.sin(a)) || 1, dark: true }, t);
  }
}

let bowCanvas;

/** The bow in the cloud (Genesis 9:13). */
function drawBow(ctx, t = 0) {
  bowCanvas ??= paintBow();
  ctx.save();
  ctx.globalAlpha = 0.62 + Math.sin(t * 0.5) * 0.04;
  ctx.globalCompositeOperation = 'screen';
  ctx.drawImage(bowCanvas, 0, 0);
  ctx.restore();
}

/**
 * The bow painted once: one soft band whose colours blend into each other,
 * fading out at both feet and at its edges, as a real rainbow does.
 */
function paintBow() {
  const W = 960;
  const H = 640;
  const cx = 480;
  const cy = 560;
  const outer = 470;
  const band = 54;
  const canvas = Object.assign(document.createElement('canvas'), { width: W, height: H });
  const g = canvas.getContext('2d');
  const spectrum = g.createRadialGradient(cx, cy, outer - band, cx, cy, outer);
  const stops = [
    [0, 'rgba(120, 80, 200, 0)'], [0.12, 'rgba(120, 80, 200, 0.55)'], [0.28, 'rgba(70, 120, 220, 0.7)'],
    [0.45, 'rgba(90, 190, 110, 0.75)'], [0.6, 'rgba(240, 220, 90, 0.8)'], [0.76, 'rgba(240, 150, 70, 0.75)'],
    [0.9, 'rgba(225, 80, 70, 0.6)'], [1, 'rgba(225, 80, 70, 0)'],
  ];
  for (const [at, colour] of stops) spectrum.addColorStop(at, colour);
  g.fillStyle = spectrum;
  g.beginPath();
  g.arc(cx, cy, outer, Math.PI, 0);
  g.arc(cx, cy, outer - band, 0, Math.PI, true);
  g.fill();
  // Fade the feet into the haze near the ground and ease the ends.
  g.globalCompositeOperation = 'destination-in';
  const fade = g.createLinearGradient(0, 0, 0, cy);
  fade.addColorStop(0, 'rgba(0,0,0,1)');
  fade.addColorStop(0.55, 'rgba(0,0,0,0.85)');
  fade.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = fade;
  g.fillRect(0, 0, W, H);
  return canvas;
}

/** Speech no one can follow (Genesis 11:7): scribbles over the builders. */
function drawBabble(ctx, t, actors) {
  ctx.save();
  ctx.strokeStyle = 'rgba(255, 255, 255, 0.85)';
  ctx.fillStyle = 'rgba(255, 255, 255, 0.85)';
  ctx.lineWidth = 1.5;
  actors.forEach((a, i) => {
    if (a.figure === 'child') return;
    const x = a.x + 14;
    const y = a.y - 44 - Math.sin(t * 3 + i) * 3;
    ctx.beginPath();
    ctx.ellipse(x, y, 20, 12, 0, 0, TAU);
    ctx.fill();
    ctx.strokeStyle = '#3b2a1a';
    ctx.beginPath();
    for (let k = 0; k < 5; k++) {
      const sx = x - 13 + k * 6;
      ctx.moveTo(sx, y + Math.sin(t * 6 + k + i) * 3);
      ctx.lineTo(sx + 4, y - Math.cos(t * 5 + k * 2 + i) * 4);
    }
    ctx.stroke();
  });
  ctx.restore();
}

// ---------------------------------------------------------------- player

/** The witness the player controls: a lion, a lamb, a dove, a child, a cow or a donkey. */
export function drawPlayer(ctx, kind, p, t) {
  if (kind === 'cow' || kind === 'donkey') {
    drawBeast(ctx, { kind, x: p.x, y: p.y, moving: p.moving, facing: p.facing, seed: 5, rest: p.pose === 'rest' ? 'down' : 'stand', rider: p.rider }, t);
    return;
  }
  if (kind === 'lamb') {
    drawAnimal(ctx, { kind: 'lamb', x: p.x, y: p.y, moving: p.moving, facing: p.facing, seed: 7, rest: p.pose === 'rest' ? 'down' : 'stand' }, t);
    return;
  }
  if (kind === 'dove') {
    ctx.save();
    ctx.filter = 'grayscale(1) brightness(2.1)';
    const perched = !p.moving || p.pose === 'rest';
    const name = perched ? 'bird_perch' : `bird_fly_${Math.floor(t * 9) % 2}`;
    const lift = perched ? 0 : -10;
    if (!blit(ctx, name, p.x, p.y + 6 + lift, fit('bird_perch', 22), (p.facing ?? 1) < 0)) {
      drawAnimal(ctx, { kind: 'bird', x: p.x, y: p.y, moving: p.moving, seed: 1, facing: p.facing }, t);
    }
    ctx.restore();
    if (p.leaf) {
      ctx.fillStyle = '#7fa65a';
      ctx.beginPath();
      ctx.ellipse(p.x + (p.facing ?? 1) * 12, p.y - 4 + lift, 5, 2.5, 0.4, 0, TAU);
      ctx.fill();
    }
    return;
  }
  if (kind === 'child') {
    drawPerson(ctx, { ...p, figure: 'child', id: 'player', carry: p.carry }, t);
    return;
  }
  drawLion(ctx, p, t);
}

/** Space each kind of witness may move in. A dove may fly anywhere. */
export function playerBounds(kind, bounds) {
  if (kind === 'dove') return { minX: 16, maxX: W - 16, minY: 24, maxY: H - 16 };
  return bounds ?? { minX: 20, maxX: W - 20, minY: 40, maxY: H - 16 };
}

export { fitHeight };
