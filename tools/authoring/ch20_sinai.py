"""Chapter 20: Sinai (Exodus 19, 20:1-21, 24:3-8). A child at the foot of the mountain.

God is not shown: the mountain is cloud, smoke, fire and the sound of the
trumpet, as Exodus 19:16-19 describes. The commandments are quoted whole.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

E = "Exodus"

chapter = {
    "id": "20-sinai", "number": 20, "title": "Sinai", "witness": "A child at the foot of Sinai",
    "passages": [f"{E} 19:1-25", f"{E} 20:1-21", f"{E} 24:3-8"],
    "notes": ["Jewish tradition counts the commandments a little differently from most Christian traditions, beginning with I am the LORD thy God. The Quran also gives a list of commands to Moses' people in Surah 17, verses 22 to 39, and speaks of the covenant at the mountain."],
    "words": [
        W("שׁוֹפָר", "shofar", "trumpet; a ram's horn", f"{E} 19:16"),
        W("שַׁבָּת", "Shabbat", "sabbath; rest", f"{E} 20:8"),
        W("בְּרִית", "berit", "covenant", f"{E} 24:7"),
    ],
    "scenes": [
        {
            "id": "sn-camp", "title": "Before the mount",
            "intro": [D("sn-you", "You are a child in the camp. In the third month out of Egypt the camp comes to a mountain and stops.")],
            "tasks": [T("t-sn-water", "carry water", "You carry water from the brook that runs down the mountain.")],
            "event": [
                R("sn-19-1", f"{E} 19:1-2", "In the third month after the children of Israel were gone forth out of Egypt, they came into the wilderness of Sinai, and there Israel camped before the mount."),
                R("sn-19-3", f"{E} 19:3", "Moses went up unto God, and the LORD called unto him out of the mountain, to say to the house of Jacob and the children of Israel:"),
                S("sn-19-4", f"{E} 19:4"),
                S("sn-19-5", f"{E} 19:5"),
                R("sn-19-6", f"{E} 19:6-7", "They would be unto him a kingdom of priests, and an holy nation. Moses came and called the elders and laid before them all these words."),
                S("sn-19-8", f"{E} 19:8"),
                R("sn-19-9", f"{E} 19:9", "The LORD said he would come in a thick cloud, that the people might hear when he spoke with Moses, and believe him for ever."),
            ],
            "beats": [
                B("sn-arrive", "watch", ["sn-19-1", "sn-19-3"], "Watch Moses climb."),
                B("sn-eagle", "watch", ["sn-19-4", "sn-19-5", "sn-19-6"], "Listen when Moses comes down to the elders."),
                B("sn-answer", "ask", ["sn-19-8", "sn-19-9"], ask=("What did all the people answer together?", [
                    opt("All that the LORD hath spoken we will do", "sn-19-8"), opt("We will think on it"), opt("Let Moses go alone")])),
            ],
            "marks": [
                M("sn-19-4", "On eagles' wings"),
                M("sn-19-5", "A peculiar treasure unto me"),
                M("sn-19-8", "All that the LORD hath spoken we will do"),
            ],
        },
        {
            "id": "sn-bounds", "title": "The boundary",
            "intro": [D("sn-prepare", "For two days the camp washes. Clothes hang on every rope and bush.")],
            "tasks": [
                T("t-sn-wash", "wash clothes", "You beat your tunic on a stone in the brook and spread it in the sun."),
                T("t-sn-mark", "mark boundary", "You set a stone on the line, and another, a pace apart."),
            ],
            "event": [
                R("sn-19-10", f"{E} 19:10-11", "Moses was told to sanctify the people today and tomorrow, and let them wash their clothes, and be ready against the third day, for the third day the LORD would come down in the sight of all the people upon mount Sinai."),
                S("sn-19-12", f"{E} 19:12"),
                R("sn-19-13", f"{E} 19:13", "No hand was to touch it, whether man or beast. When the trumpet sounded long, they would come up to the mount."),
                R("sn-19-14", f"{E} 19:14-15", "Moses went down and sanctified the people, and they washed their clothes, and he told them to be ready against the third day."),
            ],
            "beats": [
                B("sn-sanctify", "watch", ["sn-19-10"], "Listen to Moses."),
                B("sn-line", "near boundary", ["sn-19-12", "sn-19-13"], "Carry stones to mark the boundary."),
                B("sn-ready", "rest", ["sn-19-14"], "Rest and be ready for the third day."),
            ],
            "marks": [
                M("sn-19-12", "Set bounds unto the people round about"),
                M("sn-19-13", "When the trumpet soundeth long"),
            ],
        },
        {
            "id": "sn-third", "title": "The third day",
            "intro": [D("sn-dawn", "Before light you wake to a sound like the whole sky cracking.")],
            "event": [
                S("sn-19-16", f"{E} 19:16"),
                S("sn-19-17", f"{E} 19:17"),
                S("sn-19-18", f"{E} 19:18"),
                S("sn-19-19", f"{E} 19:19"),
                R("sn-19-20", f"{E} 19:20-25", "The LORD came down upon the top of the mount and called Moses up. Moses was told to go down and charge the people not to break through unto the LORD to gaze, and to come up again with Aaron. So Moses went down unto the people and spake unto them."),
            ],
            "beats": [
                B("sn-thunder", "watch", ["sn-19-16"], "Look at the mountain."),
                B("sn-meet", "near boundary", ["sn-19-17", "sn-19-18"], "Go with the people to the foot of the mount."),
                B("sn-louder", "ask", ["sn-19-19", "sn-19-20"], ask=("As the trumpet sounds louder and louder, what is the mountain like?", [
                    opt("Altogether on a smoke, quaking greatly", "sn-19-18"), opt("Quiet and green"), opt("Covered in snow")])),
            ],
            "marks": [
                M("sn-19-16", "The voice of the trumpet exceeding loud"),
                M("sn-19-18", "As the smoke of a furnace"),
                M("sn-19-19", "Louder and louder"),
            ],
        },
        {
            "id": "sn-words", "title": "All these words",
            "intro": [D("sn-still", "Everyone stands behind the line of stones. No one moves.")],
            "event": [
                S("sn-20-1", f"{E} 20:1"),
                S("sn-20-2", f"{E} 20:2"),
                S("sn-20-3", f"{E} 20:3"),
                S("sn-20-4", f"{E} 20:4-6"),
                S("sn-20-7", f"{E} 20:7"),
                S("sn-20-8", f"{E} 20:8"),
                S("sn-20-9", f"{E} 20:9-11"),
                S("sn-20-12", f"{E} 20:12"),
                S("sn-20-13", f"{E} 20:13"),
                S("sn-20-14", f"{E} 20:14"),
                S("sn-20-15", f"{E} 20:15"),
                S("sn-20-16", f"{E} 20:16"),
                S("sn-20-17", f"{E} 20:17"),
                S("sn-20-18", f"{E} 20:18"),
                S("sn-20-19", f"{E} 20:19"),
                S("sn-20-20", f"{E} 20:20"),
                S("sn-20-21", f"{E} 20:21"),
            ],
            "beats": [
                B("sn-first", "watch", ["sn-20-1", "sn-20-2", "sn-20-3", "sn-20-4"], "Listen."),
                B("sn-name", "watch", ["sn-20-7"], "Listen."),
                B("sn-sabbath", "ask", ["sn-20-8", "sn-20-9"], ask=("Which day is to be kept holy?", [
                    opt("The sabbath day, the seventh", "sn-20-8"), opt("The first day of each month"), opt("The day they left Egypt")])),
                B("sn-honour", "watch", ["sn-20-12", "sn-20-13", "sn-20-14", "sn-20-15", "sn-20-16", "sn-20-17"], "Listen."),
                B("sn-afar", "near camp", ["sn-20-18", "sn-20-19"], "Step back with the people."),
                B("sn-fear", "watch", ["sn-20-20", "sn-20-21"], "Watch Moses."),
            ],
            "marks": [
                M("sn-20-2", "Out of the house of bondage"),
                M("sn-20-3", "No other gods before me"),
                M("sn-20-8", "Remember the sabbath day"),
                M("sn-20-12", "Honour thy father and thy mother"),
                M("sn-20-19", "Speak thou with us, and we will hear"),
                M("sn-20-21", "The thick darkness where God was"),
            ],
        },
        {
            "id": "sn-covenant", "title": "The book of the covenant",
            "intro": [D("sn-altar", "Early in the morning there is work again: stones to carry for an altar under the hill.")],
            "tasks": [T("t-sn-stones", "carry stones", "You carry a stone for one of the twelve pillars.")],
            "event": [
                S("sn-24-3", f"{E} 24:3"),
                S("sn-24-4", f"{E} 24:4"),
                R("sn-24-5", f"{E} 24:5-6", "He sent young men of the children of Israel, who offered burnt offerings and peace offerings of oxen. Moses took half of the blood and put it in basons, and half he sprinkled on the altar."),
                S("sn-24-7", f"{E} 24:7"),
                R("sn-24-8", f"{E} 24:8", "Moses took the blood and sprinkled it on the people, and said, behold the blood of the covenant, which the LORD hath made with you concerning all these words."),
            ],
            "beats": [
                B("sn-told", "watch", ["sn-24-3"], "Gather to hear Moses."),
                B("sn-pillars", "near pillars", ["sn-24-4", "sn-24-5"], "Carry your stone to the pillars."),
                B("sn-book", "ask", ["sn-24-7", "sn-24-8"], ask=("Moses reads the book of the covenant. What do the people say?", [
                    opt("All that the LORD hath said will we do, and be obedient", "sn-24-7"), opt("It is too much"), opt("Read it again tomorrow")])),
            ],
            "marks": [
                M("sn-24-4", "Twelve pillars, for the twelve tribes"),
                M("sn-24-7", "The book of the covenant"),
            ],
        },
    ],
    "retell": {
        "teller": "The old one who stood at Sinai", "listener": "A child",
        "intro": [D("rt-sn", "One who stood behind the line of stones as a child tells it, and the listener tells it back.")],
        "cards": [
            pick("c-sn-wings", "How did the LORD say he had brought them out of Egypt?", "A great bird.",
                 opt("On eagles' wings", "sn-19-4"), opt("In chariots"), opt("On the backs of camels")),
            pick("c-sn-mount", "What was mount Sinai like on the third day?", "Smoke and trembling.",
                 opt("Altogether on a smoke, and the whole mount quaked", "sn-19-18"), opt("Lit by the sun and silent"), opt("Flooded with water")),
            order("c-sn-order", "Put these commandments in order.", "As they were spoken.",
                  ("No other gods before me", "sn-20-3"), ("Not take the name of the LORD in vain", "sn-20-7"),
                  ("Remember the sabbath day", "sn-20-8"), ("Honour thy father and thy mother", "sn-20-12"),
                  ("Thou shalt not kill", "sn-20-13")),
            pick("c-sn-afraid", "When the people saw the thunderings and the smoke, what did they ask Moses?", "They stood afar off.",
                 opt("Speak thou with us, and we will hear", "sn-20-19"), opt("Take us back to Egypt"), opt("Let us climb up too")),
            pick("c-sn-answer", "What did the people say twice, at Sinai?", "They answered with one voice.",
                 opt("All the words which the LORD hath said will we do", "sn-24-3"), opt("We have heard enough"), opt("Moses is our king")),
        ],
    },
}

people = [{"id": f"p{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 120 + (i * 89) % 720, "y": 420 + (i * 41) % 140} for i in range(12)]
moses = {"id": "moses", "kind": "person", "figure": "man", "x": 480, "y": 360, "carry": "staff"}
mount = {"id": "sinai", "kind": "hilltop", "x": 480, "y": 260}
tents = [{"id": f"t{i}", "kind": "tent", "x": x, "y": y} for i, (x, y) in enumerate([(120, 470), (300, 520), (680, 520), (850, 470)])]
line = [{"id": f"b{i}", "kind": "stones", "x": 180 + i * 80, "y": 330, "n": 2} for i in range(8)]

look = {
    "player": "child",
    "spots": {"boundary": {"x": 480, "y": 360}, "camp": {"x": 480, "y": 520}, "pillars": {"x": 480, "y": 330}},
    "scenes": {
        "sn-camp": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 540}, "props": [mount] + tents, "actors": people + [moses]},
        "sn-bounds": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 540}, "props": [mount] + tents + line[:3], "actors": people + [moses]},
        "sn-third": {"mode": "land", "biome": "mountain", "light": "evening", "player": {"x": 300, "y": 540}, "props": [mount] + tents + line,
                     "actors": people + [moses], "effects": {"mountainCloud": {"x": 480, "y": 110}}},
        "sn-words": {"mode": "land", "biome": "mountain", "light": "evening", "player": {"x": 480, "y": 400}, "props": [mount] + line,
                     "actors": [{**p, "y": 380 + (p["y"] - 420) // 3} for p in people] + [moses],
                     "effects": {"mountainCloud": {"x": 480, "y": 110}, "smoke": {"x": 480, "y": 140}}},
        "sn-covenant": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 520},
                        "props": [mount, {"id": "altar", "kind": "altar", "x": 480, "y": 330}] + [{"id": f"pl{i}", "kind": "stones", "x": 300 + i * 32, "y": 360, "pillar": True} for i in range(6)],
                        "actors": people + [moses]},
    },
    "cues": {
        "sn-19-3": {"set": {"moses": {"x": 480, "y": 120}}},
        "sn-19-6": {"set": {"moses": {"x": 480, "y": 360}}},
        "sn-19-9": {"effects": {"mountainCloud": {"x": 480, "y": 110}}},
        "sn-19-12": {"props": line},
        "sn-19-16": {"effects": {"mountainCloud": {"x": 480, "y": 100}}, "light": "evening"},
        "sn-19-18": {"effects": {"smoke": [{"x": 440, "y": 140}, {"x": 520, "y": 150}], "fireFall": {"x": 480, "y": 130}}},
        "sn-19-20": {"set": {"moses": {"x": 480, "y": 130}}, "effects": {"fireFall": False}},
        "sn-20-18": {"set": {f"p{i}": {"y": 520} for i in range(12)}},
        "sn-20-21": {"set": {"moses": {"x": 480, "y": 160}}},
        "sn-24-4": {"props": [{"id": f"pl{i}", "kind": "stones", "x": 300 + i * 32, "y": 360, "pillar": True} for i in range(12)]},
        "sn-24-5": {"effects": {"smoke": {"x": 480, "y": 300}}},
    },
    "lineSounds": {"sn-19-16": "land_rising", "sn-19-19": "land_rising", "sn-20-1": "soft_wind_over_waters"},
    "loops": {"land": [["soft_wind_over_waters", 0.15]]},
    "intro": ["You are a child in the camp at the foot of mount Sinai. Carry water, wash your clothes, mark the boundary with stones, and listen."],
}

if __name__ == "__main__":
    build(chapter, look)
