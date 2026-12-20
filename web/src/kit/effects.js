// What happens in the air and over the ground. God is never shown: where
// the text has the LORD go before the people, the game draws the cloud or
// the fire the text names, and where an angel appears, only light.

import { WORLD } from '../world.js';
import { glow, oval, box, flame, specks } from './paint.js';
import { image } from '../draw.js';

/**
 * Draws a painted effect with its bottom centre at (x, bottom), `height` tall,
 * or `width` wide when given. `light` blends it as light. Returns false when
 * the painting isn't loaded.
 */
function painted(ctx, name, x, bottom, { height, width, alpha = 1, stretch = false, light = false } = {}) {
  const img = image(`sprite_fx-${name}`);
  if (!img) return false;
  const h = height ?? (width / img.width) * img.height;
  const w = stretch && width ? width : width ?? (height / img.height) * img.width;
  ctx.save();
  ctx.globalAlpha = alpha;
  // Light adds to what is behind it instead of covering it.
  if (light) ctx.globalCompositeOperation = 'screen';
  ctx.drawImage(img, x - w / 2, bottom - h, w, h);
  ctx.restore();
  return true;
}

const W = WORLD.width;
const H = WORLD.height;

/** The pillar of cloud by day or fire by night (Exodus 13:21). */
function pillar(ctx, t, e) {
  const x = e.x ?? 480;
  const sway = Math.sin(t * 0.6) * 6;
  if (e.kind === 'fire') {
    glow(ctx, x, 200, 180, '255, 150, 60', 0.45);
    if (painted(ctx, 'pillar-fire', x + sway, 380, { height: 400, alpha: 0.92 + Math.sin(t * 7) * 0.05 })) return;
    for (let i = 0; i < 6; i++) flame(ctx, x + Math.sin(i) * 10, 360 - i * 50, 70, t, i);
    return;
  }
  if (painted(ctx, 'pillar-cloud', x + sway, 380, { height: 400, alpha: 0.8 })) return;
  for (let i = 0; i < 7; i++) oval(ctx, x + Math.sin(t * 0.6 + i) * 8, 340 - i * 46, 48 - i * 2, 30, 'rgba(240, 240, 235, 0.85)');
}

/** The sea divided, with a dry path between two walls of water (Exodus 14:22). */
function parted(ctx, t, e) {
  const x = e.x ?? 480;
  const w = e.w ?? 140;
  const top = e.top ?? 0;
  const bottom = e.bottom ?? 300;
  if (painted(ctx, 'parted', x, bottom, { width: w + 260, height: bottom - top, stretch: true })) return;
  box(ctx, x - w / 2, top, w, bottom - top, '#d8c49a');
  for (const side of [-1, 1]) {
    const g = ctx.createLinearGradient(x + side * (w / 2), 0, x + side * (w / 2 + 40), 0);
    g.addColorStop(0, 'rgba(160, 210, 240, 0.95)');
    g.addColorStop(1, 'rgba(60, 110, 160, 0)');
    ctx.fillStyle = g;
    ctx.fillRect(side < 0 ? x - w / 2 - 40 : x + w / 2, top, 40, bottom - top);
  }
}

/** Light where the text names a presence: an angel, the fourth in the fire. */
function presence(ctx, t, e) {
  const pulse = 1 + Math.sin(t * 2) * 0.06;
  glow(ctx, e.x, e.y, (e.r ?? 60) * pulse, e.color ?? '255, 246, 220', 0.85);
}

/** Fire coming down on an altar (1 Kings 18:38). */
function fireFall(ctx, t, e) {
  glow(ctx, e.x, e.y - 120, 160, '255, 190, 90', 0.5);
  if (painted(ctx, 'firefall', e.x, e.y, { height: e.y + 20, alpha: 0.95 })) {
    for (let i = -2; i <= 2; i++) flame(ctx, e.x + i * 12, e.y, 50, t, i);
    return;
  }
  box(ctx, e.x - 14, 0, 28, e.y - 20, 'rgba(255, 210, 120, 0.55)');
  for (let i = -2; i <= 2; i++) flame(ctx, e.x + i * 12, e.y, 50, t, i);
}

/** A column of smoke rising from a place (Genesis 19:28, Exodus 19:18). */
function smoke(ctx, t, e) {
  if (painted(ctx, 'smoke', e.x + Math.sin(t * 0.3) * 5, (e.y ?? 300) + 10, { height: 320, alpha: 0.8 })) return;
  for (let i = 0; i < 9; i++) {
    const y = (e.y ?? 300) - i * 34 - ((t * 12) % 34);
    oval(ctx, e.x + Math.sin(t * 0.5 + i) * (8 + i * 3), y, 26 + i * 6, 18 + i * 3, `rgba(70, 64, 60, ${0.5 - i * 0.04})`);
  }
}

/** Stars over the whole sky (Genesis 15:5). */
function stars(ctx, t) {
  ctx.fillStyle = 'rgba(8, 12, 30, 0.6)';
  ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 260; i++) {
    const x = (i * 173.3) % W;
    const y = (i * 97.7) % H;
    const tw = 0.5 + Math.sin(t * 2 + i) * 0.4;
    ctx.fillStyle = `rgba(255, 250, 230, ${tw})`;
    ctx.fillRect(x, y, i % 7 ? 1.5 : 2.5, i % 7 ? 1.5 : 2.5);
  }
}

