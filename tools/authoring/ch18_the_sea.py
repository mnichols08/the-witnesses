"""Chapter 18: The Sea (Exodus 13:17-22, 14:5-31, 15:1-2, 15:20-21). A child in the crowd.

The LORD going before the people is shown only as the pillar the text
names. The Egyptians in the sea are seen from the far shore, far off.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

E = "Exodus"

chapter = {
    "id": "18-the-sea", "number": 18, "title": "The Sea", "witness": "A child in the crowd",
    "passages": [f"{E} 13:17-22", f"{E} 14:5-31", f"{E} 15:1-2", f"{E} 15:20-21"],
    "words": [
        W("יַם־סוּף", "Yam Suf", "the Red sea; word for word, sea of reeds", f"{E} 13:18"),
        W("עַמּוּד עָנָן", "amud anan", "pillar of cloud", f"{E} 13:21"),
        W("תֹּף", "tof", "timbrel; a hand drum", f"{E} 15:20"),
    ],
    "scenes": [
        {
            "id": "se-way", "title": "The way of the wilderness",
            "intro": [D("se-you", "You are a child in the great crowd out of Egypt. You hold a goat's rope in one hand and your little brother's hand in the other.")],
            "tasks": [T("t-se-herd", "herd", "You pull the goat back into line. It wants every bush it sees.")],
            "event": [
                R("se-13-17", f"{E} 13:17-18", "God did not lead them by the way of the land of the Philistines, though that was near, lest the people repent when they saw war, but led them about through the way of the wilderness of the Red sea. They went up harnessed out of Egypt."),
                S("se-13-19", f"{E} 13:19"),
                R("se-13-20", f"{E} 13:20", "They took their journey from Succoth and encamped in Etham, in the edge of the wilderness."),
                S("se-13-21", f"{E} 13:21"),
                S("se-13-22", f"{E} 13:22"),
            ],
            "beats": [
                B("se-lead", "watch", ["se-13-17"], "Walk with the crowd."),
                B("se-bones", "near coffin", ["se-13-19"], "Walk beside the men carrying a heavy chest."),
                B("se-etham", "watch", ["se-13-20"], "Watch the camp go up at Etham."),
                B("se-pillar", "ask", ["se-13-21", "se-13-22"], ask=("What goes before the people by day and by night?", [
                    opt("A pillar of cloud by day, a pillar of fire by night", "se-13-21"), opt("A star"), opt("Moses with a torch")])),
            ],
            "marks": [
                M("se-13-19", "Moses took the bones of Joseph"),
                M("se-13-21", "A pillar of a cloud, a pillar of fire"),
            ],
        },
        {
            "id": "se-chase", "title": "Chariots",
            "intro": [D("se-camp", "The camp is set by the sea. Then someone on the rise shouts and points back the way you came.")],
            "tasks": [T("t-se-stay", "stay with family", "You keep hold of your brother's hand and stand close to your mother.")],
            "event": [
                R("se-14-5", f"{E} 14:5-9", "It was told the king of Egypt that the people fled, and his heart was turned against them. He made ready his chariot and took six hundred chosen chariots and all the chariots of Egypt, and pursued the children of Israel, and overtook them encamping by the sea."),
                S("se-14-10", f"{E} 14:10"),
                R("se-14-11", f"{E} 14:11-12", "They said to Moses, because there were no graves in Egypt, hast thou taken us away to die in the wilderness? It had been better for us to serve the Egyptians."),
                S("se-14-13", f"{E} 14:13"),
                S("se-14-14", f"{E} 14:14"),
            ],
            "beats": [
                B("se-pursue", "near rise", ["se-14-5", "se-14-10"], "Go up to the rise and look back."),
                B("se-cry", "watch", ["se-14-11"], "Watch the crowd."),
                B("se-stand", "ask", ["se-14-13", "se-14-14"], ask=("What does Moses tell the frightened people?", [
                    opt("Fear ye not, stand still, and see the salvation of the LORD", "se-14-13"), opt("Run to the mountains"), opt("Go back to Egypt")])),
            ],
            "marks": [
                M("se-14-5", "Six hundred chosen chariots"),
                M("se-14-13", "Stand still, and see the salvation of the LORD"),
                M("se-14-14", "The LORD shall fight for you"),
            ],
        },
        {
            "id": "se-cross", "title": "Through the midst of the sea",
            "intro": [D("se-night", "Night comes. The cloud has moved behind the camp, between you and the chariots.")],
            "event": [
                R("se-14-15", f"{E} 14:15-18", "The LORD told Moses to speak to the children of Israel that they go forward, and to lift up his rod and stretch his hand over the sea and divide it, that they might go on dry ground through the midst of the sea."),
                R("se-14-19", f"{E} 14:19-20", "The angel of God which went before the camp removed and went behind them, and the pillar of the cloud went from before their face and stood behind them. It was a cloud and darkness to the Egyptians, but gave light by night to Israel, so that the one came not near the other all the night."),
                S("se-14-21", f"{E} 14:21"),
                S("se-14-22", f"{E} 14:22"),
                D("se-walk", "You walk down onto the sea floor. It is firm under your feet. On both sides the water stands higher than a house."),
                R("se-14-23", f"{E} 14:23-25", "The Egyptians pursued and went in after them into the midst of the sea. In the morning watch the LORD troubled the host of the Egyptians and took off their chariot wheels, and they said, let us flee from the face of Israel."),
                R("se-14-26", f"{E} 14:26-28", "Moses stretched forth his hand over the sea, and the sea returned to his strength when the morning appeared. The waters covered the chariots and the horsemen and all the host of Pharaoh that came into the sea after them."),
                S("se-14-29", f"{E} 14:29"),
            ],
            "beats": [
                B("se-forward", "watch", ["se-14-15", "se-14-19"], "Watch the cloud move behind the camp."),
                B("se-wind", "watch", ["se-14-21", "se-14-22"], "Watch Moses at the water's edge."),
                B("se-floor", "near far-shore", ["se-walk"], "Walk through the sea to the far shore."),
                B("se-wheels", "watch", ["se-14-23", "se-14-26", "se-14-29"], "Look back from the far shore."),
            ],
            "marks": [
                M("se-14-19", "The pillar of the cloud stood behind them"),
                M("se-14-21", "A strong east wind all that night"),
                M("se-14-22", "A wall unto them on their right hand, and on their left"),
                M("se-14-29", "Upon dry land in the midst of the sea"),
            ],
        },
        {
            "id": "se-song", "title": "The song",
            "intro": [D("se-morning", "On the far shore people are laughing and weeping at once. Someone is beating a drum.")],
            "tasks": [T("t-se-dance", "dance", "You stamp and turn with the other children until you are dizzy.")],
            "event": [
                R("se-14-30", f"{E} 14:30-31", "Thus the LORD saved Israel that day out of the hand of the Egyptians, and the people feared the LORD, and believed the LORD and his servant Moses."),
                S("se-15-1", f"{E} 15:1"),
                S("se-15-2", f"{E} 15:2"),
                S("se-15-20", f"{E} 15:20"),
                S("se-15-21", f"{E} 15:21"),
            ],
            "beats": [
                B("se-saved", "watch", ["se-14-30", "se-15-1", "se-15-2"], "Listen to Moses and the people sing."),
                B("se-miriam", "near miriam", ["se-15-20"], "Go to the women with timbrels."),
                B("se-sang", "ask", ["se-15-21"], ask=("Who leads the women with a timbrel?", [
                    opt("Miriam the prophetess, the sister of Aaron", "se-15-20"), opt("Pharaoh's daughter"), opt("Sarah")])),
            ],
            "marks": [
                M("se-15-1", "Then sang Moses"),
                M("se-15-2", "The LORD is my strength and song"),
                M("se-15-20", "With timbrels and with dances"),
            ],
        },
    ],
    "retell": {
        "teller": "The old one who crossed", "listener": "A child",
        "intro": [D("rt-se", "Years later, one who crossed the sea as a child tells it, and the listener tells it back.")],
        "cards": [
            pick("c-se-bones", "What did Moses carry out of Egypt, as Joseph had asked?", "From the end of Genesis.",
                 opt("The bones of Joseph", "se-13-19"), opt("Pharaoh's crown"), opt("The cup of Joseph")),
            pick("c-se-pillar", "What led them by night?", "By day it was a cloud.",
                 opt("A pillar of fire", "se-13-21"), opt("The moon"), opt("A great star")),
            order("c-se-order", "Put these in order.", "From Etham to the song.",
                  ("They camp at Etham", "se-13-20"), ("Pharaoh's chariots draw near", "se-14-10"),
                  ("A strong east wind divides the sea", "se-14-21"), ("Israel walks on dry land in the midst of the sea", "se-14-29"),
                  ("Miriam takes a timbrel", "se-15-20")),
            pick("c-se-walls", "How did the waters stand as they crossed?", "Right and left.",
                 opt("As a wall on the right hand and on the left", "se-14-22"), opt("Frozen like ice"), opt("Low, up to their knees")),
            pick("c-se-song", "What did Miriam sing?", "She answered them.",
                 opt("Sing ye to the LORD, for he hath triumphed gloriously", "se-15-21"), opt("We are home at last"), opt("Pharaoh is king no more")),
        ],
    },
}

crowd = [{"id": f"c{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 120 + (i * 83) % 720, "y": 400 + (i * 37) % 160,
          "carry": ["sack", None, "jar", "wood"][i % 4]} for i in range(14)]

look = {
    "player": "child",
    "spots": {"coffin": {"x": 620, "y": 460}, "rise": {"x": 860, "y": 500}, "far-shore": {"x": 480, "y": 60}},
    "scenes": {
        "se-way": {
            "mode": "land", "biome": "desert", "player": {"x": 200, "y": 500},
            "props": [{"id": "coffin", "kind": "arkchest", "x": 620, "y": 470}],
            "actors": crowd + [{"id": "moses", "kind": "person", "figure": "man", "x": 560, "y": 360, "carry": "staff"}],
            "herd": [["goat", 4], ["lamb", 4], ["cow", 2]], "herdArea": {"x": 120, "y": 420, "w": 300, "h": 140},
            "effects": {"pillar": {"x": 700}},
        },
        "se-chase": {
            "mode": "land", "biome": "shore", "shoreY": 260, "player": {"x": 400, "y": 520},
            "props": [{"id": "tent", "kind": "tent", "x": 200, "y": 330}, {"id": "tent2", "kind": "tent", "x": 620, "y": 340}],
            "actors": crowd + [{"id": "moses", "kind": "person", "figure": "man", "x": 480, "y": 300, "carry": "staff"}],
            "effects": {"pillar": {"x": 480}},
        },
        "se-cross": {
            "mode": "land", "biome": "shore", "shoreY": 260, "light": "night", "player": {"x": 480, "y": 520},
            "actors": crowd + [{"id": "moses", "kind": "person", "figure": "man", "x": 480, "y": 290, "carry": "staff"}],
            "effects": {"pillar": {"x": 840, "kind": "fire"}},
        },
        "se-song": {
            "mode": "land", "biome": "shore", "shoreY": 220, "player": {"x": 300, "y": 470},
            "actors": crowd + [{"id": "miriam", "kind": "person", "figure": "woman", "x": 640, "y": 380, "carry": "harp"},
                               {"id": "moses", "kind": "person", "figure": "man", "x": 480, "y": 300, "carry": "staff"}]
            + [{"id": f"dancer{i}", "kind": "person", "figure": "woman", "x": 600 + i * 40, "y": 420 + (i % 2) * 20} for i in range(4)],
        },
    },
    "cues": {
        "se-14-10": {"props": [{"id": f"ch{i}", "kind": "beast", "beast": "horse", "x": 900 + i * 15, "y": 560 - i * 8} for i in range(3)]},
        "se-14-19": {"effects": {"pillar": {"x": 840, "kind": "fire"}}},
        "se-14-21": {"effects": {"parted": {"x": 480, "w": 150, "top": 0, "bottom": 262}}, "wind": True},
        "se-14-22": {"set": {f"c{i}": {"x": 440 + (i % 4) * 25, "y": 60 + (i % 5) * 40} for i in range(0, 14, 2)}},
        "se-walk": {"wind": False},
        "se-14-26": {"effects": {"parted": False, "dim": 0.15}},
        "se-14-29": {"effects": {"dim": False}, "light": "evening"},
    },
    "lineSounds": {"se-14-21": "soft_wind_over_waters", "se-14-26": "soft_water_creatures"},
    "loops": {"land": [["soft_water_creatures", 0.15]]},
    "intro": ["You are a child in the great crowd that has just left Egypt. Herd the goats, keep hold of your family, and follow the pillar."],
}

if __name__ == "__main__":
    build(chapter, look)
