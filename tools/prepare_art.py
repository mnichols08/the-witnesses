"""Turns raw generated art into game-ready assets in web/assets/.

Sprites are painted on flat #FF00FF magenta. Each pixel is treated as a
blend of the sprite and magenta, so soft edges and painted shadows keep
partial transparency instead of a pink fringe. Sprite sheets are sliced
on a regular grid and each frame is trimmed. A manifest.json lists every
image so the game loads exactly what exists.

Usage: python3 tools/prepare_art.py <folder of raw images>
Raw file names are the keys of TILES, SPRITES, BACKGROUNDS and SHEETS below.
"""

import json
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "web" / "assets"

# raw file -> (asset name, size in pixels)
TILES = {
    "grass_tile.jpg": ("grass", 256),
    "meadow_tile.jpg": ("meadow", 256),
    "water_tile.jpg": ("water", 256),
}
PATCHES = {
    "clearing_tile.jpg": ("clearing", 256),
}
# raw file -> (asset name, width in pixels)
SPRITES = {
    "orchard_tree_a.jpg": ("orchard_tree", 192),
    "tree_of_life.jpg": ("tree_of_life", 240),
    "tree_of_knowledge.jpg": ("tree_of_knowledge", 200),
    "shade_tree.jpg": ("shade_tree", 192),
    "reeds.jpg": ("reeds", 96),
    "old_woman.png": ("old_woman", 260),
    "child.png": ("child", 200),
}
# raw file -> (asset name, width, height): scaled to cover, then centre-cropped
BACKGROUNDS = {
    "camp_background.png": ("camp_background", 1600, 1000),
    "title_art.jpg": ("title_art", 1600, 900),
    "social_preview.jpg": ("social_preview", 1200, 630),
    "parchment.jpg": ("parchment", 512, 512),
    "app_icon.jpg": ("app_icon", 512, 512),
}
# Sprites on a pink background that is not pure magenta; see corner_key.
# Value: (asset name, width, colour kept, haze thinning) for warm_grade.
CORNER_KEYED = {
    "heirloom_lamp.jpg": ("heirloom_lamp", 256, 0.6, 2.2),
    **{f"flaming_sword_0{i + 1}.jpg": (f"sword_{i}", 160, 1.0, 1.0) for i in range(8)},
    **{f"vision_{n}.jpg": (f"vision_{n}", 512, 0.25, 1.0) for n in [
        "deep", "light", "firmament", "land", "plants", "lights", "creatures", "beasts", "people",
        "mist", "man", "garden", "two_trees", "rivers", "lion",
    ]},
}
# Animated GIFs on magenta: frame index -> asset name.
GIFS = {
    "lion_extra.gif": {"scale": 0.55, "frames": {
        0: "lion_roar_0", 1: "lion_roar_1", 2: "lion_up_0", 3: "lion_up_1",
        4: "lion_down_0", 5: "lion_down_1", 6: "lion_down_2", 7: "lion_down_3",
    }},
}
# raw file -> grid and the frames to keep: name -> (row, col).
# `scale` resizes every frame of the sheet by the same factor, so poses
# within a sheet keep their relative sizes.
SHEETS = {
    "lion_sheet.jpg": {
        "cols": 10, "rows": 6, "scale": 1.0,
        "frames": {
            **{f"lion_walk_{c}": (0, c) for c in range(10)},
            "lion_drink_0": (5, 0), "lion_drink_1": (5, 1),
            "lion_idle": (5, 3),
            "lion_rest": (5, 6),
        },
    },
    "animals_sheet.png": {
        "cols": 4, "rows": 4, "scale": 0.6,
        "frames": {
            "cow_stand": (0, 0), "cow_walk_0": (0, 1), "cow_walk_1": (0, 2), "cow_graze": (0, 3),
            "lamb_stand": (1, 0), "lamb_walk_0": (1, 1), "lamb_walk_1": (1, 2), "lamb_lie": (1, 3),
            "goat_stand": (2, 0), "goat_walk_0": (2, 1), "goat_walk_1": (2, 2), "goat_graze": (2, 3),
            "bird_fly_0": (3, 0), "bird_fly_1": (3, 1), "bird_perch": (3, 2), "bird_peck": (3, 3),
        },
    },
    "deer_sheet.png": {
        "cols": 6, "rows": 7, "scale": 1.0,
        "frames": {
            "deer_stand": (0, 0), "deer_graze": (4, 0), "deer_lie": (6, 0),
            **{f"deer_walk_{c}": (5, c) for c in range(6)},
        },
    },
    "people_sheet.jpg": {
        "cols": 4, "rows": 6, "scale": 1.0,
        "frames": {
            f"person_{who}_{dress}_{pose}": (row, col)
            for row, (who, dress) in enumerate(
                [("man", "base"), ("woman", "base"), ("man", "fig"), ("woman", "fig"), ("man", "skins"), ("woman", "skins")]
            )
            for col, pose in enumerate(["stand", "walk_0", "walk_1", "lie"])
        },
    },
    "serpent_trail.jpg": {
        "cols": 4, "rows": 1, "scale": 0.6,
        "frames": {f"serpent_trail_{c}": (0, c) for c in range(4)},
    },
    "fire_sheet.png": {
        "cols": 4, "rows": 1, "scale": 0.7,
        "frames": {f"fire_{c}": (0, c) for c in range(4)},
    },
    "details_sheet.png": {
        "cols": 3, "rows": 3, "scale": 0.5,
        "frames": {
            "tuft_0": (0, 0), "tuft_1": (0, 1), "tuft_2": (0, 2),
            "flowers_0": (1, 0), "flowers_1": (1, 1), "flowers_2": (1, 2),
            "stones_0": (2, 0), "stones_1": (2, 1), "reeds_small": (2, 2),
        },
    },
    "orchard_pair.jpg": {
        "cols": 2, "rows": 1, "scale": 0.4,
        "frames": {"orchard_fig": (0, 0), "orchard_gold": (0, 1)},
    },
}