/** A stair of light reaching up, seen from far off (Genesis 28:12). */
function ladder(ctx, t, e) {
  const x = e.x ?? 480;
  glow(ctx, x, 120, 160, '255, 245, 210', 0.4);
  if (painted(ctx, 'ladder', x, (e.y ?? 420) + 10, { height: (e.y ?? 420) + 30, alpha: 0.75 + Math.sin(t * 1.5) * 0.08, light: true })) return;
  ctx.strokeStyle = 'rgba(255, 245, 210, 0.7)';
  ctx.lineWidth = 3;
  for (const dx of [-22, 22]) {
    ctx.beginPath();
    ctx.moveTo(x + dx * 1.6, e.y ?? 420);
    ctx.lineTo(x + dx * 0.5, -10);
    ctx.stroke();
  }
  for (let y = (e.y ?? 420) - 20; y > 0; y -= 34) {
    const k = y / (e.y ?? 420);
    ctx.beginPath();
    ctx.moveTo(x - 22 * (0.5 + k * 1.1), y);
    ctx.lineTo(x + 22 * (0.5 + k * 1.1), y);
    ctx.stroke();
  }
  for (let i = 0; i < 6; i++) {
    const y = ((t * 30 + i * 70) % ((e.y ?? 420) + 40)) - 20;
    glow(ctx, x + (i % 2 ? 6 : -6), (e.y ?? 420) - y, 10, '255, 250, 230', 0.8);
  }
}

/** Hail falling with fire running along the ground (Exodus 9:23). */
function hail(ctx, t) {
  ctx.fillStyle = 'rgba(30, 35, 50, 0.35)';
  ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = 'rgba(235, 240, 250, 0.85)';
  for (let i = 0; i < 140; i++) {
    const x = (i * 61.7 + t * 30) % W;
    const y = (i * 37.3 + t * 600) % H;
    ctx.fillRect(x, y, 3, 3);
  }
}

/** A cloud of small dark things: frogs, lice, flies or locusts. */
function swarm(ctx, t, e) {
  const n = e.n ?? 220;
  ctx.fillStyle = e.color ?? 'rgba(40, 30, 20, 0.7)';
  for (let i = 0; i < n; i++) {
    const x = (i * 83.1 + Math.sin(t * 3 + i) * (e.still ? 0 : 14)) % W;
    const y = (i * 47.9 + Math.cos(t * 2.5 + i) * (e.still ? 0 : 10) + (e.ground ? 0 : 0)) % H;
    ctx.fillRect(x, y, e.size ?? 3, (e.size ?? 3) * 0.7);
  }
}

/** Small white rounds on the ground at morning (Exodus 16:14). */
function manna(ctx) {
  specks(ctx, 320, 'rgba(250, 248, 238, 0.9)', [0, 60, W, H - 60], 2, 11);
}

/** Wind-driven rain with flashes of light. */
function storm(ctx, t) {
  ctx.fillStyle = 'rgba(20, 25, 40, 0.45)';
  ctx.fillRect(0, 0, W, H);
  ctx.strokeStyle = 'rgba(200, 215, 235, 0.55)';
  ctx.lineWidth = 1.3;
  for (let i = 0; i < 200; i++) {
    const x = (i * 61.7 + t * 200) % W;
    const y = (i * 37.3 + t * 700) % H;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x - 10, y + 16);
    ctx.stroke();
  }
  if (Math.sin(t * 1.7) > 0.985) {
    ctx.fillStyle = 'rgba(255,255,255,0.35)';
    ctx.fillRect(0, 0, W, H);
  }
}

/** Thick darkness over the land, except where the people live (Exodus 10:23). */
function darkness(ctx, t, e) {
  ctx.fillStyle = 'rgba(5, 6, 12, 0.82)';
  ctx.fillRect(0, 0, W, H);
  if (e.lightAt) glow(ctx, e.lightAt.x, e.lightAt.y, e.lightAt.r ?? 180, '255, 220, 160', 0.55);
}

/** A cloud over a mountain top (Exodus 19:16; 24:15). */
function mountainCloud(ctx, t, e) {
  if (painted(ctx, 'mountain-cloud', (e.x ?? 480) + Math.sin(t * 0.2) * 6, (e.y ?? 90) + 70, { width: 420, alpha: 0.92 })) {
    if (Math.sin(t * 2.3) > 0.97) glow(ctx, e.x ?? 480, e.y ?? 90, 160, '255, 255, 255', 0.6);
    return;
  }
  for (let i = 0; i < 8; i++) oval(ctx, (e.x ?? 480) + Math.cos(i) * 110, (e.y ?? 90) + Math.sin(i * 1.7) * 24, 80, 34, 'rgba(70, 70, 80, 0.75)');
  if (Math.sin(t * 2.3) > 0.97) glow(ctx, e.x ?? 480, e.y ?? 90, 160, '255, 255, 255', 0.6);
}

/** Rain coming after the drought, a small cloud first (1 Kings 18:44). */
function smallCloud(ctx, t, e) {
  oval(ctx, e.x ?? 820, e.y ?? 60, 24, 10, 'rgba(90, 90, 100, 0.8)');
}

const EFFECTS = {
  pillar, parted, presence, fireFall, smoke, stars, ladder, hail, swarm, manna, storm,
  darkness, mountainCloud, smallCloud,
};

/** Draw every effect a scene has switched on. Values may be true or settings. */
export function drawKitEffects(ctx, t, effects = {}) {
  for (const [name, value] of Object.entries(effects)) {
    if (!value || !EFFECTS[name]) continue;
    const list = Array.isArray(value) ? value : [value === true ? {} : value];
    for (const e of list) EFFECTS[name](ctx, t, e);
  }
}

export const KIT_EFFECTS = Object.keys(EFFECTS);
