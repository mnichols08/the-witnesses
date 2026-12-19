"""Helpers for writing chapter files in Python, so scripture lines are
copied from the source text by reference instead of typed by hand.

    from chapter_writer import Book, S, R, D, write
    S("id", "Genesis 4:9")         # scripture: text copied from the source
    R("id", "Genesis 4:2", "...")  # retelling, in your own words
    D("id", "...")                 # daily life: invented, no reference

The result is ordinary TOML; the checker (`witness check`) is still the
judge of accuracy.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_books = {}


def _verses(book):
    if book not in _books:
        data = json.loads((ROOT / "sources" / "kjv" / f"{book}.json").read_text())
        _books[book] = [[v["text"].strip() for v in c["verses"]] for c in data["chapters"]]
    return _books[book]


def scripture(ref):
    """The exact source text of a reference like `Genesis 4:9` or `Genesis 4:3-5`."""
    book, cv = ref.rsplit(" ", 1)
    start, _, end = cv.partition("-")
    c, v = map(int, start.split(":"))
    if not end:
        ec, ev = c, v
    elif ":" in end:
        ec, ev = map(int, end.split(":"))
    else:
        ec, ev = c, int(end)
    verses = _verses(book)
    out = []
    for ch in range(c, ec + 1):
        first = v if ch == c else 1
        last = ev if ch == ec else len(verses[ch - 1])
        out += verses[ch - 1][first - 1:last]
    return " ".join(out)


_disputed = None


def disputed(ref):
    """True if the two KJV copies disagree on any verse in `ref`."""
    global _disputed
    if _disputed is None:
        data = json.loads((ROOT / "sources" / "kjv" / "disputed.json").read_text())
        _disputed = {(book, *map(int, cv.split(":"))) for book, refs in data.items() for cv in refs}
    book, cv = ref.rsplit(" ", 1)
    start, _, end = cv.partition("-")
    c, v = map(int, start.split(":"))
    if not end:
        return (book, c, v) in _disputed
    ec, ev = map(int, end.split(":")) if ":" in end else (c, int(end))
    return any(k[0] == book and (c, v) <= (k[1], k[2]) <= (ec, ev) for k in _disputed)


def S(id, ref):
    if disputed(ref):
        raise ValueError(f"{ref} is disputed between KJV copies; retell it with R() instead")
    return {"id": id, "layer": "scripture", "ref": ref, "text": scripture(ref)}


def R(id, ref, text):
    return {"id": id, "layer": "retelling", "ref": ref, "text": text}


def D(id, text):
    return {"id": id, "layer": "daily_life", "text": text}


def T(id, verb, text):
    """A task the player can do, with the daily-life line it plays."""
    return {"id": id, "verb": verb, "lines": [D(f"{id}-l", text)]}


def B(id, when, lines, hint=None, ask=None):
    """A beat: `when` is watch, rest, ask, `near <target>` or `go <place>`."""
    b = {"id": id, "when": when, "lines": lines}
    if hint:
        b["hint"] = hint
    if ask:
        b["ask"] = ask
    return b


def M(line, label):
    """A detail the player can tap to remember, tied to a line."""
    return {"id": f"m-{line}", "label": label, "line": line}


def W(hebrew, translit, meaning, ref):
    return {"hebrew": hebrew, "translit": translit, "meaning": meaning, "ref": ref}


def pick(id, prompt, hint, *options):
    return {"id": id, "kind": "pick", "prompt": prompt, "hint": hint, "options": list(options)}


def order(id, prompt, hint, *items):
    """Items as (text, line) pairs, in the right order."""
    return {"id": id, "kind": "order", "prompt": prompt, "hint": hint,
            "items": [{"text": t, "line": l} for t, l in items]}


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def inline(d):
    parts = []
    for k, v in d.items():
        if v is None:
            continue
        if isinstance(v, bool):
            parts.append(f"{k} = {'true' if v else 'false'}")
        elif isinstance(v, list):
            parts.append(f"{k} = [" + ", ".join(inline(x) if isinstance(x, dict) else q(x) for x in v) + "]")
        elif isinstance(v, dict):
            parts.append(f"{k} = {inline(v)}")
        else:
            parts.append(f"{k} = {q(v)}")
    return "{ " + ", ".join(parts) + " }"


def lines_block(key, lines):
    if not lines:
        return ""
    return f"{key} = [\n" + "".join(f"  {inline(l)},\n" for l in lines) + "]\n"


def opt(text, line=None, picture=None):
    o = {"text": text}
    if line:
        o["correct"] = True
        o["line"] = line
    if picture:
        o["picture"] = picture
    return o


def write(path, chapter):
    out = [f"# {chapter['title']}. Written with tools/chapter_writer.py; checked by `witness check`.\n"]
    for k in ["id", "number", "title", "witness"]:
        v = chapter[k]
        out.append(f"{k} = {v}\n" if isinstance(v, int) else f"{k} = {q(v)}\n")
    out.append("passages = [" + ", ".join(q(p) for p in chapter["passages"]) + "]\n")
    out.append('translation = "KJV"\n')
    if chapter.get("notes"):
        out.append("notes = [\n" + "".join(f"  {q(n)},\n" for n in chapter["notes"]) + "]\n")
    if chapter.get("words"):
        out.append("words = [\n" + "".join(f"  {inline(w)},\n" for w in chapter["words"]) + "]\n")
    for scene in chapter["scenes"]:
        out.append("\n[[scenes]]\n")
        out.append(f"id = {q(scene['id'])}\ntitle = {q(scene['title'])}\n")
        out.append(lines_block("intro", scene.get("intro", [])))
        if scene.get("places"):
            out.append("places = [\n" + "".join(
                f"  {{ id = {q(p['id'])}, name = {q(p['name'])}, lines = [" + ", ".join(inline(l) for l in p["lines"]) + "] },\n"
                for p in scene["places"]) + "]\n")
        if scene.get("tasks"):
            out.append("tasks = [\n" + "".join(
                f"  {{ id = {q(t['id'])}, verb = {q(t['verb'])}, lines = [" + ", ".join(inline(l) for l in t["lines"]) + "] },\n"
                for t in scene["tasks"]) + "]\n")
        out.append(lines_block("event", scene.get("event", [])))
        if scene.get("marks"):
            out.append("marks = [\n" + "".join(f"  {inline(m)},\n" for m in scene["marks"]) + "]\n")
        for b in scene.get("beats", []):
            out.append("\n[[scenes.beats]]\n")
            out.append(f"id = {q(b['id'])}\nwhen = {q(b['when'])}\n")
            if b.get("hint"):
                out.append(f"hint = {q(b['hint'])}\n")
            out.append("lines = [" + ", ".join(q(x) for x in b["lines"]) + "]\n")
            if b.get("ask"):
                prompt, options = b["ask"]
                out.append(f"ask = {{ prompt = {q(prompt)}, options = [\n" + "".join(f"  {inline(o)},\n" for o in options) + "] }\n")
    r = chapter["retell"]
    out.append(f"\n[retell]\nteller = {q(r['teller'])}\nlistener = {q(r['listener'])}\n")
    out.append(lines_block("intro", r.get("intro", [])))
    for c in r["cards"]:
        out.append("\n[[retell.cards]]\n")
        out.append(f"id = {q(c['id'])}\nkind = {q(c['kind'])}\nprompt = {q(c['prompt'])}\nhint = {q(c['hint'])}\n")
        key = "options" if c["kind"] == "pick" else "items"
        out.append(f"{key} = [\n" + "".join(f"  {inline(o)},\n" for o in c[key]) + "]\n")
    Path(path).write_text("".join(out))


def write_set(cid, look):
    """Write web/src/sets/<cid>.js: how the chapter's scenes look."""
    head = f"// Chapter set for {cid}. Written by its script in tools/authoring/. Do not edit.\n\n"
    body = json.dumps({"id": cid, **look}, ensure_ascii=False, indent=1)
    (ROOT / "web" / "src" / "sets" / f"{cid}.js").write_text(head + "export default " + body + ";\n")


def build(chapter, look):
    """Write the chapter file, its set and the catalog."""
    import catalog
    write(ROOT / "chapters" / f"{chapter['id']}.toml", chapter)
    write_set(chapter["id"], look)
    catalog.write()
