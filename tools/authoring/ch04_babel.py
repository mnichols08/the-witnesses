"""Chapter 4: Babel (Genesis 11:1-9). The witness is a brickmaker's child.

Genesis 11:3 is retold, not quoted, because the two KJV copies disagree on
one word (thoroughly or throughly) until it is checked in print.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, opt, write, ROOT

G = "Genesis"
chapter = {
    "id": "04-babel", "number": 4, "title": "The Tower", "witness": "A brickmaker's child",
    "passages": [f"{G} 11:1-9"],
    "words": [
        {"hebrew": "שָׂפָה", "translit": "safah", "meaning": "language; also lip, or edge", "ref": f"{G} 11:1"},
        {"hebrew": "שֵׁם", "translit": "shem", "meaning": "name", "ref": f"{G} 11:4"},
        {"hebrew": "בָּבֶל", "translit": "Bavel", "meaning": "Babel; the text ties it to balal, to confound", "ref": f"{G} 11:9"},
    ],
    "scenes": [
        {
            "id": "bb-plain", "title": "The plain of Shinar",
            "intro": [
                D("bb-wake", "You are a brickmaker's child. Clay dries on your arms, and the plain is flat as far as you can see."),
                D("bb-pits", "Near the river, men dig clay. Women shape it in wooden frames. The bricks lie in rows to bake."),
            ],
            "tasks": [
                {"id": "t-bb-mold", "verb": "mold", "lines": [D("tk-bb-mold", "You press wet clay into a wooden frame and smooth the top with your palm.")]},
                {"id": "t-bb-carry", "verb": "carry", "lines": [D("tk-bb-carry", "You lift a dry brick. It is heavier than it looks.")]},
            ],
            "event": [
                S("bb-11-1", f"{G} 11:1"),
                R("bb-11-2", f"{G} 11:2", "As people journeyed from the east, they found a plain in the land of Shinar, and they dwelt there."),
                D("bb-help", "You kneel at the clay pit and fill a frame with the others."),
                R("bb-11-3", f"{G} 11:3", "They said to one another, come, let us make brick and burn them well. They had brick for stone, and slime for mortar."),
            ],
            "beats": [
                {"id": "bb-one", "when": "watch", "hint": "Watch the people on the plain.", "lines": ["bb-11-1", "bb-11-2"]},
                {"id": "bb-clay", "when": "near clay", "hint": "Go to the clay pit and help.", "lines": ["bb-help", "bb-11-3"]},
            ],
            "marks": [
                {"id": "m-bb-one", "label": "One language, one speech", "line": "bb-11-1"},
                {"id": "m-bb-shinar", "label": "A plain in the land of Shinar", "line": "bb-11-2"},
                {"id": "m-bb-brick", "label": "Brick for stone, slime for mortar", "line": "bb-11-3"},
            ],
        },
        {
            "id": "bb-tower", "title": "The tower",
            "intro": [D("bb-rise", "The tower is a square of brick, rising layer by layer. A ramp winds around it.")],
            "tasks": [
                {"id": "t-bb-carry2", "verb": "carry", "lines": [D("tk-bb-carry2", "You carry a brick up the ramp and set it down at the top of the pile.")]},
            ],
            "event": [
                D("bb-ramp", "You climb the ramp with a brick in your arms. From up here the people below look small."),
                S("bb-11-4", f"{G} 11:4"),
                S("bb-11-5", f"{G} 11:5"),
                S("bb-11-6", f"{G} 11:6"),
                S("bb-11-7", f"{G} 11:7"),
                D("bb-confused", "The man beside you speaks, and you do not know his words. He stares at you. Someone shouts, and no one understands."),
            ],
            "beats": [
                {"id": "bb-up", "when": "near tower", "hint": "Carry bricks to the tower.", "lines": ["bb-ramp"]},
                {"id": "bb-name", "when": "ask", "lines": ["bb-11-4"], "ask": ("What do the builders want to make for themselves?", [
                    opt("A name", "bb-11-4"), opt("A garden"), opt("An ark")])},
                {"id": "bb-down", "when": "watch", "hint": "Watch.", "lines": ["bb-11-5", "bb-11-6", "bb-11-7"]},
                {"id": "bb-strange", "when": "watch", "hint": "Listen to the builders.", "lines": ["bb-confused"]},
            ],
            "marks": [
                {"id": "m-bb-heaven", "label": "A tower whose top may reach unto heaven", "line": "bb-11-4"},
                {"id": "m-bb-confound", "label": "Confound their language", "line": "bb-11-7"},
            ],
        },
        {
            "id": "bb-scatter", "title": "Scattered",
            "intro": [D("bb-quiet", "No one is building. The ramp is empty, and tools lie where they were dropped.")],
            "event": [
                S("bb-11-8", f"{G} 11:8"),
                D("bb-leave", "Your family gathers what it can carry. You walk away from the city with them, and other families walk away in other directions."),
                S("bb-11-9", f"{G} 11:9"),
            ],
            "beats": [
                {"id": "bb-scatter-go", "when": "near road", "hint": "Walk away from the city with your family.", "lines": ["bb-11-8", "bb-leave"]},
                {"id": "bb-babel", "when": "ask", "lines": ["bb-11-9"], "ask": ("What is the city called?", [
                    opt("Babel", "bb-11-9"), opt("Enoch"), opt("Nod")])},
            ],
            "marks": [
                {"id": "m-bb-scattered", "label": "Scattered abroad upon the face of all the earth", "line": "bb-11-8"},
                {"id": "m-bb-babel", "label": "The name of it called Babel", "line": "bb-11-9"},
            ],
        },
    ],
    "retell": {
        "teller": "The old woman", "listener": "The child",
        "intro": [D("rt-bb", "The old woman says she knows these stories in one language, and that is a gift. The child tells it back with her.")],
        "cards": [
            {"id": "c-bb-order", "kind": "order", "prompt": "Put these in order.", "hint": "What did they need before they could build?", "items": [
                {"text": "They find a plain in Shinar", "line": "bb-11-2"},
                {"text": "They make brick", "line": "bb-11-3"},
                {"text": "They say, let us build a city and a tower", "line": "bb-11-4"},
                {"text": "The LORD confounds their language", "line": "bb-11-7"},
                {"text": "They are scattered and stop building", "line": "bb-11-8"},
            ]},
            {"id": "c-bb-language", "kind": "pick", "prompt": "At the start, how many languages did the whole earth have?", "hint": "Everyone could understand everyone.", "options": [
                opt("One", "bb-11-1"), opt("Seven"), opt("Seventy")]},
            {"id": "c-bb-land", "kind": "pick", "prompt": "Where did they settle?", "hint": "A plain, in a land with a name.", "options": [
                opt("The land of Nod"), opt("A plain in the land of Shinar", "bb-11-2"), opt("The mountains of Ararat")]},
            {"id": "c-bb-mortar", "kind": "pick", "prompt": "What did they use for mortar?", "hint": "They had brick for stone.", "options": [
                opt("Slime", "bb-11-3"), opt("Mud and straw"), opt("Lime and sand")]},
            {"id": "c-bb-why", "kind": "pick", "prompt": "Why did they want to make a name?", "hint": "They were afraid of something happening to them.", "options": [
                opt("Lest they be scattered abroad", "bb-11-4"), opt("To be remembered as kings"), opt("To frighten other cities")]},
            {"id": "c-bb-babel", "kind": "pick", "prompt": "Why is the city called Babel?", "hint": "The name sounds like a Hebrew word.", "options": [
                opt("The LORD did there confound the language of all the earth", "bb-11-9"), opt("It was the first city ever built"), opt("A king named it after himself")]},
        ],
    },
}

if __name__ == "__main__":
    write(ROOT / "chapters" / "04-babel.toml", chapter)
