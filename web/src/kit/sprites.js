// Painted sprites that stand in for the drawn kit.
//
// A painted sprite takes the place of a drawn prop only when the prop is
// plain: no state such as a stage, a flame or a glow that the painting
// can't show. The sprite is fitted into the box the drawn version would
// fill, so scenes keep their layout. When a sprite is missing, the drawn
// version is used.

import { image } from '../draw.js';

/** Keys a prop can carry and still be drawn as a sprite. */
const PLAIN = new Set(['kind', 'x', 'y', 'w', 'h', 'r', 's', 'scale', 'flip', 'depth', 'id', 'seed', 'size']);

const boxes = new Map();
/** Keys that move or name a prop without changing its drawn shape. */
const SAME_SHAPE = new Set(['x', 'y', 'id', 'seed', 'flip', 'depth']);
let scratch;

/** True when every key on the prop is one a still painting can show. */
export function isPlain(p) {
  return Object.keys(p).every((k) => PLAIN.has(k) || k.startsWith('_'));
}

/**
 * The box the drawn version of a prop fills, relative to its (x, y):
 * { left, top, width, height }. Faint pixels such as soft shadows are left out.
 */
export function measure(fn, p, t = 0) {
  const shape = Object.fromEntries(Object.entries(p).filter(([k]) => !SAME_SHAPE.has(k) && !k.startsWith('_')));
  const key = JSON.stringify(shape);
  if (boxes.has(key)) return boxes.get(key);
  const W = 1600;
  const H = 1200;
  const ox = 800;
  const oy = 900;
  scratch ??= Object.assign(document.createElement('canvas'), { width: W, height: H });
  const ctx = scratch.getContext('2d', { willReadFrequently: true });
  ctx.clearRect(0, 0, W, H);
  fn(ctx, { ...p, x: ox, y: oy, flip: false }, t);
  const data = ctx.getImageData(0, 0, W, H).data;
  let x0 = W;
  let y0 = H;
  let x1 = -1;
  let y1 = -1;
  for (let y = 0; y < H; y += 2) {
    for (let x = 0; x < W; x += 2) {
      if (data[(y * W + x) * 4 + 3] > 90) {
        if (x < x0) x0 = x;
        if (x > x1) x1 = x;
        if (y < y0) y0 = y;
        if (y > y1) y1 = y;
      }
    }
  }
  const box = x1 < 0 ? null : { left: x0 - ox, top: y0 - oy, width: x1 - x0 + 2, height: y1 - y0 + 2 };
  boxes.set(key, box);
  return box;
}

/**
 * Draws `name` so it fits inside `box` (relative to x, y), standing on the
 * box's bottom edge and centred across it. `scaleBy` names the frame whose size
 * sets the scale, so walking frames of different widths stay the same size.
 * Returns false when the art is missing.
 */
