"""Turns raw generated art into game-ready assets in web/assets/.

Sprites are painted on flat #FF00FF magenta. Each pixel is treated as a
blend of the sprite and magenta, so soft edges and painted shadows keep
partial transparency instead of a pink fringe.

Usage: python3 tools/prepare_art.py <folder of raw images>
The raw file names are listed in ART below.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "web" / "assets"

# name -> (raw file, kind, target size in pixels)
# Sprites are stored at twice their on-screen size for sharp high-DPI screens.
ART = {
    "grass": ("grass_tile.jpg", "tile", 256),
    "meadow": ("meadow_tile.jpg", "tile", 256),
    "water": ("water_tile.jpg", "tile", 256),
    "clearing": ("clearing_tile.jpg", "patch", 256),
    "orchard_tree": ("orchard_tree_a.jpg", "sprite", 192),
    "tree_of_life": ("tree_of_life.jpg", "sprite", 240),
    "tree_of_knowledge": ("tree_of_knowledge.jpg", "sprite", 240),
    "shade_tree": ("shade_tree.jpg", "sprite", 192),
    "reeds": ("reeds.jpg", "sprite", 96),
}


def unmagenta(img: Image.Image) -> Image.Image:
    """Removes a magenta background, keeping soft edges and shadows."""
    src = img.convert("RGB")
    out = Image.new("RGBA", src.size)
    pixels = src.load()
    dest = out.load()
    for y in range(src.height):
        for x in range(src.width):
            r, g, b = pixels[x, y]
            key = (min(r, b) - g) / 255  # 1.0 for pure magenta, <= 0 for most foliage
            alpha = 1 - max(0.0, min(1.0, key))
            if alpha < 0.04:
                dest[x, y] = (0, 0, 0, 0)
                continue
            # Unblend: pixel = alpha * fg + (1 - alpha) * magenta(255, 0, 255)
            fr = (r - (1 - alpha) * 255) / alpha
            fb = (b - (1 - alpha) * 255) / alpha
            fg = g / alpha
            clip = lambda v: int(max(0, min(255, round(v))))
            dest[x, y] = (clip(fr), clip(fg), clip(fb), int(alpha * 255))
    return out


def trim(img: Image.Image) -> Image.Image:
    alpha = img.getchannel("A").point(lambda a: 255 if a > 10 else 0)
    box = alpha.getbbox()
    return img.crop(box) if box else img


def fit_width(img: Image.Image, width: int) -> Image.Image:
    height = round(img.height * width / img.width)
    return img.resize((width, height), Image.LANCZOS)


def patch(img: Image.Image, size: int) -> Image.Image:
    """A round patch that fades at the edge, for the clearing."""
    img = img.convert("RGBA").resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((size * 0.12, size * 0.12, size * 0.88, size * 0.88), fill=255)
    img.putalpha(mask.filter(ImageFilter.GaussianBlur(size * 0.08)))
    return img


def main(raw_dir: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (file, kind, size) in ART.items():
        img = Image.open(Path(raw_dir) / file)
        if kind == "tile":
            result = img.convert("RGB").resize((size, size), Image.LANCZOS)
        elif kind == "patch":
            result = patch(img, size)
        else:
            result = fit_width(trim(unmagenta(img)), size)
        result.save(OUT / f"{name}.png", optimize=True)
        print(f"{name}.png {result.size}")


if __name__ == "__main__":
    main(sys.argv[1])
