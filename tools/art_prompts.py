"""Write art/scene_prompts.json: one painting prompt per scene, chapters 2-55.

    python3 tools/art_prompts.py

Each prompt describes the scene's ground and setting from its set (biome,
light, river, title) and keeps the house rules: no people, no animals and
no text, since the game draws its figures on top.
"""

import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

GROUND = {
    "pasture": "green grassy pasture land in the hills of the ancient Near East",
    "dry": "dry scrubby hill country with pale grass and stony ground",
    "plain": "a wide flat river plain of tilled earth and short grass",
    "flood": "a vast still flood of water under a heavy sky",
    "desert": "open desert of soft sand dunes and scattered stones",
    "city": "packed earth and worn stone paving of an ancient Near Eastern town",
    "courtyard": "a stone flagged courtyard of an ancient palace, a low wall along the top edge",
    "riverbank": "grassy ground falling to a wide slow river along the bottom edge",
    "shore": "a pale sand shore along the bottom with the sea across the top",
    "mountain": "bare rocky mountain ground with scree and boulders",
    "grain": "a ripe golden barley field from edge to edge",
    "sea": "open sea seen from above with waves and no land",
}

LIGHT = {
    None: "soft clear daylight",
    "day": "soft clear daylight",
    "evening": "warm golden evening light",
    "night": "deep blue moonlit night",
}

STYLE = (
    "Painted background for a 2D game, seen from above at a gentle three-quarter angle, wide 16:9 landscape. "
    "{ground}{extra}. {light}. Setting: {setting}. "
    "Open empty ground across the middle and bottom for characters to walk. "
    "No people, no animals, no text, no buildings in the foreground. "
    "Soft painterly style, warm muted earthy colors."
)


def load_set(cid):
    """Read a set with node, since the first sets are written by hand in JavaScript."""
    import subprocess
    path = ROOT / "web" / "src" / "sets" / f"{cid}.js"
    code = f"import(process.argv[1]).then(m => console.log(JSON.stringify(m.default)))"
    return json.loads(subprocess.run(["node", "-e", code, path.as_uri()], capture_output=True, text=True, check=True).stdout)


def prompt(chapter, scene, look):
    biome = look.get("biome", "pasture")
    extra = ""
    if look.get("river"):
        extra = ", with a small stream crossing it"
    setting = f"{chapter['title']}, {scene['title']} ({chapter['passages'][0]})"
    ground = GROUND.get(biome, GROUND["pasture"])
    light = LIGHT.get(look.get("light"), LIGHT[None])
    return STYLE.format(ground=ground[0].upper() + ground[1:], extra=extra,
                        light=light[0].upper() + light[1:], setting=setting)


def main():
    out = []
    for path in sorted((ROOT / "chapters").glob("*.toml"))[1:]:
        chapter = tomllib.loads(path.read_text())
        looks = load_set(chapter["id"])["scenes"]
        for scene in chapter["scenes"]:
            look = looks.get(scene["id"], {})
            if look.get("mode") != "land":
                continue
            out.append({"chapter": chapter["id"], "scene": scene["id"], "prompt": prompt(chapter, scene, look)})
    (ROOT / "art").mkdir(exist_ok=True)
    (ROOT / "art" / "scene_prompts.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(len(out), "scene prompts")


if __name__ == "__main__":
    main()
