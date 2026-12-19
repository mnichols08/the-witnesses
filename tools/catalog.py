"""Write web/src/sets/catalog.js: the acts and the chapters that exist.

    python3 tools/catalog.py

A chapter appears once chapters/<id>.toml exists. Its title and witness
come from that file, so the picker can never disagree with the chapter.
"""

import json
import tomllib
from pathlib import Path

from plan import ACTS, CHAPTERS

ROOT = Path(__file__).resolve().parent.parent


def entries():
    out = []
    for number, cid, act, passages in CHAPTERS:
        path = ROOT / "chapters" / f"{cid}.toml"
        if not path.exists():
            continue
        data = tomllib.loads(path.read_text())
        out.append({"id": cid, "act": act, "number": number, "title": data["title"],
                    "witness": data["witness"], "passages": passages})
    return out


def write():
    chapters = entries()
    acts = [{"number": n, "title": t} for n, t in ACTS if any(c["act"] == n for c in chapters)]
    text = (
        "// Written by tools/catalog.py from tools/plan.py and chapters/. Do not edit.\n\n"
        f"export const ACTS = {json.dumps(acts, ensure_ascii=False, indent=2)};\n\n"
        f"export const CHAPTERS = {json.dumps(chapters, ensure_ascii=False, indent=2)};\n"
    )
    (ROOT / "web" / "src" / "sets" / "catalog.js").write_text(text)
    return chapters


if __name__ == "__main__":
    print(f"{len(write())} chapters in the catalog")
