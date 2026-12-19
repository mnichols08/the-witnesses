"""Chapter 52: Esther (Esther 1-9, in parts). A palace maid in Susa.

The maid is one of Esther's maidens, who fasted with her (Esther 4:16).
The book never names God, and the chapter does not either, except where
the codex notes it.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

ES = "Esther"

chapter = {
    "id": "52-esther", "number": 52, "title": "Esther", "witness": "A palace maid in Susa",
    "passages": [f"{ES} 1:10-12", f"{ES} 2:15-17", f"{ES} 3:5-6", f"{ES} 3:13", f"{ES} 4:13-16", f"{ES} 5:1-3",
                 f"{ES} 7:1-6", f"{ES} 7:10", f"{ES} 8:15-17", f"{ES} 9:20-22"],
    "notes": ["The book of Esther never names God, yet is read as a story of hidden providence. Jewish communities read the whole scroll aloud every year at the feast of Purim, and make noise each time Haman's name is read."],
    "words": [
        W("אֶסְתֵּר", "Ester", "Esther; her Hebrew name in the text is Hadassah, myrtle", f"{ES} 2:15"),
        W("צוּמוּ", "tzumu", "fast ye", f"{ES} 4:16"),
        W("שַׁרְבִיט", "sharvit", "sceptre", f"{ES} 5:2"),
    ],
    "scenes": [
        {
            "id": "eh-feast", "title": "The king's feast",
            "intro": [D("eh-you", "You are a maid in the palace at Shushan. The king has been feasting for seven days, and you have carried wine the whole time.")],
            "tasks": [
                T("t-eh-wine", "carry wine", "You carry a gold cup of wine through the garden court, very carefully."),
                T("t-eh-fold", "fold linen", "You fold white and blue hangings and stack them."),
            ],
            "event": [
                R("eh-1-10", f"{ES} 1:10-11", "On the seventh day, when the heart of the king was merry with wine, he commanded the seven chamberlains to bring Vashti the queen before the king with the crown royal, to shew the people and the princes her beauty."),
                S("eh-1-12", f"{ES} 1:12"),
                R("eh-2-15", f"{ES} 2:15-16", "When the turn of Esther, the daughter of Abihail the uncle of Mordecai, was come to go in unto the king, she required nothing but what Hegai the king's chamberlain appointed, and she obtained favour in the sight of all them that looked upon her."),
                S("eh-2-17", f"{ES} 2:17"),
            ],
            "beats": [
                B("eh-vashti", "watch", ["eh-1-10", "eh-1-12"], "Serve wine at the feast."),
                B("eh-turn", "near esther", ["eh-2-15"], "Go to the new young woman in the women's house."),
                B("eh-crown", "ask", ["eh-2-17"], ask=("What did the king do for Esther?", [
                    opt("Set the royal crown upon her head and made her queen", "eh-2-17"), opt("Sent her home"), opt("Gave her a house in the city")])),
            ],
            "marks": [
                M("eh-1-12", "The queen Vashti refused to come"),
                M("eh-2-17", "Made her queen instead of Vashti"),
            ],
        },
        {
            "id": "eh-plot", "title": "The decree",
            "intro": [D("eh-gate", "At the king's gate everyone bows when Haman passes. One man, Mordecai, never does.")],
            "tasks": [T("t-eh-message", "carry message", "You carry a message from the queen's rooms to the gate and back.")],
            "event": [
                S("eh-3-5", f"{ES} 3:5"),
                R("eh-3-6", f"{ES} 3:6", "He thought scorn to lay hands on Mordecai alone, for they had shewed him the people of Mordecai, and Haman sought to destroy all the Jews throughout the whole kingdom of Ahasuerus."),
                R("eh-3-13", f"{ES} 3:13", "Letters were sent by posts into all the king's provinces, to destroy all Jews, both young and old, little children and women, in one day, the thirteenth day of the twelfth month, which is the month Adar."),
                D("eh-sack", "Mordecai is at the gate in sackcloth. The queen sends you down with words and you bring his back."),
                R("eh-4-13", f"{ES} 4:13", "Mordecai sent back to Esther, think not with thyself that thou shalt escape in the king's house, more than all the Jews."),
                S("eh-4-14", f"{ES} 4:14"),
                R("eh-4-15", f"{ES} 4:15", "Then Esther bade them return Mordecai this answer,"),
                S("eh-4-16", f"{ES} 4:16"),
            ],
            "beats": [
                B("eh-bowed", "near gate", ["eh-3-5", "eh-3-6"], "Carry the queen's message to the gate."),
                B("eh-letters", "watch", ["eh-3-13"], "Watch the posts ride out."),
                B("eh-run", "near mordecai", ["eh-sack", "eh-4-13"], "Run down to Mordecai at the gate."),
                B("eh-time", "ask", ["eh-4-14"], ask=("What does Mordecai ask about Esther?", [
                    opt("Who knoweth whether thou art come to the kingdom for such a time as this?", "eh-4-14"), opt("Why have you forgotten us?"), opt("When will you leave the palace?")])),
                B("eh-fast", "watch", ["eh-4-15", "eh-4-16"], "Carry back the queen's answer."),
            ],
            "marks": [
                M("eh-3-5", "Mordecai bowed not"),
                M("eh-3-13", "The thirteenth day of the month Adar"),
                M("eh-4-14", "For such a time as this"),
                M("eh-4-16", "If I perish, I perish"),
            ],
        },
        {
            "id": "eh-sceptre", "title": "The golden sceptre",
            "intro": [D("eh-third", "Three days. You fast with the queen and the other maidens. On the third day she puts on her royal apparel.")],
            "tasks": [T("t-eh-dress", "help dress", "You fasten the queen's royal robe with shaking fingers.")],
            "event": [
                R("eh-5-1", f"{ES} 5:1-2", "On the third day Esther stood in the inner court of the king's house. When the king saw Esther the queen standing in the court, she obtained favour in his sight, and the king held out to Esther the golden sceptre that was in his hand. Esther drew near and touched the top of the sceptre."),
                S("eh-5-3", f"{ES} 5:3"),
            ],
            "beats": [
                B("eh-court", "near court", ["eh-5-1"], "Walk behind the queen to the inner court."),
                B("eh-half", "ask", ["eh-5-3"], ask=("What did the king offer Esther?", [
                    opt("It shall be even given thee to the half of the kingdom", "eh-5-3"), opt("A new palace"), opt("Nothing")])),
            ],
            "marks": [
                M("eh-5-1", "She touched the top of the sceptre"),
                M("eh-5-3", "To the half of the kingdom"),
            ],
        },
        {
            "id": "eh-banquet", "title": "The second banquet",
            "intro": [D("eh-wait", "You carry dishes to the queen's banquet for the king and Haman, for the second time.")],
            "tasks": [T("t-eh-serve", "serve", "You set a dish before the king and step back against the wall.")],
            "event": [
                R("eh-7-1", f"{ES} 7:1-2", "The king and Haman came to banquet with Esther the queen, and the king said again on the second day at the banquet of wine, what is thy petition, queen Esther? It shall be granted thee."),
                S("eh-7-3", f"{ES} 7:3"),
                R("eh-7-4", f"{ES} 7:4", "For we are sold, I and my people, to be destroyed, to be slain, and to perish."),
                S("eh-7-5", f"{ES} 7:5"),
                S("eh-7-6", f"{ES} 7:6"),
                R("eh-7-10", f"{ES} 7:10", "So they hanged Haman on the gallows that he had prepared for Mordecai. Then was the king's wrath pacified."),
            ],
            "beats": [
                B("eh-petition", "watch", ["eh-7-1", "eh-7-3", "eh-7-4"], "Stand against the wall and listen."),
                B("eh-who", "ask", ["eh-7-5", "eh-7-6"], ask=("The king asks who has done this. Whom does Esther name?", [
                    opt("This wicked Haman", "eh-7-6"), opt("Mordecai"), opt("The king's chamberlains")])),
                B("eh-pacified", "watch", ["eh-7-10"], "Watch."),
            ],
            "marks": [
                M("eh-7-3", "Let my life be given me at my petition"),
                M("eh-7-6", "The adversary and enemy is this wicked Haman"),
            ],
        },
        {
            "id": "eh-light", "title": "Light, and gladness",
            "intro": [D("eh-streets", "The decree is turned around. You go out into the streets of Shushan, and everyone is out.")],
            "tasks": [T("t-eh-gifts", "carry gifts", "You carry a basket of food to a neighbour's door, as everyone is doing.")],
            "event": [
                R("eh-8-15", f"{ES} 8:15", "Mordecai went out from the presence of the king in royal apparel of blue and white, with a great crown of gold, and the city of Shushan rejoiced and was glad."),
                S("eh-8-16", f"{ES} 8:16"),
                R("eh-8-17", f"{ES} 8:17", "In every province and city where the king's decree came, the Jews had joy and gladness, a feast and a good day."),
                R("eh-9-20", f"{ES} 9:20-22", "Mordecai wrote these things and sent letters to all the Jews, to keep the fourteenth and fifteenth days of the month Adar yearly, as the days wherein they rested from their enemies, when sorrow was turned to joy and mourning into a good day, days of feasting and joy, and of sending portions one to another, and gifts to the poor."),
            ],
            "beats": [
                B("eh-apparel", "near mordecai", ["eh-8-15"], "Go to the gate to see Mordecai come out."),
                B("eh-gladness", "watch", ["eh-8-16", "eh-8-17"], "Walk through the streets."),
                B("eh-keep", "ask", ["eh-9-20"], ask=("What were the people to send in these days each year?", [
                    opt("Portions one to another, and gifts to the poor", "eh-9-20"), opt("Taxes to the king"), opt("Nothing; only fast")])),
            ],
            "marks": [
                M("eh-8-16", "Light, and gladness, and joy, and honour"),
                M("eh-9-20", "Sorrow turned to joy"),
            ],
        },
    ],
    "retell": {
        "teller": "The old maid of Shushan", "listener": "A child",
        "intro": [D("rt-eh", "On the fourteenth of Adar, the old maid who fasted with Esther tells it, and the child tells it back with a rattle every time Haman is named.")],
        "cards": [
            pick("c-eh-why", "Why was Haman full of wrath?", "At the gate.",
                 opt("Mordecai bowed not, nor did him reverence", "eh-3-5"), opt("The king forgot him"), opt("Esther insulted him")),
            pick("c-eh-time", "What did Mordecai ask Esther?", "Such a time.",
                 opt("Who knoweth whether thou art come to the kingdom for such a time as this?", "eh-4-14"), opt("Have you forgotten your people?"), opt("Will you flee?")),
            pick("c-eh-fast", "How long did Esther ask everyone to fast?", "Night or day.",
                 opt("Three days, night or day", "eh-4-16"), opt("Seven days"), opt("Forty days")),
            order("c-eh-order", "Put these in order.", "From the feast to the gladness.",
                  ("Vashti refuses to come", "eh-1-12"), ("Esther is made queen", "eh-2-17"),
                  ("Letters sent for the month Adar", "eh-3-13"), ("The king holds out the golden sceptre", "eh-5-1"),
                  ("Light, and gladness, and joy", "eh-8-16")),
            pick("c-eh-name", "Whom did Esther name as the adversary?", "At the second banquet.",
                 opt("This wicked Haman", "eh-7-6"), opt("The king himself"), opt("Vashti")),
        ],
    },
}

palace = {"id": "palace", "kind": "palace", "x": 480, "y": 230, "w": 440}
esther = {"id": "esther", "kind": "person", "figure": "woman", "x": 300, "y": 330}
maids = [{"id": f"maid{i}", "kind": "person", "figure": "woman", "x": 200 + i * 40, "y": 360} for i in range(3)]

look = {
    "player": "child",
    "spots": {"gate": {"x": 480, "y": 330}, "court": {"x": 480, "y": 340}},
    "scenes": {
        "eh-feast": {"mode": "land", "biome": "courtyard", "player": {"x": 200, "y": 500},
                     "props": [palace, {"id": "table", "kind": "table", "x": 480, "y": 400, "w": 300, "set": True}, {"id": "palm", "kind": "palm", "x": 820, "y": 380}],
                     "actors": [{"id": "king", "kind": "person", "figure": "man", "x": 480, "y": 360}]
                     + [{"id": f"guest{i}", "kind": "person", "figure": "man", "x": 360 + i * 60, "y": 430} for i in range(5)]},
        "eh-plot": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 500},
                    "props": [{"id": "gate", "kind": "gate", "x": 480, "y": 280}],
                    "actors": [{"id": "mordecai", "kind": "person", "figure": "man", "x": 420, "y": 330}, {"id": "haman", "kind": "person", "figure": "man", "x": 760, "y": 400}]
                    + [{"id": f"s{i}", "kind": "person", "figure": "man", "x": 540 + i * 40, "y": 340} for i in range(4)]},
        "eh-sceptre": {"mode": "land", "biome": "courtyard", "player": {"x": 200, "y": 500},
                       "props": [palace, {"id": "throne", "kind": "throne", "x": 480, "y": 300}],
                       "actors": [{"id": "king", "kind": "person", "figure": "man", "x": 480, "y": 310}, {**esther, "x": 300, "y": 420}] + maids},
        "eh-banquet": {"mode": "land", "biome": "courtyard", "light": "evening", "player": {"x": 200, "y": 500},
                       "props": [{"id": "table", "kind": "table", "x": 480, "y": 380, "w": 260, "set": True}],
                       "actors": [{"id": "king", "kind": "person", "figure": "man", "x": 420, "y": 350}, {**esther, "x": 480, "y": 340},
                                  {"id": "haman", "kind": "person", "figure": "man", "x": 560, "y": 350}]},
        "eh-light": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 500},
                     "props": [{"id": "gate", "kind": "gate", "x": 480, "y": 280}] + [{"id": f"h{i}", "kind": "stonehouse", "x": 140 + i * 240, "y": 440, "lit": True} for i in range(4)],
                     "actors": [{"id": "mordecai", "kind": "person", "figure": "man", "x": 480, "y": 320}]
                     + [{"id": f"c{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 160 + (i * 83) % 680, "y": 360 + (i * 37) % 60, "carry": "basket"} for i in range(10)]},
    },
    "cues": {
        "eh-1-12": {"effects": {"dim": 0.15}, "add": esther},
        "eh-2-15": {"effects": {"dim": False}},
        "eh-2-17": {"set": {"esther": {"x": 480, "y": 370}}},
        "eh-3-5": {"set": {"haman": {"x": 520, "y": 340}}},
        "eh-3-13": {"add": [{"id": f"post{i}", "kind": "person", "figure": "man", "x": 480 + i * 30, "y": 320} for i in range(3)]},
        "eh-sack": {"remove": ["post0", "post1", "post2", "haman"]},
        "eh-5-1": {"set": {"esther": {"x": 460, "y": 340}}},
        "eh-7-6": {"effects": {"dim": 0.15}},
        "eh-7-10": {"remove": ["haman"], "effects": {"dim": False}},
        "eh-8-16": {"light": "evening"},
    },
    "lineSounds": {"eh-8-16": "land_rising"},
    "loops": {"land": [["soft_ambient_garden", 0.12]]},
    "intro": ["You are a maid in the palace at Shushan. Carry wine, fold the linen, run messages for the queen, and fast with her when she asks."],
}

if __name__ == "__main__":
    build(chapter, look)
