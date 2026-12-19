"""Chapter 50: The Furnace (Daniel 3). A metalworker's child at Dura.

The child works the bellows for the image of gold, and later for the
furnace. The fourth in the fire is shown only as light. Daniel 3 is in
Aramaic, so its words are Aramaic.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

DN = "Daniel"

chapter = {
    "id": "50-the-furnace", "number": 50, "title": "The Furnace", "witness": "A metalworker's child at Dura",
    "passages": [f"{DN} 3:1-30"],
    "notes": ["Daniel 3:25 in the King James Version reads, like the Son of God. The Aramaic can also be read, like a son of the gods, and many translations give it that way. The text leaves the fourth unnamed."],
    "words": [
        W("צְלֵם", "tzelem", "an image (Aramaic)", f"{DN} 3:1"),
        W("אַתּוּן נוּרָא", "attun nura", "the burning fiery furnace (Aramaic)", f"{DN} 3:6"),
        W("רְבִיעָאָה", "revi'a'ah", "the fourth (Aramaic)", f"{DN} 3:25"),
    ],
    "scenes": [
        {
            "id": "fu-image", "title": "The image of gold",
            "intro": [D("fu-you", "You work the bellows for a metalworker in Babylon. For months the whole shop has made one thing: sheets of gold for the king's image.")],
            "tasks": [
                T("t-fu-pump", "pump bellows", "You push the bellows down with both hands and the coals go white."),
                T("t-fu-sweep", "sweep filings", "You sweep up gold filings into a dish. Not one may be lost."),
            ],
            "event": [
                S("fu-3-1", f"{DN} 3:1"),
                R("fu-3-2", f"{DN} 3:2-3", "Nebuchadnezzar sent to gather the princes, governors, captains, judges, treasurers, counsellors, sheriffs and all the rulers of the provinces to the dedication of the image, and they stood before it."),
                R("fu-3-4", f"{DN} 3:4-6", "A herald cried aloud that when they heard the sound of the cornet, flute, harp, sackbut, psaltery, dulcimer and all kinds of musick, all people, nations and languages should fall down and worship the golden image, and whoso fell not down should the same hour be cast into the midst of a burning fiery furnace."),
                R("fu-3-7", f"{DN} 3:7", "When all the people heard the sound of the musick, they fell down and worshipped the golden image that Nebuchadnezzar the king had set up."),
            ],
            "beats": [
                B("fu-set", "watch", ["fu-3-1"], "Look out at the plain of Dura."),
                B("fu-gather", "near crowd", ["fu-3-2", "fu-3-4"], "Go with your master to the plain."),
                B("fu-music", "ask", ["fu-3-7"], ask=("When the music played, what were the people to do?", [
                    opt("Fall down and worship the golden image", "fu-3-4"), opt("Dance"), opt("Go home")])),
            ],
            "marks": [
                M("fu-3-1", "Threescore cubits high, in the plain of Dura"),
                M("fu-3-4", "A burning fiery furnace"),
            ],
        },
        {
            "id": "fu-three", "title": "Three who stood",
            "intro": [D("fu-standing", "Everyone is face down. You peek up. Far off, three men are still standing.")],
            "event": [
                R("fu-3-8", f"{DN} 3:8-12", "Certain Chaldeans came and accused the Jews to the king: there are certain Jews whom thou hast set over the affairs of the province of Babylon, Shadrach, Meshach and Abednego. These men, O king, have not regarded thee: they serve not thy gods, nor worship the golden image."),
                R("fu-3-13", f"{DN} 3:13-15", "Nebuchadnezzar in his rage and fury commanded them brought, and asked if it were true. He gave them one more chance to fall down at the sound of the musick, and if not, they would be cast the same hour into the furnace, and asked, who is that God that shall deliver you out of my hands?"),
                S("fu-3-16", f"{DN} 3:16"),
                S("fu-3-17", f"{DN} 3:17"),
                S("fu-3-18", f"{DN} 3:18"),
            ],
            "beats": [
                B("fu-accused", "watch", ["fu-3-8"], "Stay down, and watch."),
                B("fu-brought", "near king", ["fu-3-13"], "Creep closer to the king's seat."),
                B("fu-ifnot", "ask", ["fu-3-16", "fu-3-17", "fu-3-18"], ask=("What did the three say if God did not deliver them?", [
                    opt("Be it known, we will not serve thy gods", "fu-3-18"), opt("Then we will bow"), opt("Then we will run")])),
            ],
            "marks": [
                M("fu-3-8", "Shadrach, Meshach, and Abednego"),
                M("fu-3-17", "Our God whom we serve is able to deliver us"),
                M("fu-3-18", "But if not"),
            ],
        },
        {
            "id": "fu-fire", "title": "Seven times hotter",
            "intro": [D("fu-ordered", "Your master is ordered to heat the furnace. You work the bellows until your arms shake.")],
            "tasks": [T("t-fu-pump2", "pump bellows", "You pump the bellows. The heat comes through the wall at you.")],
            "event": [
                R("fu-3-19", f"{DN} 3:19", "Nebuchadnezzar was full of fury, and the form of his visage was changed, and he commanded that they should heat the furnace one seven times more than it was wont to be heated."),
                R("fu-3-20", f"{DN} 3:20-21", "He commanded the most mighty men of his army to bind Shadrach, Meshach and Abednego, and they were bound in their coats, their hosen, their hats and their other garments, and cast into the midst of the burning fiery furnace."),
                R("fu-3-22", f"{DN} 3:22-23", "Because the furnace was exceeding hot, the flame slew the men that took them up. And the three men fell down bound into the midst of the burning fiery furnace."),
                S("fu-3-24", f"{DN} 3:24"),
                S("fu-3-25", f"{DN} 3:25"),
            ],
            "beats": [
                B("fu-hotter", "near furnace", ["fu-3-19"], "Go to the bellows at the furnace."),
                B("fu-cast", "rest", ["fu-3-20", "fu-3-22"], "Keep pumping. Do not look up."),
                B("fu-four", "ask", ["fu-3-24", "fu-3-25"], ask=("The king looks into the fire. How many men does he see walking?", [
                    opt("Four, loose, walking in the midst of the fire", "fu-3-25"), opt("Three, bound"), opt("None")])),
            ],
            "marks": [
                M("fu-3-19", "One seven times more"),
                M("fu-3-25", "Four men loose, walking in the midst of the fire"),
            ],
        },
        {
            "id": "fu-out", "title": "No smell of fire",
            "intro": [D("fu-door", "The king goes near to the mouth of the furnace and calls in.")],
            "event": [
                R("fu-3-26", f"{DN} 3:26", "Nebuchadnezzar came near to the mouth of the burning fiery furnace and said, Shadrach, Meshach and Abednego, ye servants of the most high God, come forth, and come hither. And they came forth of the midst of the fire."),
                S("fu-3-27", f"{DN} 3:27"),
                R("fu-3-28", f"{DN} 3:28", "Nebuchadnezzar said, blessed be the God of Shadrach, Meshach and Abednego, who hath sent his angel and delivered his servants that trusted in him, and yielded their bodies, that they might not serve nor worship any god except their own God."),
                R("fu-3-29", f"{DN} 3:29-30", "He made a decree that no people should speak any thing amiss against their God, because there is no other God that can deliver after this sort. Then the king promoted Shadrach, Meshach and Abednego in the province of Babylon."),
            ],
            "beats": [
                B("fu-come", "watch", ["fu-3-26"], "Watch the mouth of the furnace."),
                B("fu-smell", "near three", ["fu-3-27"], "Go closer with the princes."),
                B("fu-blessed", "ask", ["fu-3-28", "fu-3-29"], ask=("What did the king say after?", [
                    opt("Blessed be the God of Shadrach, Meshach, and Abednego", "fu-3-28"), opt("Heat it again"), opt("Send them away from Babylon")])),
            ],
            "marks": [
                M("fu-3-27", "Nor the smell of fire had passed on them"),
                M("fu-3-28", "Sent his angel, and delivered his servants"),
            ],
        },
    ],
    "retell": {
        "teller": "The old metalworker", "listener": "A child",
        "intro": [D("rt-fu", "The old metalworker shows the child his burn scars from the bellows, and tells it. The child tells it back.")],
        "cards": [
            pick("c-fu-where", "Where did the king set up the image?", "A plain.",
                 opt("In the plain of Dura", "fu-3-1"), opt("In the temple at Jerusalem"), opt("By the river Chebar")),
            pick("c-fu-ifnot", "What did the three say before the fire?", "Our God is able. But if not.",
                 opt("Our God is able to deliver us; but if not, we will not serve thy gods", "fu-3-18"), opt("Spare us and we will bow"), opt("We did not hear the music")),
            order("c-fu-order", "Put these in order.", "From the image to the promotion.",
                  ("The golden image is set up", "fu-3-1"), ("The three do not fall down", "fu-3-8"),
                  ("The furnace is heated seven times more", "fu-3-19"), ("Four men walk in the fire", "fu-3-25"),
                  ("Not an hair singed, no smell of fire", "fu-3-27")),
            pick("c-fu-four", "What did the king see in the furnace?", "Loose, unhurt.",
                 opt("Four men walking in the midst of the fire", "fu-3-25"), opt("Three men burning"), opt("An empty furnace")),
            pick("c-fu-smell", "What was found on the three when they came out?", "Nothing at all.",
                 opt("Not an hair singed, nor the smell of fire", "fu-3-27"), opt("Burns on their hands"), opt("Ash on their coats")),
        ],
    },
}

three = [{"id": f"t{i}", "kind": "person", "figure": "man", "x": 720 + i * 40, "y": 400} for i in range(3)]
crowd = [{"id": f"c{i}", "kind": "person", "figure": ["man", "woman"][i % 2], "x": 160 + (i * 83) % 640, "y": 430 + (i * 31) % 120} for i in range(14)]

look = {
    "player": "child",
    "spots": {"crowd": {"x": 420, "y": 440}, "king": {"x": 300, "y": 340}, "furnace": {"x": 560, "y": 400}, "three": {"x": 600, "y": 400}},
    "scenes": {
        "fu-image": {"mode": "land", "biome": "plain", "player": {"x": 160, "y": 500},
                     "props": [{"id": "statue", "kind": "statue", "x": 620, "y": 320, "h": 260}, {"id": "kiln", "kind": "kiln", "x": 200, "y": 420}],
                     "actors": [{"id": "master", "kind": "person", "figure": "man", "x": 240, "y": 440}]},
        "fu-three": {"mode": "land", "biome": "plain", "player": {"x": 160, "y": 500},
                     "props": [{"id": "statue", "kind": "statue", "x": 620, "y": 300, "h": 260}, {"id": "throne", "kind": "throne", "x": 300, "y": 330}],
                     "actors": [{**c, "pose": "lying"} for c in crowd] + three + [{"id": "king", "kind": "person", "figure": "man", "x": 300, "y": 340}]},
        "fu-fire": {"mode": "land", "biome": "plain", "light": "evening", "player": {"x": 200, "y": 500},
                    "props": [{"id": "furnace", "kind": "furnace", "x": 560, "y": 380}, {"id": "statue", "kind": "statue", "x": 860, "y": 260, "h": 200}],
                    "actors": three + [{"id": "king", "kind": "person", "figure": "man", "x": 340, "y": 400}]},
        "fu-out": {"mode": "land", "biome": "plain", "light": "evening", "player": {"x": 200, "y": 500},
                   "props": [{"id": "furnace", "kind": "furnace", "x": 560, "y": 380}],
                   "actors": [{"id": "king", "kind": "person", "figure": "man", "x": 460, "y": 420}]
                   + [{"id": f"pr{i}", "kind": "person", "figure": "man", "x": 300 + i * 40, "y": 470} for i in range(5)]},
    },
    "cues": {
        "fu-3-2": {"add": crowd},
        "fu-3-7": {"set": {f"c{i}": {"pose": "lying"} for i in range(14)}},
        "fu-3-13": {"set": {f"t{i}": {"x": 360 + i * 40, "y": 380} for i in range(3)}},
        "fu-3-20": {"set": {f"t{i}": {"x": 540 + i * 20, "y": 360} for i in range(3)}},
        "fu-3-22": {"remove": [f"t{i}" for i in range(3)]},
        "fu-3-25": {"effects": {"presence": [{"x": 560, "y": 340, "r": 50}]}},
        "fu-3-26": {"add": [{"id": f"o{i}", "kind": "person", "figure": "man", "x": 560 + i * 40, "y": 410} for i in range(3)]},
        "fu-3-27": {"set": {f"o{i}": {"x": 600 + i * 40, "y": 430} for i in range(3)}},
    },
    "lineSounds": {"fu-3-25": "celestial_appearance", "fu-3-19": "flaming_sword_whoosh"},
    "loops": {"land": [["soft_wind_over_waters", 0.08]]},
    "intro": ["You work the bellows for a metalworker in Babylon. Pump the bellows, sweep the gold, and go out to the plain of Dura when the king calls everyone."],
}

if __name__ == "__main__":
    build(chapter, look)
