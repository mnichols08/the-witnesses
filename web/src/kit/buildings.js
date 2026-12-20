// Buildings and large structures. Every function takes (ctx, p, t) where
// p.x, p.y is the point where the thing meets the ground.

import { shadow, box, poly, oval, glow, flame } from './paint.js';
import { image } from '../draw.js';

const STONE = '#c9b99c';
const STONE_DARK = '#9d8b6e';
const MUD = '#b89a72';

/** A stone well with a rim and a rope (Genesis 21, 24, 29). */
export function well(ctx, p) {
  shadow(ctx, p.x, p.y + 4, 34);
  oval(ctx, p.x, p.y - 8, 30, 14, STONE_DARK);
  oval(ctx, p.x, p.y - 12, 26, 11, STONE);
  oval(ctx, p.x, p.y - 12, 17, 7, '#2a3a44');
  if (p.rope !== false) {
    ctx.strokeStyle = '#7a5a36';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(p.x + 22, p.y - 14);
    ctx.lineTo(p.x + 30, p.y - 40);
    ctx.stroke();
  }
}

/**
 * A repeating painted brick face for walls, lined up with the wall's top-left
 * corner, or null when the painting isn't loaded.
 */
function brickFace(ctx, x, y) {
  const img = image('sprite_walltile');
  if (!img) return null;
  const pattern = ctx.createPattern(img, 'repeat');
  const k = 70 / img.height;
  pattern.setTransform(new DOMMatrix([k, 0, 0, k, x, y]));
  return pattern;
}

/** The painted gateway standing in a wall, as tall as the wall. False when not loaded. */
function gateSprite(ctx, x, y, wallHeight) {
  const img = image('sprite_gate');
  if (!img) return false;
  const h = wallHeight + 16;
  const w = (img.width / img.height) * h;
  ctx.drawImage(img, x - w / 2, y - h + 4, w, h);
  return true;
}

/** A city wall seen from the front, with battlements. `fallen` lays it flat (Joshua 6:20). */
export function wall(ctx, p) {
  const w = p.w ?? 300;
  const h = p.fallen ? 16 : (p.h ?? 90);
  const x = p.x - w / 2;
  if (p.fallen) {
    for (let i = 0; i < w / 18; i++) oval(ctx, x + i * 18 + 9, p.y - 6 - (i % 3) * 4, 12, 7, i % 2 ? STONE : STONE_DARK);
    return;
  }
  shadow(ctx, p.x, p.y + 4, w / 2, 10);
  const face = brickFace(ctx, x, p.y - h);
  box(ctx, x, p.y - h, w, h, face ?? MUD);
  if (face) {
    // Shade the face lower down so it reads as standing on the ground.
    const fade = ctx.createLinearGradient(0, p.y - h, 0, p.y);
    fade.addColorStop(0, 'rgba(255, 230, 190, 0.08)');
    fade.addColorStop(1, 'rgba(40, 25, 10, 0.28)');
    box(ctx, x, p.y - h, w, h, fade);
  } else {
    ctx.strokeStyle = 'rgba(80, 60, 40, 0.3)';
    for (let y = p.y - h + 14; y < p.y; y += 14) {
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x + w, y);
      ctx.stroke();
    }
  }
  for (let bx = x; bx < x + w; bx += 24) box(ctx, bx, p.y - h - 10, 14, 10, face ?? MUD);
  if (p.gate && !gateSprite(ctx, p.x, p.y, h)) box(ctx, p.x - 22, p.y - 52, 44, 52, '#3a2a1c', 20);
  if (p.window) {
    box(ctx, p.x + (p.window - 0.5) * w - 8, p.y - h + 22, 16, 18, '#2a1c12');
    if (p.cord) box(ctx, p.x + (p.window - 0.5) * w - 1, p.y - h + 38, 3, 44, '#c0262c');
  }
}