def unmagenta(img: Image.Image) -> Image.Image:
    """Removes a magenta background, keeping soft edges and shadows."""
    rgb = np.asarray(img.convert("RGB")).astype(np.float32)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    key = np.clip((np.minimum(r, b) - g) / 255, 0, 1)  # 1 for pure magenta
    alpha = 1 - key
    safe = np.maximum(alpha, 1e-3)
    # Unblend: pixel = alpha * fg + (1 - alpha) * magenta(255, 0, 255)
    fr = (r - (1 - alpha) * 255) / safe
    fb = (b - (1 - alpha) * 255) / safe
    fg = g / safe
    out = np.dstack([fr, fg, fb, alpha * 255])
    out[alpha < 0.04] = 0
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")


def corner_key(img: Image.Image) -> Image.Image:
    """Keys out a pink or magenta background that is not pure #FF00FF.

    The background colour is read from the corners. A pixel's "pinkness"
    is how far green falls below red and blue, measured against the
    background's own pinkness, so warm beige and gold stay solid.
    """
    rgb = np.asarray(img.convert("RGB")).astype(np.float32)
    corners = np.concatenate([rgb[:8, :8], rgb[:8, -8:], rgb[-8:, :8], rgb[-8:, -8:]]).reshape(-1, 3)
    bg = np.median(corners, axis=0)
    bg_pink = max(1.0, min(bg[0], bg[2]) - bg[1])
    pink = (np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1]) / bg_pink
    alpha = 1 - np.clip(pink, 0, 1)
    safe = np.maximum(alpha, 1e-3)[..., None]
    fg = np.clip((rgb - (1 - safe) * bg) / safe, 0, 255)
    out = np.dstack([fg, alpha * 255])
    out[alpha < 0.04] = 0
    return Image.fromarray(out.astype(np.uint8), "RGBA")


def warm_grade(img: Image.Image, keep: float = 0.2, haze: float = 1.0) -> Image.Image:
    """Tones an image to warm grey-gold, like firelit smoke, removing pink casts.

    `keep` is how much of the original colour survives; `haze` above 1
    thins the faint, smoky parts of the alpha.
    """
    rgba = np.asarray(img.convert("RGBA")).astype(np.float32)
    rgb, alpha = rgba[..., :3], rgba[..., 3:] / 255
    lum = (rgb * [0.299, 0.587, 0.114]).sum(axis=-1, keepdims=True)
    gold = np.clip(lum * np.array([1.08, 0.94, 0.72]), 0, 255)
    rgb = gold * (1 - keep) + rgb * keep
    alpha = alpha ** haze
    return Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), "RGBA")


def feather(img: Image.Image, width: float = 0.14) -> Image.Image:
    """Fades the outer edge of a round picture so it dissolves into the sky."""
    rgba = np.asarray(img.convert("RGBA")).astype(np.float32)
    h, w = rgba.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    radius = min(w, h) / 2
    dist = np.hypot(xx - w / 2, yy - h / 2)
    rgba[..., 3] *= np.clip((radius - dist) / (radius * width), 0, 1)
    return Image.fromarray(rgba.astype(np.uint8), "RGBA")


def gif_frames(path: Path):
    from PIL import ImageSequence
    return [f.convert("RGB").copy() for f in ImageSequence.Iterator(Image.open(path))]


def trim(img: Image.Image, threshold: int = 40) -> Image.Image:
    """Crops to the sprite, ignoring faint specks from neighbouring cells."""
    mask = np.asarray(img.getchannel("A")) > threshold
    if not mask.any():
        return img
    rows = np.where(mask.any(axis=1))[0]
    cols = np.where(mask.any(axis=0))[0]
    return img.crop((cols[0], rows[0], cols[-1] + 1, rows[-1] + 1))


def resize(img: Image.Image, width: int = None, scale: float = None) -> Image.Image:
    factor = scale if scale is not None else width / img.width
    if abs(factor - 1) < 1e-6:
        return img
    return img.resize((max(1, round(img.width * factor)), max(1, round(img.height * factor))), Image.LANCZOS)


