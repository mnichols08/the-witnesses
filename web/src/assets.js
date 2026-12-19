// Loads the art in web/assets. Missing images are skipped, so the game
// still runs with its drawn shapes.

export const ART_NAMES = [
  'grass',
  'meadow',
  'water',
  'clearing',
  'orchard_tree',
  'tree_of_life',
  'tree_of_knowledge',
  'shade_tree',
  'reeds',
];

export async function loadArt(base) {
  const entries = await Promise.all(
    ART_NAMES.map(
      (name) =>
        new Promise((resolve) => {
          const img = new Image();
          img.onload = () => resolve([name, img]);
          img.onerror = () => resolve(null);
          img.src = `${base}${name}.png`;
        }),
    ),
  );
  return Object.fromEntries(entries.filter(Boolean));
}