/** A house of stone or mud brick with a flat roof. */
export function stonehouse(ctx, p) {
  const w = p.w ?? 90;
  shadow(ctx, p.x, p.y + 3, w * 0.6, 10);
  box(ctx, p.x - w / 2, p.y - 62, w, 62, p.color ?? MUD);
  box(ctx, p.x - w / 2 - 4, p.y - 68, w + 8, 8, STONE_DARK);
  box(ctx, p.x - 10, p.y - 32, 20, 32, '#3a2a1c', 3);
  if (p.lit) glow(ctx, p.x + w / 4, p.y - 40, 24, '255, 200, 120', 0.6);
  box(ctx, p.x + w / 4 - 6, p.y - 46, 12, 12, p.lit ? '#f4c66a' : '#3a2a1c');
}

/** A great house with columns: Pharaoh's court, Solomon's palace, Susa. */
export function palace(ctx, p) {
  const w = p.w ?? 360;
  const x = p.x - w / 2;
  shadow(ctx, p.x, p.y + 4, w / 2 + 10, 14);
  box(ctx, x - 10, p.y - 14, w + 20, 14, STONE_DARK);
  box(ctx, x, p.y - 130, w, 116, p.color ?? STONE);
  box(ctx, x - 14, p.y - 148, w + 28, 18, STONE_DARK);
  const n = Math.floor(w / 46);
  for (let i = 0; i < n; i++) {
    const cx = x + 23 + i * ((w - 46) / Math.max(1, n - 1));
    box(ctx, cx - 7, p.y - 128, 14, 114, '#e8dcc4');
  }
  box(ctx, p.x - 26, p.y - 76, 52, 62, '#3a2a1c', 4);
}

/** The temple Solomon built: a stone house with two pillars at the porch (1 Kings 7:21). */
export function temple(ctx, p) {
  const w = p.w ?? 260;
  const x = p.x - w / 2;
  const built = p.stage ?? 3;
  shadow(ctx, p.x, p.y + 4, w / 2 + 20, 14);
  box(ctx, x - 20, p.y - 12, w + 40, 12, STONE_DARK);
  if (built < 1) return;
  const height = built === 1 ? 50 : built === 2 ? 110 : 160;
  box(ctx, x, p.y - 12 - height, w, height, p.gold ? '#d8c08a' : '#e4d6b6');
  ctx.strokeStyle = 'rgba(110, 90, 60, 0.3)';
  for (let y = p.y - 12 - height + 18; y < p.y - 12; y += 18) {
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x + w, y);
    ctx.stroke();
  }
  if (built < 3) return;
  box(ctx, x - 10, p.y - 184, w + 20, 14, STONE_DARK);
  for (const cx of [p.x - 60, p.x + 60]) box(ctx, cx - 9, p.y - 130, 18, 118, '#b8894a', 4);
  box(ctx, p.x - 24, p.y - 82, 48, 70, '#4a3420', 6);
  if (p.glory) glow(ctx, p.x, p.y - 100, 170, '255, 245, 220', 0.75);
}

/** The tent of meeting: a courtyard of hangings around a tent (Exodus 26, 27). */
export function tabernacle(ctx, p) {
  const stage = p.stage ?? 3;
  shadow(ctx, p.x, p.y + 6, 200, 20);
  if (stage >= 1) {
    ctx.strokeStyle = '#7a6040';
    ctx.lineWidth = 3;
    for (let i = 0; i <= 10; i++) {
      const x = p.x - 190 + i * 38;
      ctx.beginPath();
      ctx.moveTo(x, p.y);
      ctx.lineTo(x, p.y - 46);
      ctx.stroke();
    }
  }
  if (stage >= 2) {
    box(ctx, p.x - 190, p.y - 44, 380, 34, 'rgba(240, 236, 222, 0.92)');
    box(ctx, p.x - 30, p.y - 44, 60, 34, '#6a4a8a');
  }
  if (stage >= 3) {
    poly(ctx, [[p.x - 70, p.y - 30], [p.x + 70, p.y - 30], [p.x + 60, p.y - 110], [p.x - 60, p.y - 110]], '#5a4630');
    box(ctx, p.x - 64, p.y - 118, 128, 12, '#4a3a28', 4);
  }
  if (p.cloud) {
    oval(ctx, p.x, p.y - 150, 120, 46, 'rgba(245, 245, 240, 0.85)');
    glow(ctx, p.x, p.y - 110, 150, '255, 248, 225', 0.5);
  }
}

