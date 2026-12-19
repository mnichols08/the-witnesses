// Every playable chapter, in story order. Each has a chapter file (the
// words, checked for accuracy) and a set (how its scenes look).

export const ACTS = [
  { number: 1, title: 'Beginnings' },
];

export const CHAPTERS = [
  { id: '01-eden', act: 1, number: 1, title: 'The Garden', witness: 'A lion', passages: 'Genesis 1\u20133' },
  { id: '02-two-brothers', act: 1, number: 2, title: 'Two Brothers', witness: 'A lamb', passages: 'Genesis 4' },
  { id: '03-the-flood', act: 1, number: 3, title: 'The Flood', witness: 'A dove', passages: 'Genesis 6\u20139' },
  { id: '04-babel', act: 1, number: 4, title: 'The Tower', witness: 'A brickmaker\u2019s child', passages: 'Genesis 11' },
];

export async function loadSet(id) {
  return (await import(`./${id}.js`)).default;
}

export async function loadChapterText(id) {
  const res = await fetch(`chapters/${id}.toml`);
  if (!res.ok) throw new Error(`chapter ${id} is missing`);
  return res.text();
}
