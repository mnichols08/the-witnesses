"""Chapter 53: The Foundation (Ezra 1:1-5, 3:10-13, 4:4-5, 6:14-16). A returning child.

The child walks home from Babylon with the first company and hears the
foundation laid with weeping and shouting at once. Ezra 2:2, 3:6 and
4:10 are disputed and are not part of the chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

EZ = "Ezra"

chapter = {
    "id": "53-the-foundation", "number": 53, "title": "The Foundation", "witness": "A returning child",
    "passages": [f"{EZ} 1:1-5", f"{EZ} 3:10-13", f"{EZ} 4:4-5", f"{EZ} 6:14-16"],
    "words": [
        W("כּוֹרֶשׁ", "Koresh", "Cyrus", f"{EZ} 1:1"),
        W("יִסְּדוּ", "yissedu", "they laid the foundation", f"{EZ} 3:10"),
        W("בְּכִי", "bekhi", "weeping", f"{EZ} 3:13"),
    ],
    "scenes": [
        {
            "id": "fd-decree", "title": "Who is there among you?",
            "intro": [D("fd-you", "You were born in Babylon. Your grandmother talks about Jerusalem as if she could see it. Today a herald reads a decree in the street.")],
            "tasks": [T("t-fd-pack", "pack", "You pack the family's bowls into a basket, wrapped in straw.")],
            "event": [
                S("fd-1-1", f"{EZ} 1:1"),
                S("fd-1-2", f"{EZ} 1:2"),
                R("fd-1-3", f"{EZ} 1:3-4", "Who is there among you of all his people? His God be with him, and let him go up to Jerusalem, which is in Judah, and build the house of the LORD God of Israel. And whosoever remaineth, let the men of his place help him with silver, gold, goods and beasts, beside the freewill offering for the house of God."),
                R("fd-1-5", f"{EZ} 1:5", "Then rose up the chief of the fathers of Judah and Benjamin, the priests and the Levites, with all them whose spirit God had raised, to go up to build the house of the LORD which is in Jerusalem."),
            ],
            "beats": [
                B("fd-herald", "near herald", ["fd-1-1", "fd-1-2"], "Go and listen to the herald."),
                B("fd-who", "watch", ["fd-1-3"], "Listen."),
                B("fd-rose", "ask", ["fd-1-5"], ask=("Who rose up to go?", [
                    opt("All them whose spirit God had raised", "fd-1-5"), opt("Only the king's soldiers"), opt("No one")])),
            ],
            "marks": [
                M("fd-1-1", "The LORD stirred up the spirit of Cyrus"),
                M("fd-1-2", "He hath charged me to build him an house"),
                M("fd-1-5", "Whose spirit God had raised"),
            ],
        },
        {
            "id": "fd-stones", "title": "Weeping and shouting",
            "intro": [D("fd-ruins", "After the long road, Jerusalem. Your grandmother stops and does not move for a long time. It is mostly stones.")],
            "tasks": [T("t-fd-carry", "carry stones", "You carry stones from the rubble to the builders, one at a time.")],
            "event": [
                R("fd-3-10", f"{EZ} 3:10", "When the builders laid the foundation of the temple of the LORD, they set the priests in their apparel with trumpets, and the Levites the sons of Asaph with cymbals, to praise the LORD after the ordinance of David king of Israel."),
                S("fd-3-11", f"{EZ} 3:11"),
                S("fd-3-12", f"{EZ} 3:12"),
                S("fd-3-13", f"{EZ} 3:13"),
            ],
            "beats": [
                B("fd-lay", "near builders", ["fd-3-10"], "Carry a stone to the builders."),
                B("fd-sang", "watch", ["fd-3-11"], "Stand with the people."),
                B("fd-two", "ask", ["fd-3-12", "fd-3-13"], ask=("The old men who had seen the first house: what did they do?", [
                    opt("Wept with a loud voice", "fd-3-12"), opt("Shouted for joy"), opt("Went back to Babylon")])),
            ],
            "marks": [
                M("fd-3-11", "His mercy endureth for ever"),
                M("fd-3-12", "Many wept with a loud voice"),
                M("fd-3-13", "Could not discern the noise of the shout of joy"),
            ],
        },
        {
            "id": "fd-wait", "title": "Weakened hands",
            "intro": [D("fd-years", "The work stops. The people of the land write letters and hire counsellors against it. Years go by with the foundation bare.")],
            "tasks": [T("t-fd-farm", "work fields", "You work the fields outside the city instead, year after year.")],
            "event": [
                R("fd-4-4", f"{EZ} 4:4-5", "The people of the land weakened the hands of the people of Judah and troubled them in building, and hired counsellors against them to frustrate their purpose, all the days of Cyrus king of Persia, even until the reign of Darius."),
            ],
            "beats": [B("fd-stopped", "rest", ["fd-4-4"], "Let the years pass.")],
            "marks": [M("fd-4-4", "Weakened the hands of the people")],
        },
        {
            "id": "fd-finished", "title": "The house was finished",
            "intro": [D("fd-again", "Two prophets, Haggai and Zechariah, tell everyone to build again. You are grown, and you carry stones again.")],
            "tasks": [T("t-fd-carry2", "carry stones", "You carry a stone on your shoulder up the steps of the house.")],
            "event": [
                R("fd-6-14", f"{EZ} 6:14", "The elders of the Jews builded, and they prospered through the prophesying of Haggai the prophet and Zechariah, and they finished it according to the commandment of the God of Israel, and of Cyrus, Darius and Artaxerxes."),
                S("fd-6-15", f"{EZ} 6:15"),
                R("fd-6-16", f"{EZ} 6:16", "The children of Israel, the priests, the Levites and the rest of the children of the captivity kept the dedication of this house of God with joy."),
            ],
            "beats": [
                B("fd-build", "near temple", ["fd-6-14"], "Carry your stone to the house."),
                B("fd-done", "ask", ["fd-6-15", "fd-6-16"], ask=("How was the dedication of the house kept?", [
                    opt("With joy", "fd-6-16"), opt("With weeping"), opt("In silence")])),
            ],
            "marks": [
                M("fd-6-14", "Through the prophesying of Haggai and Zechariah"),
                M("fd-6-15", "The month Adar, the sixth year of Darius"),
                M("fd-6-16", "Kept the dedication with joy"),
            ],
        },
    ],
    "retell": {
        "teller": "The one who came home", "listener": "A child",
        "intro": [D("rt-fd", "On the temple steps, the one who came home from Babylon as a child tells it, and the listener tells it back.")],
        "cards": [
            pick("c-fd-cyrus", "Who made the decree that the people could go home?", "King of Persia.",
                 opt("Cyrus", "fd-1-1"), opt("Nebuchadnezzar"), opt("Pharaoh")),
            pick("c-fd-sound", "What sound was heard when the foundation was laid?", "Two at once.",
                 opt("Weeping and shouting, so the noise could not be told apart", "fd-3-13"), opt("Only silence"), opt("Only trumpets")),
            pick("c-fd-old", "Why did the old men weep?", "They had seen something before.",
                 opt("They had seen the first house", "fd-3-12"), opt("They were tired"), opt("They missed Babylon")),
            order("c-fd-order", "Put these in order.", "From the decree to the dedication.",
                  ("Cyrus makes a proclamation", "fd-1-1"), ("The chief of the fathers rise up to go", "fd-1-5"),
                  ("The foundation is laid", "fd-3-10"), ("The work is frustrated for years", "fd-4-4"),
                  ("The house is finished in Adar", "fd-6-15")),
            pick("c-fd-mercy", "What did they sing at the foundation?", "For ever.",
                 opt("For he is good, for his mercy endureth for ever", "fd-3-11"), opt("Babylon has fallen"), opt("Cyrus is king")),
        ],
    },
}

look = {
    "player": "child",
    "spots": {"herald": {"x": 600, "y": 360}, "builders": {"x": 480, "y": 330}, "temple": {"x": 480, "y": 330}},
    "scenes": {
        "fd-decree": {"mode": "land", "biome": "riverbank", "riverY": 480, "player": {"x": 200, "y": 420},
                      "props": [{"id": f"h{i}", "kind": "stonehouse", "x": 160 + i * 240, "y": 230} for i in range(4)],
                      "actors": [{"id": "herald", "kind": "person", "figure": "man", "x": 600, "y": 360, "carry": "scroll"}, {"id": "granny", "kind": "person", "figure": "woman", "x": 260, "y": 400}]},
        "fd-stones": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 500},
                      "props": [{"id": "rubble", "kind": "stones", "x": 260, "y": 470, "n": 12}, {"id": "found", "kind": "temple", "x": 480, "y": 300, "stage": 0}],
                      "actors": [{"id": "granny", "kind": "person", "figure": "woman", "x": 300, "y": 440}]
                      + [{"id": f"pr{i}", "kind": "person", "figure": "man", "x": 360 + i * 50, "y": 340, "carry": ["trumpet", "harp"][i % 2]} for i in range(6)]
                      + [{"id": f"old{i}", "kind": "person", "figure": "man", "x": 680 + i * 40, "y": 420} for i in range(3)]},
        "fd-wait": {"mode": "land", "biome": "grain", "player": {"x": 300, "y": 480},
                    "props": [{"id": "found", "kind": "temple", "x": 640, "y": 260, "stage": 0}, {"id": "sheaves", "kind": "sheaves", "x": 300, "y": 400, "n": 4}]},
        "fd-finished": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 500},
                        "props": [{"id": "temple", "kind": "temple", "x": 480, "y": 280, "stage": 2}],
                        "actors": [{"id": f"b{i}", "kind": "person", "figure": "man", "x": 320 + i * 70, "y": 380, "carry": "stone"} for i in range(5)]},
    },
    "cues": {
        "fd-1-5": {"add": [{"id": f"go{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 400 + i * 50, "y": 420, "carry": "sack"} for i in range(6)]},
        "fd-3-10": {"props": {"id": "found", "kind": "temple", "x": 480, "y": 300, "stage": 1}},
        "fd-6-15": {"props": {"id": "temple", "kind": "temple", "x": 480, "y": 280, "stage": 3}},
        "fd-6-16": {"add": [{"id": f"c{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 180 + (i * 83) % 600, "y": 440 + (i * 31) % 100} for i in range(10)]},
    },
    "lineSounds": {"fd-3-13": "land_rising"},
    "loops": {"land": [["soft_wind_over_waters", 0.1]]},
    "intro": ["You were born in Babylon. Pack your family's things, walk the long road home, and carry stones for the house of the LORD."],
}

if __name__ == "__main__":
    build(chapter, look)
