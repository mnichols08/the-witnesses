// Smaller things in a scene. Every function takes (ctx, p, t).

import { shadow, box, poly, oval, glow, flame, TAU } from './paint.js';

/** A date palm. */
export function palm(ctx, p, t) {
  const h = p.h ?? 120;
  const sway = Math.sin(t * 0.8 + p.x) * 3;
  shadow(ctx, p.x, p.y + 2, 26);
  ctx.strokeStyle = '#7a5a3a';
  ctx.lineWidth = 7;
  ctx.beginPath();
  ctx.moveTo(p.x, p.y);
  ctx.quadraticCurveTo(p.x + 8, p.y - h / 2, p.x + sway, p.y - h);
  ctx.stroke();
  ctx.strokeStyle = '#4f7a3a';
  ctx.lineWidth = 5;
  for (let i = 0; i < 7; i++) {
    const a = (i / 7) * TAU;
    ctx.beginPath();
    ctx.moveTo(p.x + sway, p.y - h);
    ctx.quadraticCurveTo(p.x + sway + Math.cos(a) * 30, p.y - h - 16, p.x + sway + Math.cos(a) * 46, p.y - h + 18 + Math.abs(Math.sin(a)) * 6);
    ctx.stroke();
  }
}

/** A large stone or boulder. */
export function rock(ctx, p) {
  const r = p.r ?? 34;
  shadow(ctx, p.x, p.y + 2, r);
  oval(ctx, p.x, p.y - r * 0.5, r, r * 0.7, '#8d7f6a');
  oval(ctx, p.x - r * 0.2, p.y - r * 0.7, r * 0.6, r * 0.35, '#a39580');
  if (p.water) box(ctx, p.x - 6, p.y - r * 0.4, 12, r * 0.4 + 40, '#6aa7d8', 5);
}

/** A desert bush. `burning` shows fire that does not consume it (Exodus 3:2). */
export function bush(ctx, p, t) {
  shadow(ctx, p.x, p.y + 2, 24);
  for (let i = 0; i < 6; i++) oval(ctx, p.x + Math.cos(i) * 14, p.y - 18 - Math.sin(i * 2) * 8, 14, 10, '#5a6e3a');
  if (p.burning) {
    glow(ctx, p.x, p.y - 30, 90, '255, 190, 90', 0.6);
    for (let i = -1; i <= 1; i++) flame(ctx, p.x + i * 12, p.y - 10, 40, t, i + 3);
  }
}

/** A thicket, with a ram caught by its horns if asked (Genesis 22:13). */
export function thicket(ctx, p) {
  for (let i = 0; i < 8; i++) oval(ctx, p.x + ((i * 23) % 60) - 30, p.y - 14 - (i % 3) * 8, 16, 10, '#4f5f34');
  if (p.ram) {
    oval(ctx, p.x + 6, p.y - 12, 18, 11, '#e9e2d0');
    oval(ctx, p.x - 12, p.y - 20, 8, 7, '#e9e2d0');
    ctx.strokeStyle = '#8a6a44';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(p.x - 14, p.y - 26, 6, Math.PI, TAU * 0.9);
    ctx.stroke();
  }
}

/** A wooden cart. `ark` carries a gold chest on it (1 Samuel 6:11). */
export function cart(ctx, p) {
  shadow(ctx, p.x, p.y + 4, 46);
  box(ctx, p.x - 44, p.y - 30, 88, 14, '#8a6440', 3);
  for (const dx of [-28, 28]) {
    oval(ctx, p.x + dx, p.y - 10, 12, 12, '#5a4028');
    oval(ctx, p.x + dx, p.y - 10, 4, 4, '#2a1c12');
  }
  if (p.ark) arkchest(ctx, { x: p.x, y: p.y - 30, small: true });
  if (p.load) box(ctx, p.x - 36, p.y - 48, 72, 18, '#c9ab7f', 6);
}

/** The ark of the covenant: a gold chest with carrying poles, no figures drawn. */
export function arkchest(ctx, p) {
  const k = p.small ? 0.7 : 1;
  if (!p.small) shadow(ctx, p.x, p.y + 2, 40 * k);
  box(ctx, p.x - 30 * k, p.y - 28 * k, 60 * k, 28 * k, '#d6a93e', 3);
  box(ctx, p.x - 32 * k, p.y - 32 * k, 64 * k, 6 * k, '#f0cc66', 2);
  box(ctx, p.x - 46 * k, p.y - 16 * k, 92 * k, 4 * k, '#8a6a30');
  if (p.glow) glow(ctx, p.x, p.y - 30, 70, '255, 236, 180', 0.5);
}

