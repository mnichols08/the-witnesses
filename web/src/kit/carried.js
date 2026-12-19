// More small things people carry, drawn at the hand point (x, y).

import { box, oval, flame } from './paint.js';

export const CARRIED = {
  jar: (ctx, x, y) => {
    oval(ctx, x, y - 4, 6, 8, '#b0703f');
    box(ctx, x - 3, y - 14, 6, 4, '#9a5e34');
  },
  wood: (ctx, x, y) => {
    for (let i = 0; i < 3; i++) box(ctx, x - 10, y - 6 + i * 3, 20, 3, '#7a5a3a', 1);
  },
  torch: (ctx, x, y, t) => {
    box(ctx, x - 1.5, y - 14, 3, 14, '#6a4a2c');
    flame(ctx, x, y - 13, 12, t, x);
  },
  sheaf: (ctx, x, y) => {
    box(ctx, x - 4, y - 16, 8, 18, '#d9b55a', 3);
  },
  bread: (ctx, x, y) => oval(ctx, x, y - 2, 8, 4, '#d8a85a'),
  scroll: (ctx, x, y) => box(ctx, x - 7, y - 5, 14, 6, '#e8dcb8', 3),
  stone: (ctx, x, y) => oval(ctx, x, y - 3, 8, 6, '#9a8c76'),
  sack: (ctx, x, y) => oval(ctx, x, y - 4, 8, 8, '#c9ab7f'),
  water: (ctx, x, y) => {
    oval(ctx, x, y - 4, 6, 8, '#b0703f');
    oval(ctx, x, y - 12, 3, 1.5, '#7fb2dd');
  },
  harp: (ctx, x, y) => {
    ctx.strokeStyle = '#8a6a30';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(x - 4, y);
    ctx.quadraticCurveTo(x + 10, y - 10, x - 2, y - 18);
    ctx.lineTo(x - 4, y);
    ctx.stroke();
  },
  trumpet: (ctx, x, y) => {
    ctx.strokeStyle = '#d8c08a';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(x - 8, y - 4);
    ctx.quadraticCurveTo(x + 2, y - 10, x + 10, y - 16);
    ctx.stroke();
  },
  staff: (ctx, x, y) => box(ctx, x - 1.5, y - 34, 3, 44, '#7a5a3a'),
  sling: (ctx, x, y) => {
    ctx.strokeStyle = '#6a4a2c';
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x + 6, y + 10);
    ctx.stroke();
  },
};
