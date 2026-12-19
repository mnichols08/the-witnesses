// Every playable chapter, in story order. Each has a chapter file (the
// words, checked for accuracy) and a set (how its scenes look). The list
// itself is written by tools/catalog.py.

export { ACTS, CHAPTERS } from './catalog.js';

export async function loadSet(id) {
  return (await import(`./${id}.js`)).default;
}

export async function loadChapterText(id) {
  const res = await fetch(`chapters/${id}.toml`);
  if (!res.ok) throw new Error(`chapter ${id} is missing`);
  return res.text();
}
