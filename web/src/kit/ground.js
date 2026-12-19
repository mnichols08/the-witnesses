// Grounds for open scenes. Each draws the whole world rectangle.

import { WORLD } from '../world.js';
import { pattern } from '../draw.js';
import { specks, oval, box } from './paint.js';

const W = WORLD.width;
const H = WORLD.height;

function gradient(ctx, top, bottom) {
  const g = ctx.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, top);
  g.addColorStop(1, bottom);
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, W, H);
}

/** Sand and dunes: the wilderness, the Negev, the road to Shur. */
function desert(ctx) {
  gradient(ctx, '#e2c58f', '#c89d5f');
  for (let i = 0; i < 7; i++) {
    oval(ctx, (i * 173) % W, 80 + ((i * 89) % 440), 190, 40, 'rgba(255, 240, 200, 0.18)');
    oval(ctx, (i * 173 + 40) % W, 100 + ((i * 89) % 440), 170, 26, 'rgba(150, 100, 50, 0.12)');
  }
  specks(ctx, 180, 'rgba(120, 80, 40, 0.2)', [0, 0, W, H], 1.5, 3);
}

/** Packed earth and paving: a town, a camp, a city street. */
function city(ctx) {
  gradient(ctx, '#cbb79a', '#a99272');
  ctx.strokeStyle = 'rgba(80, 60, 40, 0.18)';
  ctx.lineWidth = 1;
  for (let y = 0; y < H; y += 26) {
    for (let x = (y / 26) % 2 ? 0 : 22; x < W; x += 44) ctx.strokeRect(x, y, 44, 26);
  }
}

/** Stone flags inside a court: a palace, the temple yard, a prison. */
function courtyard(ctx) {
  gradient(ctx, '#d6c7ad', '#b8a585');
  ctx.strokeStyle = 'rgba(90, 70, 50, 0.22)';
  for (let y = 0; y < H; y += 48) for (let x = 0; x < W; x += 64) ctx.strokeRect(x, y, 64, 48);
  box(ctx, 0, 0, W, 70, '#9c8565');
  box(ctx, 0, 64, W, 8, '#7d6a50');
}

/** Grass falling to a wide river along the bottom: the Nile, the Jordan, the Chebar. */
function riverbank(ctx, t, state) {
  drawGrass(ctx);
  const y = state.riverY ?? 470;
  const water = pattern(ctx, 'water');
  if (water) water.setTransform(new DOMMatrix().translateSelf(t * 12, 0).scaleSelf(0.6, 0.6));
  box(ctx, 0, y - 14, W, 22, '#8c9a5a');
  ctx.fillStyle = state.waterTint ?? water ?? '#4f86b5';
  ctx.fillRect(0, y, W, H - y);
  if (state.waterTint) return;
  ctx.fillStyle = 'rgba(30, 60, 90, 0.2)';
  ctx.fillRect(0, y, W, H - y);
}

/** Sand along the bottom, sea above it: the Red Sea, the port of Joppa. */
function shore(ctx, t, state) {
  const y = state.shoreY ?? 300;
  const water = pattern(ctx, 'water');
  if (water) water.setTransform(new DOMMatrix().translateSelf(t * 10, 0).scaleSelf(0.7, 0.7));
  ctx.fillStyle = water ?? '#3f6f9a';
  ctx.fillRect(0, 0, W, y);
  ctx.fillStyle = 'rgba(20, 45, 80, 0.3)';
  ctx.fillRect(0, 0, W, y);
  const g = ctx.createLinearGradient(0, y, 0, H);
  g.addColorStop(0, '#e6d3a3');
  g.addColorStop(1, '#cdb07a');
  ctx.fillStyle = g;
  ctx.fillRect(0, y, W, H - y);
  ctx.strokeStyle = 'rgba(255,255,255,0.6)';
  ctx.lineWidth = 3;
  ctx.beginPath();
  for (let x = 0; x <= W; x += 20) ctx.lineTo(x, y + Math.sin(x / 50 + t * 2) * 4);
  ctx.stroke();
}

/** Bare rock and scree: Sinai, Moriah, Carmel, Nebo. */
function mountain(ctx) {
  gradient(ctx, '#a99a86', '#8a7a64');
  for (let i = 0; i < 30; i++) {
    oval(ctx, (i * 137) % W, (i * 71) % H, 30 + (i % 5) * 8, 12 + (i % 3) * 4, 'rgba(70, 60, 50, 0.18)', (i % 4) * 0.3);
  }
  specks(ctx, 140, 'rgba(240, 230, 210, 0.25)', [0, 0, W, H], 2, 7);
}

/** Ripe grain from edge to edge: the barley fields of Bethlehem. */
function grain(ctx) {
  gradient(ctx, '#e3c46e', '#c9a24c');
  ctx.strokeStyle = 'rgba(150, 110, 40, 0.4)';
  ctx.lineWidth = 1.5;
  for (let y = 10; y < H; y += 14) {
    for (let x = (y % 28) / 2; x < W; x += 12) {
      ctx.beginPath();
      ctx.moveTo(x, y + 8);
      ctx.lineTo(x + 2, y);
      ctx.stroke();
    }
  }
}

/** Open water with no shore: the storm at sea. */
function sea(ctx, t) {
  const water = pattern(ctx, 'water');
  if (water) water.setTransform(new DOMMatrix().translateSelf(t * 20, Math.sin(t) * 8).scaleSelf(0.8, 0.8));
  ctx.fillStyle = water ?? '#2f5f8a';
  ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = 'rgba(10, 30, 60, 0.45)';
  ctx.fillRect(0, 0, W, H);
  ctx.strokeStyle = 'rgba(255,255,255,0.35)';
  ctx.lineWidth = 2;
  for (let i = 0; i < 34; i++) {
    const x = ((i * 137 + t * 60) % (W + 80)) - 40;
    const y = (i * 61 + Math.sin(t + i) * 6) % H;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.quadraticCurveTo(x + 16, y - 7, x + 32, y);
    ctx.stroke();
  }
}

function drawGrass(ctx) {
  ctx.fillStyle = pattern(ctx, 'grass') ?? '#7fa65a';
  ctx.fillRect(0, 0, W, H);
}

export const GROUNDS = { desert, city, courtyard, riverbank, shore, mountain, grain, sea };