/** Clay jars in a row. `torches` lights them from inside (Judges 7:16), `broken` shatters them. */
export function jars(ctx, p, t) {
  const n = p.n ?? 3;
  for (let i = 0; i < n; i++) {
    const x = p.x + (i - (n - 1) / 2) * 22;
    if (p.broken) {
      for (let k = 0; k < 3; k++) oval(ctx, x + k * 5 - 5, p.y - 3, 5, 3, '#a8693e', k);
      if (p.torches) flame(ctx, x, p.y - 4, 20, t, i);
      continue;
    }
    oval(ctx, x, p.y - 12, 9, 12, '#b0703f');
    box(ctx, x - 4, p.y - 28, 8, 6, '#9a5e34');
    if (p.torches) glow(ctx, x, p.y - 14, 16, '255, 170, 80', 0.35);
  }
}

/** A small oil lamp on the ground or a stand, lit or not (1 Samuel 3:3). */
export function lamp(ctx, p, t) {
  if (p.stand) box(ctx, p.x - 3, p.y - 50, 6, 50, '#8a6a30');
  const y = p.stand ? p.y - 50 : p.y;
  oval(ctx, p.x, y - 4, 10, 5, '#b0703f');
  if (p.lit !== false) {
    glow(ctx, p.x + 7, y - 10, 34, '255, 200, 110', 0.5);
    flame(ctx, p.x + 7, y - 6, 10, t, 1);
  }
}

/** A low table, set for a meal if asked. */
export function table(ctx, p) {
  const w = p.w ?? 120;
  shadow(ctx, p.x, p.y + 2, w / 2);
  box(ctx, p.x - w / 2, p.y - 20, w, 10, '#8a6440', 3);
  if (p.set) for (let i = 0; i < 4; i++) oval(ctx, p.x - w / 2 + 18 + i * ((w - 36) / 3), p.y - 22, 9, 4, i % 2 ? '#e3c46e' : '#c9a06a');
}

/** Sheaves of grain standing in the field. */
export function sheaves(ctx, p) {
  const n = p.n ?? 3;
  for (let i = 0; i < n; i++) {
    const x = p.x + i * 24 - (n - 1) * 12;
    poly(ctx, [[x - 9, p.y], [x - 3, p.y - 30], [x + 3, p.y - 30], [x + 9, p.y]], '#d9b55a');
    box(ctx, x - 6, p.y - 14, 12, 3, '#9a7a34');
  }
}

/** A heap of grain or a pile of sacks. */
export function grainheap(ctx, p) {
  if (p.sacks) {
    for (let i = 0; i < (p.n ?? 5); i++) oval(ctx, p.x + (i % 3) * 24 - 24, p.y - 10 - Math.floor(i / 3) * 14, 13, 11, '#c9ab7f');
    return;
  }
  ctx.fillStyle = '#e3c46e';
  ctx.beginPath();
  ctx.ellipse(p.x, p.y, p.r ?? 40, (p.r ?? 40) * 0.6, 0, Math.PI, 0);
  ctx.fill();
}

/** A ship with a mast; `tossing` rocks it in a storm (Jonah 1:4). */
export function ship(ctx, p, t) {
  const roll = p.tossing ? Math.sin(t * 2.2) * 0.12 : Math.sin(t) * 0.02;
  ctx.save();
  ctx.translate(p.x, p.y);
  ctx.rotate(roll);
  poly(ctx, [[-130, -30], [130, -30], [100, 10], [-100, 10]], '#6a4a2c');
  box(ctx, -120, -36, 240, 8, '#8a6440');
  box(ctx, -4, -180, 8, 150, '#5a3e24');
  if (!p.furled) poly(ctx, [[0, -170], [70, -60], [0, -60]], '#e8e0cc');
  ctx.restore();
}

/** A chariot with one horse drawn simply. */
export function chariot(ctx, p) {
  shadow(ctx, p.x, p.y + 4, 46);
  box(ctx, p.x - 10, p.y - 40, 34, 26, '#8a6440', 4);
  oval(ctx, p.x + 6, p.y - 14, 15, 15, '#5a4028');
  oval(ctx, p.x + 6, p.y - 14, 4, 4, '#2a1c12');
  box(ctx, p.x - 52, p.y - 30, 44, 3, '#5a4028');
}

