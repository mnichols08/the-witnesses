"""Chapter 22: The Spies (Numbers 13:1-2, 13:17-33, 14:1-10, 14:26-34). A child who grows up in the desert.

The child is one of the little ones of Numbers 14:31, who will enter the
land when the forty years are over. Numbers 14:25 is disputed and is
not part of the chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

N = "Numbers"

chapter = {
    "id": "22-the-spies", "number": 22, "title": "The Spies", "witness": "A child who grows up in the desert",
    "passages": [f"{N} 13:1-2", f"{N} 13:17-33", f"{N} 14:1-10", f"{N} 14:26-34"],
    "words": [
        W("אֶשְׁכֹּל", "eshkol", "a cluster of grapes; the brook Eshcol is named for it", f"{N} 13:24"),
        W("נְפִילִים", "nefilim", "giants", f"{N} 13:33"),
        W("חֲגָבִים", "chagavim", "grasshoppers", f"{N} 13:33"),
    ],
    "scenes": [
        {
            "id": "sp-sent", "title": "Twelve men",
            "intro": [D("sp-you", "You are a small child in the camp in the wilderness of Paran. You have never seen a field or a vineyard.")],
            "tasks": [T("t-sp-herd", "herd", "You walk the goats out to the scrub and back.")],
            "event": [
                R("sp-13-1", f"{N} 13:1-2", "The LORD told Moses to send men to search the land of Canaan, which he would give to the children of Israel: of every tribe one man, every one a ruler among them."),
                R("sp-13-17", f"{N} 13:17-20", "Moses sent them to go up southward into the mountain and see the land, what it was, and the people, whether strong or weak, few or many, and the cities, whether tents or strong holds, and whether the land was fat or lean, and to be of good courage and bring of the fruit of the land. It was the time of the firstripe grapes."),
                R("sp-13-21", f"{N} 13:21-22", "They went up and searched the land from the wilderness of Zin unto Rehob, and came by the south to Hebron, where the children of Anak were."),
            ],
            "beats": [
                B("sp-choose", "watch", ["sp-13-1"], "Watch the twelve men gather at Moses' tent."),
                B("sp-go", "near road", ["sp-13-17", "sp-13-21"], "Walk with them to the edge of the camp."),
            ],
            "marks": [
                M("sp-13-1", "Of every tribe one man"),
                M("sp-13-17", "Bring of the fruit of the land"),
            ],
        },
        {
            "id": "sp-back", "title": "Forty days",
            "intro": [D("sp-wait", "Forty days. You count them on a stick, one notch each morning.")],
            "tasks": [T("t-sp-notch", "notch", "You cut another notch in your stick and count them again.")],
            "event": [
                S("sp-13-23", f"{N} 13:23"),
                R("sp-13-24", f"{N} 13:24", "The place was called the brook Eshcol, because of the cluster of grapes which the children of Israel cut down from thence."),
                S("sp-13-25", f"{N} 13:25"),
                R("sp-13-26", f"{N} 13:26", "They came to Moses and Aaron and all the congregation in the wilderness of Paran, to Kadesh, and brought back word and shewed them the fruit of the land."),
                S("sp-13-27", f"{N} 13:27"),
                R("sp-13-28", f"{N} 13:28-29", "But the people that dwelt in the land were strong, the cities walled and very great, and they saw the children of Anak there. Amalek dwelt in the south, and the Hittites, Jebusites and Amorites in the mountains, and the Canaanites by the sea and by Jordan."),
                S("sp-13-30", f"{N} 13:30"),
                S("sp-13-31", f"{N} 13:31"),
                R("sp-13-32", f"{N} 13:32", "They brought up an evil report of the land, saying it was a land that eateth up the inhabitants, and all the people they saw were men of great stature."),
                S("sp-13-33", f"{N} 13:33"),
            ],
            "beats": [
                B("sp-return", "rest", ["sp-13-23", "sp-13-24", "sp-13-25"], "Wait the forty days."),
                B("sp-fruit", "near grapes", ["sp-13-26", "sp-13-27"], "Run to see what they carry."),
                B("sp-but", "watch", ["sp-13-28"], "Listen to the report."),
                B("sp-caleb", "ask", ["sp-13-30", "sp-13-31"], ask=("Who stilled the people and said, let us go up at once?", [
                    opt("Caleb", "sp-13-30"), opt("Aaron"), opt("Korah")])),
                B("sp-grasshoppers", "ask", ["sp-13-32", "sp-13-33"], ask=("The other spies say they seemed like what, next to the giants?", [
                    opt("Grasshoppers", "sp-13-33"), opt("Lambs"), opt("Children")])),
            ],
            "marks": [
                M("sp-13-23", "One cluster, borne between two upon a staff"),
                M("sp-13-27", "It floweth with milk and honey"),
                M("sp-13-30", "We are well able to overcome it"),
                M("sp-13-33", "In our own sight as grasshoppers"),
            ],
        },
        {
            "id": "sp-night", "title": "The night of weeping",
            "intro": [D("sp-cry", "That night the whole camp weeps. You hide under the tent flap and listen.")],
            "event": [
                R("sp-14-1", f"{N} 14:1-4", "All the congregation lifted up their voice and cried, and the people wept that night. They murmured against Moses and Aaron, wishing they had died in Egypt or in the wilderness, and said one to another, let us make a captain, and let us return into Egypt."),
                R("sp-14-5", f"{N} 14:5", "Moses and Aaron fell on their faces before all the assembly."),
                R("sp-14-6", f"{N} 14:6-7", "Joshua the son of Nun and Caleb the son of Jephunneh, which were of them that searched the land, rent their clothes and said, the land which we passed through to search it is an exceeding good land."),
                S("sp-14-8", f"{N} 14:8"),
                S("sp-14-9", f"{N} 14:9"),
                R("sp-14-10", f"{N} 14:10", "All the congregation bade stone them with stones, and the glory of the LORD appeared in the tabernacle of the congregation before all the children of Israel."),
            ],
            "beats": [
                B("sp-wept", "rest", ["sp-14-1", "sp-14-5"], "Stay under the tent flap."),
                B("sp-two", "near joshua", ["sp-14-6", "sp-14-8"], "Creep closer to the two who rent their clothes."),
                B("sp-fear-not", "ask", ["sp-14-9", "sp-14-10"], ask=("What do Joshua and Caleb tell the people?", [
                    opt("Rebel not, neither fear ye the people of the land", "sp-14-9"), opt("Go back to Egypt"), opt("Wait for another forty days")])),
            ],
            "marks": [
                M("sp-14-1", "The people wept that night"),
                M("sp-14-6", "An exceeding good land"),
                M("sp-14-9", "The LORD is with us: fear them not"),
            ],
        },
        {
            "id": "sp-forty", "title": "Your little ones",
            "intro": [D("sp-morning", "In the morning Moses speaks to all the people. You stand with the other children at the front.")],
            "tasks": [T("t-sp-grow", "herd", "You take the goats out again. You will do this a great many times.")],
            "event": [
                R("sp-14-26", f"{N} 14:26-30", "The LORD told Moses and Aaron that as the people had spoken in his ears, so would he do: their carcases would fall in this wilderness, all that were numbered from twenty years old and upward that murmured, and none of them would come into the land, save Caleb and Joshua."),
                S("sp-14-31", f"{N} 14:31"),
                R("sp-14-32", f"{N} 14:32-34", "Their children would wander in the wilderness forty years. After the number of the days in which they searched the land, forty days, each day for a year, they would bear their iniquities, forty years."),
                D("sp-grow", "Years go by. Your stick has no room for notches. Your legs grow long, and you can carry a full jar without spilling."),
            ],
            "beats": [
                B("sp-sentence", "watch", ["sp-14-26"], "Listen to Moses."),
                B("sp-little", "ask", ["sp-14-31"], ask=("Who will be brought into the land?", [
                    opt("Your little ones", "sp-14-31"), opt("All who are over twenty"), opt("Only the twelve spies")])),
                B("sp-years", "watch", ["sp-14-32"], "Listen."),
                B("sp-older", "near herd", ["sp-grow"], "Take the goats out, year after year."),
            ],
            "marks": [
                M("sp-14-26", "Save Caleb and Joshua"),
                M("sp-14-31", "Your little ones, them will I bring in"),
                M("sp-14-32", "Each day for a year, forty years"),
            ],
        },
    ],
    "retell": {
        "teller": "The one who grew up in the desert", "listener": "A child",
        "intro": [D("rt-sp", "At the edge of the land at last, the one who was a little child at Kadesh tells it, and the listener tells it back.")],
        "cards": [
            pick("c-sp-twelve", "How many men were sent to search the land?", "One from every tribe.",
                 opt("Twelve", "sp-13-1"), opt("Two"), opt("Seventy")),
            pick("c-sp-fruit", "What did they carry back between two men on a staff?", "From the brook Eshcol.",
                 opt("One cluster of grapes", "sp-13-23"), opt("A sack of gold"), opt("A lamb")),
            pick("c-sp-two", "Which two said the land was an exceeding good land?", "They rent their clothes.",
                 opt("Joshua and Caleb", "sp-14-6"), opt("Moses and Aaron"), opt("Nadab and Abihu")),
            order("c-sp-order", "Put these in order.", "From Paran and back again.",
                  ("Twelve men are sent", "sp-13-1"), ("They cut a cluster at Eshcol", "sp-13-23"),
                  ("They return after forty days", "sp-13-25"), ("The people weep all night", "sp-14-1"),
                  ("Forty years in the wilderness", "sp-14-32")),
            pick("c-sp-years", "Why forty years?", "Count the days of searching.",
                 opt("Each day of the forty days for a year", "sp-14-32"), opt("Forty was the age of Moses"), opt("Forty tribes had to gather")),
        ],
    },
}

people = [{"id": f"p{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 140 + (i * 89) % 700, "y": 400 + (i * 47) % 150} for i in range(10)]
spies = [{"id": f"spy{i}", "kind": "person", "figure": "man", "x": 360 + (i % 6) * 40, "y": 300 + (i // 6) * 30} for i in range(12)]
moses = {"id": "moses", "kind": "person", "figure": "man", "x": 480, "y": 260, "carry": "staff"}
tab = {"id": "tab", "kind": "tabernacle", "x": 480, "y": 200, "stage": 3, "cloud": True}

look = {
    "player": "child",
    "spots": {"road": {"x": 880, "y": 470}, "grapes": {"x": 760, "y": 440}, "herd": {"x": 200, "y": 470}},
    "scenes": {
        "sp-sent": {"mode": "land", "biome": "desert", "player": {"x": 200, "y": 520}, "props": [tab], "actors": people + spies + [moses],
                    "herd": [["goat", 4]], "herdArea": {"x": 80, "y": 440, "w": 200, "h": 100}},
        "sp-back": {"mode": "land", "biome": "desert", "player": {"x": 300, "y": 520}, "props": [tab], "actors": people + [moses]},
        "sp-night": {"mode": "land", "biome": "desert", "light": "night", "player": {"x": 200, "y": 470},
                     "props": [tab, {"id": "tent", "kind": "tent", "x": 200, "y": 420}],
                     "actors": people + [moses, {"id": "joshua", "kind": "person", "figure": "man", "x": 640, "y": 330}, {"id": "caleb", "kind": "person", "figure": "man", "x": 680, "y": 340}]},
        "sp-forty": {"mode": "land", "biome": "desert", "player": {"x": 480, "y": 380}, "props": [tab], "actors": people + [moses],
                     "herd": [["goat", 5]], "herdArea": {"x": 100, "y": 420, "w": 220, "h": 120}},
    },
    "cues": {
        "sp-13-17": {"set": {f"spy{i}": {"x": 900 + (i % 3) * 10, "y": 440 + i * 6} for i in range(12)}},
        "sp-13-21": {"remove": [f"spy{i}" for i in range(12)]},
        "sp-13-25": {"add": [{"id": "carrier1", "kind": "person", "figure": "man", "x": 740, "y": 430}, {"id": "carrier2", "kind": "person", "figure": "man", "x": 790, "y": 440}],
                     "props": {"id": "grapes", "kind": "jars", "x": 765, "y": 410, "n": 1}},
        "sp-14-10": {"effects": {"presence": {"x": 480, "y": 150, "r": 110}}},
        "sp-grow": {"light": "evening"},
    },
    "lineSounds": {"sp-14-1": "soft_wind_over_waters", "sp-14-10": "celestial_appearance"},
    "loops": {"land": [["soft_wind_over_waters", 0.12]]},
    "intro": ["You are a small child in the camp in the wilderness of Paran. Herd the goats, count the days, and listen to what the twelve men bring back."],
}

if __name__ == "__main__":
    build(chapter, look)
