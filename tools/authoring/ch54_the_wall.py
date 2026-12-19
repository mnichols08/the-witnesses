"""Chapter 54: The Wall (Nehemiah 1:3-4, 2:12-18, 3:1, 4:6, 4:17-18, 6:15-16, 8:1-10, in parts). A wall builder's child.

The reading of the law at the Water Gate echoes Moses' farewell in
chapter 24. Nehemiah 7:30 is disputed and is not part of the chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

NE = "Nehemiah"

chapter = {
    "id": "54-the-wall", "number": 54, "title": "The Wall", "witness": "A wall builder's child",
    "passages": [f"{NE} 1:3-4", f"{NE} 2:12-15", f"{NE} 2:17-18", f"{NE} 3:1", f"{NE} 4:6", f"{NE} 4:17-18",
                 f"{NE} 6:15-16", f"{NE} 8:1-3", f"{NE} 8:5-6", f"{NE} 8:8", f"{NE} 8:10"],
    "words": [
        W("חוֹמָה", "chomah", "wall", f"{NE} 1:3"),
        W("שַׁעַר הַמַּיִם", "sha'ar ha-mayim", "the water gate", f"{NE} 8:1"),
        W("חֶדְוָה", "chedvah", "joy; gladness", f"{NE} 8:10"),
    ],
    "scenes": [
        {
            "id": "wl-night", "title": "The night ride",
            "intro": [D("wl-you", "You live in Jerusalem among the broken walls. The gates are still burned black from long ago. One night you see a man ride out quietly by the valley gate.")],
            "tasks": [T("t-wl-rubble", "move rubble", "You heave a stone off the path so the donkey can pass.")],
            "event": [
                S("wl-1-3", f"{NE} 1:3"),
                S("wl-1-4", f"{NE} 1:4"),
                R("wl-2-12", f"{NE} 2:12-13", "Nehemiah arose in the night with a few men, and told no man what God had put in his heart to do at Jerusalem, and there was no beast with him save the beast he rode upon. He went out by night by the gate of the valley and viewed the walls of Jerusalem, which were broken down, and the gates thereof consumed with fire."),
                R("wl-2-14", f"{NE} 2:14-15", "He went on to the gate of the fountain and to the king's pool, but there was no place for the beast under him to pass. Then he went up in the night by the brook and viewed the wall, and turned back, and entered by the gate of the valley."),
            ],
            "beats": [
                B("wl-report", "watch", ["wl-1-3", "wl-1-4"], "Listen to the travellers' news of a man who wept in Shushan."),
                B("wl-ride", "near rider", ["wl-2-12"], "Follow the rider in the dark, quietly."),
                B("wl-viewed", "watch", ["wl-2-14"], "Watch him turn back."),
            ],
            "marks": [
                M("wl-1-3", "The wall of Jerusalem also is broken down"),
                M("wl-1-4", "I sat down and wept"),
                M("wl-2-12", "I told no man"),
            ],
        },
        {
            "id": "wl-build", "title": "Let us rise up and build",
            "intro": [D("wl-call", "In the morning Nehemiah calls the priests, the nobles and everyone else together.")],
            "tasks": [
                T("t-wl-stones", "carry stones", "You carry stones to your father's section of the wall."),
                T("t-wl-mortar", "mix mortar", "You stir mortar in a trough with a stick."),
            ],
            "event": [
                S("wl-2-17", f"{NE} 2:17"),
                R("wl-2-18", f"{NE} 2:18", "He told them of the hand of his God which was good upon him, and the king's words. They said, let us rise up and build. So they strengthened their hands for this good work."),
                R("wl-3-1", f"{NE} 3:1", "Then Eliashib the high priest rose up with his brethren the priests, and they builded the sheep gate, and set up the doors of it."),
                S("wl-4-6", f"{NE} 4:6"),
            ],
            "beats": [
                B("wl-reproach", "near nehemiah", ["wl-2-17", "wl-2-18"], "Go where Nehemiah is speaking."),
                B("wl-sections", "near wall", ["wl-3-1"], "Carry stones to your family's section."),
                B("wl-mind", "ask", ["wl-4-6"], ask=("The wall was joined together to half its height. Why?", [
                    opt("The people had a mind to work", "wl-4-6"), opt("The king sent slaves"), opt("It rained gold")])),
            ],
            "marks": [
                M("wl-2-17", "That we be no more a reproach"),
                M("wl-2-18", "Let us rise up and build"),
                M("wl-4-6", "The people had a mind to work"),
            ],
        },
        {
            "id": "wl-guard", "title": "One hand on the work",
            "intro": [D("wl-threat", "There are threats from outside: Sanballat and Tobiah and their men. Now every builder has a weapon near.")],
            "tasks": [T("t-wl-watch", "keep watch", "You stand on the half built wall and watch the road.")],
            "event": [
                S("wl-4-17", f"{NE} 4:17"),
                R("wl-4-18", f"{NE} 4:18", "Every one of the builders had his sword girded by his side, and so builded, and he that sounded the trumpet was by Nehemiah."),
                S("wl-6-15", f"{NE} 6:15"),
                R("wl-6-16", f"{NE} 6:16", "When all their enemies and the heathen round about heard of it, they were much cast down in their own eyes, for they perceived that this work was wrought of our God."),
            ],
            "beats": [
                B("wl-hands", "near trumpeter", ["wl-4-17", "wl-4-18"], "Bring water to the trumpeter beside Nehemiah."),
                B("wl-days", "ask", ["wl-6-15"], ask=("In how many days was the wall finished?", [
                    opt("Fifty and two days", "wl-6-15"), opt("Seven years"), opt("Forty days")])),
                B("wl-cast", "watch", ["wl-6-16"], "Look out from the finished wall."),
            ],
            "marks": [
                M("wl-4-17", "With one of his hands wrought in the work"),
                M("wl-6-15", "In fifty and two days"),
            ],
        },
        {
            "id": "wl-reading", "title": "At the water gate",
            "intro": [D("wl-gather", "The seventh month. All the people gather as one man in the street before the water gate. A wooden pulpit has been built.")],
            "event": [
                R("wl-8-1", f"{NE} 8:1-2", "They spake unto Ezra the scribe to bring the book of the law of Moses, and Ezra the priest brought the law before the congregation, both men and women, and all that could hear with understanding, upon the first day of the seventh month."),
                S("wl-8-3", f"{NE} 8:3"),
                S("wl-8-5", f"{NE} 8:5"),
                R("wl-8-6", f"{NE} 8:6", "Ezra blessed the LORD, the great God, and all the people answered, Amen, Amen, with lifting up their hands, and they bowed their heads and worshipped the LORD with their faces to the ground."),
                S("wl-8-8", f"{NE} 8:8"),
                D("wl-weep", "All around you, people are weeping as they hear the words. Some of the words you know already: you heard them from your grandmother, who heard them from hers."),
                S("wl-8-10", f"{NE} 8:10"),
            ],
            "beats": [
                B("wl-book", "near pulpit", ["wl-8-1", "wl-8-3"], "Find a place near the pulpit."),
                B("wl-stood", "watch", ["wl-8-5", "wl-8-6"], "Stand up with all the people."),
                B("wl-sense", "ask", ["wl-8-8"], ask=("How did they read the law?", [
                    opt("Distinctly, and gave the sense, and caused them to understand", "wl-8-8"), opt("Quickly, in a whisper"), opt("Only to the priests")])),
                B("wl-joy", "watch", ["wl-weep", "wl-8-10"], "Listen to Nehemiah."),
            ],
            "marks": [
                M("wl-8-3", "From the morning until midday"),
                M("wl-8-5", "All the people stood up"),
                M("wl-8-8", "Gave the sense"),
                M("wl-8-10", "The joy of the LORD is your strength"),
            ],
        },
    ],
    "retell": {
        "teller": "The wall builder's child, grown", "listener": "A child",
        "intro": [D("rt-wl", "On the wall, the one who carried stones there as a child tells it, and the listener tells it back.")],
        "cards": [
            pick("c-wl-wept", "What did Nehemiah do when he heard the wall was broken down?", "In Shushan.",
                 opt("Sat down and wept, and mourned, and fasted, and prayed", "wl-1-4"), opt("Laughed"), opt("Went to war")),
            pick("c-wl-hands", "How did the builders work with threats all around?", "Two hands.",
                 opt("With one hand in the work, and with the other a weapon", "wl-4-17"), opt("Only at night"), opt("They stopped work")),
            pick("c-wl-days", "How long did the wall take?", "Days.",
                 opt("Fifty and two days", "wl-6-15"), opt("Seven years"), opt("Forty days")),
            order("c-wl-order", "Put these in order.", "From the night ride to the reading.",
                  ("Nehemiah rides out by night", "wl-2-12"), ("Let us rise up and build", "wl-2-18"),
                  ("The people had a mind to work", "wl-4-6"), ("The wall is finished", "wl-6-15"),
                  ("Ezra reads the law at the water gate", "wl-8-3")),
            pick("c-wl-joy", "What did Nehemiah tell the weeping people?", "Do not be sorry.",
                 opt("The joy of the LORD is your strength", "wl-8-10"), opt("Weep longer"), opt("Go home and fast")),
        ],
    },
}

nehemiah = {"id": "nehemiah", "kind": "person", "figure": "man", "x": 480, "y": 330}
builders = [{"id": f"b{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 120 + i * 85, "y": 300, "carry": "stone"} for i in range(9)]

look = {
    "player": "child",
    "spots": {"rider": {"x": 700, "y": 400}, "wall": {"x": 300, "y": 280}, "trumpeter": {"x": 540, "y": 330}, "pulpit": {"x": 480, "y": 340}},
    "scenes": {
        "wl-night": {"mode": "land", "biome": "city", "light": "night", "player": {"x": 300, "y": 500},
                     "props": [{"id": "wall", "kind": "wall", "x": 480, "y": 240, "w": 960, "fallen": True}, {"id": "gate", "kind": "gate", "x": 760, "y": 260}],
                     "actors": [{"id": "traveller", "kind": "person", "figure": "man", "x": 400, "y": 460}]},
        "wl-build": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 500},
                     "props": [{"id": "wall", "kind": "wall", "x": 480, "y": 250, "w": 960, "h": 40}, {"id": "mortar", "kind": "pit", "x": 260, "y": 430, "r": 26}],
                     "actors": builders + [nehemiah]},
        "wl-guard": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 500},
                     "props": [{"id": "wall", "kind": "wall", "x": 480, "y": 250, "w": 960, "h": 70}],
                     "actors": [{**b, "carry": ["stone", "staff"][i % 2]} for i, b in enumerate(builders)]
                     + [{**nehemiah, "x": 500, "y": 340}, {"id": "trumpeter", "kind": "person", "figure": "man", "x": 540, "y": 340, "carry": "trumpet"}]},
        "wl-reading": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 520},
                       "props": [{"id": "wall", "kind": "wall", "x": 480, "y": 200, "w": 960, "h": 110, "gate": True}, {"id": "pulpit", "kind": "throne", "x": 480, "y": 320}],
                       "actors": [{"id": "ezra", "kind": "person", "figure": "man", "x": 480, "y": 310, "carry": "scroll"}, {**nehemiah, "x": 560, "y": 340}]
                       + [{"id": f"c{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 140 + (i * 83) % 700, "y": 400 + (i * 37) % 140} for i in range(16)]},
    },
    "cues": {
        "wl-1-4": {"effects": {"dim": 0.1}},
        "wl-2-12": {"effects": {"dim": False}, "props": {"id": "rider", "kind": "beast", "beast": "donkey", "x": 760, "y": 420, "rider": True}},
        "wl-2-14": {"props": {"id": "rider", "kind": "beast", "beast": "donkey", "x": 160, "y": 340, "rider": True}},
        "wl-3-1": {"props": {"id": "wall", "kind": "wall", "x": 480, "y": 250, "w": 960, "h": 60}},
        "wl-4-6": {"props": {"id": "wall", "kind": "wall", "x": 480, "y": 250, "w": 960, "h": 75}},
        "wl-6-15": {"props": {"id": "wall", "kind": "wall", "x": 480, "y": 250, "w": 960, "h": 120, "gate": True}},
        "wl-8-5": {"set": {f"c{i}": {"y": 430 + (i * 37) % 120} for i in range(16)}},
        "wl-8-6": {"set": {f"c{i}": {"pose": "lying"} for i in range(16)}},
        "wl-8-8": {"set": {f"c{i}": {"pose": None} for i in range(16)}},
    },
    "lineSounds": {"wl-6-15": "land_rising", "wl-8-3": "parchment_turn"},
    "loops": {"land": [["soft_ambient_garden", 0.1]]},
    "intro": ["You live among the broken walls of Jerusalem. Move rubble, carry stones, keep watch, and stand with everyone at the water gate."],
}

if __name__ == "__main__":
    build(chapter, look)
