"""Chapter 42: The Jordan (2 Kings 5:1-19). A chariot driver's boy in Naaman's household.

The boy holds the horses on the long road from Damascus and at the
Jordan. The little maid from Israel speaks in the text's own words.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

K = "2 Kings"

chapter = {
    "id": "42-the-jordan", "number": 42, "title": "The Jordan", "witness": "A chariot driver for Naaman",
    "passages": [f"{K} 5:1-19"],
    "words": [
        W("צָרַעַת", "tzara'at", "leprosy; a skin disease", f"{K} 5:1"),
        W("יַרְדֵּן", "Yarden", "Jordan", f"{K} 5:10"),
        W("שֶׁבַע פְּעָמִים", "sheva pe'amim", "seven times", f"{K} 5:10"),
    ],
    "scenes": [
        {
            "id": "jd-damascus", "title": "A little maid",
            "intro": [D("jd-you", "You drive for Naaman, captain of the host of the king of Syria. You groom his horses and polish his chariot.")],
            "tasks": [
                T("t-jd-groom", "groom horses", "You brush the dust out of the horses' coats in long strokes."),
                T("t-jd-polish", "polish chariot", "You rub the chariot's brass until you can see yourself in it."),
            ],
            "event": [
                S("jd-5-1", f"{K} 5:1"),
                R("jd-5-2", f"{K} 5:2", "The Syrians had brought away captive out of the land of Israel a little maid, and she waited on Naaman's wife."),
                S("jd-5-3", f"{K} 5:3"),
                R("jd-5-4", f"{K} 5:4-7", "Naaman told his lord, and the king of Syria sent a letter to the king of Israel, and Naaman took ten talents of silver, six thousand pieces of gold and ten changes of raiment. When the king of Israel read the letter he rent his clothes and said, am I God, to kill and to make alive, that this man doth send unto me to recover a man of his leprosy?"),
            ],
            "beats": [
                B("jd-captain", "watch", ["jd-5-1", "jd-5-2"], "Work in the yard of Naaman's house."),
                B("jd-maid", "near maid", ["jd-5-3"], "Carry water past the little maid from Israel."),
                B("jd-letter", "watch", ["jd-5-4"], "Make the chariot ready for a long journey."),
            ],
            "marks": [
                M("jd-5-1", "A mighty man in valour, but he was a leper"),
                M("jd-5-3", "Would God my lord were with the prophet"),
                M("jd-5-4", "Am I God, to kill and to make alive?"),
            ],
        },
        {
            "id": "jd-door", "title": "At Elisha's door",
            "intro": [D("jd-samaria", "In Israel, a message comes from a prophet named Elisha: send the man to me. You drive the horses to his door.")],
            "tasks": [T("t-jd-hold", "hold horses", "You hold the horses' heads. They stamp and want to go.")],
            "event": [
                R("jd-5-8", f"{K} 5:8", "When Elisha heard that the king had rent his clothes, he sent to him, saying, let him come now to me, and he shall know that there is a prophet in Israel."),
                S("jd-5-9", f"{K} 5:9"),
                S("jd-5-10", f"{K} 5:10"),
                R("jd-5-11", f"{K} 5:11", "Naaman was wroth and went away, and said, I thought, he will surely come out to me, and stand, and call on the name of the LORD his God, and strike his hand over the place, and recover the leper."),
                S("jd-5-12", f"{K} 5:12"),
                S("jd-5-13", f"{K} 5:13"),
            ],
            "beats": [
                B("jd-drive", "near door", ["jd-5-8", "jd-5-9"], "Drive the chariot to Elisha's door."),
                B("jd-wash", "ask", ["jd-5-10"], ask=("What does Elisha's messenger tell Naaman to do?", [
                    opt("Go and wash in Jordan seven times", "jd-5-10"), opt("Pay ten talents of silver"), opt("Go home and rest")])),
                B("jd-wroth", "watch", ["jd-5-11", "jd-5-12"], "Watch Naaman in the chariot."),
                B("jd-servants", "watch", ["jd-5-13"], "Listen to his servants."),
            ],
            "marks": [
                M("jd-5-9", "With his horses and with his chariot"),
                M("jd-5-10", "Wash in Jordan seven times"),
                M("jd-5-12", "Abana and Pharpar, rivers of Damascus"),
                M("jd-5-13", "Wash, and be clean"),
            ],
        },
        {
            "id": "jd-river", "title": "Seven times",
            "intro": [D("jd-bank", "You drive down to the Jordan. It is brown and slow and not very wide.")],
            "tasks": [T("t-jd-water", "water horses", "You lead the horses down to drink.")],
            "event": [
                S("jd-5-14", f"{K} 5:14"),
                R("jd-5-15", f"{K} 5:15", "He returned to the man of God with all his company and stood before him, and said, behold, now I know that there is no God in all the earth, but in Israel: take a blessing of thy servant."),
                R("jd-5-16", f"{K} 5:16", "Elisha said, as the LORD liveth, before whom I stand, I will receive none. He urged him, but he refused."),
                R("jd-5-17", f"{K} 5:17-19", "Naaman asked for two mules' burden of earth, for he would offer no more burnt offering to other gods but unto the LORD. Elisha said unto him, go in peace. So he departed from him a little way."),
            ],
            "beats": [
                B("jd-dip", "near river", ["jd-5-14"], "Drive down to the river's edge."),
                B("jd-flesh", "ask", ["jd-5-15"], ask=("After the seventh time, what was Naaman's flesh like?", [
                    opt("Like unto the flesh of a little child", "jd-5-14"), opt("The same as before"), opt("Like brass")])),
                B("jd-none", "near door", ["jd-5-16", "jd-5-17"], "Drive back to Elisha's house."),
            ],
            "marks": [
                M("jd-5-14", "He dipped himself seven times in Jordan"),
                M("jd-5-15", "No God in all the earth, but in Israel"),
                M("jd-5-16", "I will receive none"),
                M("jd-5-17", "Go in peace"),
            ],
        },
    ],
    "retell": {
        "teller": "The old chariot driver", "listener": "A child",
        "intro": [D("rt-jd", "The old driver, back in Damascus, tells it to a child, and the child tells it back.")],
        "cards": [
            pick("c-jd-maid", "Who told Naaman's wife about the prophet?", "Taken captive from Israel.",
                 opt("A little maid", "jd-5-3"), opt("The king of Syria"), opt("A soldier")),
            pick("c-jd-river", "Which river was Naaman told to wash in?", "Not Abana or Pharpar.",
                 opt("Jordan", "jd-5-10"), opt("Euphrates"), opt("Nile")),
            pick("c-jd-advice", "What did Naaman's servants say?", "A great thing, or a small one.",
                 opt("If he had bid thee do some great thing, wouldest thou not have done it?", "jd-5-13"), opt("Let us go home"), opt("Make Elisha come out")),
            order("c-jd-order", "Put these in order.", "From Damascus to Jordan.",
                  ("A little maid speaks of the prophet", "jd-5-3"), ("The king of Israel rends his clothes", "jd-5-4"),
                  ("A messenger says, wash seven times", "jd-5-10"), ("Naaman turns away in a rage", "jd-5-12"),
                  ("He dips seven times and is clean", "jd-5-14")),
            pick("c-jd-gift", "What did Elisha take from Naaman?", "He refused.",
                 opt("Nothing", "jd-5-16"), opt("Ten talents of silver"), opt("The chariot")),
        ],
    },
}

naaman = {"id": "naaman", "kind": "person", "figure": "man", "x": 480, "y": 330}
chariot = {"id": "chariot", "kind": "chariot", "x": 600, "y": 420}
horses = [{"id": f"horse{i}", "kind": "beast", "beast": "horse", "x": 520 - i * 60, "y": 430} for i in range(2)]

look = {
    "player": "child",
    "spots": {"maid": {"x": 320, "y": 300}, "door": {"x": 480, "y": 330}, "river": {"x": 480, "y": 440}},
    "scenes": {
        "jd-damascus": {"mode": "land", "biome": "courtyard", "player": {"x": 700, "y": 480},
                        "props": [{"id": "palace", "kind": "palace", "x": 480, "y": 220, "w": 400}, chariot] + horses,
                        "actors": [naaman, {"id": "maid", "kind": "person", "figure": "child", "x": 320, "y": 300}, {"id": "wife", "kind": "person", "figure": "woman", "x": 280, "y": 290}]},
        "jd-door": {"mode": "land", "biome": "city", "player": {"x": 860, "y": 500}, "tow": "chariot",
                    "props": [{"id": "house", "kind": "stonehouse", "x": 480, "y": 280}, {**chariot, "x": 900, "y": 500}],
                    "actors": [{"id": "messenger", "kind": "person", "figure": "man", "x": 440, "y": 320}]},
        "jd-river": {"mode": "land", "biome": "riverbank", "riverY": 440, "player": {"x": 300, "y": 360},
                     "props": [{"id": "house", "kind": "stonehouse", "x": 480, "y": 200}, {"id": "chariot", "kind": "chariot", "x": 260, "y": 380}],
                     "actors": [{**naaman, "x": 480, "y": 420}, {"id": "elisha", "kind": "person", "figure": "man", "x": 520, "y": 240}]},
    },
    "cues": {
        "jd-5-3": {"set": {"wife": {"x": 420, "y": 320}}},
        "jd-5-10": {"set": {"messenger": {"x": 520, "y": 400}}},
        "jd-5-12": {"set": {"messenger": {"x": 440, "y": 320}}},
        "jd-5-14": {"effects": {"presence": {"x": 480, "y": 460, "r": 50}}},
        "jd-5-15": {"effects": {"presence": False}, "set": {"naaman": {"x": 500, "y": 260}}},
    },
    "lineSounds": {"jd-5-14": "soft_water_creatures"},
    "loops": {"land": [["soft_ambient_garden", 0.12]]},
    "intro": ["You drive for Naaman, captain of the host of Syria. Groom the horses, polish the chariot, and drive where you are told."],
}

if __name__ == "__main__":
    build(chapter, look)
