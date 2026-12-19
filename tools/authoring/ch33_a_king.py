"""Chapter 33: A King (1 Samuel 8:4-22, 9:3-4, 9:15-17, 10:1, 10:17-24). A donkey herder at Gibeah.

The herder helps search for Kish's asses before Saul goes, and is at
Mizpeh when the lot falls and Saul is found hidden among the stuff.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

SA = "1 Samuel"

chapter = {
    "id": "33-a-king", "number": 33, "title": "A King", "witness": "A donkey herder at Gibeah",
    "passages": [f"{SA} 8:4-7", f"{SA} 8:11-22", f"{SA} 9:3-4", f"{SA} 9:15-17", f"{SA} 10:1", f"{SA} 10:17-24"],
    "words": [
        W("מֶלֶךְ", "melekh", "king", f"{SA} 8:5"),
        W("אֲתֹנוֹת", "atonot", "she asses", f"{SA} 9:3"),
        W("כֵּלִים", "kelim", "stuff; baggage, vessels", f"{SA} 10:22"),
    ],
    "scenes": [
        {
            "id": "kg-ramah", "title": "Make us a king",
            "intro": [D("kg-you", "You herd donkeys for a man of Benjamin named Kish. On market days you go with the elders to Ramah.")],
            "tasks": [T("t-kg-herd", "herd", "You keep the donkeys together at the edge of the crowd.")],
            "event": [
                R("kg-8-4", f"{SA} 8:4-5", "All the elders of Israel came to Samuel unto Ramah and said, thou art old, and thy sons walk not in thy ways: now make us a king to judge us like all the nations."),
                S("kg-8-6", f"{SA} 8:6"),
                S("kg-8-7", f"{SA} 8:7"),
                R("kg-8-11", f"{SA} 8:11-18", "Samuel told them what the king would do: he would take their sons for his chariots and his horsemen, and to plow his ground and make his weapons; their daughters to be cooks and bakers; the best of their fields and vineyards; the tenth of their seed and their sheep; and they would be his servants, and cry out in that day because of the king, and the LORD would not hear them."),
                S("kg-8-19", f"{SA} 8:19"),
                S("kg-8-20", f"{SA} 8:20"),
                R("kg-8-21", f"{SA} 8:21-22", "Samuel rehearsed their words in the ears of the LORD, and the LORD told him to hearken unto their voice and make them a king. Samuel sent every man unto his city."),
            ],
            "beats": [
                B("kg-elders", "near elders", ["kg-8-4"], "Follow the elders into Ramah."),
                B("kg-rejected", "watch", ["kg-8-6", "kg-8-7"], "Watch Samuel."),
                B("kg-warn", "watch", ["kg-8-11"], "Listen to the warning."),
                B("kg-nay", "ask", ["kg-8-19", "kg-8-20", "kg-8-21"], ask=("After the warning, what did the people say?", [
                    opt("Nay; but we will have a king over us", "kg-8-19"), opt("We will think again"), opt("Let Samuel be our king")])),
            ],
            "marks": [
                M("kg-8-7", "They have rejected me"),
                M("kg-8-11", "He will take your sons"),
                M("kg-8-20", "That we also may be like all the nations"),
            ],
        },
        {
            "id": "kg-lost", "title": "The lost asses",
            "intro": [D("kg-gone", "One morning the she asses are gone from the pen. You count twice. Every one is gone.")],
            "tasks": [T("t-kg-search", "search", "You climb a rock and look out over the hills. Nothing.")],
            "event": [
                S("kg-9-3", f"{SA} 9:3"),
                R("kg-9-4", f"{SA} 9:4", "He passed through mount Ephraim and the land of Shalisha, the land of Shalim and the land of the Benjamites, but they found them not."),
                D("kg-back", "Days later the asses wander home on their own. Saul does not come back with them."),
                R("kg-9-15", f"{SA} 9:15-16", "The LORD had told Samuel in his ear a day before Saul came, saying, tomorrow about this time I will send thee a man out of the land of Benjamin, and thou shalt anoint him to be captain over my people Israel."),
                S("kg-9-17", f"{SA} 9:17"),
                S("kg-10-1", f"{SA} 10:1"),
            ],
            "beats": [
                B("kg-send", "near saul", ["kg-9-3", "kg-9-4"], "Go to Kish's tall son, Saul."),
                B("kg-home", "near pen", ["kg-back"], "Bring the asses back into the pen."),
                B("kg-told", "watch", ["kg-9-15", "kg-9-17"], "Listen to the news from the road."),
                B("kg-oil", "ask", ["kg-10-1"], ask=("What did Samuel pour on Saul's head?", [
                    opt("A vial of oil", "kg-10-1"), opt("Water from a well"), opt("Ashes")])),
            ],
            "marks": [
                M("kg-9-3", "The asses of Kish were lost"),
                M("kg-9-17", "This same shall reign over my people"),
                M("kg-10-1", "A vial of oil"),
            ],
        },
        {
            "id": "kg-mizpeh", "title": "Hid among the stuff",
            "intro": [D("kg-gather", "Samuel calls the people together at Mizpeh. Your master's whole family goes, and you carry their baggage.")],
            "tasks": [T("t-kg-bags", "stack bags", "You stack the bags and bundles in a pile at the edge of the camp.")],
            "event": [
                R("kg-10-17", f"{SA} 10:17-19", "Samuel called the people unto the LORD to Mizpeh, and said, ye have this day rejected your God, who himself saved you out of all your adversities, and ye have said unto him, set a king over us. Now present yourselves before the LORD by your tribes and by your thousands."),
                R("kg-10-20", f"{SA} 10:20-21", "The tribe of Benjamin was taken, then the family of Matri, and Saul the son of Kish was taken, and when they sought him, he could not be found."),
                S("kg-10-22", f"{SA} 10:22"),
                D("kg-pile", "You look at the pile of bags you made. A pair of very long legs sticks out of it."),
                S("kg-10-23", f"{SA} 10:23"),
                S("kg-10-24", f"{SA} 10:24"),
            ],
            "beats": [
                B("kg-tribes", "watch", ["kg-10-17", "kg-10-20"], "Watch the lots being taken."),
                B("kg-stuff", "ask", ["kg-10-22"], ask=("Saul could not be found. Where was he?", [
                    opt("Hid among the stuff", "kg-10-22"), opt("Gone home to Gibeah"), opt("On the roof")])),
                B("kg-found", "near pile", ["kg-pile", "kg-10-23"], "Go to your pile of bags."),
                B("kg-cry", "watch", ["kg-10-24"], "Watch the people."),
            ],
            "marks": [
                M("kg-10-22", "He hath hid himself among the stuff"),
                M("kg-10-23", "Higher than any of the people"),
                M("kg-10-24", "God save the king"),
            ],
        },
    ],
    "retell": {
        "teller": "The old donkey herder", "listener": "A child",
        "intro": [D("rt-kg", "The old herder laughs telling the part about the bags. Then he tells all of it, and the child tells it back.")],
        "cards": [
            pick("c-kg-why", "Why did the elders want a king?", "Like their neighbors.",
                 opt("To judge us like all the nations", "kg-8-4"), opt("Because Samuel asked them"), opt("Because Egypt had invaded")),
            pick("c-kg-warn", "What did Samuel warn the king would take?", "Many things.",
                 opt("Their sons, daughters, fields, and a tenth of their seed and sheep", "kg-8-11"), opt("Only their gold"), opt("Nothing at all")),
            order("c-kg-order", "Put these in order.", "From Ramah to Mizpeh.",
                  ("Make us a king", "kg-8-4"), ("The asses of Kish are lost", "kg-9-3"),
                  ("Samuel anoints Saul with oil", "kg-10-1"), ("Saul is found hid among the stuff", "kg-10-22"),
                  ("God save the king", "kg-10-24")),
            pick("c-kg-tall", "How tall was Saul?", "Shoulders.",
                 opt("Higher than any of the people from his shoulders upward", "kg-10-23"), opt("The same as everyone"), opt("Shorter than his father")),
            pick("c-kg-rejected", "Whom did the LORD say the people had rejected?", "Not Samuel.",
                 opt("Me, that I should not reign over them", "kg-8-7"), opt("Samuel's sons"), opt("The Philistines")),
        ],
    },
}

samuel = {"id": "samuel", "kind": "person", "figure": "man", "x": 480, "y": 300}
elders = [{"id": f"el{i}", "kind": "person", "figure": "man", "x": 600 + i * 40, "y": 400} for i in range(6)]

look = {
    "player": "child",
    "spots": {"elders": {"x": 640, "y": 400}, "pen": {"x": 260, "y": 450}, "pile": {"x": 300, "y": 440}},
    "scenes": {
        "kg-ramah": {"mode": "land", "biome": "city", "player": {"x": 140, "y": 520},
                     "props": [{"id": "house", "kind": "stonehouse", "x": 480, "y": 240}], "actors": [samuel] + elders,
                     "herd": [["donkey", 3]], "herdArea": {"x": 60, "y": 440, "w": 180, "h": 100}},
        "kg-lost": {"mode": "land", "biome": "mountain", "player": {"x": 300, "y": 500},
                    "props": [{"id": "pen", "kind": "stones", "x": 260, "y": 470, "n": 10}, {"id": "house", "kind": "stonehouse", "x": 600, "y": 260}],
                    "actors": [{"id": "saul", "kind": "person", "figure": "man", "x": 640, "y": 330}, {"id": "kish", "kind": "person", "figure": "man", "x": 570, "y": 320}]},
        "kg-mizpeh": {"mode": "land", "biome": "pasture", "player": {"x": 200, "y": 520},
                      "props": [{"id": "pile", "kind": "grainheap", "x": 300, "y": 460, "sacks": True, "n": 9}],
                      "actors": [samuel] + [{"id": f"t{i}", "kind": "person", "figure": ["man", "woman"][i % 2], "x": 380 + (i % 6) * 60, "y": 360 + (i // 6) * 60} for i in range(12)]},
    },
    "cues": {
        "kg-8-4": {"set": {f"el{i}": {"x": 400 + i * 40, "y": 340} for i in range(6)}},
        "kg-9-3": {"set": {"saul": {"x": 1020, "y": 300}}},
        "kg-back": {"herd": [["donkey", 4]]},
        "kg-10-1": {"effects": {"presence": {"x": 900, "y": 200, "r": 40, "color": "255, 220, 140"}}},
        "kg-pile": {"add": {"id": "saul", "kind": "person", "figure": "man", "x": 330, "y": 470}},
        "kg-10-23": {"set": {"saul": {"x": 480, "y": 330}}},
    },
    "lineSounds": {"kg-10-24": "land_rising"},
    "loops": {"land": [["soft_ambient_garden", 0.15]]},
    "intro": ["You herd donkeys for Kish, a man of Benjamin. Keep the herd together, search the hills, and carry the family's baggage to Mizpeh."],
}

if __name__ == "__main__":
    build(chapter, look)
