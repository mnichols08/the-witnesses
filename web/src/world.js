// Garden geometry and movement. Pure functions, no drawing.

export const WORLD = { width: 960, height: 600 };

/** Walkable area: the lion stays on the bank, below the river. */
export const BOUNDS = { minX: 24, maxX: 936, minY: 118, maxY: 584 };

/** Places in Eden's naming scene, matched to chapter place ids. Checked in order. */
export const EDEN_REGIONS = [
  { id: 'middle', shape: 'circle', x: 520, y: 330, r: 95 },
  { id: 'river', shape: 'rect', x: 0, y: 0, w: 960, h: 160 },
  { id: 'orchard', shape: 'rect', x: 0, y: 160, w: 330, h: 440 },
  { id: 'meadow', shape: 'rect', x: 640, y: 380, w: 320, h: 220 },
];

export function regionAt(point, regions = []) {
  for (const r of regions) {
    if (r.shape === 'circle' && Math.hypot(point.x - r.x, point.y - r.y) <= r.r) return r.id;
    if (r.shape === 'rect' && point.x >= r.x && point.x < r.x + r.w && point.y >= r.y && point.y < r.y + r.h) return r.id;
  }
  return null;
}

export function clamp(point, bounds = BOUNDS) {
  return {
    x: Math.min(bounds.maxX, Math.max(bounds.minX, point.x)),
    y: Math.min(bounds.maxY, Math.max(bounds.minY, point.y)),
  };
}

/** Moves `from` toward `to` by at most speed * dt. Returns the new point. */
export function stepToward(from, to, speed, dt) {
  const dx = to.x - from.x;
  const dy = to.y - from.y;
  const dist = Math.hypot(dx, dy);
  const reach = speed * dt;
  if (dist <= reach || dist === 0) return { x: to.x, y: to.y };
  return { x: from.x + (dx / dist) * reach, y: from.y + (dy / dist) * reach };
}

/** Keyboard direction from a set of pressed keys, normalised. */
export function keyDirection(keys) {
  let x = 0;
  let y = 0;
  if (keys.has('ArrowLeft') || keys.has('a')) x -= 1;
  if (keys.has('ArrowRight') || keys.has('d')) x += 1;
  if (keys.has('ArrowUp') || keys.has('w')) y -= 1;
  if (keys.has('ArrowDown') || keys.has('s')) y += 1;
  const len = Math.hypot(x, y);
  return len === 0 ? { x: 0, y: 0 } : { x: x / len, y: y / len };
}

/** Converts a point in the canvas's CSS pixels to world units. */
export function toWorld(clientPoint, rect) {
  return {
    x: ((clientPoint.x - rect.left) / rect.width) * WORLD.width,
    y: ((clientPoint.y - rect.top) / rect.height) * WORLD.height,
  };
}

/** A small seeded random generator, so wandering animals are repeatable. */
export function rng(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
}
