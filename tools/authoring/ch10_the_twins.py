"""Chapter 10: The Twins (Genesis 25:19-34 and 27:1-40). A servant in Rebekah's tent.

Genesis 27:19 is disputed between KJV copies and is retold. The servant
keeps fires and pots; who cooked what is as the text says.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

G = "Genesis"

chapter = {
    "id": "10-the-twins", "number": 10, "title": "The Twins", "witness": "A servant in Rebekah's tent",
    "passages": [f"{G} 25:19-34", f"{G} 27:1-40"],
    "words": [
        W("אֱדוֹם", "Edom", "red; a name given to Esau", f"{G} 25:30"),
        W("בְּכֹרָה", "bekhorah", "birthright, the right of the firstborn", f"{G} 25:31"),
        W("בְּרָכָה", "berakhah", "blessing", f"{G} 27:35"),
    ],
    "scenes": [
        {
            "id": "tw-born", "title": "Two nations",
            "intro": [D("tw-you", "You are a servant girl in Rebekah's tent. You grind grain, stir pots, and know every voice in the camp.")],
            "tasks": [T("t-tw-grind", "grind grain", "You push the stone back and forth until the meal is fine.")],
            "event": [
                R("tw-25-19", f"{G} 25:19-20", "Isaac was forty years old when he took Rebekah to wife, the daughter of Bethuel the Syrian of Padanaram, the sister of Laban."),
                S("tw-25-21", f"{G} 25:21"),
                R("tw-25-22", f"{G} 25:22", "The children struggled together within her, and she went to enquire of the LORD."),
                S("tw-25-23", f"{G} 25:23"),
                S("tw-25-24", f"{G} 25:24"),
                S("tw-25-25", f"{G} 25:25"),
                R("tw-25-26", f"{G} 25:26", "After that his brother came out, and his hand took hold on Esau's heel, and his name was called Jacob. Isaac was threescore years old when she bare them."),
                S("tw-25-27", f"{G} 25:27"),
                S("tw-25-28", f"{G} 25:28"),
            ],
            "beats": [
                B("tw-pray", "watch", ["tw-25-19", "tw-25-21", "tw-25-22"], "Watch the tent."),
                B("tw-nations", "ask", ["tw-25-23"], ask=("Rebekah is told there are two of something in her womb. Two what?", [
                    opt("Two nations", "tw-25-23"), opt("Two kings"), opt("Two tribes of shepherds")])),
                B("tw-birth", "near tent", ["tw-25-24", "tw-25-25", "tw-25-26"], "Go to Rebekah's tent."),
                B("tw-grown", "watch", ["tw-25-27", "tw-25-28"], "Watch the brothers grow."),
            ],
            "marks": [
                M("tw-25-23", "The elder shall serve the younger"),
                M("tw-25-25", "Red, all over like an hairy garment"),
                M("tw-25-26", "His hand took hold on Esau's heel"),
                M("tw-25-28", "Isaac loved Esau, Rebekah loved Jacob"),
            ],
        },
        {
            "id": "tw-stew", "title": "Red pottage",
            "intro": [D("tw-pot", "Jacob has a pot of lentils on the fire. You keep the fire under it low, the way he likes.")],
            "tasks": [T("t-tw-stir", "stir", "You stir the pot so it will not catch. It smells of lentils and smoke.")],
            "event": [
                S("tw-25-29", f"{G} 25:29"),
                R("tw-25-30", f"{G} 25:30", "Esau said to Jacob, feed me with that same red pottage, for I am faint. Therefore was his name called Edom."),
                S("tw-25-31", f"{G} 25:31"),
                S("tw-25-32", f"{G} 25:32"),
                R("tw-25-33", f"{G} 25:33", "Jacob said, swear to me this day. And he sware unto him, and sold his birthright unto Jacob."),
                S("tw-25-34", f"{G} 25:34"),
            ],
            "beats": [
                B("tw-faint", "near esau", ["tw-25-29", "tw-25-30"], "Go to Esau, back from the field."),
                B("tw-price", "ask", ["tw-25-31", "tw-25-32", "tw-25-33"], ask=("What does Jacob ask for in exchange for the stew?", [
                    opt("Esau's birthright", "tw-25-31"), opt("Esau's bow"), opt("A flock of goats")])),
                B("tw-ate", "watch", ["tw-25-34"], "Watch Esau eat."),
            ],
            "marks": [
                M("tw-25-29", "Esau came from the field, and he was faint"),
                M("tw-25-31", "Sell me this day thy birthright"),
                M("tw-25-34", "Thus Esau despised his birthright"),
            ],
        },
        {
            "id": "tw-blessing", "title": "The voice and the hands",
            "intro": [D("tw-years", "Years pass. Isaac is old and almost blind, and keeps to his tent.")],
            "tasks": [T("t-tw-cook", "cook", "You turn the meat on the fire and add salt the way Rebekah shows you.")],
            "event": [
                S("tw-27-1", f"{G} 27:1"),
                R("tw-27-2", f"{G} 27:2-4", "Isaac said he did not know the day of his death, and asked Esau to take his bow, hunt venison, and make him savoury meat such as he loved, that his soul might bless him before he died."),
                R("tw-27-5", f"{G} 27:5-10", "Rebekah heard, and while Esau was gone hunting she told Jacob to fetch two good kids of the goats, that she would make savoury meat such as his father loved, and Jacob would bring it to his father to be blessed."),
                R("tw-27-11", f"{G} 27:11-13", "Jacob said Esau was a hairy man and he was smooth, and his father might feel him and he would bring a curse and not a blessing. His mother said, upon me be thy curse, my son, only obey my voice."),
                D("tw-kids", "You help skin the kids and keep the fire high for Rebekah's pot."),
                R("tw-27-14", f"{G} 27:14-17", "Rebekah made savoury meat, put Esau's goodly raiment on Jacob, put the skins of the kids on his hands and the smooth of his neck, and gave him the meat and bread."),
                R("tw-27-18", f"{G} 27:18-21", "Jacob went in to his father and said he was Esau his firstborn. Isaac asked how he had found it so quickly, and Jacob said the LORD his God brought it to him. Isaac asked him to come near, that he might feel him."),
                S("tw-27-22", f"{G} 27:22"),
                R("tw-27-23", f"{G} 27:23-27", "He did not discern him, because his hands were hairy. He ate and drank, and asked his son to come near and kiss him, and smelled his raiment, and blessed him."),
                S("tw-27-28", f"{G} 27:28"),
                R("tw-27-29", f"{G} 27:29", "Let people serve thee and nations bow down to thee, be lord over thy brethren, cursed be every one that curseth thee, and blessed be he that blesseth thee."),
            ],
            "beats": [
                B("tw-old", "watch", ["tw-27-1", "tw-27-2"], "Watch Isaac's tent."),
                B("tw-plan", "near rebekah", ["tw-27-5", "tw-27-11"], "Go to Rebekah."),
                B("tw-prepare", "near fire", ["tw-kids", "tw-27-14"], "Help at the fire."),
                B("tw-go-in", "watch", ["tw-27-18"], "Watch the tent door."),
                B("tw-voice", "ask", ["tw-27-22"], ask=("Isaac feels his son's hands. What does he say?", [
                    opt("The voice is Jacob's voice, but the hands are the hands of Esau", "tw-27-22"),
                    opt("These are the hands of my firstborn"), opt("Your voice has changed")])),
                B("tw-blessed", "watch", ["tw-27-23", "tw-27-28", "tw-27-29"], "Listen at the tent."),
            ],
            "marks": [
                M("tw-27-1", "His eyes were dim, so that he could not see"),
                M("tw-27-14", "The skins of the kids of the goats"),
                M("tw-27-22", "The voice is Jacob's voice"),
                M("tw-27-28", "The dew of heaven, and the fatness of the earth"),
            ],
        },
        {
            "id": "tw-esau", "title": "Esau comes in",
            "intro": [D("tw-hunter", "Late in the day, Esau comes back with venison over his shoulder, smiling.")],
            "event": [
                R("tw-27-30", f"{G} 27:30-33", "As soon as Jacob had gone out, Esau came in from hunting and brought savoury meat to his father. Isaac asked who he was. I am thy son, thy firstborn Esau, he said, and Isaac trembled very exceedingly, and said he had already eaten and blessed another, and yea, he shall be blessed."),
                S("tw-27-34", f"{G} 27:34"),
                S("tw-27-35", f"{G} 27:35"),
                R("tw-27-36", f"{G} 27:36", "Esau said, is not he rightly named Jacob, for he hath supplanted me these two times: he took away my birthright, and now he hath taken away my blessing. And he asked, hast thou not reserved a blessing for me?"),
                R("tw-27-37", f"{G} 27:37-38", "Isaac said he had made Jacob his lord and given him corn and wine, and asked what more he could do. Esau said, hast thou but one blessing, my father? Bless me, even me also. And Esau lifted up his voice and wept."),
                R("tw-27-39", f"{G} 27:39-40", "Isaac answered that his dwelling would be the fatness of the earth and the dew of heaven from above, that he would live by his sword and serve his brother, and that when he had the dominion he would break his brother's yoke from off his neck."),
            ],
            "beats": [
                B("tw-return", "near esau", ["tw-27-30"], "Go to Esau at the tent door."),
                B("tw-cry", "watch", ["tw-27-34", "tw-27-35"], "Watch."),
                B("tw-two", "ask", ["tw-27-36"], ask=("Esau says Jacob has supplanted him two times. What were they?", [
                    opt("The birthright and the blessing", "tw-27-36"), opt("The bow and the field"), opt("The flocks and the well")])),
                B("tw-weep", "watch", ["tw-27-37", "tw-27-39"], "Stay and listen."),
            ],
            "marks": [
                M("tw-27-34", "A great and exceeding bitter cry"),
                M("tw-27-35", "Hath taken away thy blessing"),
                M("tw-27-37", "Bless me, even me also"),
                M("tw-27-39", "Break his yoke from off thy neck"),
            ],
        },
    ],
    "retell": {
        "teller": "The old servant woman", "listener": "A child",
        "intro": [D("rt-tw", "The servant woman tells of the two brothers while she grinds. The child tells it back.")],
        "cards": [
            pick("c-tw-oracle", "What was Rebekah told about her sons before they were born?", "Two nations, and an older and a younger.",
                 opt("The elder shall serve the younger", "tw-25-23"), opt("The younger shall leave the land"), opt("They will build one city")),
            pick("c-tw-trade", "What did Esau give for bread and pottage of lentils?", "He despised it.",
                 opt("His birthright", "tw-25-33"), opt("His bow and quiver"), opt("Half his flocks")),
            pick("c-tw-skins", "How did Jacob seem hairy like his brother?", "From the two kids.",
                 opt("The skins of the kids on his hands and neck", "tw-27-14"), opt("He wore Esau's hunting coat only"), opt("He stayed in the dark")),
            order("c-tw-order", "Put these in order.", "Birth first.",
                  ("Jacob is born holding Esau's heel", "tw-25-26"), ("Esau sells his birthright", "tw-25-33"),
                  ("Isaac sends Esau to hunt", "tw-27-2"), ("Jacob is blessed with the dew of heaven", "tw-27-28"),
                  ("Esau cries with an exceeding bitter cry", "tw-27-34")),
            pick("c-tw-esau", "What was Esau told at the end?", "One day he would be free.",
                 opt("He would break his brother's yoke from off his neck", "tw-27-39"), opt("He would never see his brother again"), opt("He would rule over Jacob")),
        ],
    },
}

tents = [{"id": "tent-r", "kind": "tent", "x": 300, "y": 230}, {"id": "tent-i", "kind": "tent", "x": 640, "y": 220},
         {"id": "tent3", "kind": "tent", "x": 160, "y": 290}]
fire = {"id": "fire", "kind": "hearth", "x": 460, "y": 360}

look = {
    "player": "child",
    "spots": {"tent": {"x": 300, "y": 270}, "fire": {"x": 460, "y": 380}},
    "scenes": {
        "tw-born": {"mode": "land", "biome": "dry", "player": {"x": 480, "y": 520}, "props": tents + [fire],
                    "actors": [{"id": "isaac", "kind": "person", "figure": "man", "x": 600, "y": 270},
                               {"id": "rebekah", "kind": "person", "figure": "woman", "x": 330, "y": 280}]},
        "tw-stew": {"mode": "land", "biome": "dry", "light": "evening", "player": {"x": 420, "y": 420}, "props": tents + [fire],
                    "actors": [{"id": "jacob", "kind": "person", "figure": "man", "x": 500, "y": 370},
                               {"id": "esau", "kind": "person", "figure": "man", "x": 860, "y": 450, "carry": "staff"}]},
        "tw-blessing": {"mode": "land", "biome": "dry", "player": {"x": 420, "y": 470}, "props": tents + [fire],
                        "actors": [{"id": "isaac", "kind": "person", "figure": "man", "x": 640, "y": 260},
                                   {"id": "rebekah", "kind": "person", "figure": "woman", "x": 330, "y": 290},
                                   {"id": "esau", "kind": "person", "figure": "man", "x": 600, "y": 300, "carry": "staff"},
                                   {"id": "jacob", "kind": "person", "figure": "man", "x": 360, "y": 320}]},
        "tw-esau": {"mode": "land", "biome": "dry", "light": "evening", "player": {"x": 300, "y": 470}, "props": tents + [fire],
                    "actors": [{"id": "isaac", "kind": "person", "figure": "man", "x": 640, "y": 260},
                               {"id": "esau", "kind": "person", "figure": "man", "x": 880, "y": 400, "carry": "staff"}]},
    },
    "cues": {
        "tw-25-24": {"add": [{"id": "baby1", "kind": "person", "figure": "child", "x": 360, "y": 300},
                             {"id": "baby2", "kind": "person", "figure": "child", "x": 380, "y": 305}]},
        "tw-25-27": {"remove": ["baby1", "baby2"],
                     "add": [{"id": "esau", "kind": "person", "figure": "man", "x": 820, "y": 400, "carry": "staff"},
                             {"id": "jacob", "kind": "person", "figure": "man", "x": 300, "y": 300}]},
        "tw-25-29": {"set": {"esau": {"x": 540, "y": 380}}},
        "tw-27-2": {"set": {"esau": {"x": 1020, "y": 480}}},
        "tw-27-14": {"set": {"jacob": {"x": 480, "y": 330}}},
        "tw-27-18": {"set": {"jacob": {"x": 620, "y": 280}}},
        "tw-27-29": {"set": {"jacob": {"x": 200, "y": 330}}},
        "tw-27-30": {"set": {"esau": {"x": 620, "y": 290}}},
        "tw-27-34": {"effects": {"dim": 0.2}},
    },
    "lineSounds": {},
    "loops": {"land": [["soft_ambient_garden", 0.2]]},
    "intro": ["You are a servant girl in Rebekah's tent. Grind, stir and cook, and hear everything that is said in the camp."],
}

if __name__ == "__main__":
    build(chapter, look)
