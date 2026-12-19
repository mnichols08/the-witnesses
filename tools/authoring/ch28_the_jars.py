"""Chapter 28: The Jars (Judges 6:11-16, 6:36-40, 7:2-8, 7:16-22, 8:22-23). A jar maker's child.

The child's family makes the empty pitchers of Judges 7:16. The angel at
the oak is shown only as light. Judges 6:24 is disputed and is not part
of the chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

JG = "Judges"

chapter = {
    "id": "28-the-jars", "number": 28, "title": "The Jars", "witness": "A jar maker's child",
    "passages": [f"{JG} 6:11-16", f"{JG} 6:36-40", f"{JG} 7:2-8", f"{JG} 7:16-22", f"{JG} 8:22-23"],
    "words": [
        W("גִּבּוֹר הֶחָיִל", "gibbor hechayil", "mighty man of valour", f"{JG} 6:12"),
        W("גִּזָּה", "gizzah", "a fleece", f"{JG} 6:37"),
        W("כַּדִּים", "kaddim", "pitchers; clay jars", f"{JG} 7:16"),
    ],
    "scenes": [
        {
            "id": "jg-press", "title": "Wheat in the winepress",
            "intro": [D("jg-you", "You are a potter's child in Ophrah. The Midianites take the harvest every year, so people hide whatever they have.")],
            "tasks": [
                T("t-jg-shape", "shape jars", "You coil clay into a jar and smooth the side with a wet hand."),
                T("t-jg-kiln", "fire kiln", "You feed the kiln and watch the jars go from gray to red."),
            ],
            "event": [
                S("jg-6-11", f"{JG} 6:11"),
                S("jg-6-12", f"{JG} 6:12"),
                R("jg-6-13", f"{JG} 6:13", "Gideon said, if the LORD be with us, why then is all this befallen us, and where be all his miracles which our fathers told us of? But now the LORD hath forsaken us, and delivered us into the hands of the Midianites."),
                S("jg-6-14", f"{JG} 6:14"),
                S("jg-6-15", f"{JG} 6:15"),
                R("jg-6-16", f"{JG} 6:16", "The LORD said unto him, surely I will be with thee, and thou shalt smite the Midianites as one man."),
            ],
            "beats": [
                B("jg-oak", "near press", ["jg-6-11"], "Carry a jar to the winepress by the oak."),
                B("jg-valour", "watch", ["jg-6-12", "jg-6-13", "jg-6-14"], "Watch the light under the oak."),
                B("jg-least", "ask", ["jg-6-15", "jg-6-16"], ask=("What does Gideon say about himself?", [
                    opt("My family is poor, and I am the least in my father's house", "jg-6-15"), opt("I am the strongest in Manasseh"), opt("I am a king's son")])),
            ],
            "marks": [
                M("jg-6-11", "Threshed wheat by the winepress"),
                M("jg-6-12", "Thou mighty man of valour"),
                M("jg-6-15", "The least in my father's house"),
            ],
        },
        {
            "id": "jg-fleece", "title": "The fleece",
            "intro": [D("jg-floor", "At evening Gideon lays a fleece of wool on the threshing floor. You watch from the potter's yard.")],
            "tasks": [T("t-jg-bowl", "fetch bowl", "You bring a bowl from the kiln. It is still warm.")],
            "event": [
                R("jg-6-36", f"{JG} 6:36-37", "Gideon said to God, if thou wilt save Israel by mine hand, behold, I will put a fleece of wool in the floor, and if the dew be on the fleece only and it be dry upon all the earth beside, then shall I know."),
                S("jg-6-38", f"{JG} 6:38"),
                R("jg-6-39", f"{JG} 6:39", "Gideon said, let not thine anger be hot against me, let me prove but this once with the fleece: let it now be dry only upon the fleece, and upon all the ground let there be dew."),
                S("jg-6-40", f"{JG} 6:40"),
            ],
            "beats": [
                B("jg-lay", "watch", ["jg-6-36"], "Watch the threshing floor."),
                B("jg-wet", "near floor", ["jg-6-38"], "Bring your bowl to the floor in the morning."),
                B("jg-dry", "rest", ["jg-6-39"], "Sleep another night."),
                B("jg-second", "ask", ["jg-6-40"], ask=("On the second morning, what was dry?", [
                    opt("Only the fleece; there was dew on all the ground", "jg-6-40"), opt("All the ground and the fleece"), opt("Nothing was dry")])),
            ],
            "marks": [
                M("jg-6-38", "A bowl full of water"),
                M("jg-6-40", "Dry upon the fleece only"),
            ],
        },
        {
            "id": "jg-three", "title": "Three hundred",
            "intro": [D("jg-army", "Men gather to Gideon by the well of Harod. Many more than you can count. Then many of them go home.")],
            "tasks": [T("t-jg-water", "carry jars", "You carry a stack of new jars down to the water on your back.")],
            "event": [
                R("jg-7-2", f"{JG} 7:2-3", "The LORD said the people were too many, lest Israel vaunt themselves, saying, mine own hand hath saved me. Whosoever was fearful and afraid could return. Twenty and two thousand returned, and there remained ten thousand."),
                R("jg-7-4", f"{JG} 7:4-6", "The people were still too many, and Gideon brought them down to the water. Every one that lapped of the water with his tongue, as a dog lappeth, was set by himself. The number that lapped, putting their hand to their mouth, were three hundred men, and all the rest bowed down upon their knees to drink."),
                S("jg-7-7", f"{JG} 7:7"),
                R("jg-7-8", f"{JG} 7:8", "The people took victuals in their hand and their trumpets, and he sent the rest every man unto his tent, and kept the three hundred. The host of Midian was beneath him in the valley."),
            ],
            "beats": [
                B("jg-fearful", "watch", ["jg-7-2"], "Watch the men by the well."),
                B("jg-lap", "near water", ["jg-7-4"], "Go down to the water where they drink."),
                B("jg-300", "ask", ["jg-7-7", "jg-7-8"], ask=("How many men did Gideon keep?", [
                    opt("Three hundred", "jg-7-7"), opt("Ten thousand"), opt("Twenty and two thousand")])),
            ],
            "marks": [
                M("jg-7-2", "Lest Israel vaunt themselves"),
                M("jg-7-4", "As a dog lappeth"),
                M("jg-7-7", "By the three hundred men will I save you"),
            ],
        },
        {
            "id": "jg-night", "title": "The sword of the LORD, and of Gideon",
            "intro": [D("jg-order", "Gideon's men come to your father's yard and take every empty pitcher you have made. And torches.")],
            "tasks": [T("t-jg-hand", "hand out", "You hand an empty jar and a torch to each man as he passes.")],
            "event": [
                S("jg-7-16", f"{JG} 7:16"),
                R("jg-7-17", f"{JG} 7:17-18", "He told them, look on me, and do likewise, and when I blow with a trumpet, blow ye the trumpets also on every side of all the camp, and say, the sword of the LORD, and of Gideon."),
                R("jg-7-19", f"{JG} 7:19", "Gideon and the hundred men with him came to the outside of the camp in the beginning of the middle watch, and they blew the trumpets and brake the pitchers that were in their hands."),
                S("jg-7-20", f"{JG} 7:20"),
                S("jg-7-21", f"{JG} 7:21"),
                R("jg-7-22", f"{JG} 7:22", "The three hundred blew the trumpets, and the LORD set every man's sword against his fellow throughout all the host, and the host fled."),
                D("jg-shards", "In the morning you go out to the hillside. It is covered in pieces of your jars."),
                R("jg-8-22", f"{JG} 8:22", "The men of Israel said unto Gideon, rule thou over us, both thou, and thy son, and thy son's son also, for thou hast delivered us from the hand of Midian."),
                S("jg-8-23", f"{JG} 8:23"),
            ],
            "beats": [
                B("jg-pitchers", "near men", ["jg-7-16", "jg-7-17"], "Bring the jars and torches to the men."),
                B("jg-watch", "rest", ["jg-7-19"], "Wait for the middle watch."),
                B("jg-break", "ask", ["jg-7-20", "jg-7-21", "jg-7-22"], ask=("What did the three hundred cry when the pitchers broke?", [
                    opt("The sword of the LORD, and of Gideon", "jg-7-20"), opt("Midian has fallen"), opt("Run, run")])),
                B("jg-hill", "near hill", ["jg-shards"], "Go out to the hillside in the morning."),
                B("jg-rule", "ask", ["jg-8-22", "jg-8-23"], ask=("The people ask Gideon to rule over them. What does he say?", [
                    opt("The LORD shall rule over you", "jg-8-23"), opt("My son shall be your king"), opt("Give me a crown")])),
            ],
            "marks": [
                M("jg-7-16", "Empty pitchers, and lamps within the pitchers"),
                M("jg-7-20", "The sword of the LORD, and of Gideon"),
                M("jg-7-21", "Every man in his place round about the camp"),
                M("jg-8-23", "The LORD shall rule over you"),
            ],
        },
    ],
    "retell": {
        "teller": "The old potter", "listener": "A child",
        "intro": [D("rt-jg", "The old potter holds up a broken shard she kept, and tells it. The child tells it back.")],
        "cards": [
            pick("c-jg-where", "Where was Gideon threshing wheat?", "Hiding it from Midian.",
                 opt("By the winepress", "jg-6-11"), opt("On the town square"), opt("In the temple")),
            pick("c-jg-fleece", "On the first morning, how much water came from the fleece?", "He wrung it out.",
                 opt("A bowl full", "jg-6-38"), opt("A single drop"), opt("None")),
            order("c-jg-order", "Put these in order.", "From the winepress to the hillside.",
                  ("The angel at the oak", "jg-6-12"), ("Dew only on the fleece", "jg-6-38"),
                  ("Three hundred men who lapped", "jg-7-7"), ("Pitchers broken, lamps held high", "jg-7-20"),
                  ("The LORD shall rule over you", "jg-8-23")),
            pick("c-jg-few", "Why were so many men sent home?", "So no one could boast.",
                 opt("Lest Israel vaunt themselves, saying, mine own hand hath saved me", "jg-7-2"), opt("There was not enough food"), opt("They were too young")),
            pick("c-jg-hands", "What did each man hold in his hands that night?", "Left and right.",
                 opt("A lamp in the left, a trumpet in the right", "jg-7-20"), opt("A sword and a shield"), opt("A bow and arrows")),
        ],
    },
}

men = [{"id": f"m{i}", "kind": "person", "figure": "man", "x": 400 + (i % 5) * 50, "y": 360 + (i // 5) * 50} for i in range(10)]
gideon = {"id": "gideon", "kind": "person", "figure": "man", "x": 560, "y": 340}

look = {
    "player": "child",
    "spots": {"press": {"x": 600, "y": 380}, "floor": {"x": 480, "y": 400}, "water": {"x": 480, "y": 460}, "men": {"x": 520, "y": 400}, "hill": {"x": 700, "y": 300}},
    "scenes": {
        "jg-press": {"mode": "land", "biome": "pasture", "player": {"x": 200, "y": 500},
                     "props": [{"id": "kiln", "kind": "kiln", "x": 200, "y": 400}, {"id": "wheel", "kind": "wheel", "x": 280, "y": 440},
                               {"id": "jars", "kind": "jars", "x": 160, "y": 470, "n": 5}, {"id": "oak", "kind": "tree", "x": 680, "y": 320, "w": 130},
                               {"id": "press", "kind": "pit", "x": 600, "y": 400, "r": 30}],
                     "actors": [{**gideon, "x": 600, "y": 380}]},
        "jg-fleece": {"mode": "land", "biome": "pasture", "light": "evening", "player": {"x": 200, "y": 500},
                      "props": [{"id": "kiln", "kind": "kiln", "x": 200, "y": 400}, {"id": "floor", "kind": "threshing", "x": 480, "y": 400},
                                {"id": "fleece", "kind": "fleece", "x": 480, "y": 400}],
                      "actors": [{**gideon, "x": 540, "y": 380}]},
        "jg-three": {"mode": "land", "biome": "pasture", "player": {"x": 200, "y": 520}, "river": {"y": 470, "width": 40},
                     "props": [{"id": "well", "kind": "well", "x": 760, "y": 300}],
                     "actors": men + [gideon] + [{"id": f"x{i}", "kind": "person", "figure": "man", "x": 160 + (i % 8) * 90, "y": 220 + (i // 8) * 50} for i in range(16)]},
        "jg-night": {"mode": "land", "biome": "pasture", "light": "night", "player": {"x": 200, "y": 520},
                     "props": [{"id": "jars", "kind": "jars", "x": 300, "y": 470, "n": 6}, {"id": "hill", "kind": "hilltop", "x": 700, "y": 300}],
                     "actors": men + [gideon]},
    },
    "cues": {
        "jg-6-12": {"effects": {"presence": {"x": 680, "y": 300, "r": 70}}},
        "jg-6-16": {"effects": {"presence": False}},
        "jg-6-38": {"light": "day", "props": {"id": "fleece", "kind": "fleece", "x": 480, "y": 400, "wet": True}},
        "jg-6-40": {"props": {"id": "fleece", "kind": "fleece", "x": 480, "y": 400, "wet": False, "dewGround": True}},
        "jg-7-2": {"set": {f"x{i}": {"x": -60} for i in range(10)}},
        "jg-7-8": {"set": {f"x{i}": {"x": 1020} for i in range(10, 16)}},
        "jg-7-16": {"set": {f"m{i}": {"carry": "jar"} for i in range(10)}},
        "jg-7-19": {"set": {f"m{i}": {"x": 620 + (i % 5) * 60, "y": 180 + (i // 5) * 60} for i in range(10)}},
        "jg-7-20": {"set": {f"m{i}": {"carry": "torch"} for i in range(10)}, "props": {"id": "jars", "kind": "jars", "x": 300, "y": 470, "n": 6, "broken": True}},
        "jg-shards": {"light": "evening", "props": {"id": "shards", "kind": "jars", "x": 700, "y": 200, "n": 7, "broken": True}},
    },
    "lineSounds": {"jg-7-20": "land_rising", "jg-6-12": "soft_light_burst"},
    "loops": {"land": [["soft_ambient_garden", 0.15]]},
    "intro": ["You are a potter's child in Ophrah. Shape jars, fire the kiln, and watch what Gideon does with them."],
}

if __name__ == "__main__":
    build(chapter, look)
