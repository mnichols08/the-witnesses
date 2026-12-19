// Animals with no painted sprites, drawn in code as side-on silhouettes:
// the camel, the donkey and the horse. Others use the painted art.

import { drawAnimal, image } from '../draw.js';
import { measure, drawInBox, poseFrame } from './sprites.js';
import { shadow, oval, box, poly } from './paint.js';

function legs(ctx, x, y, spread, height, t, moving, color) {
  ctx.strokeStyle = color;
  ctx.lineWidth = 4;
  ctx.lineCap = 'round';
  const step = moving ? Math.sin(t * 8) * 5 : 0;
  for (const [dx, phase] of [[-spread, 1], [-spread + 7, -1], [spread - 7, 1], [spread, -1]]) {
    ctx.beginPath();
    ctx.moveTo(x + dx, y - height);
    ctx.lineTo(x + dx + step * phase, y);
    ctx.stroke();
  }
}

function camel(ctx, a, t) {
  const bob = a.moving ? Math.abs(Math.sin(t * 4)) * 2 : 0;
  const y = a.y - bob;
  legs(ctx, a.x, a.y, 16, 30, t, a.moving, '#a0784a');
  oval(ctx, a.x, y - 38, 26, 13, '#c09466');
  oval(ctx, a.x - 2, y - 50, 12, 10, '#c09466');
  poly(ctx, [[a.x + 20, y - 42], [a.x + 32, y - 66], [a.x + 38, y - 64], [a.x + 28, y - 36]], '#c09466');
  oval(ctx, a.x + 38, y - 68, 9, 5, '#b08458');
  if (a.load) box(ctx, a.x - 16, y - 62, 30, 12, a.load === true ? '#6a4a8a' : a.load, 4);
}

function donkey(ctx, a, t) {
  const y = a.y - (a.moving ? Math.abs(Math.sin(t * 6)) * 1.5 : 0);
  legs(ctx, a.x, a.y, 13, 18, t, a.moving, '#6f6458');
  oval(ctx, a.x, y - 26, 20, 10, '#8a7d70');
  poly(ctx, [[a.x + 14, y - 30], [a.x + 24, y - 44], [a.x + 32, y - 40], [a.x + 20, y - 24]], '#8a7d70');
  oval(ctx, a.x + 31, y - 40, 7, 5, '#7a6e62');
  for (const dx of [22, 26]) box(ctx, a.x + dx, y - 56, 3, 12, '#6f6458', 2);
  if (a.load) box(ctx, a.x - 12, y - 40, 24, 10, a.load === true ? '#a5844a' : a.load, 3);
  if (a.rider) box(ctx, a.x - 5, y - 60, 10, 26, '#3a2c22', 4);
}

function horse(ctx, a, t) {
  const y = a.y - (a.moving ? Math.abs(Math.sin(t * 7)) * 2 : 0);
  legs(ctx, a.x, a.y, 16, 24, t, a.moving, '#4a3426');
  oval(ctx, a.x, y - 32, 24, 11, '#6a4a34');
  poly(ctx, [[a.x + 16, y - 36], [a.x + 26, y - 56], [a.x + 36, y - 52], [a.x + 24, y - 28]], '#6a4a34');
  oval(ctx, a.x + 35, y - 52, 8, 5, '#5a3e2c');
}

const KIT = { camel, donkey, horse };

/** Draw any creature: painted art where there is some, code where not. */
export function drawBeast(ctx, a, t) {
  const fn = KIT[a.kind];
  if (!fn) return drawAnimal(ctx, a, t);
  if (drawBeastSprite(ctx, a, t, fn)) return true;
  shadow(ctx, a.x, a.y + 2, 24);
  ctx.save();
  if ((a.facing ?? 1) < 0) {
    ctx.translate(a.x * 2, 0);
    ctx.scale(-1, 1);
  }
  fn(ctx, a, t);
  ctx.restore();
  return true;
}

export const KIT_CREATURES = Object.keys(KIT);

/** A painted beast standing or walking. Lying down or ridden, it is drawn instead. */
function drawBeastSprite(ctx, a, t, fn) {
  const base = `sprite_${a.kind}`;
  if (!image(`${base}_stand`) || a.rest === 'down' || a.rider) return false;
  const box = measure(fn, { kind: a.kind, size: a.size }, 0);
  return drawInBox(ctx, poseFrame(base, a.moving, t, a.seed ?? 0), a.x, a.y, box, (a.facing ?? 1) < 0, `${base}_stand`);
}