/** A fleece on the threshing floor, wet or dry (Judges 6:37). */
export function fleece(ctx, p) {
  oval(ctx, p.x, p.y, 34, 14, p.wet ? '#bfc6c8' : '#efe7d4');
  if (p.wet) for (let i = 0; i < 5; i++) oval(ctx, p.x - 20 + i * 10, p.y + 12, 3, 2, '#7fb2dd');
  if (p.dewGround) for (let i = 0; i < 24; i++) oval(ctx, p.x - 90 + ((i * 37) % 180), p.y - 30 + ((i * 23) % 60), 2, 1.4, '#a8d0ef');
}

/** Dry bones on the ground (Ezekiel 37:1). */
export function bones(ctx, p) {
  ctx.strokeStyle = '#e8e0cc';
  ctx.lineWidth = 3;
  ctx.lineCap = 'round';
  for (let i = 0; i < (p.n ?? 30); i++) {
    const x = p.x + ((i * 97) % (p.w ?? 600)) - (p.w ?? 600) / 2;
    const y = p.y + ((i * 53) % 160) - 80;
    const a = (i * 1.7) % Math.PI;
    ctx.beginPath();
    ctx.moveTo(x - Math.cos(a) * 9, y - Math.sin(a) * 4);
    ctx.lineTo(x + Math.cos(a) * 9, y + Math.sin(a) * 4);
    ctx.stroke();
  }
}

/** A scribe's desk with scrolls and an ink pot. */
export function desk(ctx, p) {
  table(ctx, { x: p.x, y: p.y, w: 90 });
  for (let i = 0; i < (p.scrolls ?? 2); i++) {
    box(ctx, p.x - 30 + i * 22, p.y - 30, 16, 8, '#e8dcb8', 4);
  }
  oval(ctx, p.x + 30, p.y - 24, 5, 4, '#1a1410');
}

/** A brazier or hearth with a fire (Jeremiah 36:22). */
export function hearth(ctx, p, t) {
  oval(ctx, p.x, p.y - 4, 22, 9, '#5a4632');
  flame(ctx, p.x, p.y - 6, 28, t, 4);
  glow(ctx, p.x, p.y - 16, 70, '255, 160, 70', 0.35);
}

/** A potter's wheel with a pot on it (Jeremiah 18:3). */
export function wheel(ctx, p, t) {
  oval(ctx, p.x, p.y - 4, 26, 8, '#6a4a2c');
  const spin = Math.sin(t * 6) * 2;
  oval(ctx, p.x + spin * 0.3, p.y - 18, p.marred ? 10 : 13, p.marred ? 9 : 14, '#b0703f');
}

/** A loom with cloth on it (Exodus 35:25). */
export function loom(ctx, p) {
  box(ctx, p.x - 30, p.y - 70, 6, 70, '#7a5a3a');
  box(ctx, p.x + 24, p.y - 70, 6, 70, '#7a5a3a');
  box(ctx, p.x - 24, p.y - 64, 48, 46, p.color ?? '#6a4a8a');
}

/** A heap of offerings for the tabernacle: gold, silver, brass, cloth (Exodus 35:22). */
export function offerings(ctx, p) {
  oval(ctx, p.x - 20, p.y - 6, 18, 8, '#e0b84a');
  oval(ctx, p.x + 16, p.y - 6, 16, 7, '#c8ccd2');
  oval(ctx, p.x, p.y - 14, 14, 6, '#b5793a');
  box(ctx, p.x - 30, p.y - 26, 22, 10, '#6a4a8a', 3);
  box(ctx, p.x + 8, p.y - 28, 22, 10, '#a83a3a', 3);
}

/** A pool of standing water. `bitter` gives it a dull green cast (Exodus 15:23). */
export function pool(ctx, p, t) {
  const r = p.r ?? 70;
  oval(ctx, p.x, p.y, r + 8, (r + 8) * 0.4, '#8c9a5a');
  oval(ctx, p.x, p.y, r, r * 0.4, p.bitter ? '#6f8a6a' : '#5b9bd5');
  oval(ctx, p.x - r * 0.3 + Math.sin(t) * 4, p.y - r * 0.08, r * 0.3, r * 0.06, 'rgba(255,255,255,0.35)');
}

/** A throne on a raised step. */
export function throne(ctx, p) {
  box(ctx, p.x - 40, p.y - 14, 80, 14, '#9d8b6e');
  box(ctx, p.x - 24, p.y - 80, 48, 66, '#b8894a', 6);
  box(ctx, p.x - 18, p.y - 46, 36, 8, '#8a6a30');
}

export const OBJECTS = {
  palm, rock, bush, thicket, cart, arkchest, jars, lamp, table, sheaves, grainheap, ship, chariot,
  fleece, bones, desk, hearth, wheel, loom, offerings, throne, pool,
};