def patch(img: Image.Image, size: int) -> Image.Image:
    """A round patch that fades at the edge, for the clearing."""
    img = img.convert("RGBA").resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((size * 0.12, size * 0.12, size * 0.88, size * 0.88), fill=255)
    img.putalpha(mask.filter(ImageFilter.GaussianBlur(size * 0.08)))
    return img


def cover(img: Image.Image, width: int, height: int) -> Image.Image:
    factor = max(width / img.width, height / img.height)
    img = img.convert("RGB").resize((round(img.width * factor), round(img.height * factor)), Image.LANCZOS)
    left = (img.width - width) // 2
    top = (img.height - height) // 2
    return img.crop((left, top, left + width, top + height))


def slice_sheet(img: Image.Image, cols: int, rows: int):
    """Returns a function giving the frame at (row, col).

    Generated sheets are only roughly on a grid, so each frame is the
    largest connected shape whose centre falls in its cell, cut out with
    only its own pixels. If no shape is centred there, the cell is used.
    """
    keyed = unmagenta(img)
    rgba = np.asarray(keyed)
    solid = rgba[..., 3] > 40
    labels, _ = ndimage.label(ndimage.binary_dilation(solid, iterations=2))
    shapes = []
    for index, box in enumerate(ndimage.find_objects(labels), start=1):
        size = int((labels[box] == index).sum())
        cy = (box[0].start + box[0].stop) / 2
        cx = (box[1].start + box[1].stop) / 2
        shapes.append((index, box, size, cx, cy))
    cw, ch = keyed.width / cols, keyed.height / rows

    def cell(row, col):
        inside = [s for s in shapes
                  if col * cw <= s[3] < (col + 1) * cw and row * ch <= s[4] < (row + 1) * ch and s[2] > 400]
        if not inside:
            box = (round(col * cw), round(row * ch), round((col + 1) * cw), round((row + 1) * ch))
            return trim(keyed.crop(box))
        index, box, *_ = max(inside, key=lambda s: s[2])
        part = rgba[box].copy()
        part[labels[box] != index] = 0
        return trim(Image.fromarray(part, "RGBA"))

    return cell


def main(raw_dir: str) -> None:
    raw = Path(raw_dir)
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {}

    def save(name: str, img: Image.Image, fmt: str = "png") -> None:
        file = f"{name}.{fmt}"
        if fmt == "jpg":
            img.save(OUT / file, quality=85, optimize=True)
        else:
            img.save(OUT / file, optimize=True)
        manifest[name] = file
        print(f"{file} {img.size}")

    for file, (name, size) in TILES.items():
        if (raw / file).exists():
            save(name, Image.open(raw / file).convert("RGB").resize((size, size), Image.LANCZOS))
    for file, (name, size) in PATCHES.items():
        if (raw / file).exists():
            save(name, patch(Image.open(raw / file), size))
    for file, (name, width) in SPRITES.items():
        if (raw / file).exists():
            save(name, resize(trim(unmagenta(Image.open(raw / file))), width=width))
    for file, (name, width, height) in BACKGROUNDS.items():
        if (raw / file).exists():
            save(name, cover(Image.open(raw / file), width, height), "jpg")
            if name == "app_icon":
                icon = Image.open(raw / file).convert("RGB")
                for size, icon_name in [(180, "apple_touch_icon"), (64, "favicon")]:
                    save(icon_name, icon.resize((size, size), Image.LANCZOS))
    for file, (name, width, keep, haze) in CORNER_KEYED.items():
        if (raw / file).exists():
            keyed = warm_grade(corner_key(Image.open(raw / file)), keep, haze)
            # Turning frames keep their full square, so they share one centre.
            if not name.startswith("sword_"):
                keyed = trim(keyed)
            if name.startswith("vision_"):
                keyed = feather(keyed)
            save(name, resize(keyed, width=width))
    for file, spec in GIFS.items():
        if (raw / file).exists():
            frames = gif_frames(raw / file)
            for index, name in spec["frames"].items():
                save(name, resize(trim(unmagenta(frames[index])), scale=spec["scale"]))
    for file, spec in SHEETS.items():
        if not (raw / file).exists():
            continue
        cell = slice_sheet(Image.open(raw / file), spec["cols"], spec["rows"])
        for name, (row, col) in spec["frames"].items():
            save(name, resize(cell(row, col), scale=spec["scale"]))

    # Keep entries for assets already in the folder from earlier runs.
    path = OUT / "manifest.json"
    old = json.loads(path.read_text()) if path.exists() else {}
    for name, file in old.items():
        if name not in manifest and (OUT / file).exists():
            manifest[name] = file
    path.write_text(json.dumps(dict(sorted(manifest.items())), indent=1) + "\n")
    print(f"manifest.json: {len(manifest)} images")


if __name__ == "__main__":
    main(sys.argv[1])
