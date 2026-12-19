"""Cut a sprite out of a flat magenta background and trim it.

Usage: MANIFEST=web/assets/manifest.json python3 tools/key_sprite.py OUT_DIR IN_FILE...
Each input becomes OUT_DIR/<name>.webp with a transparent background,
trimmed to its contents and no larger than MAX pixels on its long side.
"""
import os
import sys

import numpy as np
from PIL import Image

MAX = 512


def background_colour(rgb):
    """The flat backdrop colour, read from the magenta-ish pixels along the border."""
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]]).astype(np.float32)
    r, g, b = border[:, 0], border[:, 1], border[:, 2]
    pink = border[(r > 120) & (b > 90) & (g < r * 0.6)]
    return np.median(pink, axis=0) if len(pink) else np.array([255, 0, 255], np.float32)


def magenta_alpha(rgb):
    """Alpha from how far each pixel is from the backdrop colour (0 = backdrop)."""
    bg = background_colour(rgb)
    d = np.sqrt(((rgb.astype(np.float32) - bg) ** 2).sum(axis=-1))
    return np.clip((d - 40) / 60, 0, 1)


def trim_black_bars(rgb):
    """Cut away solid black bars some images come padded with."""
    dark = rgb.max(axis=-1) < 12
    cols = np.where(~dark.all(axis=0))[0]
    rows = np.where(~dark.all(axis=1))[0]
    return rgb[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]


def despill(rgb, alpha):
    """Take the magenta cast out of glows and edges.

    Any pixel where red and blue both stand above green has its excess pulled
    back toward green, so a soft glow painted over magenta turns neutral
    instead of pink. Orange fire and blue cloth are untouched, since in those
    one of red or blue is low.
    """
    out = rgb.astype(np.float32)
    r, g, b = out[..., 0], out[..., 1], out[..., 2]
    excess = np.clip(np.minimum(r, b) - g, 0, None)
    pull = excess * np.where(alpha < 0.98, 1.0, 0.85)
    out[..., 0] = r - pull
    out[..., 2] = b - pull
    return out.clip(0, 255).astype(np.uint8)


def largest_parts(img, count):
    """The `count` biggest separate figures in a keyed image, left to right."""
    from scipy import ndimage

    solid = np.asarray(img)[..., 3] > 128
    labels, n = ndimage.label(ndimage.binary_dilation(solid, iterations=4))
    sizes = ndimage.sum(solid, labels, range(1, n + 1))
    keep = sorted(np.argsort(sizes)[::-1][:count] + 1)
    boxes = ndimage.find_objects(labels)
    parts = []
    for k in keep:
        ys, xs = boxes[k - 1]
        mask = labels[ys, xs] == k
        part = np.asarray(img)[ys, xs].copy()
        part[..., 3] = np.where(mask, part[..., 3], 0)
        parts.append((xs.start, Image.fromarray(part, "RGBA")))
    return [p for _, p in sorted(parts, key=lambda q: q[0])]


def key_full(path):
    """Keyed but not yet trimmed or shrunk."""
    rgb = trim_black_bars(np.asarray(Image.open(path).convert("RGB")))
    alpha = magenta_alpha(rgb)
    rgb = despill(rgb, alpha)
    return Image.fromarray(np.dstack([rgb, (alpha * 255).astype(np.uint8)]), "RGBA")


def save(img, out_dir, name):
    img = img.crop(img.getbbox())
    img.thumbnail((MAX, MAX), Image.LANCZOS)
    img.save(os.path.join(out_dir, name + ".webp"), "WEBP", quality=80, method=6)
    print(name, img.size)


def main():
    out_dir, files = sys.argv[1], sys.argv[2:]
    os.makedirs(out_dir, exist_ok=True)
    for f in files:
        name = os.path.basename(f).split(".")[0].split(" (")[0].removeprefix("sprite-")
        if name.endswith("tile"):
            # A repeating texture: no keying, just a small square.
            tile = Image.open(f).convert("RGB")
            side = min(tile.size)
            tile = tile.crop((0, 0, side, side)).resize((256, 256), Image.LANCZOS)
            tile.save(os.path.join(out_dir, name + ".webp"), "WEBP", quality=82, method=6)
            print(name, tile.size)
            continue
        full = key_full(f)
        if name.startswith("robe-") or name in SHEETS:
            parts = largest_parts(full, 3)
            if len(parts) != 3:
                print(name, "SHEET SPLIT FAILED", len(parts))
                continue
            for part, pose in zip(parts, ["stand", "walk_0", "walk_1"]):
                save(part, out_dir, f"{name}_{pose}")
        elif name.startswith("fx-"):
            # Effects such as the parted sea can be several separate pieces.
            save(full, out_dir, name)
        else:
            save(largest_parts(full, 1)[0], out_dir, name)


SHEETS = {"soldier", "camel", "donkey", "horse"}


def add_to_manifest(sprite_dir, manifest_path):
    """List every sprite in the art manifest as sprite_<name>."""
    import json

    manifest = json.load(open(manifest_path))
    folder = os.path.basename(sprite_dir.rstrip("/"))
    for f in sorted(os.listdir(sprite_dir)):
        if f.endswith(".webp"):
            manifest[f"sprite_{f[:-5]}"] = f"{folder}/{f}"
    with open(manifest_path, "w") as out:
        json.dump(manifest, out, indent=1)
        out.write("\n")


if __name__ == "__main__":
    main()
    if os.environ.get("MANIFEST"):
        add_to_manifest(sys.argv[1], os.environ["MANIFEST"])