export function drawInBox(ctx, name, x, y, box, flip = false, scaleBy = name, filter = null, grow = 1) {
  const img = image(name);
  const ref = image(scaleBy) ?? img;
  if (!img || !box) return false;
  const k = Math.min(box.width / ref.width, (box.height * grow) / ref.height);
  const w = img.width * k;
  const h = img.height * k;
  const cx = x + box.left + box.width / 2;
  const bottom = y + box.top + box.height;
  ctx.save();
  ctx.fillStyle = 'rgba(0,0,0,0.2)';
  ctx.beginPath();
  ctx.ellipse(cx, bottom - h * 0.03, w * 0.42, Math.max(4, h * 0.06), 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.translate(cx, bottom);
  if (flip) ctx.scale(-1, 1);
  if (filter) ctx.filter = filter;
  ctx.drawImage(img, -w / 2, -h, w, h);
  ctx.restore();
  return true;
}

/**
 * Props whose state has its own painting. Each kind lists the state keys the
 * paintings cover and picks the painting for a prop's state.
 */
const STAGED = {
  ark: { keys: ['stage', 'door', 'floating', 'window'], pick: (p) => (p.stage === 1 ? 'ark-frame' : p.stage === 2 ? 'ark-half' : p.door === 'open' ? 'ark-open' : 'ark') },
  tower: { keys: ['stage', 'unfinished'], pick: (p) => ((p.stage ?? 4) <= 2 ? 'tower-low' : p.stage === 3 ? 'tower-mid' : 'tower') },
  temple: { keys: ['stage', 'gold', 'glory'], pick: (p) => ['temple-found', 'temple-low', 'temple-walls', 'temple'][p.stage ?? 3] },
  tabernacle: { keys: ['stage', 'cloud'], pick: (p) => ((p.stage ?? 3) >= 3 ? 'tabernacle' : null) },
  wall: { keys: ['fallen'], pick: (p) => (p.fallen ? 'wall-fallen' : null) },
  stones: { keys: ['n', 'pillar', 'oil'], pick: (p) => (p.pillar ? 'stone-pillar' : (p.n ?? 6) <= 3 ? 'stone-pair' : 'stones') },
  jars: { keys: ['n', 'broken'], pick: (p) => (p.broken ? 'jars-broken' : p.n === 1 ? 'jar' : 'jars') },
  lamp: { keys: ['stand'], pick: (p) => (p.stand ? 'lamp-stand' : 'lamp') },
  stonehouse: { keys: ['lit', 'color'], pick: () => 'stonehouse' },
  grainheap: { keys: ['sacks', 'n'], pick: (p) => (p.sacks ? 'sacks' : 'grainheap') },
  rock: { keys: ['water'], pick: (p) => (p.water ? 'rock-water' : 'rock') },
  wheel: { keys: ['marred'], pick: (p) => (p.marred ? 'wheel-marred' : 'wheel') },
  ship: { keys: ['furled', 'tossing'], pick: () => 'ship' },
  fleece: { keys: ['wet', 'dewGround'], pick: () => 'fleece' },
  table: { keys: ['set'], pick: () => 'table' },
  desk: { keys: ['scrolls'], pick: () => 'desk' },
  sheaves: { keys: ['n'], pick: () => 'sheaves' },
  bones: { keys: ['n'], pick: () => 'bones' },
  cart: { keys: ['load', 'ark'], pick: () => 'cart' },
  well: { keys: ['rope'], pick: () => 'well' },
  loom: { keys: ['color'], pick: () => 'loom' },
  pool: { keys: ['bitter'], pick: () => 'pool' },
};

/** How much taller than the drawn outline a painting may stand, by kind. */
const GROW = { ark: 2.4, temple: 2, tabernacle: 1.8, tower: 1.5, palace: 1.4 };

/** The painting for a prop, or null when it has state no painting shows. */
export function spriteFor(p) {
  const staged = STAGED[p.kind];
  if (staged) {
    const extra = Object.keys(p).filter((k) => !PLAIN.has(k) && !k.startsWith('_'));
    if (!extra.every((k) => staged.keys.includes(k))) return null;
    const name = staged.pick(p);
    return name ? `sprite_${name}` : null;
  }
  return isPlain(p) ? `sprite_${p.kind}` : null;
}

/** Draws a prop as its painted sprite. Returns false to fall back to drawing. */
export function drawPropSprite(ctx, p, t, fn) {
  const name = spriteFor(p);
  if (!name || !image(name)) return false;
  const bob = p.floating ? Math.sin(t * 1.2) * 3 : 0;
  const box = measure(fn, { ...p, floating: false }, 0);
  const roll = p.tossing ? Math.sin(t * 2.2) * 0.12 : 0;
  if (roll) {
    ctx.save();
    ctx.translate(p.x, p.y);
    ctx.rotate(roll);
    ctx.translate(-p.x, -p.y);
  }
  const drawn = drawInBox(ctx, name, p.x, p.y + bob, box, p.flip, name, tintFor(p), GROW[p.kind] ?? 1.2);
  if (roll) ctx.restore();
  if (!drawn) return false;
  if (p.kind === 'cart' && p.ark && box) drawInBox(ctx, 'sprite_arkchest', p.x, p.y - box.height * 0.45, { ...box, height: box.height * 0.7 });
  if (p.lit && box) lightAt(ctx, p.x + box.left + box.width * 0.72, p.y + box.top + box.height * 0.45, 26, t);
  if (p.kind === 'lamp' && box) lightAt(ctx, p.x, p.y + box.top + 4, 34, t);
  if (p.dewGround) dew(ctx, p);
  if (p.cloud && box) drawCloudOver(ctx, p.x + box.left + box.width / 2, p.y + box.top, t);
  if (p.glory && box) glory(ctx, p.x + box.left + box.width / 2, p.y + box.top + box.height / 2, box.width);
  return true;
}

/** The filter that shows a prop's state on its painting, or null. */
function tintFor(p) {
  if (p.gold) return 'sepia(0.55) saturate(1.7) brightness(1.05)'; // overlaid with gold (1 Kings 6:22)
  if (p.wet) return 'brightness(0.82) saturate(0.7)'; // the fleece wet with dew (Judges 6:38)
  if (p.bitter) return 'sepia(0.5) hue-rotate(-20deg)'; // the bitter water at Marah (Exodus 15:23)
  return null;
}

/** A warm flicker of lamplight: a lit window or a lamp's flame. */
function lightAt(ctx, x, y, r, t) {
  const k = 1 + Math.sin(t * 7 + x) * 0.06;
  const g = ctx.createRadialGradient(x, y, 0, x, y, r * k);
  g.addColorStop(0, 'rgba(255, 214, 140, 0.75)');
  g.addColorStop(1, 'rgba(255, 190, 110, 0)');
  ctx.fillStyle = g;
  ctx.fillRect(x - r * 2, y - r * 2, r * 4, r * 4);
}

/** Dew on the ground around a dry fleece (Judges 6:40). */
function dew(ctx, p) {
  ctx.fillStyle = 'rgba(168, 208, 239, 0.9)';
  for (let i = 0; i < 24; i++) {
    ctx.beginPath();
    ctx.ellipse(p.x - 90 + ((i * 37) % 180), p.y - 30 + ((i * 23) % 60), 2, 1.4, 0, 0, Math.PI * 2);
    ctx.fill();
  }
}

/** The cloud resting on the tent (Exodus 40:34). */
function drawCloudOver(ctx, x, y, t) {
  const img = image('sprite_fx-pillar-cloud');
  if (!img) return;
  const h = 260;
  const w = (img.width / img.height) * h;
  ctx.save();
  ctx.globalAlpha = 0.88;
  ctx.drawImage(img, x - w / 2 + Math.sin(t * 0.4) * 4, y - h + 30, w, h);
  ctx.restore();
}

/** Light filling the house (1 Kings 8:11). Only light: God is never shown. */
function glory(ctx, x, y, width) {
  const g = ctx.createRadialGradient(x, y, 0, x, y, width * 0.8);
  g.addColorStop(0, 'rgba(255, 246, 220, 0.75)');
  g.addColorStop(1, 'rgba(255, 246, 220, 0)');
  ctx.fillStyle = g;
  ctx.fillRect(x - width, y - width, width * 2, width * 2);
}

/** The frame for a walking or standing figure with stand / walk_0 / walk_1 art. */
export function poseFrame(base, moving, t, seed = 0) {
  if (!moving) return `${base}_stand`;
  return `${base}_walk_${Math.floor(t * 4 + seed) % 2}`;
}
