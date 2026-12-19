"""Chapter 2: Two brothers (Genesis 4). The witness is a lamb in Abel's flock.

Genesis gives no altar and no fire for the offerings, so the scene shows
only the brothers bringing them. The killing in the field is seen from far
off, as the text gives it, in one sentence.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, opt, write, ROOT

G = "Genesis"
chapter = {
    "id": "02-two-brothers", "number": 2, "title": "Two Brothers", "witness": "A lamb",
    "passages": [f"{G} 4:1-26"],
    "words": [
        {"hebrew": "קַיִן", "translit": "Kayin", "meaning": "Cain; Eve's words I have gotten (kaniti) sound like his name", "ref": f"{G} 4:1"},
        {"hebrew": "הֶבֶל", "translit": "Hevel", "meaning": "Abel; the same word means breath or vapor", "ref": f"{G} 4:2"},
        {"hebrew": "שֵׁת", "translit": "Shet", "meaning": "Seth; Eve's word appointed (shat) sounds like his name", "ref": f"{G} 4:25"},
    ],
    "scenes": [
        {
            "id": "tb-telling", "title": "Two sons",
            "intro": [D("tb-fire", "The fire again, another night. The child asks what happened after the garden. The old woman pulls her shawl close and begins.")],
            "event": [
                S("tb-4-1", f"{G} 4:1"),
                R("tb-4-2", f"{G} 4:2", "Then Eve bore his brother Abel. Abel was a keeper of sheep, and Cain was a tiller of the ground."),
                D("tb-turn", "The old woman says this part belongs to a lamb in Abel's flock."),
            ],
            "beats": [
                {"id": "tb-born", "when": "watch", "hint": "Listen to the old woman.", "lines": ["tb-4-1"]},
                {"id": "tb-work", "when": "ask", "lines": ["tb-4-2", "tb-turn"], "ask": ("What work does Abel do?", [
                    opt("He keeps sheep", "tb-4-2"), opt("He tills the ground"), opt("He builds a city")])},
            ],
            "marks": [{"id": "m-tb-work", "label": "Abel kept sheep, Cain tilled the ground", "line": "tb-4-2"}],
        },
        {
            "id": "tb-pasture", "title": "The offerings",
            "intro": [
                D("tb-wake", "You are a lamb. The grass is short and sweet, and the other sheep are warm around you."),
                D("tb-rows", "Past the pasture, rows of tilled ground run toward the hills."),
            ],
            "tasks": [
                {"id": "t-tb-graze", "verb": "graze", "lines": [D("tk-tb-graze", "You crop the grass close to the ground.")]},
                {"id": "t-tb-bleat", "verb": "bleat", "lines": [D("tk-tb-bleat", "You bleat. Another lamb answers.")]},
            ],
            "event": [
                D("tb-follow", "The shepherd walks ahead, and the flock follows him to new grass."),
                S("tb-4-3", f"{G} 4:3"),
                S("tb-4-4", f"{G} 4:4"),
                S("tb-4-5", f"{G} 4:5"),
                S("tb-4-6", f"{G} 4:6-7"),
            ],
            "beats": [
                {"id": "tb-shepherd", "when": "near abel", "hint": "Follow the shepherd.", "lines": ["tb-follow", "tb-4-3"]},
                {"id": "tb-abel", "when": "ask", "lines": ["tb-4-4", "tb-4-5"], "ask": ("Cain brings fruit of the ground. What does Abel bring?", [
                    opt("The firstlings of his flock", "tb-4-4"), opt("Fruit from the trees"), opt("Grain from the field")])},
                {"id": "tb-warning", "when": "watch", "hint": "Watch.", "lines": ["tb-4-6"]},
            ],
            "marks": [
                {"id": "m-tb-fruit", "label": "Cain brought the fruit of the ground", "line": "tb-4-3"},
                {"id": "m-tb-firstlings", "label": "Abel brought the firstlings of his flock", "line": "tb-4-4"},
                {"id": "m-tb-door", "label": "Sin lieth at the door", "line": "tb-4-6"},
            ],
        },
        {
            "id": "tb-field", "title": "In the field",
            "intro": [D("tb-edge", "Evening. The flock settles. You wander to the edge of the pasture, where the tilled field begins.")],
            "event": [
                D("tb-far", "Far out in the field, two figures walk together. You stand still at the edge of the grass."),
                S("tb-4-8", f"{G} 4:8"),
                S("tb-4-9", f"{G} 4:9"),
                S("tb-4-10", f"{G} 4:10"),
                R("tb-4-11", f"{G} 4:11-12", "Cain was cursed from the earth that had received his brother's blood. The ground would no longer yield its strength to him, and he would be a fugitive and a vagabond."),
                S("tb-4-13", f"{G} 4:13"),
                R("tb-4-14", f"{G} 4:14", "Cain said he was driven out from the face of the earth and hidden from the LORD's face, and that anyone who found him would slay him."),
                S("tb-4-15", f"{G} 4:15"),
                S("tb-4-16", f"{G} 4:16"),
            ],
            "beats": [
                {"id": "tb-edge-go", "when": "near field", "hint": "Walk to the edge of the field.", "lines": ["tb-far", "tb-4-8"]},
                {"id": "tb-where", "when": "rest", "hint": "Lie down in the grass and stay still.", "lines": ["tb-4-9", "tb-4-10"]},
                {"id": "tb-curse", "when": "watch", "hint": "Keep listening.", "lines": ["tb-4-11", "tb-4-13", "tb-4-14"]},
                {"id": "tb-mark", "when": "ask", "lines": ["tb-4-15", "tb-4-16"], "ask": ("What does the LORD set upon Cain?", [
                    opt("A mark, lest any finding him should kill him", "tb-4-15"), opt("A crown"), opt("A heavy stone")])},
            ],
            "marks": [
                {"id": "m-tb-keeper", "label": "Am I my brother's keeper?", "line": "tb-4-9"},
                {"id": "m-tb-markcain", "label": "A mark upon Cain", "line": "tb-4-15"},
                {"id": "m-tb-nod", "label": "The land of Nod, east of Eden", "line": "tb-4-16"},
            ],
        },
        {
            "id": "tb-generations", "title": "The generations",
            "intro": [D("tb-later", "Back at the fire. The old woman counts names on her fingers, the way her own mother did.")],
            "event": [
                S("tb-4-17", f"{G} 4:17"),
                R("tb-4-18", f"{G} 4:18", "Enoch's line ran on: Irad, Mehujael, Methusael, and Lamech."),
                R("tb-4-19", f"{G} 4:19-20", "Lamech took two wives, Adah and Zillah. Adah bore Jabal, the father of those who dwell in tents and have cattle."),
                S("tb-4-21", f"{G} 4:21"),
                R("tb-4-22", f"{G} 4:22", "Zillah bore Tubalcain, who taught every worker in brass and iron, and his sister was Naamah."),
                S("tb-4-23", f"{G} 4:23-24"),
                S("tb-4-25", f"{G} 4:25"),
                S("tb-4-26", f"{G} 4:26"),
            ],
            "beats": [
                {"id": "tb-city", "when": "watch", "hint": "Listen to the names.", "lines": ["tb-4-17", "tb-4-18", "tb-4-19"]},
                {"id": "tb-harp", "when": "ask", "lines": ["tb-4-21", "tb-4-22", "tb-4-23"], "ask": ("Jabal fathered those who live in tents. What did his brother Jubal father?", [
                    opt("All who handle the harp and organ", "tb-4-21"), opt("All who work in brass and iron"), opt("All who build cities")])},
                {"id": "tb-seth", "when": "watch", "hint": "Listen.", "lines": ["tb-4-25", "tb-4-26"]},
            ],
            "marks": [
                {"id": "m-tb-enoch", "label": "A city called Enoch", "line": "tb-4-17"},
                {"id": "m-tb-seth", "label": "Seth, appointed instead of Abel", "line": "tb-4-25"},
            ],
        },
    ],
    "retell": {
        "teller": "The old woman", "listener": "The child",
        "intro": [D("rt-tb", "The child is quiet for a long time. Then asks to hear it again, and you tell it back.")],
        "cards": [
            {"id": "c-tb-order", "kind": "order", "prompt": "Put these in order.", "hint": "What did the brothers do before they went into the field?", "items": [
                {"text": "Cain and Abel bring their offerings", "line": "tb-4-3"},
                {"text": "The brothers are in the field", "line": "tb-4-8"},
                {"text": "The LORD sets a mark upon Cain", "line": "tb-4-15"},
                {"text": "Cain dwells in the land of Nod", "line": "tb-4-16"},
                {"text": "Seth is born", "line": "tb-4-25"},
            ]},
            {"id": "c-tb-keeper", "kind": "pick", "prompt": "Who was the keeper of sheep?", "hint": "Your own flock had a shepherd.", "options": [
                opt("Cain"), opt("Abel", "tb-4-2"), opt("Seth"), opt("Lamech")]},
            {"id": "c-tb-cain", "kind": "pick", "prompt": "What did Cain bring as his offering?", "hint": "Cain tilled the ground.", "options": [
                opt("The firstlings of his flock"), opt("The fruit of the ground", "tb-4-3"), opt("Gold and onyx"), opt("Nothing at all")]},
            {"id": "c-tb-answer", "kind": "pick", "prompt": "Asked where his brother was, what did Cain answer?", "hint": "He asked a question back.", "options": [
                opt("He is in the field"), opt("I know not: Am I my brother's keeper?", "tb-4-9"), opt("He went to the land of Nod"), opt("He is with the flock")]},
            {"id": "c-tb-mark", "kind": "pick", "prompt": "Why did the LORD set a mark upon Cain?", "hint": "Cain was afraid of what others would do.", "options": [
                opt("Lest any finding him should kill him", "tb-4-15"), opt("To show he was a king"), opt("So he could find his way home")]},
            {"id": "c-tb-nod", "kind": "pick", "prompt": "Where did Cain go to dwell?", "hint": "It was east of the garden.", "options": [
                opt("The land of Nod, on the east of Eden", "tb-4-16"), opt("The plain of Shinar"), opt("The mountains of Ararat")]},
            {"id": "c-tb-jubal", "kind": "pick", "prompt": "Who was the father of all who handle the harp and organ?", "hint": "His brother lived in tents.", "options": [
                opt("Jabal"), opt("Jubal", "tb-4-21"), opt("Tubalcain"), opt("Enoch")]},
            {"id": "c-tb-seth", "kind": "pick", "prompt": "Why did Eve name her son Seth?", "hint": "She said God had given her something in place of what was lost.", "options": [
                opt("God had appointed her another seed instead of Abel", "tb-4-25"), opt("He was born in the field"), opt("He would build a city")]},
        ],
    },
}

if __name__ == "__main__":
    write(ROOT / "chapters" / "02-two-brothers.toml", chapter)
