"""Chapter 47: The Potter (Jeremiah 18:1-6, 36:4, 36:21-23, 36:27-28, 36:32, 38:6, 38:10-13). A helper to Baruch the scribe.

The helper grinds ink for Baruch and copies the second roll. The
dungeon of Jeremiah 38:6 is seen from its edge, and the rescue with
old rags and cords is the text's own.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

JR = "Jeremiah"

chapter = {
    "id": "47-the-potter", "number": 47, "title": "The Potter", "witness": "A scribe's helper to Baruch",
    "passages": [f"{JR} 18:1-6", f"{JR} 36:4", f"{JR} 36:21-23", f"{JR} 36:27-28", f"{JR} 36:32", f"{JR} 38:6", f"{JR} 38:10-13"],
    "words": [
        W("יוֹצֵר", "yotzer", "potter; one who forms", f"{JR} 18:3"),
        W("בָּרוּךְ", "Barukh", "Baruch; the name means blessed", f"{JR} 36:4"),
        W("מְגִלַּת סֵפֶר", "megillat sefer", "a roll of a book; a scroll", f"{JR} 36:4"),
    ],
    "scenes": [
        {
            "id": "po-wheel", "title": "The potter's house",
            "intro": [D("po-you", "You grind ink and trim pens for Baruch the scribe, who writes for the prophet Jeremiah. Today you follow them both down to the potter's quarter.")],
            "tasks": [T("t-po-clay", "carry clay", "You carry a lump of wet clay to the potter's wheel.")],
            "event": [
                R("po-18-1", f"{JR} 18:1-2", "The word which came to Jeremiah from the LORD, saying, arise, and go down to the potter's house, and there I will cause thee to hear my words."),
                S("po-18-3", f"{JR} 18:3"),
                S("po-18-4", f"{JR} 18:4"),
                R("po-18-5", f"{JR} 18:5", "Then the word of the LORD came to Jeremiah, saying,"),
                S("po-18-6", f"{JR} 18:6"),
            ],
            "beats": [
                B("po-go", "watch", ["po-18-1"], "Walk with Jeremiah and Baruch."),
                B("po-wheels", "near wheel", ["po-18-3", "po-18-4"], "Go and watch the potter at the wheels."),
                B("po-clay", "ask", ["po-18-5", "po-18-6"], ask=("What does Jeremiah say Israel is like?", [
                    opt("The clay in the potter's hand", "po-18-6"), opt("A broken jar"), opt("The wheel itself")])),
            ],
            "marks": [
                M("po-18-3", "He wrought a work on the wheels"),
                M("po-18-4", "He made it again another vessel"),
                M("po-18-6", "As the clay is in the potter's hand"),
            ],
        },
        {
            "id": "po-roll", "title": "The roll in the fire",
            "intro": [D("po-write", "For days you grind ink while Jeremiah speaks and Baruch writes. The roll gets longer and longer.")],
            "tasks": [
                T("t-po-ink", "grind ink", "You grind the black cake with a little water until it is smooth."),
                T("t-po-trim", "trim pens", "You cut a reed pen to a fine point with a small knife."),
            ],
            "event": [
                S("po-36-4", f"{JR} 36:4"),
                D("po-palace", "The roll is taken to the king. You stand at the very back of the winter house and do not breathe."),
                R("po-36-21", f"{JR} 36:21", "The king sent Jehudi to fetch the roll, and Jehudi read it in the ears of the king and of all the princes which stood beside the king."),
                S("po-36-22", f"{JR} 36:22"),
                S("po-36-23", f"{JR} 36:23"),
            ],
            "beats": [
                B("po-dictate", "near baruch", ["po-36-4"], "Bring fresh ink to Baruch."),
                B("po-winter", "watch", ["po-palace", "po-36-21", "po-36-22"], "Watch the king by the fire."),
                B("po-knife", "ask", ["po-36-23"], ask=("What did the king do with the roll as it was read?", [
                    opt("Cut it with a penknife and cast it into the fire", "po-36-23"), opt("Kept it in the treasury"), opt("Gave it back to Baruch")])),
            ],
            "marks": [
                M("po-36-4", "Upon a roll of a book"),
                M("po-36-22", "A fire on the hearth burning before him"),
                M("po-36-23", "Cut it with the penknife"),
            ],
        },
        {
            "id": "po-again", "title": "Another roll",
            "intro": [D("po-hide", "You and Baruch hide where no one knows. The ink pot is nearly empty. You grind more.")],
            "tasks": [T("t-po-copy", "copy lines", "You copy a line from memory, slowly, with Baruch checking each word.")],
            "event": [
                R("po-36-27", f"{JR} 36:27-28", "After the king had burned the roll, the word of the LORD came to Jeremiah, saying, take thee again another roll, and write in it all the former words that were in the first roll."),
                S("po-36-32", f"{JR} 36:32"),
            ],
            "beats": [
                B("po-new", "watch", ["po-36-27"], "Unroll a new skin for Baruch."),
                B("po-more", "ask", ["po-36-32"], ask=("What was written in the second roll?", [
                    opt("All the words of the first, and many like words besides", "po-36-32"), opt("Only half the words"), opt("Nothing; it was left blank")])),
            ],
            "marks": [
                M("po-36-27", "Take thee again another roll"),
                M("po-36-32", "Many like words"),
            ],
        },
        {
            "id": "po-dungeon", "title": "Old rags and cords",
            "intro": [D("po-taken", "Years later, in the siege, the princes take Jeremiah away. You follow at a distance to the court of the prison.")],
            "event": [
                S("po-38-6", f"{JR} 38:6"),
                R("po-38-10", f"{JR} 38:10-11", "The king commanded Ebedmelech the Ethiopian to take thirty men and take up Jeremiah out of the dungeon before he died. Ebedmelech took old cast clouts and old rotten rags out of the house of the king, and let them down by cords into the dungeon."),
                D("po-rags", "Ebedmelech sends you running for more rags from the storeroom. You bring an armful."),
                S("po-38-12", f"{JR} 38:12"),
                R("po-38-13", f"{JR} 38:13", "So they drew up Jeremiah with cords and took him up out of the dungeon, and Jeremiah remained in the court of the prison."),
            ],
            "beats": [
                B("po-mire", "near pit", ["po-38-6"], "Creep to the edge of the dungeon."),
                B("po-ethiopian", "watch", ["po-38-10"], "Watch the man who comes with cords."),
                B("po-armful", "near ebedmelech", ["po-rags", "po-38-12"], "Bring the rags to Ebedmelech."),
                B("po-up", "ask", ["po-38-13"], ask=("How did they draw Jeremiah up?", [
                    opt("With cords, and old rags under his armholes", "po-38-12"), opt("With a ladder"), opt("He climbed out himself")])),
            ],
            "marks": [
                M("po-38-6", "Jeremiah sunk in the mire"),
                M("po-38-10", "Ebedmelech the Ethiopian"),
                M("po-38-12", "Old cast clouts and rotten rags"),
            ],
        },
    ],
    "retell": {
        "teller": "The old scribe's helper", "listener": "A child",
        "intro": [D("rt-po", "The old helper still grinds ink every morning. She tells it to a child learning letters, who tells it back.")],
        "cards": [
            pick("c-po-marred", "What did the potter do when the vessel was marred?", "He did not throw the clay away.",
                 opt("He made it again another vessel", "po-18-4"), opt("He broke the wheel"), opt("He sold it anyway")),
            pick("c-po-wrote", "Who wrote down Jeremiah's words?", "A scribe.",
                 opt("Baruch the son of Neriah", "po-36-4"), opt("Shaphan"), opt("The king")),
            order("c-po-order", "Put these in order.", "From the wheel to the dungeon.",
                  ("The vessel is marred on the wheel", "po-18-4"), ("Baruch writes the roll", "po-36-4"),
                  ("The king cuts it and burns it", "po-36-23"), ("Another roll, with many like words", "po-36-32"),
                  ("Jeremiah is drawn up with cords", "po-38-13")),
            pick("c-po-fire", "Where did the king burn the roll?", "In the winterhouse.",
                 opt("In the fire on the hearth before him", "po-36-22"), opt("In the temple"), opt("Outside the gate")),
            pick("c-po-ebed", "Who drew Jeremiah out of the dungeon?", "From the king's house.",
                 opt("Ebedmelech the Ethiopian", "po-38-10"), opt("Baruch"), opt("The princes")),
        ],
    },
}

jeremiah = {"id": "jeremiah", "kind": "person", "figure": "man", "x": 420, "y": 330}
baruch = {"id": "baruch", "kind": "person", "figure": "man", "x": 480, "y": 340, "carry": "scroll"}

look = {
    "player": "child",
    "spots": {"wheel": {"x": 560, "y": 380}, "pit": {"x": 480, "y": 380}},
    "scenes": {
        "po-wheel": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 500},
                     "props": [{"id": "wheel", "kind": "wheel", "x": 560, "y": 380}, {"id": "kiln", "kind": "kiln", "x": 720, "y": 360}, {"id": "jars", "kind": "jars", "x": 700, "y": 440, "n": 5}],
                     "actors": [jeremiah, baruch, {"id": "potter", "kind": "person", "figure": "man", "x": 600, "y": 370}]},
        "po-roll": {"mode": "land", "biome": "courtyard", "light": "evening", "player": {"x": 200, "y": 500},
                    "props": [{"id": "desk", "kind": "desk", "x": 300, "y": 420}, {"id": "hearth", "kind": "hearth", "x": 640, "y": 380}, {"id": "throne", "kind": "throne", "x": 720, "y": 320}],
                    "actors": [{**baruch, "x": 320, "y": 400}, {"id": "king", "kind": "person", "figure": "man", "x": 720, "y": 330}]
                    + [{"id": f"pr{i}", "kind": "person", "figure": "man", "x": 560 + i * 40, "y": 300} for i in range(3)]},
        "po-again": {"mode": "land", "biome": "courtyard", "light": "night", "player": {"x": 300, "y": 480},
                     "props": [{"id": "desk", "kind": "desk", "x": 480, "y": 420, "scrolls": 3}, {"id": "lamp", "kind": "lamp", "x": 400, "y": 420}],
                     "actors": [{**baruch, "x": 500, "y": 400}, {**jeremiah, "x": 560, "y": 400}]},
        "po-dungeon": {"mode": "land", "biome": "courtyard", "player": {"x": 200, "y": 520},
                       "props": [{"id": "pit", "kind": "pit", "x": 480, "y": 400, "r": 50}, {"id": "prison", "kind": "prison", "x": 760, "y": 300}],
                       "actors": [{"id": f"pri{i}", "kind": "person", "figure": "man", "x": 580 + i * 40, "y": 420} for i in range(3)]},
    },
    "cues": {
        "po-18-4": {"props": {"id": "wheel", "kind": "wheel", "x": 560, "y": 380, "marred": True}},
        "po-18-6": {"props": {"id": "wheel", "kind": "wheel", "x": 560, "y": 380, "marred": False}},
        "po-36-21": {"add": {"id": "jehudi", "kind": "person", "figure": "man", "x": 600, "y": 380, "carry": "scroll"}},
        "po-36-23": {"set": {"jehudi": {"carry": None}}, "effects": {"smoke": {"x": 640, "y": 340}}},
        "po-38-6": {"effects": {"dim": 0.15}},
        "po-38-10": {"add": {"id": "ebedmelech", "kind": "person", "figure": "man", "x": 760, "y": 470}},
        "po-38-12": {"set": {"ebedmelech": {"x": 520, "y": 400}}},
        "po-38-13": {"effects": {"dim": False}, "add": {"id": "jeremiah", "kind": "person", "figure": "man", "x": 440, "y": 380}},
    },
    "lineSounds": {"po-36-23": "flaming_sword_whoosh", "po-36-4": "parchment_turn"},
    "loops": {"land": [["soft_ambient_garden", 0.1]]},
    "intro": ["You grind ink and trim pens for Baruch, the scribe of the prophet Jeremiah. Carry clay, copy lines, and run when you are sent."],
}

if __name__ == "__main__":
    build(chapter, look)
