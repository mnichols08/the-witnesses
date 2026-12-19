"""Chapter 8: The Mountain (Genesis 22:1-19). A young servant left at the foot.

Genesis 22:5 has the young men stay below with the ass, so the witness
never sees the top. What was said and done there is told on the road
home. The binding is retold plainly, without detail beyond the text.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

G = "Genesis"

chapter = {
    "id": "08-the-mountain", "number": 8, "title": "The Mountain", "witness": "A young servant left at the foot of the mountain",
    "passages": [f"{G} 22:1-19"],
    "notes": [
        "Jewish tradition calls this the Akedah, the binding of Isaac, and reads it at the new year, Rosh Hashanah, when the ram's horn is blown.",
        "The Quran tells of the sacrifice in Surah 37, verses 99 to 111, without naming the son, and many Muslim scholars hold that he was Ismail. Eid al-Adha remembers the ram given in his place.",
    ],
    "words": [
        W("הִנֵּנִי", "hineni", "here am I", f"{G} 22:1"),
        W("שֶׂה", "seh", "a lamb, or one of the flock", f"{G} 22:7"),
        W("אַיִל", "ayil", "ram", f"{G} 22:13"),
    ],
    "scenes": [
        {
            "id": "mt-road", "title": "Three days",
            "intro": [D("mt-who", "You are one of two young men in Abraham's household, trusted with the donkey and the wood.")],
            "tasks": [
                T("t-mt-saddle", "saddle donkey", "You tighten the strap under the donkey's belly. It sighs and shifts its feet."),
                T("t-mt-wood", "cut wood", "You split a branch along its grain. The pieces fall clean."),
            ],
            "event": [
                S("mt-22-1", f"{G} 22:1"),
                S("mt-22-2", f"{G} 22:2"),
                S("mt-22-3", f"{G} 22:3"),
                D("mt-walk", "You walk beside the donkey. Isaac walks near his father. No one says much."),
                S("mt-22-4", f"{G} 22:4"),
            ],
            "beats": [
                B("mt-tempt", "watch", ["mt-22-1", "mt-22-2"], "Watch Abraham in the early light."),
                B("mt-early", "near donkey", ["mt-22-3"], "Go to the donkey and help load the wood."),
                B("mt-days", "watch", ["mt-walk"], "Walk on."),
                B("mt-third", "ask", ["mt-22-4"], ask=("On which day does Abraham see the place afar off?", [
                    opt("The third day", "mt-22-4"), opt("The seventh day"), opt("The first evening")])),
            ],
            "marks": [
                M("mt-22-1", "Here I am"),
                M("mt-22-2", "The land of Moriah"),
                M("mt-22-3", "He clave the wood"),
                M("mt-22-4", "On the third day"),
            ],
        },
        {
            "id": "mt-foot", "title": "Abide ye here",
            "intro": [D("mt-foot-in", "The path climbs between rocks. Here at the bottom there is a little shade and a thorn bush.")],
            "tasks": [T("t-mt-fire", "keep fire", "You feed the small fire one twig at a time, to make it last.")],
            "event": [
                S("mt-22-5", f"{G} 22:5"),
                S("mt-22-6", f"{G} 22:6"),
                D("mt-gone", "They climb until the rocks hide them. You and the other young man sit with the donkey and wait."),
                D("mt-wait", "The sun moves. A hawk turns over the hill. The donkey dozes."),
            ],
            "beats": [
                B("mt-abide", "near abraham", ["mt-22-5"], "Go to Abraham at the foot of the path."),
                B("mt-carry", "ask", ["mt-22-6"], ask=("Who carries the wood up the mountain?", [
                    opt("Isaac", "mt-22-6"), opt("The donkey"), opt("Abraham")])),
                B("mt-climb", "watch", ["mt-gone"], "Watch them climb."),
                B("mt-rest", "rest", ["mt-wait"], "Wait with the donkey."),
            ],
            "marks": [
                M("mt-22-5", "I and the lad will go yonder"),
                M("mt-22-6", "They went both of them together"),
            ],
        },
        {
            "id": "mt-home", "title": "Coming down",
            "intro": [D("mt-down", "Two figures come down the path, a father and a son. There is a smell of smoke on them.")],
            "event": [
                D("mt-told", "On the road home, it is told what happened on the mountain. You listen and do not ask."),
                S("mt-22-7", f"{G} 22:7"),
                S("mt-22-8", f"{G} 22:8"),
                R("mt-22-9", f"{G} 22:9-10", "They came to the place God had told him of. Abraham built an altar there and laid the wood in order, and bound Isaac his son and laid him on the altar upon the wood, and stretched forth his hand and took the knife."),
                S("mt-22-11", f"{G} 22:11"),
                S("mt-22-12", f"{G} 22:12"),
                S("mt-22-13", f"{G} 22:13"),
                S("mt-22-14", f"{G} 22:14"),
                R("mt-22-15", f"{G} 22:15-18", "The angel of the LORD called to Abraham out of heaven a second time: because he had not withheld his son, his seed would be multiplied as the stars of the heaven and as the sand upon the sea shore, and in his seed all the nations of the earth would be blessed, because he had obeyed the voice of the LORD."),
                S("mt-22-19", f"{G} 22:19"),
            ],
            "beats": [
                B("mt-meet", "near isaac", ["mt-told"], "Go to meet them at the foot of the path."),
                B("mt-question", "ask", ["mt-22-7", "mt-22-8"], ask=("On the way up, what did Isaac ask his father?", [
                    opt("Where is the lamb for a burnt offering?", "mt-22-7"), opt("How far is the place?"), opt("Who will carry the fire?")])),
                B("mt-altar", "watch", ["mt-22-9", "mt-22-11", "mt-22-12"], "Listen as you walk."),
                B("mt-ram", "ask", ["mt-22-13", "mt-22-14"], ask=("What did Abraham see behind him?", [
                    opt("A ram caught in a thicket by his horns", "mt-22-13"), opt("A lamb by the altar"), opt("A light on the rocks")])),
                B("mt-return", "near beersheba", ["mt-22-15", "mt-22-19"], "Walk home to Beersheba."),
            ],
            "marks": [
                M("mt-22-8", "God will provide himself a lamb"),
                M("mt-22-12", "Lay not thine hand upon the lad"),
                M("mt-22-13", "A ram caught in a thicket"),
                M("mt-22-14", "Jehovahjireh"),
                M("mt-22-19", "They went together to Beersheba"),
            ],
        },
    ],
    "retell": {
        "teller": "The old servant", "listener": "A child",
        "intro": [D("rt-mt", "The servant who waited with the donkey tells it, years after. The child tells it back.")],
        "cards": [
            pick("c-mt-up", "Who went up the mountain?", "Two went up, two stayed below.",
                 opt("Abraham and Isaac", "mt-22-6"), opt("Abraham and the two young men"), opt("Isaac alone")),
            pick("c-mt-carried", "What did Abraham carry?", "Isaac had the wood.",
                 opt("The fire and a knife", "mt-22-6"), opt("A lamb"), opt("Bread and water")),
            pick("c-mt-ask", "What did Isaac ask?", "He saw the fire and the wood.",
                 opt("Where is the lamb for a burnt offering?", "mt-22-7"), opt("Why did we leave the young men?"), opt("Is this the place?")),
            pick("c-mt-found", "What was offered up instead of his son?", "Caught in a thicket.",
                 opt("A ram", "mt-22-13"), opt("A lamb from the flock"), opt("A dove")),
            order("c-mt-order", "Put these in order.", "From the early morning to the road home.",
                  ("Abraham rises early and saddles his ass", "mt-22-3"), ("On the third day he sees the place", "mt-22-4"),
                  ("The young men stay with the ass", "mt-22-5"), ("The angel calls, Abraham, Abraham", "mt-22-11"),
                  ("They go together to Beersheba", "mt-22-19")),
        ],
    },
}

look = {
    "player": "child",
    "spots": {"donkey": {"x": 600, "y": 470}, "beersheba": {"x": 80, "y": 500}},
    "scenes": {
        "mt-road": {
            "mode": "land", "biome": "dry", "light": "evening", "player": {"x": 520, "y": 500},
            "props": [{"id": "tent", "kind": "tent", "x": 260, "y": 230}, {"id": "wood", "kind": "timber", "x": 420, "y": 440},
                      {"id": "donkey", "kind": "beast", "beast": "donkey", "x": 600, "y": 450, "load": True}],
            "actors": [{"id": "abraham", "kind": "person", "figure": "man", "x": 330, "y": 300},
                       {"id": "isaac", "kind": "person", "figure": "man", "x": 380, "y": 320},
                       {"id": "servant2", "kind": "person", "figure": "man", "x": 650, "y": 480}],
        },
        "mt-foot": {
            "mode": "land", "biome": "mountain", "player": {"x": 300, "y": 520},
            "props": [{"id": "hill", "kind": "hilltop", "x": 640, "y": 300}, {"id": "thorn", "kind": "bush", "x": 160, "y": 430},
                      {"id": "fire", "kind": "hearth", "x": 260, "y": 470},
                      {"id": "donkey", "kind": "beast", "beast": "donkey", "x": 380, "y": 500}],
            "actors": [{"id": "abraham", "kind": "person", "figure": "man", "x": 520, "y": 430},
                       {"id": "isaac", "kind": "person", "figure": "man", "x": 560, "y": 440, "carry": "wood"},
                       {"id": "servant2", "kind": "person", "figure": "man", "x": 330, "y": 490}],
        },
        "mt-home": {
            "mode": "land", "biome": "mountain", "light": "evening", "player": {"x": 300, "y": 520},
            "props": [{"id": "hill", "kind": "hilltop", "x": 640, "y": 300}, {"id": "thorn", "kind": "bush", "x": 160, "y": 430},
                      {"id": "donkey", "kind": "beast", "beast": "donkey", "x": 380, "y": 500}],
            "actors": [{"id": "abraham", "kind": "person", "figure": "man", "x": 600, "y": 260},
                       {"id": "isaac", "kind": "person", "figure": "man", "x": 630, "y": 270},
                       {"id": "servant2", "kind": "person", "figure": "man", "x": 330, "y": 490}],
            "effects": {"smoke": {"x": 660, "y": 150}},
        },
    },
    "cues": {
        "mt-22-1": {"wind": True},
        "mt-22-3": {"set": {"abraham": {"x": 520, "y": 420}, "isaac": {"x": 560, "y": 430}}, "wind": False},
        "mt-22-6": {"set": {"abraham": {"x": 600, "y": 330}, "isaac": {"x": 630, "y": 340}}},
        "mt-gone": {"set": {"abraham": {"x": 680, "y": 150}, "isaac": {"x": 700, "y": 160}}},
        "mt-wait": {"light": "evening"},
        "mt-told": {"set": {"abraham": {"x": 380, "y": 470}, "isaac": {"x": 340, "y": 470}}, "effects": {"smoke": False}},
        "mt-22-11": {"effects": {"presence": {"x": 680, "y": 100, "r": 60}}},
        "mt-22-13": {"props": {"id": "ram", "kind": "thicket", "x": 700, "y": 210, "ram": True}},
        "mt-22-19": {"set": {"abraham": {"x": 60, "y": 500}, "isaac": {"x": 90, "y": 510}, "servant2": {"x": 120, "y": 500}}},
    },
    "lineSounds": {"mt-22-11": "soft_light_burst", "mt-22-1": "soft_wind_over_waters"},
    "loops": {"land": [["soft_wind_over_waters", 0.15]]},
    "intro": ["You are a young servant in Abraham's house. Saddle the donkey, carry the wood, and wait where you are told."],
}

if __name__ == "__main__":
    build(chapter, look)
