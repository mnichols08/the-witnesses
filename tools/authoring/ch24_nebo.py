"""Chapter 24: Nebo (Deuteronomy 6:4-7, 31:1-8, 31:24-26, 32:1-4, 34:1-12). A young guide at the edge of the land.

Deuteronomy is Moses telling the story again to the next generation, so
this chapter is the game's own campfire, told by the one who led them.
The guide is one of the little ones of chapter 22, grown.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

DT = "Deuteronomy"

chapter = {
    "id": "24-nebo", "number": 24, "title": "Nebo", "witness": "A young guide at the edge of the land",
    "passages": [f"{DT} 6:4-7", f"{DT} 31:1-8", f"{DT} 31:24-26", f"{DT} 32:1-4", f"{DT} 34:1-12"],
    "notes": [
        "The words of Deuteronomy 6:4, Hear, O Israel, in Hebrew the Shema, are said morning and evening in Jewish prayer.",
        "The Quran names Moses, Musa, more often than any other prophet.",
    ],
    "words": [
        W("שְׁמַע", "shema", "hear; listen and obey", f"{DT} 6:4"),
        W("אֶחָד", "echad", "one", f"{DT} 6:4"),
        W("צוּר", "tzur", "rock", f"{DT} 32:4"),
    ],
    "scenes": [
        {
            "id": "nb-hear", "title": "Hear, O Israel",
            "intro": [
                D("nb-you", "You were a little child at Kadesh. Now you are grown, on the plains of Moab across from Jericho, and the forty years are almost done."),
                D("nb-old", "Moses is speaking to all the people, day after day. You lead the old ones who cannot see to where they can hear."),
            ],
            "tasks": [
                T("t-nb-lead", "lead", "You take an old woman's hand and walk her slowly to a place near the front."),
                T("t-nb-water", "carry water", "You carry water along the rows of listeners."),
            ],
            "event": [
                S("nb-6-4", f"{DT} 6:4"),
                S("nb-6-5", f"{DT} 6:5"),
                S("nb-6-6", f"{DT} 6:6"),
                S("nb-6-7", f"{DT} 6:7"),
            ],
            "beats": [
                B("nb-lead-old", "near elder", ["nb-6-4"], "Lead the old man to the front to hear."),
                B("nb-love", "ask", ["nb-6-5"], ask=("With what are they to love the LORD their God?", [
                    opt("With all thine heart, soul and might", "nb-6-5"), opt("With gold and offerings"), opt("With the sword")])),
                B("nb-teach", "watch", ["nb-6-6", "nb-6-7"], "Listen."),
            ],
            "marks": [
                M("nb-6-4", "The LORD our God is one LORD"),
                M("nb-6-5", "All thine heart, all thy soul, all thy might"),
                M("nb-6-7", "Teach them diligently unto thy children"),
            ],
        },
        {
            "id": "nb-joshua", "title": "Be strong",
            "intro": [D("nb-day", "One morning Moses calls Joshua out before everyone.")],
            "event": [
                R("nb-31-1", f"{DT} 31:1-3", "Moses spoke these words to all Israel: he was an hundred and twenty years old that day, and could no more go out and come in, and the LORD had said he would not go over this Jordan. The LORD would go over before them, and Joshua would go over before them."),
                R("nb-31-4", f"{DT} 31:4-5", "The LORD would do to the nations as he did to Sihon and Og, and they were to do according to all the commandments."),
                S("nb-31-6", f"{DT} 31:6"),
                R("nb-31-7", f"{DT} 31:7", "Moses called unto Joshua and said to him in the sight of all Israel, be strong and of a good courage, for thou must go with this people unto the land, and thou shalt cause them to inherit it."),
                S("nb-31-8", f"{DT} 31:8"),
            ],
            "beats": [
                B("nb-120", "ask", ["nb-31-1"], ask=("How old is Moses on that day?", [
                    opt("An hundred and twenty years", "nb-31-1"), opt("Eighty years"), opt("Forty years")])),
                B("nb-nations", "watch", ["nb-31-4", "nb-31-6"], "Listen."),
                B("nb-charge", "near joshua", ["nb-31-7", "nb-31-8"], "Go closer to where Joshua stands."),
            ],
            "marks": [
                M("nb-31-1", "Thou shalt not go over this Jordan"),
                M("nb-31-6", "Be strong and of a good courage"),
                M("nb-31-8", "He will not fail thee, neither forsake thee"),
            ],
        },
        {
            "id": "nb-book", "title": "The book and the song",
            "intro": [D("nb-scroll", "Moses has written everything down. The Levites gather by the ark.")],
            "tasks": [T("t-nb-carry", "carry water", "You carry water to the Levites standing in the sun.")],
            "event": [
                R("nb-31-24", f"{DT} 31:24-26", "When Moses had made an end of writing the words of this law in a book, he commanded the Levites which bare the ark of the covenant to take this book of the law and put it in the side of the ark, that it might be there for a witness."),
                S("nb-32-1", f"{DT} 32:1"),
                S("nb-32-2", f"{DT} 32:2"),
                R("nb-32-3", f"{DT} 32:3", "Because I will publish the name of the LORD: ascribe ye greatness unto our God."),
                S("nb-32-4", f"{DT} 32:4"),
            ],
            "beats": [
                B("nb-ark", "near ark", ["nb-31-24"], "Take water to the Levites at the ark."),
                B("nb-song", "watch", ["nb-32-1", "nb-32-2", "nb-32-3"], "Listen to the song."),
                B("nb-rock", "ask", ["nb-32-4"], ask=("In the song, what is the LORD called?", [
                    opt("The Rock, whose work is perfect", "nb-32-4"), opt("The River"), opt("The King of Moab")])),
            ],
            "marks": [
                M("nb-31-24", "In the side of the ark, for a witness"),
                M("nb-32-2", "My doctrine shall drop as the rain"),
                M("nb-32-4", "He is the Rock, his work is perfect"),
            ],
        },
        {
            "id": "nb-view", "title": "The top of Pisgah",
            "intro": [D("nb-climb", "Moses walks out of the camp toward the mountain alone. No one follows.")],
            "event": [
                R("nb-34-1", f"{DT} 34:1-3", "Moses went up from the plains of Moab unto the mountain of Nebo, to the top of Pisgah, over against Jericho, and the LORD shewed him all the land: Gilead unto Dan, all Naphtali, Ephraim and Manasseh, all Judah unto the utmost sea, the south, and the plain of the valley of Jericho, the city of palm trees, unto Zoar."),
                S("nb-34-4", f"{DT} 34:4"),
                S("nb-34-5", f"{DT} 34:5"),
                S("nb-34-6", f"{DT} 34:6"),
                S("nb-34-7", f"{DT} 34:7"),
                R("nb-34-8", f"{DT} 34:8", "The children of Israel wept for Moses in the plains of Moab thirty days."),
                R("nb-34-9", f"{DT} 34:9", "Joshua the son of Nun was full of the spirit of wisdom, for Moses had laid his hands upon him, and the children of Israel hearkened unto him."),
                S("nb-34-10", f"{DT} 34:10"),
                R("nb-34-11", f"{DT} 34:11-12", "None like him in all the signs and wonders which the LORD sent him to do in Egypt, and in all that mighty hand and great terror which Moses shewed in the sight of all Israel."),
            ],
            "beats": [
                B("nb-up", "near foot", ["nb-34-1", "nb-34-4"], "Walk as far as the foot of the mountain."),
                B("nb-died", "watch", ["nb-34-5", "nb-34-6", "nb-34-7"], "Wait at the foot of Nebo."),
                B("nb-mourn", "rest", ["nb-34-8", "nb-34-9"], "Mourn with the camp."),
                B("nb-face", "ask", ["nb-34-10", "nb-34-11"], ask=("How did the LORD know Moses, the text says?", [
                    opt("Face to face", "nb-34-10"), opt("Only in dreams"), opt("Through Aaron")])),
            ],
            "marks": [
                M("nb-34-4", "Thou shalt not go over thither"),
                M("nb-34-6", "No man knoweth of his sepulchre"),
                M("nb-34-7", "His eye was not dim"),
                M("nb-34-10", "Whom the LORD knew face to face"),
            ],
        },
    ],
    "retell": {
        "teller": "The guide", "listener": "A child born in the wilderness",
        "intro": [D("rt-nb", "The guide sits by a fire on the plains of Moab and tells a child born in the wilderness, as Moses told them all. The child tells it back.")],
        "cards": [
            pick("c-nb-shema", "What are the first words of the Shema?", "Hear.",
                 opt("Hear, O Israel: The LORD our God is one LORD", "nb-6-4"), opt("In the beginning God created"), opt("Let my people go")),
            pick("c-nb-teach", "Where are these words to be taught?", "Every part of the day.",
                 opt("In thine house, by the way, lying down and rising up", "nb-6-7"), opt("Only in the tabernacle"), opt("Only on the sabbath")),
            pick("c-nb-courage", "What did Moses say to Joshua before all Israel?", "Twice in the chapter.",
                 opt("Be strong and of a good courage", "nb-31-7"), opt("Go back to Egypt"), opt("Wait for another forty years")),
            order("c-nb-order", "Put these in order.", "From the plains of Moab to the mourning.",
                  ("Hear, O Israel", "nb-6-4"), ("Moses charges Joshua", "nb-31-7"),
                  ("The book is put in the side of the ark", "nb-31-24"), ("Moses sees the land from Pisgah", "nb-34-1"),
                  ("Israel weeps for Moses thirty days", "nb-34-8")),
            pick("c-nb-grave", "What is known of where Moses was buried?", "In a valley in Moab.",
                 opt("No man knoweth of his sepulchre unto this day", "nb-34-6"), opt("He lies in the cave of Machpelah"), opt("He was buried at Sinai")),
        ],
    },
}

people = [{"id": f"p{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 140 + (i * 89) % 700, "y": 400 + (i * 47) % 150} for i in range(12)]
moses = {"id": "moses", "kind": "person", "figure": "man", "x": 480, "y": 290, "carry": "staff"}
tents = [{"id": f"t{i}", "kind": "tent", "x": x, "y": y} for i, (x, y) in enumerate([(120, 220), (260, 190), (720, 200), (860, 240)])]

look = {
    "player": "child",
    "spots": {"ark": {"x": 600, "y": 340}, "foot": {"x": 760, "y": 360}},
    "scenes": {
        "nb-hear": {"mode": "land", "biome": "plain", "player": {"x": 200, "y": 520}, "props": tents, "actors": people + [moses,
                    {"id": "elder", "kind": "person", "figure": "man", "x": 820, "y": 520, "carry": "staff"}]},
        "nb-joshua": {"mode": "land", "biome": "plain", "player": {"x": 200, "y": 520}, "props": tents,
                      "actors": people + [moses, {"id": "joshua", "kind": "person", "figure": "man", "x": 560, "y": 320}]},
        "nb-book": {"mode": "land", "biome": "plain", "player": {"x": 200, "y": 520},
                    "props": tents + [{"id": "ark", "kind": "arkchest", "x": 600, "y": 320}],
                    "actors": people + [moses] + [{"id": f"lev{i}", "kind": "person", "figure": "man", "x": 560 + i * 30, "y": 300 + (i % 2) * 20} for i in range(3)]},
        "nb-view": {"mode": "land", "biome": "plain", "light": "evening", "player": {"x": 300, "y": 520},
                    "props": [{"id": "nebo", "kind": "hilltop", "x": 760, "y": 290}] + tents[:2],
                    "actors": people[:8] + [{**moses, "x": 640, "y": 380}, {"id": "joshua", "kind": "person", "figure": "man", "x": 400, "y": 420}]},
    },
    "cues": {
        "nb-6-4": {"set": {"elder": {"x": 470, "y": 380}}},
        "nb-31-7": {"set": {"moses": {"x": 520, "y": 310}}},
        "nb-31-24": {"props": {"id": "ark", "kind": "arkchest", "x": 600, "y": 320, "glow": True}},
        "nb-34-1": {"set": {"moses": {"x": 790, "y": 160}}},
        "nb-34-5": {"remove": ["moses"], "effects": {"presence": {"x": 790, "y": 150, "r": 60}}},
        "nb-34-8": {"effects": {"presence": False, "dim": 0.2}, "light": "night"},
        "nb-34-9": {"effects": {"dim": False}, "light": "day"},
    },
    "lineSounds": {"nb-6-4": "soft_wind_over_waters", "nb-34-5": "soft_light_burst"},
    "loops": {"land": [["soft_wind_over_waters", 0.12]]},
    "intro": ["You were a little child at Kadesh. Now you are grown, on the plains of Moab. Lead the old ones to hear Moses, and carry water."],
}

if __name__ == "__main__":
    build(chapter, look)
