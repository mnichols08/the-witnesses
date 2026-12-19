"""Chapter 27: Deborah (Judges 4:1-10, 4:12-24, 5:1-3, 5:20-21, 5:31). A water carrier at Deborah's palm.

The battle by the Kishon is seen from mount Tabor, far off and in rain.
What happened at Jael's tent reaches the palm as news and is retold
plainly.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

JG = "Judges"

chapter = {
    "id": "27-deborah", "number": 27, "title": "Deborah", "witness": "A water carrier at Deborah's palm",
    "passages": [f"{JG} 4:1-10", f"{JG} 4:12-24", f"{JG} 5:1-3", f"{JG} 5:20-21", f"{JG} 5:31"],
    "words": [
        W("דְּבוֹרָה", "Devorah", "Deborah; the word means bee", f"{JG} 4:4"),
        W("תֹּמֶר", "tomer", "palm tree", f"{JG} 4:5"),
        W("נַחַל קִישׁוֹן", "nachal Kishon", "the river Kishon", f"{JG} 4:7"),
    ],
    "scenes": [
        {
            "id": "db-palm", "title": "Under the palm",
            "intro": [D("db-you", "You carry water to the people who wait under a palm tree in mount Ephraim, between Ramah and Bethel, to be judged.")],
            "tasks": [T("t-db-water", "fetch water", "You walk down to the spring and back with a full jar on your head.")],
            "event": [
                R("db-4-1", f"{JG} 4:1-3", "The children of Israel again did evil in the sight of the LORD, and he sold them into the hand of Jabin king of Canaan, whose captain was Sisera. He had nine hundred chariots of iron, and twenty years he mightily oppressed them, and they cried unto the LORD."),
                S("db-4-4", f"{JG} 4:4"),
                S("db-4-5", f"{JG} 4:5"),
            ],
            "beats": [
                B("db-oppress", "watch", ["db-4-1"], "Listen to the people waiting under the palm."),
                B("db-judge", "near deborah", ["db-4-4", "db-4-5"], "Carry water to the woman under the palm."),
            ],
            "marks": [
                M("db-4-1", "Nine hundred chariots of iron"),
                M("db-4-4", "Deborah, a prophetess"),
                M("db-4-5", "The palm tree of Deborah"),
            ],
        },
        {
            "id": "db-barak", "title": "A message for Barak",
            "intro": [D("db-run", "Deborah calls you over. You are fast, and she has a message to send.")],
            "tasks": [T("t-db-run", "run", "You run the stony road north with the message held in your head, word by word.")],
            "event": [
                R("db-4-6", f"{JG} 4:6-7", "She sent and called Barak the son of Abinoam out of Kedeshnaphtali, and told him that the LORD God of Israel commanded him to go toward mount Tabor with ten thousand men of Naphtali and Zebulun, and that Sisera and his chariots would be drawn to the river Kishon and delivered into his hand."),
                S("db-4-8", f"{JG} 4:8"),
                S("db-4-9", f"{JG} 4:9"),
                R("db-4-10", f"{JG} 4:10", "Barak called Zebulun and Naphtali to Kedesh, and went up with ten thousand men at his feet, and Deborah went up with him."),
            ],
            "beats": [
                B("db-message", "near barak", ["db-4-6"], "Run north and find Barak."),
                B("db-if", "ask", ["db-4-8"], ask=("What does Barak say to Deborah?", [
                    opt("If thou wilt go with me, then I will go", "db-4-8"), opt("I will go alone"), opt("Send someone else")])),
                B("db-woman", "watch", ["db-4-9", "db-4-10"], "Watch Deborah answer."),
            ],
            "marks": [
                M("db-4-6", "Toward mount Tabor"),
                M("db-4-8", "If thou wilt go with me"),
                M("db-4-9", "Into the hand of a woman"),
            ],
        },
        {
            "id": "db-tabor", "title": "Down from Tabor",
            "intro": [D("db-mount", "On mount Tabor ten thousand men wait. Below, along the river, the iron chariots gather.")],
            "tasks": [T("t-db-skins", "carry water skins", "You carry skins of water along the lines of waiting men.")],
            "event": [
                R("db-4-12", f"{JG} 4:12-13", "They told Sisera that Barak was gone up to mount Tabor, and Sisera gathered all his chariots, nine hundred chariots of iron, and all his people, unto the river of Kishon."),
                S("db-4-14", f"{JG} 4:14"),
                R("db-4-15", f"{JG} 4:15-16", "The LORD discomfited Sisera and all his chariots and all his host before Barak. Sisera lighted down off his chariot and fled away on his feet, and Barak pursued after the chariots, and all the host of Sisera fell."),
                S("db-5-20", f"{JG} 5:20"),
                S("db-5-21", f"{JG} 5:21"),
            ],
            "beats": [
                B("db-gather", "watch", ["db-4-12"], "Look down at the river from the mountain."),
                B("db-up", "ask", ["db-4-14"], ask=("What does Deborah say to Barak?", [
                    opt("Up; for this is the day", "db-4-14"), opt("Wait until night"), opt("Go home")])),
                B("db-storm", "near edge", ["db-4-15", "db-5-20", "db-5-21"], "Go to the edge and watch, far off."),
            ],
            "marks": [
                M("db-4-14", "Is not the LORD gone out before thee?"),
                M("db-5-20", "The stars in their courses fought"),
                M("db-5-21", "The river of Kishon swept them away"),
            ],
        },
        {
            "id": "db-song", "title": "The song",
            "intro": [D("db-news", "News reaches the camp at evening of where Sisera ran, and what happened at a tent in the plain.")],
            "tasks": [T("t-db-drum", "keep the beat", "You tap a jar with your fingers while the women sing.")],
            "event": [
                R("db-4-17", f"{JG} 4:17-20", "Sisera fled away on his feet to the tent of Jael the wife of Heber the Kenite, for there was peace between Jabin and the house of Heber. Jael went out and said, turn in, my lord, turn in to me, fear not. She covered him with a mantle, gave him milk when he asked for water, and he told her to stand in the door and say no man was there."),
                R("db-4-21", f"{JG} 4:21", "Jael took a nail of the tent and an hammer in her hand and went softly unto him, for he was fast asleep and weary, and smote him, and so he died."),
                R("db-4-22", f"{JG} 4:22", "As Barak pursued Sisera, Jael came out to meet him and showed him the man he sought, and Sisera lay dead."),
                R("db-4-23", f"{JG} 4:23-24", "So God subdued on that day Jabin the king of Canaan before the children of Israel, and their hand prospered until they had destroyed him."),
                S("db-5-1", f"{JG} 5:1"),
                R("db-5-2", f"{JG} 5:2", "Praise ye the LORD for the avenging of Israel, when the people willingly offered themselves."),
                S("db-5-3", f"{JG} 5:3"),
                S("db-5-31", f"{JG} 5:31"),
            ],
            "beats": [
                B("db-jael", "watch", ["db-4-17", "db-4-21", "db-4-22"], "Listen to the news."),
                B("db-subdued", "watch", ["db-4-23"], "Listen."),
                B("db-sang", "near deborah", ["db-5-1", "db-5-2", "db-5-3"], "Go to where Deborah and Barak are singing."),
                B("db-rest", "ask", ["db-5-31"], ask=("At the end of the song, how long did the land have rest?", [
                    opt("Forty years", "db-5-31"), opt("Seven years"), opt("A hundred years")])),
            ],
            "marks": [
                M("db-4-21", "A nail of the tent"),
                M("db-5-1", "Then sang Deborah and Barak"),
                M("db-5-31", "As the sun when he goeth forth in his might"),
            ],
        },
    ],
    "retell": {
        "teller": "The old water carrier", "listener": "A child",
        "intro": [D("rt-db", "Under a palm, the old water carrier tells it, and taps a jar to keep the beat of the song. The child tells it back.")],
        "cards": [
            pick("c-db-who", "Who judged Israel under the palm tree?", "A prophetess.",
                 opt("Deborah", "db-4-4"), opt("Jael"), opt("Miriam")),
            pick("c-db-barak", "What did Barak ask of Deborah?", "He would not go without her.",
                 opt("That she would go with him", "db-4-8"), opt("That she would send more men"), opt("That she would stay home")),
            pick("c-db-honour", "Into whose hand did Deborah say Sisera would be sold?", "Not Barak's.",
                 opt("A woman's", "db-4-9"), opt("A king's"), opt("A child's")),
            order("c-db-order", "Put these in order.", "From the palm to the song.",
                  ("Deborah judges under the palm", "db-4-5"), ("She sends for Barak", "db-4-6"),
                  ("Up; for this is the day", "db-4-14"), ("The river Kishon sweeps them away", "db-5-21"),
                  ("Then sang Deborah and Barak", "db-5-1")),
            pick("c-db-stars", "What does the song say fought against Sisera?", "From heaven.",
                 opt("The stars in their courses", "db-5-20"), opt("The lions of the hills"), opt("The kings of Egypt")),
        ],
    },
}

deborah = {"id": "deborah", "kind": "person", "figure": "woman", "x": 480, "y": 330}
crowd = [{"id": f"w{i}", "kind": "person", "figure": ["man", "woman"][i % 2], "x": 200 + (i * 97) % 600, "y": 420 + (i * 41) % 120} for i in range(8)]

look = {
    "player": "child",
    "spots": {"edge": {"x": 700, "y": 330}},
    "scenes": {
        "db-palm": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 520},
                    "props": [{"id": "palm", "kind": "palm", "x": 480, "y": 300, "h": 150}, {"id": "jars", "kind": "jars", "x": 160, "y": 470, "n": 3}],
                    "actors": [deborah] + crowd},
        "db-barak": {"mode": "land", "biome": "pasture", "player": {"x": 120, "y": 520},
                     "props": [{"id": "house", "kind": "stonehouse", "x": 780, "y": 240}],
                     "actors": [{"id": "barak", "kind": "person", "figure": "man", "x": 760, "y": 320}]},
        "db-tabor": {"mode": "land", "biome": "mountain", "player": {"x": 240, "y": 520},
                     "props": [{"id": "hill", "kind": "hilltop", "x": 300, "y": 360}],
                     "actors": [{**deborah, "x": 360, "y": 300}, {"id": "barak", "kind": "person", "figure": "man", "x": 420, "y": 310}]
                     + [{"id": f"m{i}", "kind": "person", "figure": "man", "x": 160 + (i % 6) * 50, "y": 420 + (i // 6) * 40} for i in range(12)]},
        "db-song": {"mode": "land", "biome": "pasture", "light": "evening", "player": {"x": 200, "y": 520},
                    "props": [{"id": "fire", "kind": "hearth", "x": 480, "y": 400}],
                    "actors": [{**deborah, "x": 450, "y": 360}, {"id": "barak", "kind": "person", "figure": "man", "x": 520, "y": 360}] + crowd},
    },
    "cues": {
        "db-4-12": {"props": [{"id": f"chariot{i}", "kind": "chariot", "x": 600 + (i % 4) * 80, "y": 520 + (i // 4) * 40} for i in range(8)]},
        "db-4-14": {"set": {f"m{i}": {"x": 560 + (i % 6) * 50, "y": 470 + (i // 6) * 30} for i in range(12)}},
        "db-4-15": {"effects": {"storm": True}},
        "db-5-21": {"removeProps": [f"chariot{i}" for i in range(8)]},
        "db-5-1": {"effects": {"storm": False}},
    },
    "lineSounds": {"db-4-15": "land_rising", "db-5-21": "gentle_river"},
    "loops": {"land": [["soft_ambient_garden", 0.15]]},
    "intro": ["You carry water to the people waiting under Deborah's palm. Fetch water, run messages, and see what happens by the river Kishon."],
}

if __name__ == "__main__":
    build(chapter, look)
