"""Chapter 49: By the River (Psalm 137:1-6; Ezekiel 1:1, 1:4, 1:26-28, 3:15, 37:1-14). A captive child by the river.

The child of the last chapter, now in Babylon. Ezekiel's visions are
his own words, shown only as light and cloud; the child sees the
prophet, not the vision. The valley of bones is told as Ezekiel told it.
Psalm 137:7-9, a cry against Edom and Babylon, is left for the codex.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

PS = "Psalms"
EZ = "Ezekiel"

chapter = {
    "id": "49-by-the-river", "number": 49, "title": "By the River", "witness": "A captive child by the river",
    "passages": [f"{PS} 137:1-6", f"{EZ} 1:1", f"{EZ} 1:4", f"{EZ} 1:26-28", f"{EZ} 3:15", f"{EZ} 37:1-14"],
    "words": [
        W("נַהֲרוֹת בָּבֶל", "naharot Bavel", "the rivers of Babylon", f"{PS} 137:1"),
        W("כְּבָר", "Kevar", "Chebar, a river or canal in Babylon", f"{EZ} 1:1"),
        W("רוּחַ", "ruach", "breath; also wind, and spirit", f"{EZ} 37:9"),
    ],
    "scenes": [
        {
            "id": "rv-willows", "title": "Upon the willows",
            "intro": [D("bv-you", "You were carried away from Jerusalem as a child. Now you dig canals by the rivers of Babylon, where the land is flat and green and not your own.")],
            "tasks": [
                T("t-bv-dig", "dig canal", "You dig the canal bank with a wooden spade and pile the mud behind you."),
                T("t-bv-gather", "gather reeds", "You cut reeds at the edge of the canal for baskets."),
            ],
            "event": [
                S("bv-137-1", f"{PS} 137:1"),
                S("bv-137-2", f"{PS} 137:2"),
                S("bv-137-3", f"{PS} 137:3"),
                S("bv-137-4", f"{PS} 137:4"),
                S("bv-137-5", f"{PS} 137:5"),
                S("bv-137-6", f"{PS} 137:6"),
            ],
            "beats": [
                B("bv-wept", "rest", ["bv-137-1", "bv-137-2"], "Sit down by the river at the end of the day."),
                B("bv-song", "near guards", ["bv-137-3"], "Walk past the guards on the bank."),
                B("bv-strange", "ask", ["bv-137-4"], ask=("How shall we sing the LORD's song in what kind of land?", [
                    opt("A strange land", "bv-137-4"), opt("A dry land"), opt("A green land")])),
                B("bv-forget", "watch", ["bv-137-5", "bv-137-6"], "Listen to the old ones."),
            ],
            "marks": [
                M("bv-137-1", "There we sat down, yea, we wept"),
                M("bv-137-2", "We hanged our harps upon the willows"),
                M("bv-137-5", "If I forget thee, O Jerusalem"),
            ],
        },
        {
            "id": "rv-chebar", "title": "By the river Chebar",
            "intro": [D("bv-priest", "There is a priest among the captives, Ezekiel the son of Buzi. One day by the river Chebar he stands very still, staring north.")],
            "tasks": [T("t-bv-water", "carry water", "You carry water from the canal to the houses at Telabib.")],
            "event": [
                S("bv-ez-1-1", f"{EZ} 1:1"),
                S("bv-ez-1-4", f"{EZ} 1:4"),
                D("bv-see", "You look where he looks. You see weather coming, and a brightness in the cloud, and nothing else you can name."),
                R("bv-ez-1-26", f"{EZ} 1:26-28", "Ezekiel told of the likeness of a throne, and upon it a likeness as the appearance of a man, with brightness round about like the bow that is in the cloud in the day of rain. This was the appearance of the likeness of the glory of the LORD, and when he saw it, he fell upon his face."),
                S("bv-ez-3-15", f"{EZ} 3:15"),
            ],
            "beats": [
                B("bv-north", "near ezekiel", ["bv-ez-1-1", "bv-ez-1-4"], "Go to the priest standing by the river."),
                B("bv-cloud", "watch", ["bv-see", "bv-ez-1-26"], "Look north."),
                B("bv-astonished", "ask", ["bv-ez-3-15"], ask=("Afterward, how long did Ezekiel sit astonished at Telabib?", [
                    opt("Seven days", "bv-ez-3-15"), opt("Forty days"), opt("One night")])),
            ],
            "marks": [
                M("bv-ez-1-1", "The heavens were opened"),
                M("bv-ez-1-4", "A whirlwind came out of the north"),
                M("bv-ez-1-26", "The likeness of the glory of the LORD"),
            ],
        },
        {
            "id": "rv-bones", "title": "Can these bones live?",
            "intro": [D("bv-gather", "Years later the elders gather at Ezekiel's house. You sit at the back. He tells them what he saw in a valley.")],
            "event": [
                S("bv-37-1", f"{EZ} 37:1"),
                S("bv-37-2", f"{EZ} 37:2"),
                S("bv-37-3", f"{EZ} 37:3"),
                R("bv-37-4", f"{EZ} 37:4-6", "He was told to prophesy upon these bones and say, O ye dry bones, hear the word of the LORD: I will cause breath to enter into you, and ye shall live, and I will lay sinews upon you, and bring up flesh, and cover you with skin, and ye shall know that I am the LORD."),
                S("bv-37-7", f"{EZ} 37:7"),
                R("bv-37-8", f"{EZ} 37:8", "When he beheld, the sinews and the flesh came up upon them, and the skin covered them above, but there was no breath in them."),
                R("bv-37-9", f"{EZ} 37:9", "He was told to prophesy unto the wind: come from the four winds, O breath, and breathe upon these slain, that they may live."),
                S("bv-37-10", f"{EZ} 37:10"),
                S("bv-37-11", f"{EZ} 37:11"),
                R("bv-37-12", f"{EZ} 37:12-14", "He was told to prophesy: O my people, I will open your graves and bring you into the land of Israel, and shall put my spirit in you, and ye shall live, and I shall place you in your own land."),
            ],
            "beats": [
                B("bv-valley", "rest", ["bv-37-1", "bv-37-2"], "Sit at the back of the room and listen."),
                B("bv-live", "ask", ["bv-37-3"], ask=("Asked if the bones could live, what did Ezekiel answer?", [
                    opt("O Lord GOD, thou knowest", "bv-37-3"), opt("No, never"), opt("Yes, tomorrow")])),
                B("bv-shaking", "watch", ["bv-37-4", "bv-37-7", "bv-37-8"], "Keep listening."),
                B("bv-breath", "watch", ["bv-37-9", "bv-37-10"], "Keep listening."),
                B("bv-hope", "ask", ["bv-37-11", "bv-37-12"], ask=("What were the bones, Ezekiel said?", [
                    opt("The whole house of Israel", "bv-37-11"), opt("The army of Babylon"), opt("The bones of the kings")])),
            ],
            "marks": [
                M("bv-37-1", "The valley which was full of bones"),
                M("bv-37-3", "Son of man, can these bones live?"),
                M("bv-37-10", "An exceeding great army"),
                M("bv-37-11", "Our hope is lost"),
                M("bv-37-12", "I will open your graves"),
            ],
        },
    ],
    "retell": {
        "teller": "The captive from Jerusalem", "listener": "A child born in Babylon",
        "intro": [D("rt-bv", "By the canal, the one who was carried away tells it to a child born in Babylon, who has never seen Jerusalem. The child tells it back.")],
        "cards": [
            pick("c-bv-harps", "Where did they hang their harps?", "By the rivers.",
                 opt("Upon the willows", "bv-137-2"), opt("In the temple"), opt("On the city wall")),
            pick("c-bv-forget", "What did the singers promise never to forget?", "The city.",
                 opt("Jerusalem", "bv-137-5"), opt("Egypt"), opt("Their harps")),
            pick("c-bv-north", "What came out of the north as Ezekiel watched?", "By the river Chebar.",
                 opt("A whirlwind, a great cloud, and a fire", "bv-ez-1-4"), opt("An army"), opt("A flood")),
            order("c-bv-order", "Put these in order.", "From the willows to the valley.",
                  ("We hanged our harps upon the willows", "bv-137-2"), ("The heavens were opened by Chebar", "bv-ez-1-1"),
                  ("A valley full of dry bones", "bv-37-1"), ("Bone came together to his bone", "bv-37-7"),
                  ("Breath came into them, and they lived", "bv-37-10")),
            pick("c-bv-promise", "What was promised to the house of Israel?", "Graves opened.",
                 opt("I will bring you into the land of Israel", "bv-37-12"), opt("You will rule Babylon"), opt("You will never return")),
        ],
    },
}

look = {
    "player": "child",
    "spots": {"guards": {"x": 720, "y": 360}},
    "scenes": {
        "rv-willows": {"mode": "land", "biome": "riverbank", "riverY": 430, "light": "evening", "player": {"x": 200, "y": 380},
                       "props": [{"id": f"willow{i}", "kind": "tree", "x": 140 + i * 230, "y": 400, "w": 110} for i in range(4)],
                       "actors": [{"id": f"cap{i}", "kind": "person", "figure": ["man", "woman"][i % 2], "x": 260 + i * 70, "y": 400} for i in range(4)]
                       + [{"id": "guard1", "kind": "person", "figure": "man", "x": 720, "y": 340, "carry": "staff"}, {"id": "guard2", "kind": "person", "figure": "man", "x": 770, "y": 350, "carry": "staff"}]},
        "rv-chebar": {"mode": "land", "biome": "riverbank", "riverY": 460, "player": {"x": 200, "y": 400},
                      "props": [{"id": "house", "kind": "stonehouse", "x": 200, "y": 240}, {"id": "house2", "kind": "stonehouse", "x": 360, "y": 220}],
                      "actors": [{"id": "ezekiel", "kind": "person", "figure": "man", "x": 600, "y": 400}]},
        "rv-bones": {"mode": "land", "biome": "courtyard", "light": "evening", "player": {"x": 200, "y": 500},
                     "props": [{"id": "lamp", "kind": "lamp", "x": 480, "y": 380, "stand": True}],
                     "actors": [{"id": "ezekiel", "kind": "person", "figure": "man", "x": 520, "y": 330}]
                     + [{"id": f"el{i}", "kind": "person", "figure": "man", "x": 360 + (i % 4) * 80, "y": 420 + (i // 4) * 40} for i in range(8)]},
    },
    "cues": {
        "bv-137-2": {"set": {f"cap{i}": {"carry": "harp"} for i in range(4)}},
        "bv-137-3": {"set": {"guard1": {"x": 620, "y": 380}}},
        "bv-ez-1-4": {"effects": {"mountainCloud": {"x": 720, "y": 90}}, "wind": True},
        "bv-see": {"effects": {"presence": {"x": 720, "y": 100, "r": 90, "color": "255, 236, 190"}}},
        "bv-ez-1-26": {"set": {"ezekiel": {"pose": "lying"}}},
        "bv-ez-3-15": {"wind": False, "effects": {"mountainCloud": False, "presence": False}, "set": {"ezekiel": {"pose": None, "x": 300, "y": 300}}},
        "bv-37-1": {"props": {"id": "vision", "kind": "bones", "x": 480, "y": 160, "n": 40, "w": 700}},
        "bv-37-10": {"removeProps": "vision", "effects": {"presence": {"x": 480, "y": 150, "r": 140}}},
        "bv-37-12": {"effects": {"presence": False}},
    },
    "lineSounds": {"bv-ez-1-4": "soft_wind_over_waters", "bv-37-7": "land_rising", "bv-37-9": "soft_wind_over_waters"},
    "loops": {"land": [["gentle_river", 0.15]]},
    "intro": ["You were carried away from Jerusalem as a child. Now you dig canals and cut reeds by the rivers of Babylon, and listen to the captives' songs."],
}

if __name__ == "__main__":
    build(chapter, look)
