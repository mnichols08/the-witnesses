// Painted scene backdrops. A scene whose painting exists at
// assets/scenes/<scene id>.webp is drawn on it; until it loads, or if
// there is none, the scene keeps its code-drawn ground.

const cache = new Map();

function load(id) {
  if (cache.has(id)) return cache.get(id);
  const entry = { img: new Image(), ready: false };
  entry.img.onload = () => { entry.ready = true; };
  entry.img.onerror = () => { entry.failed = true; };
  entry.img.src = `assets/scenes/${id}.webp`;
  cache.set(id, entry);
  return entry;
}

/** Draw the scene's painting over the whole world. Returns false if there is none yet. */
export function drawBackdrop(ctx, id, width, height) {
  if (!id) return false;
  const entry = load(id);
  if (!entry.ready) return false;
  const { img } = entry;
  const scale = Math.max(width / img.naturalWidth, height / img.naturalHeight);
  const w = img.naturalWidth * scale;
  const h = img.naturalHeight * scale;
  ctx.drawImage(img, (width - w) / 2, (height - h) / 2, w, h);
  return true;
}
