// Loads the art listed in web/assets/manifest.json. Images that fail to
// load are skipped, so the game still runs with its drawn shapes.

export async function loadArt(base) {
  let manifest;
  try {
    manifest = await (await fetch(`${base}manifest.json`)).json();
  } catch {
    return {};
  }
  const entries = await Promise.all(
    Object.entries(manifest).map(
      ([name, file]) =>
        new Promise((resolve) => {
          const img = new Image();
          img.onload = () => resolve([name, img]);
          img.onerror = () => resolve(null);
          img.src = `${base}${file}`;
        }),
    ),
  );
  return Object.fromEntries(entries.filter(Boolean));
}
