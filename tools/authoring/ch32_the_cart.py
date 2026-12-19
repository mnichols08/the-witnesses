"""Chapter 32: The Cart (1 Samuel 4:3-4, 4:10-11, 5:1-5, 5:8-10, 6:1-2, 6:7-13, 6:16). A cow harnessed to a cart.

The capture and the cities are told in the Philistine pens where the
cow is kept. The chapter ends with the reapers of Bethshemesh rejoicing;
1 Samuel 6:14-15 is left for the codex.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

SA = "1 Samuel"

chapter = {
    "id": "32-the-cart", "number": 32, "title": "The Cart", "witness": "A cow harnessed to a cart",
    "passages": [f"{SA} 4:3-4", f"{SA} 4:10-11", f"{SA} 5:1-5", f"{SA} 5:8-10", f"{SA} 6:1-2", f"{SA} 6:7-13", f"{SA} 6:16"],
    "words": [
        W("אֲרוֹן", "aron", "ark; a chest", f"{SA} 4:3"),
        W("פָּרוֹת", "parot", "kine; cows", f"{SA} 6:7"),
        W("בֵּית שֶׁמֶשׁ", "Beit Shemesh", "Bethshemesh; house of the sun", f"{SA} 6:9"),
    ],
    "scenes": [
        {
            "id": "ct-pens", "title": "In the land of the Philistines",
            "intro": [D("ct-you", "You are a milch cow in a pen in the land of the Philistines. Your calf sleeps against your side. The herdsmen talk while they work.")],
            "tasks": [
                T("t-ct-graze", "graze", "You pull at the hay in the rack."),
                T("t-ct-low", "low", "You low for your calf, and it answers."),
            ],
            "event": [
                R("ct-4-3", f"{SA} 4:3-4", "The elders of Israel had said, let us fetch the ark of the covenant of the LORD out of Shiloh, that it may save us. They brought it from Shiloh, and the two sons of Eli, Hophni and Phinehas, were there with it."),
                R("ct-4-10", f"{SA} 4:10", "The Philistines fought, and Israel was smitten, and they fled every man into his tent."),
                S("ct-4-11", f"{SA} 4:11"),
                R("ct-5-1", f"{SA} 5:1-2", "The Philistines took the ark of God from Ebenezer unto Ashdod, and brought it into the house of Dagon and set it by Dagon."),
                S("ct-5-3", f"{SA} 5:3"),
                R("ct-5-4", f"{SA} 5:4-5", "The next morning Dagon was fallen again before the ark, and his head and both palms of his hands were cut off upon the threshold. Therefore neither the priests of Dagon nor any that come into Dagon's house tread on the threshold of Dagon in Ashdod unto this day."),
                R("ct-5-8", f"{SA} 5:8-10", "The lords of the Philistines carried the ark about unto Gath, and the hand of the LORD was against the city with a very great destruction, and they sent it to Ekron, and the Ekronites cried out, they have brought about the ark of the God of Israel to us, to slay us and our people."),
                R("ct-6-1", f"{SA} 6:1-2", "The ark was in the country of the Philistines seven months, and they called for the priests and the diviners, asking what they should do with it, and how they should send it to his place."),
            ],
            "beats": [
                B("ct-talk", "watch", ["ct-4-3", "ct-4-10", "ct-4-11"], "Listen to the herdsmen."),
                B("ct-dagon", "watch", ["ct-5-1", "ct-5-3", "ct-5-4"], "Keep listening."),
                B("ct-cities", "ask", ["ct-5-8", "ct-6-1"], ask=("How long was the ark in the country of the Philistines?", [
                    opt("Seven months", "ct-6-1"), opt("Seven days"), opt("Seven years")])),
            ],
            "marks": [
                M("ct-4-11", "The ark of God was taken"),
                M("ct-5-3", "Dagon was fallen upon his face"),
                M("ct-6-1", "Seven months"),
            ],
        },
        {
            "id": "ct-yoke", "title": "The new cart",
            "intro": [D("ct-men", "Men come into the pen with a yoke. They choose you, and one other cow. Your calf is pushed back behind the gate.")],
            "event": [
                S("ct-6-7", f"{SA} 6:7"),
                R("ct-6-8", f"{SA} 6:8-9", "They were to lay the ark upon the cart, with jewels of gold in a coffer by its side, and send it away and watch: if it went up by the way of his own coast to Bethshemesh, then the LORD had done them this great evil, and if not, it was a chance that happened to them."),
                S("ct-6-10", f"{SA} 6:10"),
                R("ct-6-11", f"{SA} 6:11", "They laid the ark of the LORD upon the cart, and the coffer with the mice of gold and the images of their emerods."),
            ],
            "beats": [
                B("ct-chosen", "watch", ["ct-6-7", "ct-6-8"], "Stand in the yoke."),
                B("ct-calves", "ask", ["ct-6-10", "ct-6-11"], ask=("What did the Philistines do with the calves?", [
                    opt("Shut up their calves at home", "ct-6-10"), opt("Tied them behind the cart"), opt("Sent them ahead")])),
            ],
            "marks": [
                M("ct-6-7", "Two milch kine, on which there hath come no yoke"),
                M("ct-6-10", "Shut up their calves at home"),
            ],
        },
        {
            "id": "ct-road", "title": "The straight way",
            "intro": [D("ct-pull", "The cart is heavy. Behind you, your calf is calling. The road goes up toward the hills.")],
            "event": [
                S("ct-6-12", f"{SA} 6:12"),
                D("ct-wheat", "The road comes out among wheat fields. People are reaping in the valley, and they stop."),
                S("ct-6-13", f"{SA} 6:13"),
                R("ct-6-16", f"{SA} 6:16", "When the five lords of the Philistines had seen it, they returned to Ekron the same day."),
            ],
            "beats": [
                B("ct-straight", "near bethshemesh", ["ct-6-12"], "Pull the cart up the road. Do not turn aside."),
                B("ct-field", "near stone", ["ct-wheat", "ct-6-13"], "Walk on into the field, to the great stone."),
                B("ct-lords", "ask", ["ct-6-16"], ask=("What did the lords of the Philistines do when they saw?", [
                    opt("They returned to Ekron the same day", "ct-6-16"), opt("They took the ark back"), opt("They followed to Shiloh")])),
            ],
            "marks": [
                M("ct-6-12", "Lowing as they went, and turned not aside"),
                M("ct-6-13", "They rejoiced to see it"),
            ],
        },
    ],
    "retell": {
        "teller": "A reaper of Bethshemesh", "listener": "A child",
        "intro": [D("rt-ct", "A reaper of Bethshemesh tells of the day two cows brought the ark home up the road. The child tells it back.")],
        "cards": [
            pick("c-ct-taken", "What happened at the battle?", "The ark and Eli's sons.",
                 opt("The ark of God was taken, and Hophni and Phinehas were slain", "ct-4-11"), opt("Israel won and kept the ark"), opt("The ark was hidden in a cave")),
            pick("c-ct-dagon", "What happened to Dagon in the morning?", "In front of the ark.",
                 opt("He was fallen upon his face to the earth", "ct-5-3"), opt("He was gone from the house"), opt("He was covered in gold")),
            order("c-ct-order", "Put the ark's journey in order.", "From the battle to the field.",
                  ("The ark is taken", "ct-4-11"), ("Into the house of Dagon at Ashdod", "ct-5-1"),
                  ("Carried about to Gath, then Ekron", "ct-5-8"), ("Laid on a new cart with two kine", "ct-6-11"),
                  ("The reapers of Bethshemesh rejoice", "ct-6-13")),
            pick("c-ct-test", "What was the test of the cart?", "Which way would they go?",
                 opt("Whether the kine took the straight way to Bethshemesh", "ct-6-8"), opt("Whether the cart broke"), opt("Whether it rained")),
            pick("c-ct-way", "How did the kine go?", "Even though their calves were behind.",
                 opt("Lowing as they went, and turned not aside", "ct-6-12"), opt("Running back toward home"), opt("Slowly, stopping to graze")),
        ],
    },
}

look = {
    "player": "cow",
    "spots": {"bethshemesh": {"x": 900, "y": 300}, "stone": {"x": 600, "y": 300}},
    "scenes": {
        "ct-pens": {"mode": "land", "biome": "dry", "player": {"x": 400, "y": 420},
                    "props": [{"id": "pen", "kind": "stones", "x": 300, "y": 470, "n": 10}, {"id": "house", "kind": "stonehouse", "x": 760, "y": 240}],
                    "actors": [{"id": "herd1", "kind": "person", "figure": "man", "x": 560, "y": 400}, {"id": "herd2", "kind": "person", "figure": "man", "x": 620, "y": 420}],
                    "herd": [["cow", 3], ["lamb", 2]], "herdArea": {"x": 200, "y": 380, "w": 260, "h": 120}},
        "ct-yoke": {"mode": "land", "biome": "dry", "player": {"x": 400, "y": 420},
                    "props": [{"id": "pen", "kind": "stones", "x": 300, "y": 470, "n": 10}, {"id": "cart", "kind": "cart", "x": 500, "y": 430}],
                    "actors": [{"id": f"pr{i}", "kind": "person", "figure": "man", "x": 600 + i * 40, "y": 400} for i in range(4)]},
        "ct-road": {"mode": "land", "biome": "dry", "player": {"x": 100, "y": 500}, "tow": "cart",
                    "props": [{"id": "cart", "kind": "cart", "x": 40, "y": 520, "ark": True}, {"id": "stone", "kind": "rock", "x": 600, "y": 300, "r": 40}],
                    "actors": [{"id": f"lord{i}", "kind": "person", "figure": "man", "x": 60 + i * 40, "y": 560} for i in range(5)]},
    },
    "cues": {
        "ct-6-7": {"props": {"id": "cart", "kind": "cart", "x": 500, "y": 430}},
        "ct-6-11": {"props": {"id": "cart", "kind": "cart", "x": 500, "y": 430, "ark": True}},
        "ct-6-12": {"set": {f"lord{i}": {"x": 600 + i * 40, "y": 520} for i in range(5)}},
        "ct-wheat": {"biome": "grain",
                     "add": [{"id": f"reaper{i}", "kind": "person", "figure": "man", "x": 300 + i * 90, "y": 220, "carry": "sheaf"} for i in range(5)]},
        "ct-6-13": {"set": {f"reaper{i}": {"x": 520 + i * 40, "y": 270} for i in range(5)}},
        "ct-6-16": {"set": {f"lord{i}": {"x": -60} for i in range(5)}, "light": "evening"},
    },
    "lineSounds": {"ct-6-12": "soft_beasts"},
    "loops": {"land": [["soft_ambient_garden", 0.15]]},
    "intro": ["You are a milch cow in a pen in the land of the Philistines. Graze, low for your calf, and pull the cart where it must go."],
}

if __name__ == "__main__":
    build(chapter, look)
