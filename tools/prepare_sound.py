"""Turns raw sound effects into game-ready files in web/assets/sound/.

Every effect is brought to the same loudness, so none is lost or startling.
Background loops get their end crossfaded into their start, so they repeat
without a click. Needs ffmpeg on the PATH.

Usage: python3 tools/prepare_sound.py <folder of raw .mp3 files>
"""

import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "web" / "assets" / "sound"

# Loudness target in LUFS. Loops sit lower, under everything else.
EFFECT_LOUDNESS = -20
LOOP_LOUDNESS = -24
LOOPS = {"soft_ambient_garden", "gentle_river"}
CROSSFADE_SECONDS = 1.0


def ffmpeg(*args: str) -> None:
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def prepare(src: Path, dest: Path) -> None:
    name = src.stem
    loud = f"loudnorm=I={LOOP_LOUDNESS if name in LOOPS else EFFECT_LOUDNESS}:TP=-2:LRA=11"
    if name in LOOPS:
        d = CROSSFADE_SECONDS
        # The same file read twice: its first second fades in under its end.
        graph = (
            f"[0]atrim={d},asetpts=PTS-STARTPTS[body];"
            f"[1]atrim=0:{d},asetpts=PTS-STARTPTS[head];"
            f"[body][head]acrossfade=d={d}:c1=tri:c2=tri,{loud},aresample=44100[out]"
        )
        ffmpeg("-i", str(src), "-i", str(src), "-filter_complex", graph, "-map", "[out]", "-b:a", "96k", str(dest))
    else:
        ffmpeg("-i", str(src), "-af", f"{loud},aresample=44100", "-b:a", "96k", str(dest))


def main(raw_dir: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for src in sorted(Path(raw_dir).glob("*.mp3")):
        dest = OUT / src.name
        prepare(src, dest)
        print(dest.name)


if __name__ == "__main__":
    main(sys.argv[1])
