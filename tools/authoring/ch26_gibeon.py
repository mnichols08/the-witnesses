"""Chapter 26: Gibeon (Joshua 9:3-27, 10:12-14, 24:14-18). A Gibeonite water carrier.

The child becomes one of the drawers of water of Joshua 9:21. The battle
before the long day is not shown; only the sky over Gibeon. Joshua 10:1
and 10:3 are disputed and are not part of the chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

J = "Joshua"

chapter = {
    "id": "26-gibeon", "number": 26, "title": "Gibeon", "witness": "A Gibeonite water carrier",
    "passages": [f"{J} 9:3-27", f"{J} 10:12-14", f"{J} 24:14-18"],
    "words": [
        W("חֹטְבֵי עֵצִים", "chotvei etzim", "hewers of wood", f"{J} 9:21"),
        W("שֹׁאֲבֵי מַיִם", "sho'avei mayim", "drawers of water", f"{J} 9:21"),
        W("שֶׁמֶשׁ", "shemesh", "sun", f"{J} 10:12"),
    ],
    "scenes": [
        {
            "id": "gb-disguise", "title": "Old sacks",
            "intro": [D("gb-you", "You are a child of Gibeon. Everyone has heard what happened at Jericho and Ai. The elders talk late into the night.")],
            "tasks": [
                T("t-gb-patch", "patch shoes", "You stitch a patch onto an old shoe with coarse thread, on purpose, badly."),
                T("t-gb-bread", "dry bread", "You set loaves out in the sun to go hard and spotted."),
            ],
            "event": [
                R("gb-9-3", f"{J} 9:3-4", "When the inhabitants of Gibeon heard what Joshua had done unto Jericho and to Ai, they did work wilily, and made as if they had been ambassadors, and took old sacks upon their asses, and wine bottles, old, and rent, and bound up."),
                S("gb-9-5", f"{J} 9:5"),
                R("gb-9-6", f"{J} 9:6-8", "They went to Joshua at the camp at Gilgal and said, we be come from a far country: now therefore make ye a league with us. The men of Israel said, peradventure ye dwell among us. They said, we are thy servants."),
                R("gb-9-9", f"{J} 9:9-11", "They said they came from a very far country because of the name of the LORD, for they had heard of his fame and all he did in Egypt and to the two kings beyond Jordan, and their elders had sent them with victuals for the journey to say, we are your servants."),
                S("gb-9-12", f"{J} 9:12"),
                R("gb-9-13", f"{J} 9:13", "These bottles of wine were new when we filled them, and behold, they be rent, and these our garments and our shoes are become old by reason of the very long journey."),
                S("gb-9-14", f"{J} 9:14"),
                S("gb-9-15", f"{J} 9:15"),
            ],
            "beats": [
                B("gb-plan", "watch", ["gb-9-3", "gb-9-5"], "Watch the elders load the asses."),
                B("gb-gilgal", "near joshua", ["gb-9-6", "gb-9-9"], "Walk behind the men to the camp at Gilgal."),
                B("gb-show", "watch", ["gb-9-12", "gb-9-13"], "Watch them show the bread."),
                B("gb-counsel", "ask", ["gb-9-14", "gb-9-15"], ask=("What did the men of Israel not do before making the league?", [
                    opt("Ask counsel at the mouth of the LORD", "gb-9-14"), opt("Count the Gibeonites"), opt("Taste the wine")])),
            ],
            "marks": [
                M("gb-9-5", "Dry and mouldy bread"),
                M("gb-9-12", "We took it hot out of our houses"),
                M("gb-9-14", "Asked not counsel at the mouth of the LORD"),
                M("gb-9-15", "Joshua made peace with them"),
            ],
        },
        {
            "id": "gb-found", "title": "Three days later",
            "intro": [D("gb-home", "Back in Gibeon, everyone waits. On the third day there are many tents on the hills.")],
            "tasks": [T("t-gb-draw", "draw water", "You let the bucket down and pull it up, again and again.")],
            "event": [
                R("gb-9-16", f"{J} 9:16-18", "At the end of three days they heard that they were their neighbours and dwelt among them. The children of Israel came to their cities, Gibeon, Chephirah, Beeroth and Kirjathjearim, but smote them not, because the princes had sworn to them by the LORD God of Israel. And all the congregation murmured against the princes."),
                R("gb-9-19", f"{J} 9:19-21", "The princes said, we have sworn unto them by the LORD God of Israel: now therefore we may not touch them, lest wrath be upon us. Let them live, but let them be hewers of wood and drawers of water unto all the congregation."),
                R("gb-9-22", f"{J} 9:22-23", "Joshua called for them and asked why they had beguiled him, saying, we are very far from you, when they dwelt among them. Now they were cursed, and some of them would always be bondmen, hewers of wood and drawers of water for the house of his God."),
                R("gb-9-24", f"{J} 9:24-25", "They answered that it was certainly told them that the LORD commanded Moses to give them all the land, and they were sore afraid of their lives. We are in thine hand, they said, as it seemeth good and right unto thee to do unto us, do."),
                R("gb-9-26", f"{J} 9:26-27", "So did he unto them, and delivered them out of the hand of the children of Israel, that they slew them not. Joshua made them that day hewers of wood and drawers of water for the congregation and for the altar of the LORD."),
            ],
            "beats": [
                B("gb-known", "watch", ["gb-9-16"], "Watch the tents on the hills."),
                B("gb-oath", "watch", ["gb-9-19"], "Listen to the princes at the gate."),
                B("gb-called", "near joshua", ["gb-9-22", "gb-9-24"], "Go with the elders to Joshua."),
                B("gb-water", "ask", ["gb-9-26"], ask=("What did the Gibeonites become?", [
                    opt("Hewers of wood and drawers of water", "gb-9-26"), opt("Soldiers of Israel"), opt("Kings of four cities")])),
            ],
            "marks": [
                M("gb-9-16", "They were their neighbours"),
                M("gb-9-19", "We have sworn unto them"),
                M("gb-9-26", "That they slew them not"),
            ],
        },
        {
            "id": "gb-sun", "title": "Sun, stand thou still",
            "intro": [D("gb-kings", "Five kings come against Gibeon because it made peace with Israel. Joshua's army marches all night from Gilgal. You hide on the hill with the water jars.")],
            "tasks": [T("t-gb-jar", "carry jar", "You carry a jar to the men resting on the hill.")],
            "event": [
                S("gb-10-12", f"{J} 10:12"),
                S("gb-10-13", f"{J} 10:13"),
                R("gb-10-14", f"{J} 10:14", "There was no day like that before it or after it, that the LORD hearkened unto the voice of a man, for the LORD fought for Israel."),
            ],
            "beats": [
                B("gb-hill", "near hill", ["gb-10-12"], "Go up the hill above Gibeon."),
                B("gb-still", "ask", ["gb-10-13", "gb-10-14"], ask=("What did the sun do?", [
                    opt("Stood still in the midst of heaven about a whole day", "gb-10-13"), opt("Went dark at noon"), opt("Rose in the west")])),
            ],
            "marks": [
                M("gb-10-12", "Sun, stand thou still upon Gibeon"),
                M("gb-10-13", "The book of Jasher"),
                M("gb-10-14", "No day like that"),
            ],
        },
        {
            "id": "gb-choose", "title": "At Shechem",
            "intro": [D("gb-old", "Many years later, Joshua is very old. All the tribes gather at Shechem. You carry water among them, as you always do.")],
            "tasks": [T("t-gb-water2", "carry water", "You pour water for an old soldier who once marched all night to Gibeon.")],
            "event": [
                R("gb-24-14", f"{J} 24:14", "Joshua told the people to fear the LORD and serve him in sincerity and in truth, and put away the gods their fathers served on the other side of the flood and in Egypt."),
                S("gb-24-15", f"{J} 24:15"),
                R("gb-24-16", f"{J} 24:16-18", "The people answered, God forbid that we should forsake the LORD, to serve other gods, for he brought us and our fathers up out of Egypt and did great signs and preserved us. Therefore will we also serve the LORD, for he is our God."),
            ],
            "beats": [
                B("gb-gather", "near joshua", ["gb-24-14"], "Carry water to where Joshua speaks."),
                B("gb-house", "ask", ["gb-24-15", "gb-24-16"], ask=("What did Joshua say of himself and his house?", [
                    opt("As for me and my house, we will serve the LORD", "gb-24-15"), opt("We will go back across Jordan"), opt("We will choose tomorrow")])),
            ],
            "marks": [
                M("gb-24-15", "Choose you this day whom ye will serve"),
                M("gb-24-16", "God forbid that we should forsake the LORD"),
            ],
        },
    ],
    "retell": {
        "teller": "The old water carrier of Gibeon", "listener": "A child",
        "intro": [D("rt-gb", "By the altar's water jars, the old water carrier of Gibeon tells it, and the child tells it back.")],
        "cards": [
            pick("c-gb-trick", "How did the Gibeonites make it seem they came from far away?", "Their provisions.",
                 opt("Old sacks, rent wine bottles, clouted shoes, and mouldy bread", "gb-9-5"), opt("They rode camels from Egypt"), opt("They spoke a strange language")),
            pick("c-gb-mistake", "What did Israel's men fail to do?", "Before the league.",
                 opt("Ask counsel at the mouth of the LORD", "gb-9-14"), opt("Count the days"), opt("Send spies")),
            pick("c-gb-kept", "Why did Israel not smite Gibeon when the truth came out?", "Words spoken by the LORD's name.",
                 opt("The princes had sworn to them by the LORD", "gb-9-16"), opt("Gibeon was too strong"), opt("They paid tribute in gold")),
            order("c-gb-order", "Put these in order.", "From the old bread to Shechem.",
                  ("Old bread and clouted shoes", "gb-9-5"), ("Joshua makes peace with them", "gb-9-15"),
                  ("They become drawers of water", "gb-9-26"), ("The sun stands still upon Gibeon", "gb-10-13"),
                  ("Choose you this day whom ye will serve", "gb-24-15")),
            pick("c-gb-choose", "What did Joshua say his house would do?", "As for me.",
                 opt("Serve the LORD", "gb-24-15"), opt("Return to Egypt"), opt("Rule over Gibeon")),
        ],
    },
}

elders = [{"id": f"el{i}", "kind": "person", "figure": "man", "x": 380 + i * 50, "y": 360} for i in range(4)]
joshua = {"id": "joshua", "kind": "person", "figure": "man", "x": 760, "y": 330}
tents = [{"id": f"t{i}", "kind": "tent", "x": 640 + (i % 3) * 100, "y": 200 + (i // 3) * 60} for i in range(6)]

look = {
    "player": "child",
    "spots": {"hill": {"x": 480, "y": 260}},
    "scenes": {
        "gb-disguise": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 520},
                        "props": [{"id": "gate", "kind": "gate", "x": 160, "y": 300}, {"id": "bread", "kind": "table", "x": 300, "y": 420, "set": True}],
                        "actors": elders + [joshua], "herd": [["donkey", 3]], "herdArea": {"x": 360, "y": 420, "w": 200, "h": 80}},
        "gb-found": {"mode": "land", "biome": "city", "player": {"x": 300, "y": 520},
                     "props": [{"id": "gate", "kind": "gate", "x": 160, "y": 300}, {"id": "well", "kind": "well", "x": 300, "y": 440}] + tents,
                     "actors": elders + [joshua]},
        "gb-sun": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 520},
                   "props": [{"id": "hill", "kind": "hilltop", "x": 480, "y": 330}, {"id": "jars", "kind": "jars", "x": 240, "y": 470, "n": 4}],
                   "actors": [{"id": f"rest{i}", "kind": "person", "figure": "man", "x": 360 + i * 70, "y": 440} for i in range(4)] + [{**joshua, "x": 520, "y": 230}]},
        "gb-choose": {"mode": "land", "biome": "pasture", "player": {"x": 160, "y": 520},
                      "props": [{"id": "stone", "kind": "stones", "x": 520, "y": 300, "pillar": True}, {"id": "oak", "kind": "tree", "x": 600, "y": 300, "w": 120}],
                      "actors": [{**joshua, "x": 480, "y": 320}] + [{"id": f"tr{i}", "kind": "person", "figure": ["man", "woman"][i % 2], "x": 160 + (i * 83) % 700, "y": 400 + (i * 37) % 140} for i in range(12)]},
    },
    "cues": {
        "gb-9-3": {"set": {f"el{i}": {"x": 420 + i * 40, "y": 440} for i in range(4)}},
        "gb-9-6": {"set": {f"el{i}": {"x": 640 + i * 30, "y": 360} for i in range(4)}},
        "gb-9-16": {"light": "evening"},
        "gb-9-22": {"set": {"joshua": {"x": 420, "y": 360}}},
        "gb-10-12": {"effects": {"presence": {"x": 760, "y": 70, "r": 90, "color": "255, 230, 150"}}},
        "gb-10-13": {"effects": {"presence": [{"x": 760, "y": 70, "r": 100, "color": "255, 230, 150"}, {"x": 160, "y": 90, "r": 40, "color": "220, 230, 255"}]}},
    },
    "lineSounds": {"gb-10-13": "soft_light_burst"},
    "loops": {"land": [["soft_ambient_garden", 0.15]]},
    "intro": ["You are a child of Gibeon. Patch old shoes, dry the bread, draw the water, and see what becomes of your people's trick."],
}

if __name__ == "__main__":
    build(chapter, look)
