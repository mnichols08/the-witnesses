"""Chapter 48: The Siege (2 Kings 25:1-4, 25:8-12; Lamentations 1:1, 3:22-23, 5:21). A child in the besieged city.

The fall is seen from a hiding place and told plainly. What was done to
King Zedekiah (2 Kings 25:5-7) is left for the codex. The child is
carried away, and becomes the captive of the next chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

K = "2 Kings"
LM = "Lamentations"

chapter = {
    "id": "48-the-siege", "number": 48, "title": "The Siege", "witness": "A child in the besieged city",
    "passages": [f"{K} 25:1-4", f"{K} 25:8-12", f"{LM} 1:1", f"{LM} 3:22-23", f"{LM} 5:21"],
    "notes": ["Jewish tradition reads the book of Lamentations, Eikhah, on the fast of the ninth of Av, which remembers the fall of the temple."],
    "words": [
        W("רָעָב", "ra'av", "famine", f"{K} 25:3"),
        W("אֵיכָה", "eikhah", "how; the first word and Hebrew name of Lamentations", f"{LM} 1:1"),
        W("חֲסָדִים", "chasadim", "mercies", f"{LM} 3:22"),
    ],
    "scenes": [
        {
            "id": "sg-siege", "title": "Forts round about",
            "intro": [D("sg-you", "You live in Jerusalem. The Babylonian army has built forts around the walls. Every day there is a little less bread.")],
            "tasks": [
                T("t-sg-share", "share bread", "You break your piece of bread and give half to your little sister."),
                T("t-sg-water", "fetch water", "You fetch water from the pool, the one that still has water in it."),
            ],
            "event": [
                R("sg-25-1", f"{K} 25:1", "In the ninth year of Zedekiah's reign, in the tenth month, Nebuchadnezzar king of Babylon came with all his host against Jerusalem, and pitched against it, and built forts against it round about."),
                S("sg-25-2", f"{K} 25:2"),
                S("sg-25-3", f"{K} 25:3"),
            ],
            "beats": [
                B("sg-forts", "near wall", ["sg-25-1"], "Climb up and look over the wall."),
                B("sg-long", "rest", ["sg-25-2"], "The months go by."),
                B("sg-famine", "ask", ["sg-25-3"], ask=("By the ninth day of the fourth month, what had happened in the city?", [
                    opt("There was no bread for the people of the land", "sg-25-3"), opt("The army had gone home"), opt("A great feast was held")])),
            ],
            "marks": [
                M("sg-25-1", "Forts against it round about"),
                M("sg-25-3", "There was no bread"),
            ],
        },
        {
            "id": "sg-fall", "title": "The breach",
            "intro": [D("sg-night", "One night there is shouting at the wall. Your mother pulls you into the cellar under the house.")],
            "tasks": [T("t-sg-hide", "hide", "You crouch in the dark of the cellar and hold your sister's hand.")],
            "event": [
                R("sg-25-4", f"{K} 25:4", "The city was broken up, and all the men of war fled by night by the way of the gate between two walls, which is by the king's garden, and the king went the way toward the plain."),
                R("sg-25-8", f"{K} 25:8", "In the fifth month, in the nineteenth year of Nebuchadnezzar, came Nebuzaradan, captain of the guard, unto Jerusalem."),
                S("sg-25-9", f"{K} 25:9"),
                S("sg-25-10", f"{K} 25:10"),
            ],
            "beats": [
                B("sg-broken", "rest", ["sg-25-4"], "Stay hidden in the cellar."),
                B("sg-fire", "near door", ["sg-25-8", "sg-25-9"], "Creep up to the cellar door and look out."),
                B("sg-walls", "ask", ["sg-25-10"], ask=("What did the army of the Chaldees do to the walls?", [
                    opt("Brake them down round about", "sg-25-10"), opt("Made them higher"), opt("Left them standing")])),
            ],
            "marks": [
                M("sg-25-4", "The city was broken up"),
                M("sg-25-9", "He burnt the house of the LORD"),
                M("sg-25-10", "The walls of Jerusalem round about"),
            ],
        },
        {
            "id": "sg-march", "title": "Carried away",
            "intro": [D("sg-out", "In the morning soldiers bring everyone out into the street. You are tied in a line with the others.")],
            "event": [
                R("sg-25-11", f"{K} 25:11", "The rest of the people that were left in the city, and those that fell away to the king of Babylon, with the remnant of the multitude, did Nebuzaradan the captain of the guard carry away."),
                S("sg-25-12", f"{K} 25:12"),
                D("sg-look", "At the top of the road you look back once. Smoke stands over the city where the house of the LORD was."),
                S("sg-lam-1-1", f"{LM} 1:1"),
            ],
            "beats": [
                B("sg-line", "near road", ["sg-25-11"], "Walk where you are pushed, toward the road north."),
                B("sg-left", "ask", ["sg-25-12"], ask=("Who was left behind in the land?", [
                    opt("The poor of the land, to be vinedressers and husbandmen", "sg-25-12"), opt("The king and his princes"), opt("The priests")])),
                B("sg-back", "watch", ["sg-look", "sg-lam-1-1"], "Look back at the city."),
            ],
            "marks": [
                M("sg-25-11", "Did Nebuzaradan carry away"),
                M("sg-25-12", "The poor of the land"),
                M("sg-lam-1-1", "How doth the city sit solitary"),
            ],
        },
        {
            "id": "sg-morning", "title": "New every morning",
            "intro": [D("sg-road", "On the long road, an old man walking beside you says words under his breath every morning. You learn them.")],
            "tasks": [T("t-sg-walk", "walk", "You walk, one foot after the other, with your sister on your back.")],
            "event": [
                S("sg-lam-3-22", f"{LM} 3:22"),
                S("sg-lam-3-23", f"{LM} 3:23"),
                S("sg-lam-5-21", f"{LM} 5:21"),
            ],
            "beats": [
                B("sg-mercies", "near old", ["sg-lam-3-22"], "Walk beside the old man."),
                B("sg-new", "ask", ["sg-lam-3-23", "sg-lam-5-21"], ask=("What does the old man say is new every morning?", [
                    opt("The LORD's compassions; great is thy faithfulness", "sg-lam-3-23"), opt("The road"), opt("The bread")])),
            ],
            "marks": [
                M("sg-lam-3-22", "His compassions fail not"),
                M("sg-lam-3-23", "They are new every morning"),
                M("sg-lam-5-21", "Turn thou us unto thee, O LORD"),
            ],
        },
    ],
    "retell": {
        "teller": "The old one from Jerusalem", "listener": "A child born in Babylon",
        "intro": [D("rt-sg", "By a river in Babylon, the one who was a child in the siege tells it to a child born there, who tells it back.")],
        "cards": [
            pick("c-sg-forts", "What did the king of Babylon build around Jerusalem?", "Round about.",
                 opt("Forts", "sg-25-1"), opt("A new wall"), opt("A temple")),
            pick("c-sg-bread", "What happened inside the city during the siege?", "The fourth month.",
                 opt("There was no bread for the people", "sg-25-3"), opt("The wells overflowed"), opt("The king gave a feast")),
            order("c-sg-order", "Put these in order.", "From the forts to the road.",
                  ("Forts round about the city", "sg-25-1"), ("No bread for the people", "sg-25-3"),
                  ("The city is broken up", "sg-25-4"), ("The house of the LORD is burned", "sg-25-9"),
                  ("The people are carried away", "sg-25-11")),
            pick("c-sg-left", "Who did the captain leave in the land?", "To work the vines.",
                 opt("The poor of the land", "sg-25-12"), opt("The soldiers"), opt("The princes")),
            pick("c-sg-morning", "What did the old man say on the road?", "Every morning.",
                 opt("His compassions fail not; they are new every morning", "sg-lam-3-23"), opt("We will never return"), opt("Walk faster")),
        ],
    },
}

family = [{"id": "mother", "kind": "person", "figure": "woman", "x": 360, "y": 420}, {"id": "sister", "kind": "person", "figure": "child", "x": 320, "y": 440}]

look = {
    "player": "child",
    "spots": {"wall": {"x": 480, "y": 300}, "door": {"x": 300, "y": 350}, "road": {"x": 880, "y": 470}},
    "scenes": {
        "sg-siege": {"mode": "land", "biome": "city", "player": {"x": 300, "y": 500},
                     "props": [{"id": "wall", "kind": "wall", "x": 480, "y": 260, "w": 960, "h": 100}, {"id": "house", "kind": "stonehouse", "x": 200, "y": 380}],
                     "actors": family, "effects": {"smoke": [{"x": 200, "y": 120}, {"x": 760, "y": 110}]}},
        "sg-fall": {"mode": "land", "biome": "city", "light": "night", "player": {"x": 240, "y": 480},
                    "props": [{"id": "house", "kind": "stonehouse", "x": 300, "y": 320, "w": 160}, {"id": "temple", "kind": "temple", "x": 700, "y": 220, "w": 220}],
                    "actors": family},
        "sg-march": {"mode": "land", "biome": "dry", "player": {"x": 200, "y": 480},
                     "props": [{"id": "wall", "kind": "wall", "x": 240, "y": 200, "w": 460, "fallen": True}],
                     "actors": family + [{"id": f"cap{i}", "kind": "person", "figure": ["man", "woman"][i % 2], "x": 300 + i * 60, "y": 470} for i in range(8)]
                     + [{"id": f"sol{i}", "kind": "person", "figure": "man", "x": 260 + i * 160, "y": 420, "carry": "staff"} for i in range(4)],
                     "effects": {"smoke": [{"x": 200, "y": 150}, {"x": 300, "y": 160}]}},
        "sg-morning": {"mode": "land", "biome": "desert", "light": "evening", "player": {"x": 200, "y": 470},
                       "actors": [{"id": "old", "kind": "person", "figure": "man", "x": 420, "y": 450, "carry": "staff"}]
                       + [{"id": f"cap{i}", "kind": "person", "figure": ["man", "woman"][i % 2], "x": 480 + i * 60, "y": 470} for i in range(6)]},
    },
    "cues": {
        "sg-25-2": {"light": "evening"},
        "sg-25-3": {"light": "day", "effects": {"dim": 0.15}},
        "sg-25-9": {"effects": {"smoke": [{"x": 700, "y": 160}, {"x": 760, "y": 180}, {"x": 640, "y": 190}], "fireFall": False}},
        "sg-25-10": {"effects": {"dim": 0.2}},
        "sg-25-11": {"set": {f"cap{i}": {"x": 700 + i * 25} for i in range(8)}},
        "sg-lam-3-23": {"light": "day"},
    },
    "lineSounds": {"sg-25-9": "land_rising"},
    "loops": {"land": [["soft_wind_over_waters", 0.1]]},
    "intro": ["You are a child in Jerusalem during the siege of Babylon. Share your bread, fetch water, and hide when your mother tells you."],
}

if __name__ == "__main__":
    build(chapter, look)
