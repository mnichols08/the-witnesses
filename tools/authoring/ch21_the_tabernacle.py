"""Chapter 21: The Tabernacle (Exodus 25-40, in parts). A helper to the craftsmen.

Played in the order the camp lived it: the calf while Moses was on the
mount, the second tablets, then the plan he was shown (Exodus 25, 31),
told when he came down, and the work. Leviticus is left for the codex.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

E = "Exodus"

chapter = {
    "id": "21-the-tabernacle", "number": 21, "title": "The Tabernacle", "witness": "A helper to the craftsmen",
    "passages": [f"{E} 25:1-9", f"{E} 31:1-6", f"{E} 32:1-8", f"{E} 32:15-20", f"{E} 34:1-4", f"{E} 35:20-29", f"{E} 36:5-7", f"{E} 40:33-38"],
    "notes": ["The book of Leviticus, which follows, sets out the offerings, the priesthood, the clean and the unclean, and the Day of Atonement, when the high priest went into the holiest place once a year. Jewish tradition keeps that day as Yom Kippur."],
    "words": [
        W("מִשְׁכָּן", "mishkan", "tabernacle; a dwelling place", f"{E} 25:9"),
        W("עֵגֶל", "egel", "calf", f"{E} 32:4"),
        W("כָּבוֹד", "kavod", "glory; weight, honor", f"{E} 40:34"),
    ],
    "scenes": [
        {
            "id": "tn-calf", "title": "Forty days",
            "intro": [D("tn-you", "You help the metalworkers in the camp: you work the bellows, sort scraps, and run errands. Moses has been up the mount a long time.")],
            "tasks": [T("t-tn-sort", "sort metals", "You sort the scraps: gold in one bowl, silver in another, brass on the cloth.")],
            "event": [
                S("tn-32-1", f"{E} 32:1"),
                R("tn-32-2", f"{E} 32:2-4", "Aaron told them to break off the golden earrings of their wives, sons and daughters and bring them. He received them, fashioned it with a graving tool after he had made it a molten calf, and they said, these be thy gods, O Israel, which brought thee up out of the land of Egypt."),
                D("tn-bellows", "You work the bellows until the gold runs. You do not like the shape it takes."),
                R("tn-32-5", f"{E} 32:5-6", "Aaron built an altar before it and proclaimed a feast to the LORD for tomorrow. They rose up early, offered burnt offerings, and the people sat down to eat and to drink, and rose up to play."),
                R("tn-32-7", f"{E} 32:7-8", "The LORD told Moses to go down, for his people had corrupted themselves, turned aside quickly out of the way, made a molten calf, worshipped it, and sacrificed to it."),
                R("tn-32-15", f"{E} 32:15", "Moses turned and went down from the mount with the two tables of the testimony in his hand, written on both their sides."),
                S("tn-32-16", f"{E} 32:16"),
                R("tn-32-17", f"{E} 32:17-18", "Joshua heard the noise of the people as they shouted and said there was a noise of war in the camp. Moses said it was not the voice of them that shout for mastery, but the noise of them that sing."),
                S("tn-32-19", f"{E} 32:19"),
                R("tn-32-20", f"{E} 32:20", "He took the calf they had made, burnt it in the fire, ground it to powder, strawed it upon the water, and made the children of Israel drink of it."),
            ],
            "beats": [
                B("tn-delay", "watch", ["tn-32-1", "tn-32-2"], "Watch the crowd at Aaron's tent."),
                B("tn-fire", "near furnace", ["tn-bellows"], "Go to the fire."),
                B("tn-feast", "watch", ["tn-32-5", "tn-32-7"], "Watch the feast."),
                B("tn-down", "near path", ["tn-32-15", "tn-32-16", "tn-32-17"], "Go to the foot of the mount path."),
                B("tn-broke", "ask", ["tn-32-19", "tn-32-20"], ask=("Moses sees the calf and the dancing. What does he do with the tables?", [
                    opt("Casts them out of his hands and breaks them", "tn-32-19"), opt("Gives them to Aaron"), opt("Sets them on the altar")])),
            ],
            "marks": [
                M("tn-32-1", "Moses delayed to come down"),
                M("tn-32-2", "A molten calf"),
                M("tn-32-16", "The writing was the writing of God"),
                M("tn-32-19", "Brake them beneath the mount"),
            ],
        },
        {
            "id": "tn-again", "title": "Two tables like the first",
            "intro": [D("tn-quiet", "The camp is very quiet for many days.")],
            "tasks": [T("t-tn-chips", "sweep chips", "You sweep up stone chips where Moses has been hewing.")],
            "event": [
                R("tn-34-1", f"{E} 34:1", "The LORD told Moses to hew two tables of stone like unto the first, and he would write on them the words that were in the first tables, which he brake."),
                R("tn-34-2", f"{E} 34:2-3", "He was to be ready in the morning and come up to the top of mount Sinai alone, and no man nor flock nor herd was to feed before that mount."),
                S("tn-34-4", f"{E} 34:4"),
            ],
            "beats": [
                B("tn-hew", "near moses", ["tn-34-1", "tn-34-2"], "Go to where Moses hews the stone."),
                B("tn-up", "ask", ["tn-34-4"], ask=("What does Moses carry up the mountain this time?", [
                    opt("Two tables of stone he hewed himself", "tn-34-4"), opt("The broken pieces of the first tables"), opt("The golden calf")])),
            ],
            "marks": [
                M("tn-34-1", "Hew thee two tables of stone like unto the first"),
                M("tn-34-4", "Rose up early in the morning"),
            ],
        },
        {
            "id": "tn-work", "title": "Willing hearts",
            "intro": [D("tn-plan", "Moses comes down and tells the whole camp what he was shown on the mount.")],
            "tasks": [
                T("t-tn-weave", "weave", "You pass the shuttle through blue and purple threads, the way the women showed you."),
                T("t-tn-timber", "carry timber", "You carry a plank of shittim wood to Bezaleel's bench."),
            ],
            "event": [
                R("tn-25-1", f"{E} 25:1-7", "The LORD told Moses to take an offering from every man that giveth it willingly with his heart: gold, silver and brass, blue, purple and scarlet, fine linen, goats' hair, rams' skins dyed red, badgers' skins, shittim wood, oil for the light, spices, onyx stones and stones to be set."),
                S("tn-25-8", f"{E} 25:8"),
                R("tn-25-9", f"{E} 25:9", "It was to be made after the pattern of the tabernacle that was shewed him, and all its instruments."),
                R("tn-31-1", f"{E} 31:1-6", "The LORD had called by name Bezaleel the son of Uri of the tribe of Judah, and filled him with the spirit of God, in wisdom and understanding and knowledge, to devise cunning works in gold, silver and brass, in cutting stones, and in carving timber. With him was Aholiab of the tribe of Dan."),
                R("tn-35-20", f"{E} 35:20-24", "All the congregation went out, and every one whose heart stirred him up and whose spirit made him willing brought the LORD's offering: bracelets, earrings, rings and tablets of gold, blue and purple and scarlet, fine linen, goats' hair, red skins of rams, badgers' skins, silver, brass and shittim wood."),
                S("tn-35-25", f"{E} 35:25"),
                R("tn-35-26", f"{E} 35:26-29", "The women whose heart stirred them up in wisdom spun goats' hair. The rulers brought onyx stones and stones for the ephod and breastplate, and spice and oil. The children of Israel brought a willing offering, every man and woman whose heart made them willing."),
                S("tn-36-5", f"{E} 36:5"),
                R("tn-36-6", f"{E} 36:6", "Moses gave commandment, and they caused it to be proclaimed throughout the camp, saying, let neither man nor woman make any more work for the offering. So the people were restrained from bringing."),
                S("tn-36-7", f"{E} 36:7"),
            ],
            "beats": [
                B("tn-told", "watch", ["tn-25-1", "tn-25-8", "tn-25-9"], "Listen to Moses."),
                B("tn-called", "near bezaleel", ["tn-31-1"], "Go to Bezaleel's bench."),
                B("tn-bring", "watch", ["tn-35-20", "tn-35-25", "tn-35-26"], "Watch the people bring their offerings."),
                B("tn-enough", "ask", ["tn-36-5", "tn-36-6", "tn-36-7"], ask=("Why did Moses tell the people to stop bringing?", [
                    opt("They had brought much more than enough", "tn-36-5"), opt("The gold was false"), opt("The work was cancelled")])),
            ],
            "marks": [
                M("tn-25-8", "That I may dwell among them"),
                M("tn-31-1", "Bezaleel and Aholiab"),
                M("tn-35-25", "The women that were wise hearted did spin"),
                M("tn-36-5", "Much more than enough"),
            ],
        },
        {
            "id": "tn-glory", "title": "The cloud on the tent",
            "intro": [D("tn-done", "The last hanging goes up. Everyone stands back to look.")],
            "event": [
                R("tn-40-33", f"{E} 40:33", "He reared up the court round about the tabernacle and the altar, and set up the hanging of the court gate. So Moses finished the work."),
                S("tn-40-34", f"{E} 40:34"),
                S("tn-40-35", f"{E} 40:35"),
                R("tn-40-36", f"{E} 40:36-38", "When the cloud was taken up from over the tabernacle, the children of Israel went onward in all their journeys, but if it was not taken up, they journeyed not. The cloud was on the tabernacle by day, and fire was on it by night, in the sight of all the house of Israel."),
            ],
            "beats": [
                B("tn-finished", "near court", ["tn-40-33"], "Carry the last pole to the court gate."),
                B("tn-filled", "watch", ["tn-40-34"], "Step back and look."),
                B("tn-moses", "ask", ["tn-40-35", "tn-40-36"], ask=("Why could Moses not enter the tent of the congregation?", [
                    opt("The cloud abode on it, and the glory of the LORD filled it", "tn-40-35"), opt("The door was locked"), opt("Aaron was inside")])),
            ],
            "marks": [
                M("tn-40-33", "So Moses finished the work"),
                M("tn-40-34", "The glory of the LORD filled the tabernacle"),
                M("tn-40-36", "Cloud by day, fire by night"),
            ],
        },
    ],
    "retell": {
        "teller": "The old craftsman", "listener": "A child",
        "intro": [D("rt-tn", "The old craftsman, who once worked Bezaleel's bellows, tells it, and the child tells it back.")],
        "cards": [
            pick("c-tn-calf", "What did the people make while Moses was on the mount?", "Out of earrings.",
                 opt("A molten calf of gold", "tn-32-2"), opt("A golden tent"), opt("A tower")),
            pick("c-tn-broke", "What did Moses break at the foot of the mount?", "Written by God.",
                 opt("The two tables of stone", "tn-32-19"), opt("The altar"), opt("His rod")),
            pick("c-tn-why", "Why was the sanctuary to be made?", "Dwell.",
                 opt("That I may dwell among them", "tn-25-8"), opt("To store the gold"), opt("To be a fortress")),
            order("c-tn-order", "Put these in order.", "From the calf to the glory.",
                  ("Aaron makes a molten calf", "tn-32-2"), ("Moses breaks the tables", "tn-32-19"),
                  ("He hews two new tables", "tn-34-4"), ("The people bring much more than enough", "tn-36-5"),
                  ("The glory of the LORD fills the tabernacle", "tn-40-34")),
            pick("c-tn-craft", "Who was filled with wisdom to make the works?", "Of the tribe of Judah.",
                 opt("Bezaleel, with Aholiab", "tn-31-1"), opt("Aaron, with Hur"), opt("Joshua, with Caleb")),
        ],
    },
}

people = [{"id": f"p{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 140 + (i * 89) % 700, "y": 400 + (i * 47) % 150} for i in range(10)]
moses = {"id": "moses", "kind": "person", "figure": "man", "x": 480, "y": 120, "carry": "staff"}
mount = {"id": "sinai", "kind": "hilltop", "x": 760, "y": 230}

look = {
    "player": "child",
    "spots": {"furnace": {"x": 300, "y": 400}, "path": {"x": 700, "y": 260}, "bezaleel": {"x": 620, "y": 380}, "court": {"x": 480, "y": 400}},
    "scenes": {
        "tn-calf": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 520},
                    "props": [mount, {"id": "furnace", "kind": "kiln", "x": 300, "y": 380}, {"id": "tent", "kind": "tent", "x": 460, "y": 220}],
                    "actors": people + [{"id": "aaron", "kind": "person", "figure": "man", "x": 420, "y": 300}]},
        "tn-again": {"mode": "land", "biome": "mountain", "light": "evening", "player": {"x": 200, "y": 520},
                     "props": [mount, {"id": "slab", "kind": "rock", "x": 560, "y": 420, "r": 28}],
                     "actors": [{**moses, "x": 520, "y": 410}]},
        "tn-work": {"mode": "land", "biome": "desert", "player": {"x": 200, "y": 520},
                    "props": [{"id": "gifts", "kind": "offerings", "x": 400, "y": 380}, {"id": "loom", "kind": "loom", "x": 220, "y": 340},
                              {"id": "loom2", "kind": "loom", "x": 160, "y": 380, "color": "#a83a3a"}, {"id": "wood", "kind": "timber", "x": 700, "y": 420},
                              {"id": "bench", "kind": "table", "x": 620, "y": 400}],
                    "actors": people + [{**moses, "x": 480, "y": 300}, {"id": "bezaleel", "kind": "person", "figure": "man", "x": 640, "y": 380}]},
        "tn-glory": {"mode": "land", "biome": "desert", "player": {"x": 300, "y": 540},
                     "props": [{"id": "tab", "kind": "tabernacle", "x": 480, "y": 330, "stage": 3}],
                     "actors": people[:6] + [{**moses, "x": 520, "y": 390}]},
    },
    "cues": {
        "tn-32-2": {"props": {"id": "calf", "kind": "statue", "x": 520, "y": 380, "h": 40}},
        "tn-32-5": {"props": {"id": "altar", "kind": "altar", "x": 600, "y": 400}, "set": {f"p{i}": {"x": 480 + (i % 5) * 40, "y": 430 + (i // 5) * 30} for i in range(10)}},
        "tn-32-15": {"add": {**moses, "x": 760, "y": 120, "carry": "scroll"}},
        "tn-32-19": {"set": {"moses": {"x": 640, "y": 300, "carry": None}}, "props": {"id": "shards", "kind": "stones", "x": 650, "y": 320, "n": 5}},
        "tn-32-20": {"removeProps": "calf", "effects": {"smoke": {"x": 300, "y": 360}}},
        "tn-34-4": {"set": {"moses": {"x": 760, "y": 110, "carry": "scroll"}}},
        "tn-35-20": {"props": {"id": "gifts", "kind": "offerings", "x": 400, "y": 380}},
        "tn-36-5": {"props": [{"id": "gifts2", "kind": "offerings", "x": 340, "y": 410}, {"id": "gifts3", "kind": "offerings", "x": 460, "y": 420}]},
        "tn-40-34": {"props": {"id": "tab", "kind": "tabernacle", "x": 480, "y": 330, "stage": 3, "cloud": True}},
        "tn-40-36": {"light": "evening", "effects": {"pillar": {"x": 480, "kind": "fire"}}},
    },
    "lineSounds": {"tn-32-19": "land_rising", "tn-40-34": "celestial_appearance"},
    "loops": {"land": [["soft_wind_over_waters", 0.12]]},
    "intro": ["You help the craftsmen in the camp at Sinai. Sort the metals, work the bellows, weave, and carry timber."],
}

if __name__ == "__main__":
    build(chapter, look)
