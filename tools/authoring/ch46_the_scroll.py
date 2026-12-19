"""Chapter 46: The Scroll (2 Kings 22:1-13, 23:1-4, 23:21-23, in parts). A temple repair worker's child.

The child is among the workmen mending the house of the LORD when the
book of the law is found. The reform (2 Kings 23:4-20) is summed up in
one retelling.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

K = "2 Kings"

chapter = {
    "id": "46-the-scroll", "number": 46, "title": "The Scroll", "witness": "A temple repair worker's child",
    "passages": [f"{K} 22:1-6", f"{K} 22:8", f"{K} 22:10-11", f"{K} 22:13", f"{K} 23:1-4", f"{K} 23:21-23"],
    "words": [
        W("יֹאשִׁיָּהוּ", "Yoshiyahu", "Josiah", f"{K} 22:1"),
        W("סֵפֶר הַתּוֹרָה", "sefer ha-torah", "the book of the law", f"{K} 22:8"),
        W("וַיִּקְרָאֵהוּ", "vayikra'ehu", "and he read it", f"{K} 22:10"),
    ],
    "scenes": [
        {
            "id": "sc-repair", "title": "The breaches of the house",
            "intro": [D("sc-you", "Your father is a mason. The king has ordered the house of the LORD repaired, and you go with him every day to fetch and carry.")],
            "tasks": [
                T("t-sc-stone", "carry stone", "You carry a hewn stone to a crack in the wall."),
                T("t-sc-tools", "sort tools", "You sort the chisels by size on a cloth."),
            ],
            "event": [
                S("sc-22-1", f"{K} 22:1"),
                S("sc-22-2", f"{K} 22:2"),
                R("sc-22-3", f"{K} 22:3-6", "In the eighteenth year of king Josiah, the king sent Shaphan the scribe to the house of the LORD, to Hilkiah the high priest, that the silver brought in might be given to the doers of the work, to carpenters, builders and masons, to buy timber and hewn stone to repair the house."),
                D("sc-find", "In a back room, behind rubble, your father's hand finds something wrapped in old cloth. He calls for the priest."),
                S("sc-22-8", f"{K} 22:8"),
            ],
            "beats": [
                B("sc-young", "watch", ["sc-22-1", "sc-22-2"], "Watch the young king pass in the court."),
                B("sc-money", "near masons", ["sc-22-3"], "Carry stone to the masons."),
                B("sc-found", "near room", ["sc-find", "sc-22-8"], "Clear rubble from the back room."),
            ],
            "marks": [
                M("sc-22-1", "Eight years old when he began to reign"),
                M("sc-22-2", "Turned not aside to the right hand or to the left"),
                M("sc-22-8", "I have found the book of the law"),
            ],
        },
        {
            "id": "sc-read", "title": "He rent his clothes",
            "intro": [D("sc-palace", "Shaphan carries the scroll to the king. You run beside him to the palace door.")],
            "event": [
                R("sc-22-10", f"{K} 22:10", "Shaphan the scribe shewed the king, saying, Hilkiah the priest hath delivered me a book. And Shaphan read it before the king."),
                S("sc-22-11", f"{K} 22:11"),
                R("sc-22-13", f"{K} 22:13", "The king told them to go and enquire of the LORD concerning the words of this book, for great is the wrath of the LORD, because our fathers have not hearkened unto the words of this book."),
            ],
            "beats": [
                B("sc-door", "near door", ["sc-22-10"], "Run with Shaphan to the palace."),
                B("sc-rent", "ask", ["sc-22-11"], ask=("When the king heard the words of the book, what did he do?", [
                    opt("He rent his clothes", "sc-22-11"), opt("He burned the book"), opt("He laughed")])),
                B("sc-enquire", "watch", ["sc-22-13"], "Watch the king."),
            ],
            "marks": [
                M("sc-22-10", "Shaphan read it before the king"),
                M("sc-22-11", "He rent his clothes"),
            ],
        },
        {
            "id": "sc-covenant", "title": "By a pillar",
            "intro": [D("sc-gather", "The king calls everyone to the house of the LORD, small and great. You stand on a step to see.")],
            "event": [
                R("sc-23-1", f"{K} 23:1-2", "The king gathered all the elders of Judah and Jerusalem and went up into the house of the LORD with all the people, both small and great, and he read in their ears all the words of the book of the covenant which was found in the house of the LORD."),
                R("sc-23-3", f"{K} 23:3", "The king stood by a pillar and made a covenant before the LORD, to walk after the LORD and keep his commandments with all their heart and all their soul. And all the people stood to the covenant."),
                R("sc-23-4", f"{K} 23:4", "The king commanded that all the vessels made for Baal and for the grove and for all the host of heaven be brought forth out of the temple, and he burned them without Jerusalem in the fields of Kidron."),
            ],
            "beats": [
                B("sc-all", "near pillar", ["sc-23-1"], "Find a place near the pillar."),
                B("sc-stood", "ask", ["sc-23-3"], ask=("Who stood to the covenant?", [
                    opt("All the people", "sc-23-3"), opt("Only the priests"), opt("Only the king")])),
                B("sc-burn", "watch", ["sc-23-4"], "Watch the vessels carried out."),
            ],
            "marks": [
                M("sc-23-1", "Both small and great"),
                M("sc-23-3", "The king stood by a pillar"),
            ],
        },
        {
            "id": "sc-passover", "title": "Such a passover",
            "intro": [D("sc-spring", "In spring the king commands a passover, as it is written in the book. The whole city fills with lambs and fires.")],
            "tasks": [T("t-sc-herbs", "gather herbs", "You gather bitter herbs, the way the book says.")],
            "event": [
                S("sc-23-21", f"{K} 23:21"),
                S("sc-23-22", f"{K} 23:22"),
                R("sc-23-23", f"{K} 23:23", "In the eighteenth year of king Josiah, this passover was holden to the LORD in Jerusalem."),
            ],
            "beats": [
                B("sc-keep", "watch", ["sc-23-21"], "Listen to the king's command."),
                B("sc-such", "ask", ["sc-23-22", "sc-23-23"], ask=("What does the text say about this passover?", [
                    opt("There was not holden such a passover since the days of the judges", "sc-23-22"), opt("It was small and quiet"), opt("It was the first ever")])),
            ],
            "marks": [
                M("sc-23-21", "As it is written in the book of this covenant"),
                M("sc-23-22", "There was not holden such a passover"),
            ],
        },
    ],
    "retell": {
        "teller": "The old mason", "listener": "A child",
        "intro": [D("rt-sc", "The old mason touches the stone he set in the temple wall as a child, and tells it. The child tells it back.")],
        "cards": [
            pick("c-sc-age", "How old was Josiah when he began to reign?", "Very young.",
                 opt("Eight years old", "sc-22-1"), opt("Eighteen"), opt("Thirty")),
            pick("c-sc-found", "What did Hilkiah find in the house of the LORD?", "Behind the rubble.",
                 opt("The book of the law", "sc-22-8"), opt("A chest of gold"), opt("The ark of the covenant")),
            order("c-sc-order", "Put these in order.", "From the repairs to the passover.",
                  ("Silver given to the masons and carpenters", "sc-22-3"), ("The book of the law is found", "sc-22-8"),
                  ("The king rends his clothes", "sc-22-11"), ("The king stands by a pillar", "sc-23-3"),
                  ("Such a passover", "sc-23-22")),
            pick("c-sc-reaction", "What did the king do when he heard the book read?", "His clothes.",
                 opt("He rent his clothes", "sc-22-11"), opt("He sang"), opt("He went to war")),
            pick("c-sc-who", "Who stood to the covenant?", "Small and great.",
                 opt("All the people", "sc-23-3"), opt("Only the elders"), opt("No one")),
        ],
    },
}

temple = {"id": "temple", "kind": "temple", "x": 480, "y": 240, "w": 300}

look = {
    "player": "child",
    "spots": {"masons": {"x": 640, "y": 360}, "room": {"x": 300, "y": 360}, "door": {"x": 480, "y": 330}, "pillar": {"x": 420, "y": 340}},
    "scenes": {
        "sc-repair": {"mode": "land", "biome": "courtyard", "player": {"x": 200, "y": 520},
                      "props": [temple, {"id": "rubble", "kind": "stones", "x": 300, "y": 380, "n": 10}, {"id": "tools", "kind": "desk", "x": 680, "y": 420, "scrolls": 0}],
                      "actors": [{"id": f"mason{i}", "kind": "person", "figure": "man", "x": 600 + i * 50, "y": 360, "carry": "stone"} for i in range(3)]
                      + [{"id": "father", "kind": "person", "figure": "man", "x": 320, "y": 360}]},
        "sc-read": {"mode": "land", "biome": "courtyard", "player": {"x": 200, "y": 520},
                    "props": [{"id": "palace", "kind": "palace", "x": 480, "y": 230, "w": 380}, {"id": "throne", "kind": "throne", "x": 480, "y": 320}],
                    "actors": [{"id": "josiah", "kind": "person", "figure": "man", "x": 480, "y": 330}, {"id": "shaphan", "kind": "person", "figure": "man", "x": 300, "y": 460, "carry": "scroll"}]},
        "sc-covenant": {"mode": "land", "biome": "courtyard", "player": {"x": 200, "y": 520},
                        "props": [temple, {"id": "pillar", "kind": "stones", "x": 420, "y": 330, "pillar": True}],
                        "actors": [{"id": "josiah", "kind": "person", "figure": "man", "x": 450, "y": 340, "carry": "scroll"}]
                        + [{"id": f"c{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 160 + (i * 83) % 680, "y": 420 + (i * 31) % 120} for i in range(14)]},
        "sc-passover": {"mode": "land", "biome": "city", "light": "evening", "player": {"x": 200, "y": 520},
                        "props": [{"id": f"h{i}", "kind": "stonehouse", "x": 160 + i * 220, "y": 230, "lit": True} for i in range(4)]
                        + [{"id": "fire", "kind": "hearth", "x": 480, "y": 420}, {"id": "table", "kind": "table", "x": 640, "y": 440, "set": True}],
                        "actors": [{"id": f"f{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 380 + i * 50, "y": 470} for i in range(6)],
                        "herd": [["lamb", 4]], "herdArea": {"x": 120, "y": 400, "w": 200, "h": 100}},
    },
    "cues": {
        "sc-22-1": {"add": {"id": "josiah", "kind": "person", "figure": "man", "x": 820, "y": 480}},
        "sc-22-2": {"set": {"josiah": {"x": 1020}}},
        "sc-22-8": {"add": {"id": "hilkiah", "kind": "person", "figure": "man", "x": 340, "y": 350, "carry": "scroll"}},
        "sc-22-10": {"set": {"shaphan": {"x": 440, "y": 360}}},
        "sc-22-11": {"effects": {"dim": 0.2}},
        "sc-23-4": {"effects": {"smoke": {"x": 880, "y": 300}}},
    },
    "lineSounds": {"sc-22-8": "parchment_turn", "sc-22-10": "parchment_turn"},
    "loops": {"land": [["soft_ambient_garden", 0.1]]},
    "intro": ["You are a mason's child. Carry stone and sort tools for the men repairing the house of the LORD in King Josiah's day."],
}

if __name__ == "__main__":
    build(chapter, look)
