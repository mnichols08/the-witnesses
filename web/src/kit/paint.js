// Small drawing helpers shared by the scene kit.

export const TAU = Math.PI * 2;

/** A soft oval shadow under something standing on the ground. */
export function shadow(ctx, x, y, rx, ry = rx * 0.3) {
  ctx.fillStyle = 'rgba(0,0,0,0.22)';
  ctx.beginPath();
  ctx.ellipse(x, y, rx, ry, 0, 0, TAU);
  ctx.fill();
}

/** A filled ellipse. */
export function oval(ctx, x, y, rx, ry, color, rot = 0) {
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.ellipse(x, y, rx, ry, rot, 0, TAU);
  ctx.fill();
}

/** A filled polygon from [x, y] pairs. */
export function poly(ctx, points, color) {
  ctx.fillStyle = color;
  ctx.beginPath();
  points.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
  ctx.closePath();
  ctx.fill();
}

/** A filled rectangle, optionally rounded. */
export function box(ctx, x, y, w, h, color, r = 0) {
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, r);
  ctx.fill();
}

/** A soft glow of light: how this game shows what it does not show. */
export function glow(ctx, x, y, r, color = '255, 236, 180', alpha = 0.8) {
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, `rgba(${color}, ${alpha})`);
  g.addColorStop(1, `rgba(${color}, 0)`);
  ctx.fillStyle = g;
  ctx.fillRect(x - r, y - r, r * 2, r * 2);
}

/** Specks scattered by a fixed rule, so they do not flicker. */
export function specks(ctx, count, color, area, size = 2, seed = 1) {
  ctx.fillStyle = color;
  const [x0, y0, w, h] = area;
  for (let i = 0; i < count; i++) {
    const x = x0 + ((i * 97.31 + seed * 13.7) % w);
    const y = y0 + ((i * 53.77 + seed * 29.1) % h);
    ctx.fillRect(x, y, size + (i % 3), size * 0.7);
  }
}

/** A flame that flickers, drawn as layered tongues. */
export function flame(ctx, x, y, h, t, seed = 0) {
  const flick = Math.sin(t * 11 + seed) * 0.12 + 1;
  for (const [k, c] of [[1, '#e8632a'], [0.7, '#f2a33a'], [0.4, '#fbe38a']]) {
    const hh = h * k * flick;
    const w = h * 0.32 * k;
    ctx.fillStyle = c;
    ctx.beginPath();
    ctx.moveTo(x - w, y);
    ctx.quadraticCurveTo(x - w * 0.6, y - hh * 0.6, x + Math.sin(t * 7 + seed) * w * 0.3, y - hh);
    ctx.quadraticCurveTo(x + w * 0.6, y - hh * 0.6, x + w, y);
    ctx.closePath();
    ctx.fill();
  }
}
