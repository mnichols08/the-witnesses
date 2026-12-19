"""Chapter 7: The Well (Genesis 21). A water carrier in Abraham's household.

The water carrier fills the bottle Hagar is given (Genesis 21:14) but does
not follow her: what happened in the wilderness is told later by the
herdsmen at the wells. Genesis 21:16 is disputed between KJV copies and
is retold.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

G = "Genesis"

chapter = {
    "id": "07-the-well", "number": 7, "title": "The Well", "witness": "A water carrier",
    "passages": [f"{G} 21:1-34"],
    "notes": [
        "In Islamic tradition, Hagar is called Hajar and her son Ismail. Hajar runs seven times between the hills of Safa and Marwa looking for water, and the spring of Zamzam rises for the child, near what became Mecca. Pilgrims walk her path to this day.",
        "Genesis tells the wilderness story at Beersheba and Paran. Each tradition keeps the mother who searched, the child who cried, and the water that was found.",
    ],
    "words": [
        W("צְחֹק", "tsechok", "laughter", f"{G} 21:6"),
        W("בְּאֵר", "be'er", "well", f"{G} 21:19"),
        W("בְּאֵר שָׁבַע", "Be'er Sheva", "Beersheba; well of seven, or well of the oath", f"{G} 21:31"),
    ],
    "scenes": [
        {
            "id": "we-born", "title": "A son at last",
            "intro": [D("we-job", "You are a water carrier. Every morning you walk to the well and back, a jar on each hip.")],
            "tasks": [T("t-we-fill", "fill jars", "You tip a jar into the big water pot by the tent. It is never quite full.")],
            "event": [
                S("we-21-1", f"{G} 21:1"),
                S("we-21-2", f"{G} 21:2"),
                S("we-21-3", f"{G} 21:3"),
                R("we-21-4", f"{G} 21:4", "Abraham circumcised his son Isaac when he was eight days old, as God had commanded him."),
                S("we-21-5", f"{G} 21:5"),
                S("we-21-6", f"{G} 21:6"),
                R("we-21-7", f"{G} 21:7", "She asked who would have said to Abraham that Sarah should nurse children, for she had born him a son in his old age."),
                D("we-feast", "You carry jar after jar for the feast. There are more guests than you have seen in your life."),
                S("we-21-8", f"{G} 21:8"),
            ],
            "beats": [
                B("we-birth", "watch", ["we-21-1", "we-21-2", "we-21-3", "we-21-4"], "Watch the tents."),
                B("we-age", "ask", ["we-21-5"], ask=("How old is Abraham when Isaac is born?", [
                    opt("An hundred years old", "we-21-5"), opt("Seventy and five"), opt("Two hundred")])),
                B("we-laugh", "watch", ["we-21-6", "we-21-7"], "Listen to Sarah."),
                B("we-weaned", "near feast", ["we-feast", "we-21-8"], "Carry water to the feast."),
            ],
            "marks": [
                M("we-21-2", "At the set time"),
                M("we-21-5", "An hundred years old"),
                M("we-21-6", "God hath made me to laugh"),
                M("we-21-8", "A great feast the day Isaac was weaned"),
            ],
        },
        {
            "id": "we-sent", "title": "Sent away",
            "intro": [D("we-uneasy", "After the feast the camp is quiet in a way you do not like.")],
            "tasks": [T("t-we-carry", "carry water", "You carry water past Hagar's tent. Her son, Ishmael, is nearly grown.")],
            "event": [
                S("we-21-9", f"{G} 21:9"),
                R("we-21-10", f"{G} 21:10", "Sarah told Abraham to cast out the bondwoman and her son, for the son of the bondwoman would not be heir with her son Isaac."),
                S("we-21-11", f"{G} 21:11"),
                R("we-21-12", f"{G} 21:12-13", "God told Abraham not to let it be grievous to him, but to hearken to Sarah, for in Isaac his seed would be called. And of the son of the bondwoman God would also make a nation, because he was Abraham's seed."),
                D("we-bottle", "Before dawn Abraham asks for a full skin of water. You fill it at the well yourself, to the neck."),
                S("we-21-14", f"{G} 21:14"),
            ],
            "beats": [
                B("we-mock", "watch", ["we-21-9", "we-21-10", "we-21-11"], "Watch the tents."),
                B("we-told", "watch", ["we-21-12"], "Watch Abraham."),
                B("we-fillskin", "near well", ["we-bottle"], "Fill the water skin at the well."),
                B("we-go", "ask", ["we-21-14"], ask=("What does Abraham give Hagar before she goes?", [
                    opt("Bread and a bottle of water", "we-21-14"), opt("A camel and gold"), opt("A tent and sheep")])),
            ],
            "marks": [
                M("we-21-11", "Very grievous in Abraham's sight"),
                M("we-21-12", "Of the son of the bondwoman a nation"),
                M("we-21-14", "Bread, and a bottle of water"),
            ],
        },
        {
            "id": "we-wild", "title": "The wilderness of Beersheba",
            "intro": [
                D("we-herds", "Months later you go out with the herdsmen to the wells in the wilderness. The ground is cracked and white."),
                D("we-heard", "At night the herdsmen tell what became of Hagar and the boy. This is how they tell it."),
            ],
            "tasks": [T("t-we-search", "dig", "You scrape at a damp patch of sand with your hands. Nothing comes.")],
            "event": [
                S("we-21-15", f"{G} 21:15"),
                R("we-21-16", f"{G} 21:16", "She went and sat down over against him a good way off, about a bowshot, for she said, let me not see the death of the child. She lifted up her voice and wept."),
                S("we-21-17", f"{G} 21:17"),
                R("we-21-18", f"{G} 21:18", "She was told to arise, lift up the lad and hold him in her hand, for he would be made a great nation."),
                S("we-21-19", f"{G} 21:19"),
                S("we-21-20", f"{G} 21:20"),
                R("we-21-21", f"{G} 21:21", "He dwelt in the wilderness of Paran, and his mother took him a wife out of the land of Egypt."),
            ],
            "beats": [
                B("we-spent", "rest", ["we-21-15", "we-21-16"], "Rest by the herdsmen's fire."),
                B("we-voice", "watch", ["we-21-17", "we-21-18"], "Keep listening."),
                B("we-opened", "ask", ["we-21-19"], ask=("What did Hagar see when her eyes were opened?", [
                    opt("A well of water", "we-21-19"), opt("A caravan of camels"), opt("Abraham coming for her")])),
                B("we-archer", "watch", ["we-21-20", "we-21-21"], "Listen to the end."),
            ],
            "marks": [
                M("we-21-15", "Under one of the shrubs"),
                M("we-21-17", "God heard the voice of the lad"),
                M("we-21-19", "She saw a well of water"),
                M("we-21-20", "He became an archer"),
            ],
        },
        {
            "id": "we-oath", "title": "The well of the oath",
            "intro": [D("we-king", "A king's men come to Abraham's well, and the herdsmen stand very still.")],
            "tasks": [T("t-we-draw", "draw water", "You let the rope down hand over hand and pull up a full bucket.")],
            "event": [
                R("we-21-22", f"{G} 21:22-24", "Abimelech and Phichol the chief captain of his host said to Abraham, God is with thee in all that thou doest, and asked him to swear not to deal falsely with him or his children. Abraham said, I will swear."),
                R("we-21-25", f"{G} 21:25-26", "Abraham reproved Abimelech because of a well of water that his servants had violently taken away. Abimelech said he did not know who had done it, and had not heard of it until that day."),
                R("we-21-27", f"{G} 21:27-29", "Abraham gave sheep and oxen to Abimelech, and they made a covenant. Then Abraham set seven ewe lambs of the flock by themselves, and Abimelech asked what they meant."),
                D("we-lambs", "Someone has to keep the seven lambs apart from the flock. It is you."),
                S("we-21-30", f"{G} 21:30"),
                S("we-21-31", f"{G} 21:31"),
                R("we-21-32", f"{G} 21:32-34", "So they made a covenant at Beersheba, and Abimelech and Phichol went back to the land of the Philistines. Abraham planted a grove in Beersheba, and called there on the name of the LORD, the everlasting God, and sojourned in the Philistines' land many days."),
            ],
            "beats": [
                B("we-visit", "watch", ["we-21-22", "we-21-25", "we-21-27"], "Watch from beside the well."),
                B("we-seven", "near lambs", ["we-lambs"], "Go and keep the seven lambs together."),
                B("we-witness", "ask", ["we-21-30", "we-21-31"], ask=("What are the seven ewe lambs for?", [
                    opt("A witness that Abraham digged this well", "we-21-30"), opt("A gift to the king's daughter"), opt("A feast for the soldiers")])),
                B("we-grove", "watch", ["we-21-32"], "Watch Abraham."),
            ],
            "marks": [
                M("we-21-25", "A well violently taken away"),
                M("we-21-30", "Seven ewe lambs as a witness"),
                M("we-21-31", "There they sware both of them"),
                M("we-21-32", "A grove in Beersheba"),
            ],
        },
    ],
    "retell": {
        "teller": "The old water carrier", "listener": "A child",
        "intro": [D("rt-we", "The water carrier, bent now, still carries a jar to the fire. The child tells the story back.")],
        "cards": [
            order("c-we-order", "Put these in order.", "Birth first, the oath last.",
                  ("Isaac is born", "we-21-2"), ("The feast when Isaac is weaned", "we-21-8"),
                  ("Hagar is given bread and water and sent away", "we-21-14"), ("Her eyes are opened and she sees a well", "we-21-19"),
                  ("Seven ewe lambs at Beersheba", "we-21-30")),
            pick("c-we-name", "Sarah said, God hath made me to do what?", "It is in Isaac's name.",
                 opt("To laugh", "we-21-6"), opt("To weep"), opt("To sing")),
            pick("c-we-heard", "In the wilderness, whose voice did God hear?", "The one under the shrub.",
                 opt("The voice of the lad", "we-21-17"), opt("The voice of Abraham"), opt("The voice of the herdsmen")),
            pick("c-we-promise", "What was promised for Ishmael?", "The same word Abram heard at Haran.",
                 opt("He would be made a great nation", "we-21-18"), opt("He would be a king in Egypt"), opt("He would come home to the tents")),
            pick("c-we-beersheba", "Why was the place called Beersheba?", "Two men made a promise there.",
                 opt("Because there they sware both of them", "we-21-31"), opt("Because seven wells were dug"), opt("Because Sarah was buried there")),
        ],
    },
}

tents = [{"id": "tent", "kind": "tent", "x": 300, "y": 220}, {"id": "tent2", "kind": "tent", "x": 160, "y": 270},
         {"id": "tent3", "kind": "tent", "x": 620, "y": 200}]
family = [
    {"id": "abraham", "kind": "person", "figure": "man", "x": 400, "y": 300},
    {"id": "sarah", "kind": "person", "figure": "woman", "x": 330, "y": 290},
    {"id": "hagar", "kind": "person", "figure": "woman", "x": 640, "y": 260},
    {"id": "ishmael", "kind": "person", "figure": "man", "x": 690, "y": 280},
]

look = {
    "player": "child",
    "spots": {"feast": {"x": 480, "y": 380}, "well": {"x": 140, "y": 470}, "lambs": {"x": 760, "y": 460}},
    "scenes": {
        "we-born": {
            "mode": "land", "biome": "dry", "player": {"x": 160, "y": 500},
            "props": tents + [{"id": "well", "kind": "well", "x": 140, "y": 470}, {"id": "jars", "kind": "jars", "x": 360, "y": 330, "n": 4}],
            "actors": family, "herd": [["lamb", 4], ["goat", 2]], "herdArea": {"x": 640, "y": 400, "w": 260, "h": 140},
        },
        "we-sent": {
            "mode": "land", "biome": "dry", "light": "evening", "player": {"x": 220, "y": 500},
            "props": tents + [{"id": "well", "kind": "well", "x": 140, "y": 470}],
            "actors": family,
        },
        "we-wild": {
            "mode": "land", "biome": "desert", "light": "night", "player": {"x": 420, "y": 460},
            "props": [{"id": "fire", "kind": "hearth", "x": 480, "y": 420}, {"id": "bush1", "kind": "bush", "x": 760, "y": 300},
                      {"id": "bush2", "kind": "bush", "x": 200, "y": 260}, {"id": "well", "kind": "well", "x": 800, "y": 480}],
            "actors": [{"id": "herdsman", "kind": "person", "figure": "man", "x": 520, "y": 430},
                       {"id": "herdsman2", "kind": "person", "figure": "man", "x": 440, "y": 400}],
            "herd": [["goat", 3]], "herdArea": {"x": 600, "y": 380, "w": 200, "h": 120},
        },
        "we-oath": {
            "mode": "land", "biome": "dry", "player": {"x": 260, "y": 480},
            "props": [{"id": "well", "kind": "well", "x": 480, "y": 330}, {"id": "palm", "kind": "palm", "x": 700, "y": 260}],
            "actors": [{**family[0], "x": 420, "y": 360},
                       {"id": "abimelech", "kind": "person", "figure": "man", "x": 560, "y": 350},
                       {"id": "phichol", "kind": "person", "figure": "man", "x": 600, "y": 370}],
            "herd": [["lamb", 10], ["cow", 2]], "herdArea": {"x": 640, "y": 420, "w": 280, "h": 130},
        },
    },
    "cues": {
        "we-21-2": {"add": {"id": "baby", "kind": "person", "figure": "child", "x": 360, "y": 300, "carry": "lamb"}},
        "we-21-8": {"props": {"id": "feast", "kind": "table", "x": 480, "y": 400, "w": 200, "set": True}},
        "we-21-14": {"set": {"hagar": {"x": 1020, "y": 480}, "ishmael": {"x": 1040, "y": 500}}},
        "we-21-19": {"effects": {"presence": {"x": 800, "y": 460, "r": 50}}},
        "we-21-32": {"props": {"id": "grove", "kind": "tree", "x": 300, "y": 300, "w": 100},
                     "set": {"abimelech": {"x": 1020, "y": 320}, "phichol": {"x": 1040, "y": 340}}},
    },
    "lineSounds": {"we-21-17": "soft_light_burst", "we-21-19": "gentle_river"},
    "loops": {"land": [["soft_ambient_garden", 0.2]]},
    "intro": ["You are a water carrier in Abraham's household. Carry jars, fill the skins, and look after the wells."],
}

if __name__ == "__main__":
    build(chapter, look)
