"""Chapter 19: Manna (Exodus 15:22-25, 16, 17:1-13, in parts). A child in the camp.

The battle with Amalek is seen from the hill where Moses held up his
hands (Exodus 17:10), far above the fighting.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

E = "Exodus"

chapter = {
    "id": "19-manna", "number": 19, "title": "Manna", "witness": "A child in the camp",
    "passages": [f"{E} 15:22-25", f"{E} 16:2-4", f"{E} 16:13-21", f"{E} 16:31", f"{E} 16:35", f"{E} 17:1-13"],
    "words": [
        W("מָרָה", "Marah", "bitter", f"{E} 15:23"),
        W("מָן", "man", "manna; the Hebrew sounds like asking, what is it?", f"{E} 16:15"),
        W("מְרִיבָה", "Merivah", "Meribah; striving, or quarrel", f"{E} 17:7"),
    ],
    "scenes": [
        {
            "id": "mn-marah", "title": "Bitter water",
            "intro": [D("mn-thirst", "Three days into the wilderness of Shur. Your water skin is flat and dry.")],
            "tasks": [T("t-mn-carry", "carry water skin", "You carry the empty skin anyway, in case.")],
            "event": [
                R("mn-15-22", f"{E} 15:22", "Moses brought Israel from the Red sea into the wilderness of Shur, and they went three days in the wilderness and found no water."),
                S("mn-15-23", f"{E} 15:23"),
                S("mn-15-24", f"{E} 15:24"),
                R("mn-15-25", f"{E} 15:25", "Moses cried unto the LORD, and the LORD shewed him a tree, which when he had cast into the waters, the waters were made sweet. There he made for them a statute and an ordinance, and there he proved them."),
            ],
            "beats": [
                B("mn-shur", "watch", ["mn-15-22"], "Walk with the camp."),
                B("mn-pool", "near pool", ["mn-15-23", "mn-15-24"], "Run ahead to the water."),
                B("mn-sweet", "ask", ["mn-15-25"], ask=("How were the waters made sweet?", [
                    opt("Moses cast a tree into the waters", "mn-15-25"), opt("It rained all night"), opt("They dug a new well")])),
            ],
            "marks": [
                M("mn-15-23", "They could not drink of the waters of Marah"),
                M("mn-15-25", "The waters were made sweet"),
            ],
        },
        {
            "id": "mn-morning", "title": "What is it?",
            "intro": [D("mn-hungry", "In the wilderness of Sin there is no bread. The grown ups talk about the meat pots of Egypt.")],
            "tasks": [T("t-mn-gather", "gather manna", "You scoop the small white rounds into a bowl. They melt if you are slow.")],
            "event": [
                R("mn-16-2", f"{E} 16:2-3", "The whole congregation murmured against Moses and Aaron, saying it would have been better to die in Egypt, when they sat by the flesh pots and did eat bread to the full."),
                S("mn-16-4", f"{E} 16:4"),
                S("mn-16-13", f"{E} 16:13"),
                S("mn-16-14", f"{E} 16:14"),
                S("mn-16-15", f"{E} 16:15"),
                R("mn-16-16", f"{E} 16:16-18", "Every man was to gather an omer for each person in his tent. Some gathered more, some less, but when they measured it, he that gathered much had nothing over, and he that gathered little had no lack."),
                R("mn-16-19", f"{E} 16:19-20", "Moses said, let no man leave of it till the morning. Some left of it until the morning, and it bred worms and stank, and Moses was wroth with them."),
                S("mn-16-21", f"{E} 16:21"),
                S("mn-16-31", f"{E} 16:31"),
                S("mn-16-35", f"{E} 16:35"),
            ],
            "beats": [
                B("mn-murmur", "watch", ["mn-16-2", "mn-16-4"], "Listen to the camp."),
                B("mn-quail", "rest", ["mn-16-13"], "Sleep until morning."),
                B("mn-dew", "watch", ["mn-16-14"], "Look at the ground at dawn."),
                B("mn-what", "ask", ["mn-16-15"], ask=("What do the people say when they see it?", [
                    opt("It is manna, for they wist not what it was", "mn-16-15"), opt("It is snow"), opt("It is salt from the sea")])),
                B("mn-omer", "near tent", ["mn-16-16", "mn-16-19"], "Carry your bowl back to the tent."),
                B("mn-melt", "watch", ["mn-16-21", "mn-16-31", "mn-16-35"], "Watch the sun rise higher."),
            ],
            "marks": [
                M("mn-16-4", "I will rain bread from heaven for you"),
                M("mn-16-13", "At even the quails came up"),
                M("mn-16-15", "This is the bread which the LORD hath given you"),
                M("mn-16-31", "Like coriander seed, white; like wafers made with honey"),
                M("mn-16-35", "Forty years"),
            ],
        },
        {
            "id": "mn-rock", "title": "Water from the rock",
            "intro": [D("mn-rephidim", "At Rephidim there is no water at all. Your little brother cries without tears.")],
            "tasks": [T("t-mn-jar", "fetch jar", "You carry the family jar and stand close to the front.")],
            "event": [
                R("mn-17-1", f"{E} 17:1-3", "The congregation journeyed from the wilderness of Sin and pitched in Rephidim, and there was no water for the people to drink. They chode with Moses, saying, give us water, wherefore is this that thou hast brought us up out of Egypt, to kill us and our children and our cattle with thirst?"),
                R("mn-17-4", f"{E} 17:4-5", "Moses cried unto the LORD, what shall I do unto this people? They be almost ready to stone me. He was told to go on before the people with the elders, and to take his rod in his hand."),
                S("mn-17-6", f"{E} 17:6"),
                R("mn-17-7", f"{E} 17:7", "He called the name of the place Massah, and Meribah, because of the chiding of the children of Israel, and because they tempted the LORD, saying, is the LORD among us, or not?"),
            ],
            "beats": [
                B("mn-chide", "watch", ["mn-17-1", "mn-17-4"], "Watch the crowd at Moses' tent."),
                B("mn-horeb", "near rock", ["mn-17-6"], "Follow the elders to the rock."),
                B("mn-named", "ask", ["mn-17-7"], ask=("What did the people ask that gave the place its name?", [
                    opt("Is the LORD among us, or not?", "mn-17-7"), opt("Where is Pharaoh now?"), opt("When will we reach the land?")])),
            ],
            "marks": [
                M("mn-17-1", "No water for the people to drink"),
                M("mn-17-6", "Thou shalt smite the rock"),
                M("mn-17-7", "Massah, and Meribah"),
            ],
        },
        {
            "id": "mn-hill", "title": "Hands held up",
            "intro": [D("mn-amalek", "Men run into camp shouting. Amalek has come to fight.")],
            "tasks": [T("t-mn-stone", "bring stone", "You roll a flat stone up the slope, a little at a time.")],
            "event": [
                R("mn-17-8", f"{E} 17:8-9", "Then came Amalek and fought with Israel in Rephidim. Moses told Joshua to choose men and go out to fight, and said that tomorrow he would stand on the top of the hill with the rod of God in his hand."),
                R("mn-17-10", f"{E} 17:10", "Joshua did as Moses had said and fought with Amalek, and Moses, Aaron and Hur went up to the top of the hill."),
                S("mn-17-11", f"{E} 17:11"),
                S("mn-17-12", f"{E} 17:12"),
                R("mn-17-13", f"{E} 17:13", "Joshua discomfited Amalek and his people with the edge of the sword."),
            ],
            "beats": [
                B("mn-fight", "watch", ["mn-17-8", "mn-17-10"], "Watch the men go out."),
                B("mn-up", "near moses", ["mn-17-11"], "Climb up the hill behind Moses."),
                B("mn-held", "ask", ["mn-17-12", "mn-17-13"], ask=("Moses' hands grow heavy. What do Aaron and Hur do?", [
                    opt("Sit him on a stone and hold up his hands until sunset", "mn-17-12"), opt("Take the rod from him"), opt("Carry him down the hill")])),
            ],
            "marks": [
                M("mn-17-11", "When Moses held up his hand, Israel prevailed"),
                M("mn-17-12", "His hands were steady until the going down of the sun"),
            ],
        },
    ],
    "retell": {
        "teller": "The old one from the camp", "listener": "A child",
        "intro": [D("rt-mn", "One who gathered manna every morning for forty years tells it, and the child tells it back.")],
        "cards": [
            pick("c-mn-marah", "What made the waters of Marah sweet?", "Something Moses was shown.",
                 opt("A tree cast into the waters", "mn-15-25"), opt("A stone from Egypt"), opt("Honey from the rock")),
            pick("c-mn-rule", "What happened to manna kept until morning?", "Except before the sabbath.",
                 opt("It bred worms and stank", "mn-16-19"), opt("It turned to gold"), opt("It doubled")),
            pick("c-mn-taste", "What did manna taste like?", "Wafers.",
                 opt("Like wafers made with honey", "mn-16-31"), opt("Like salt fish"), opt("Like bitter herbs")),
            order("c-mn-order", "Put these in order.", "From Shur to Rephidim.",
                  ("Bitter water at Marah", "mn-15-23"), ("Quails at evening", "mn-16-13"),
                  ("Manna in the morning", "mn-16-14"), ("Water from the rock in Horeb", "mn-17-6"),
                  ("Moses' hands held up until sunset", "mn-17-12")),
            pick("c-mn-hands", "What happened when Moses let down his hand?", "The battle turned.",
                 opt("Amalek prevailed", "mn-17-11"), opt("The sun stood still"), opt("The rock gave water")),
        ],
    },
}

camp = [{"id": f"p{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 140 + (i * 97) % 680, "y": 360 + (i * 53) % 180} for i in range(10)]
moses = {"id": "moses", "kind": "person", "figure": "man", "x": 480, "y": 300, "carry": "staff"}
tents = [{"id": f"t{i}", "kind": "tent", "x": x, "y": y} for i, (x, y) in enumerate([(160, 200), (320, 170), (640, 180), (800, 220)])]

look = {
    "player": "child",
    "spots": {"pool": {"x": 640, "y": 380}, "tent": {"x": 320, "y": 210}, "rock": {"x": 720, "y": 330}},
    "scenes": {
        "mn-marah": {"mode": "land", "biome": "desert", "player": {"x": 200, "y": 500}, "props": [{"id": "pool", "kind": "pool", "x": 640, "y": 360, "bitter": True}],
                     "actors": camp + [moses]},
        "mn-morning": {"mode": "land", "biome": "desert", "light": "evening", "player": {"x": 480, "y": 480}, "props": tents, "actors": camp + [moses]},
        "mn-rock": {"mode": "land", "biome": "mountain", "player": {"x": 240, "y": 500},
                    "props": [{"id": "rock", "kind": "rock", "x": 720, "y": 320, "r": 60}] + tents[:2], "actors": camp + [moses]},
        "mn-hill": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 520},
                    "props": [{"id": "hill", "kind": "hilltop", "x": 700, "y": 260}, {"id": "seat", "kind": "rock", "x": 700, "y": 150, "r": 16}],
                    "actors": [moses, {"id": "aaron", "kind": "person", "figure": "man", "x": 440, "y": 320}, {"id": "hur", "kind": "person", "figure": "man", "x": 520, "y": 320},
                               {"id": "joshua", "kind": "person", "figure": "man", "x": 300, "y": 420}]},
    },
    "cues": {
        "mn-15-23": {"set": {"p0": {"x": 600, "y": 400}, "p1": {"x": 680, "y": 410}}},
        "mn-15-25": {"props": {"id": "pool", "kind": "pool", "x": 640, "y": 360, "bitter": False}},
        "mn-16-13": {"herd": [["bird", 18]], "light": "night"},
        "mn-16-14": {"light": "day", "effects": {"manna": True}},
        "mn-16-21": {"effects": {"manna": False}},
        "mn-17-6": {"props": {"id": "rock", "kind": "rock", "x": 720, "y": 320, "r": 60, "water": True}, "set": {"moses": {"x": 660, "y": 330}}},
        "mn-17-10": {"set": {"moses": {"x": 680, "y": 140}, "aaron": {"x": 650, "y": 150}, "hur": {"x": 720, "y": 150}, "joshua": {"x": 120, "y": 560}},
                     "add": [{"id": f"f{i}", "kind": "person", "figure": "man", "x": 80 + i * 60, "y": 560} for i in range(8)], "effects": {"dim": 0.1}},
        "mn-17-13": {"effects": {"dim": False}, "light": "evening"},
    },
    "lineSounds": {"mn-17-6": "gentle_river", "mn-16-13": "soft_beasts"},
    "loops": {"land": [["soft_wind_over_waters", 0.12]]},
    "intro": ["You are a child in the camp in the wilderness. Gather manna each morning, fetch water where there is any, and follow the elders."],
}

if __name__ == "__main__":
    build(chapter, look)