/** Long low granaries: Joseph's storehouses (Genesis 41:48). */
export function storehouse(ctx, p) {
  const w = p.w ?? 200;
  shadow(ctx, p.x, p.y + 3, w / 2, 10);
  box(ctx, p.x - w / 2, p.y - 70, w, 70, MUD);
  for (let i = 0; i < 4; i++) {
    const cx = p.x - w / 2 + 25 + i * ((w - 50) / 3);
    oval(ctx, cx, p.y - 74, 22, 16, '#c9ab7f');
  }
  box(ctx, p.x - 14, p.y - 34, 28, 34, '#3a2a1c', 3);
}

/** A stone block with a barred window: the prison (Genesis 39:20). */
export function prison(ctx, p) {
  const w = p.w ?? 160;
  shadow(ctx, p.x, p.y + 3, w / 2, 10);
  box(ctx, p.x - w / 2, p.y - 90, w, 90, STONE_DARK);
  box(ctx, p.x - 16, p.y - 64, 32, 22, '#1c140e');
  ctx.strokeStyle = '#5a4a3a';
  ctx.lineWidth = 3;
  for (let i = -1; i <= 1; i++) {
    ctx.beginPath();
    ctx.moveTo(p.x + i * 9, p.y - 64);
    ctx.lineTo(p.x + i * 9, p.y - 42);
    ctx.stroke();
  }
  box(ctx, p.x - 14, p.y - 34, 28, 34, '#2a1c12', 3);
}

/** A rock face with a dark opening: the cave at En-gedi, the cleft at Horeb. */
export function cave(ctx, p) {
  const w = p.w ?? 200;
  poly(ctx, [[p.x - w / 2, p.y], [p.x - w / 3, p.y - 110], [p.x + w / 6, p.y - 140], [p.x + w / 2, p.y - 60], [p.x + w / 2, p.y]], '#8a7a64');
  oval(ctx, p.x, p.y - 30, w / 6, 34, '#1a140e');
}

/** A furnace with an open mouth (Daniel 3:19). */
export function furnace(ctx, p, t) {
  shadow(ctx, p.x, p.y + 4, 90, 14);
  poly(ctx, [[p.x - 90, p.y], [p.x - 70, p.y - 120], [p.x + 70, p.y - 120], [p.x + 90, p.y]], '#7a5a40');
  box(ctx, p.x - 30, p.y - 70, 60, 64, '#2a120a', 26);
  if (p.hot !== false) {
    glow(ctx, p.x, p.y - 40, 110, '255, 140, 50', 0.55);
    for (let i = -2; i <= 2; i++) flame(ctx, p.x + i * 10, p.y - 8, 44, t, i);
    flame(ctx, p.x, p.y - 118, 40, t, 9);
  }
}

/** A potter's kiln, a dome with a fire hole. */
export function kiln(ctx, p, t) {
  shadow(ctx, p.x, p.y + 3, 40, 10);
  ctx.fillStyle = '#9a6a44';
  ctx.beginPath();
  ctx.arc(p.x, p.y, 40, Math.PI, 0);
  ctx.fill();
  box(ctx, p.x - 10, p.y - 18, 20, 18, '#2a120a', 6);
  if (p.lit !== false) flame(ctx, p.x, p.y - 2, 16, t, 2);
}

