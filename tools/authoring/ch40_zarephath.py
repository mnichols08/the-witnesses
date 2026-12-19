"""Chapter 40: Zarephath (1 Kings 17). The widow's son.

The witness is the widow's son, who falls sick and is restored (1 Kings
17:17-23). The brook Cherith is told by Elijah at the widow's table.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

K = "1 Kings"

chapter = {
    "id": "40-zarephath", "number": 40, "title": "Zarephath", "witness": "A widow's child at Zarephath",
    "passages": [f"{K} 17:1-24"],
    "words": [
        W("עֹרְבִים", "orvim", "ravens", f"{K} 17:4"),
        W("קֶמַח", "kemach", "meal; flour", f"{K} 17:12"),
        W("צַפַּחַת", "tzappachat", "a cruse; a small jar for oil", f"{K} 17:12"),
    ],
    "scenes": [
        {
            "id": "zr-gate", "title": "A handful of meal",
            "intro": [
                D("zr-you", "You live with your mother in Zarephath, by the sea, near Zidon. There has been no rain for a long time. There is almost nothing left to eat."),
                D("zr-sticks", "Your mother sends you with her to the gate to gather sticks, for the last fire."),
            ],
            "tasks": [T("t-zr-sticks", "gather sticks", "You pick up two dry sticks, then a third.")],
            "event": [
                S("zr-17-1", f"{K} 17:1"),
                R("zr-17-8", f"{K} 17:8-9", "The word of the LORD came to Elijah, telling him to arise and go to Zarephath, which belongeth to Zidon, and dwell there, for a widow woman there had been commanded to sustain him."),
                S("zr-17-10", f"{K} 17:10"),
                R("zr-17-11", f"{K} 17:11", "As she was going to fetch it, he called to her and said, bring me, I pray thee, a morsel of bread in thine hand."),
                S("zr-17-12", f"{K} 17:12"),
                R("zr-17-13", f"{K} 17:13", "Elijah said unto her, fear not, go and do as thou hast said, but make me thereof a little cake first, and bring it unto me, and after make for thee and for thy son."),
                S("zr-17-14", f"{K} 17:14"),
            ],
            "beats": [
                B("zr-drought", "watch", ["zr-17-1", "zr-17-8"], "Gather sticks by the gate."),
                B("zr-stranger", "near elijah", ["zr-17-10", "zr-17-11"], "Go with your mother to the stranger."),
                B("zr-last", "watch", ["zr-17-12", "zr-17-13"], "Listen to your mother."),
                B("zr-promise", "ask", ["zr-17-14"], ask=("What does the stranger promise about the meal and the oil?", [
                    opt("They shall not fail until the LORD sends rain", "zr-17-14"), opt("They will last one more day"), opt("They will turn to gold")])),
            ],
            "marks": [
                M("zr-17-1", "There shall not be dew nor rain these years"),
                M("zr-17-12", "An handful of meal, and a little oil"),
                M("zr-17-14", "The barrel of meal shall not waste"),
            ],
        },
        {
            "id": "zr-table", "title": "The barrel that did not waste",
            "intro": [D("zr-home", "The stranger stays in the room upstairs. His name is Elijah. Every morning there is meal in the barrel.")],
            "tasks": [
                T("t-zr-bake", "bake", "You help your mother press the dough flat on the hot stone."),
                T("t-zr-look", "look in barrel", "You look in the barrel. There is still meal, and you do not understand it."),
            ],
            "event": [
                R("zr-17-15", f"{K} 17:15", "She went and did according to the saying of Elijah, and she, and he, and her house, did eat many days."),
                S("zr-17-16", f"{K} 17:16"),
                D("zr-tell", "One evening at the table Elijah tells you where he was before he came: by a brook, alone."),
                R("zr-17-2", f"{K} 17:2-4", "The word of the LORD came to him to hide himself by the brook Cherith, that is before Jordan, and drink of the brook, and the ravens were commanded to feed him there."),
                S("zr-17-6", f"{K} 17:5-6"),
                R("zr-17-7", f"{K} 17:7", "After a while the brook dried up, because there had been no rain in the land."),
            ],
            "beats": [
                B("zr-many", "near barrel", ["zr-17-15", "zr-17-16"], "Go and look in the barrel."),
                B("zr-cherith", "rest", ["zr-tell", "zr-17-2"], "Sit at the table in the evening."),
                B("zr-ravens", "ask", ["zr-17-6", "zr-17-7"], ask=("Who brought Elijah bread and flesh by the brook?", [
                    opt("The ravens", "zr-17-6"), opt("A widow"), opt("A shepherd")])),
            ],
            "marks": [
                M("zr-17-16", "The barrel of meal wasted not"),
                M("zr-17-6", "The ravens brought him bread and flesh"),
            ],
        },
        {
            "id": "zr-sick", "title": "Upstairs",
            "intro": [D("zr-ill", "One day you feel hot and heavy. Your mother puts you to bed, and the room goes far away.")],
            "event": [
                S("zr-17-17", f"{K} 17:17"),
                R("zr-17-18", f"{K} 17:18", "She said unto Elijah, what have I to do with thee, O thou man of God? Art thou come unto me to call my sin to remembrance, and to slay my son?"),
                R("zr-17-19", f"{K} 17:19-21", "He said, give me thy son. He took him out of her bosom and carried him up into a loft where he abode, and laid him upon his own bed, and cried unto the LORD, and stretched himself upon the child three times, and cried, O LORD my God, I pray thee, let this child's soul come into him again."),
                S("zr-17-22", f"{K} 17:22"),
                D("zr-wake", "You open your eyes. You are hungry. Someone is carrying you down the stairs."),
                S("zr-17-23", f"{K} 17:23"),
                S("zr-17-24", f"{K} 17:24"),
            ],
            "beats": [
                B("zr-sore", "rest", ["zr-17-17", "zr-17-18", "zr-17-19"], "Lie still."),
                B("zr-heard", "watch", ["zr-17-22", "zr-wake"], "Open your eyes."),
                B("zr-liveth", "ask", ["zr-17-23", "zr-17-24"], ask=("What does your mother say to Elijah?", [
                    opt("Now by this I know that thou art a man of God", "zr-17-24"), opt("Leave our house"), opt("Make more bread")])),
            ],
            "marks": [
                M("zr-17-17", "His sickness was so sore"),
                M("zr-17-22", "The soul of the child came into him again"),
                M("zr-17-23", "See, thy son liveth"),
            ],
        },
    ],
    "retell": {
        "teller": "The widow's son, grown", "listener": "A child",
        "intro": [D("rt-zr", "The widow's son, grown old by the sea at Zarephath, still keeps a barrel by the door. He tells it, and the child tells it back.")],
        "cards": [
            pick("c-zr-left", "What did the widow have left when Elijah came?", "Enough for one last meal.",
                 opt("An handful of meal and a little oil", "zr-17-12"), opt("A loaf and a fish"), opt("Nothing at all")),
            pick("c-zr-first", "What did Elijah ask her to do first?", "Before feeding herself.",
                 opt("Make him a little cake first", "zr-17-13"), opt("Go and buy more meal"), opt("Pray all night")),
            order("c-zr-order", "Put these in order.", "From the drought to the son restored.",
                  ("No dew nor rain, Elijah says", "zr-17-1"), ("A widow gathering sticks at the gate", "zr-17-10"),
                  ("The barrel of meal wasted not", "zr-17-16"), ("The son falls sick", "zr-17-17"),
                  ("See, thy son liveth", "zr-17-23")),
            pick("c-zr-cherith", "Where was Elijah fed before Zarephath?", "By a brook.",
                 opt("By the brook Cherith, by ravens", "zr-17-6"), opt("In the king's house"), opt("On mount Carmel")),
            pick("c-zr-know", "What did the widow know at the end?", "Truth in his mouth.",
                 opt("That he was a man of God, and the word of the LORD in his mouth is truth", "zr-17-24"), opt("That the rain would come tomorrow"), opt("That he was a king")),
        ],
    },
}

mother = {"id": "mother", "kind": "person", "figure": "woman", "x": 360, "y": 380}
elijah = {"id": "elijah", "kind": "person", "figure": "man", "x": 720, "y": 330}

look = {
    "player": "child",
    "spots": {"barrel": {"x": 440, "y": 400}},
    "scenes": {
        "zr-gate": {"mode": "land", "biome": "dry", "player": {"x": 300, "y": 480},
                    "props": [{"id": "gate", "kind": "gate", "x": 760, "y": 280}, {"id": "palm", "kind": "palm", "x": 200, "y": 300}],
                    "actors": [mother]},
        "zr-table": {"mode": "land", "biome": "courtyard", "player": {"x": 300, "y": 480},
                     "props": [{"id": "house", "kind": "stonehouse", "x": 480, "y": 230, "w": 200}, {"id": "barrel", "kind": "jars", "x": 440, "y": 400, "n": 1},
                               {"id": "hearth", "kind": "hearth", "x": 300, "y": 400}, {"id": "table", "kind": "table", "x": 600, "y": 400, "set": True}],
                     "actors": [mother, {**elijah, "x": 640, "y": 380}]},
        "zr-sick": {"mode": "land", "biome": "courtyard", "light": "evening", "player": {"x": 480, "y": 400},
                    "props": [{"id": "lamp", "kind": "lamp", "x": 400, "y": 400}],
                    "actors": [{**mother, "x": 540, "y": 380}, {**elijah, "x": 640, "y": 360}]},
    },
    "cues": {
        "zr-17-1": {"effects": {"dim": 0.1}},
        "zr-17-8": {"effects": {"dim": False}, "add": elijah},
        "zr-17-10": {"set": {"elijah": {"x": 520, "y": 380}}},
        "zr-17-2": {"light": "evening"},
        "zr-17-17": {"effects": {"dim": 0.35}},
        "zr-17-19": {"set": {"elijah": {"x": 500, "y": 390}}},
        "zr-17-22": {"effects": {"dim": False, "presence": {"x": 480, "y": 380, "r": 70}}, "light": "day"},
        "zr-17-23": {"effects": {"presence": False}, "set": {"mother": {"x": 520, "y": 410}}},
    },
    "lineSounds": {"zr-17-22": "soft_light_burst"},
    "loops": {"land": [["soft_wind_over_waters", 0.1]]},
    "intro": ["You live with your mother in Zarephath, in a long drought. Gather sticks, help bake, and look in the barrel every morning."],
}

if __name__ == "__main__":
    build(chapter, look)