/** A covered cistern or pit: Joseph's pit, Jeremiah's dungeon. */
export function pit(ctx, p) {
  oval(ctx, p.x, p.y, p.r ?? 36, (p.r ?? 36) * 0.45, '#5a4632');
  oval(ctx, p.x, p.y + 2, (p.r ?? 36) * 0.78, (p.r ?? 36) * 0.32, '#1a120c');
}

/** A tunnel mouth cut into rock with water running out (2 Kings 20:20). */
export function tunnel(ctx, p) {
  poly(ctx, [[p.x - 90, p.y], [p.x - 70, p.y - 80], [p.x + 70, p.y - 90], [p.x + 90, p.y]], '#8a7a64');
  box(ctx, p.x - 18, p.y - 46, 36, 46, '#140e0a', 16);
  if (p.water) box(ctx, p.x - 14, p.y - 4, 28, 60, '#5b9bd5', 6);
}

/** A threshing floor: a trodden circle with a heap of grain (Ruth 3). */
export function threshing(ctx, p) {
  oval(ctx, p.x, p.y, 80, 32, '#c8ab78');
  oval(ctx, p.x, p.y, 64, 24, '#d8bf8c');
  oval(ctx, p.x + 20, p.y - 6, 26, 12, '#e3c46e');
}

/** The gate of a town, where elders sat (Ruth 4:1). */
export function gate(ctx, p) {
  shadow(ctx, p.x, p.y + 3, 70, 10);
  box(ctx, p.x - 70, p.y - 100, 44, 100, MUD);
  box(ctx, p.x + 26, p.y - 100, 44, 100, MUD);
  box(ctx, p.x - 74, p.y - 116, 148, 22, STONE_DARK);
  ctx.fillStyle = 'rgba(0,0,0,0.25)';
  ctx.fillRect(p.x - 26, p.y - 94, 52, 94);
}

/** Stones set up as a heap or pillar: Bethel, Gilgal, Mizpah. */
export function stones(ctx, p) {
  if (p.pillar) {
    shadow(ctx, p.x, p.y + 2, 14);
    box(ctx, p.x - 9, p.y - 46, 18, 46, '#a39580', 6);
    if (p.oil) box(ctx, p.x - 9, p.y - 46, 18, 10, '#c9a24c', 6);
    return;
  }
  const n = p.n ?? 6;
  for (let i = 0; i < n; i++) {
    const row = Math.floor(Math.sqrt(i));
    oval(ctx, p.x + ((i * 17) % 40) - 20, p.y - row * 12, 12, 8, i % 2 ? '#a39580' : '#8d7f6a');
  }
}

/** A golden image on a plinth (Daniel 3:1). Drawn as a plain column, not a figure. */
export function statue(ctx, p) {
  const h = p.h ?? 240;
  shadow(ctx, p.x, p.y + 3, 50, 12);
  box(ctx, p.x - 40, p.y - 30, 80, 30, STONE_DARK);
  const g = ctx.createLinearGradient(p.x - 20, 0, p.x + 20, 0);
  g.addColorStop(0, '#b88a2a');
  g.addColorStop(0.5, '#f4d27a');
  g.addColorStop(1, '#a87a22');
  box(ctx, p.x - 18, p.y - 30 - h, 36, h, g, 10);
}

/** A rocky hilltop with an altar of stones: Moriah, Carmel. */
export function hilltop(ctx, p) {
  poly(ctx, [[p.x - 220, p.y], [p.x - 60, p.y - 140], [p.x + 70, p.y - 150], [p.x + 220, p.y]], '#9a8a72');
  poly(ctx, [[p.x - 60, p.y - 140], [p.x + 70, p.y - 150], [p.x + 40, p.y - 120], [p.x - 40, p.y - 118]], '#b0a088');
}

export const BUILDINGS = {
  well, wall, stonehouse, palace, temple, tabernacle, storehouse, prison, cave, furnace,
  kiln, pit, tunnel, threshing, gate, stones, statue, hilltop,
};
