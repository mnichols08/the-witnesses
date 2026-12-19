"""Chapter 6: The Visitors (Genesis 17, 18 and 19). The same servant child, older.

The child stays at Mamre. What happened in Sodom reaches the camp as a
told story, and the child sees only the smoke from the hill (Genesis
19:28). Genesis 19:4-14 and 19:30-38 are not part of this chapter.
Genesis 19:22 is disputed between KJV copies and is retold.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

G = "Genesis"

chapter = {
    "id": "06-the-visitors", "number": 6, "title": "The Visitors", "witness": "The servant child, older",
    "passages": [f"{G} 17:1-8", f"{G} 17:15-22", f"{G} 18:1-33", f"{G} 19:1-3", f"{G} 19:15-29"],
    "words": [
        W("אַבְרָהָם", "Avraham", "Abraham; the text explains it as father of many nations", f"{G} 17:5"),
        W("יִצְחָק", "Yitzchak", "Isaac; from the root for laughing", f"{G} 17:19"),
        W("מַלְאָכִים", "mal'akhim", "messengers; angels", f"{G} 19:1"),
    ],
    "scenes": [
        {
            "id": "ve-names", "title": "New names",
            "intro": [D("ve-older", "You are taller now. You still sleep near the tents at Mamre, and you still carry the water.")],
            "tasks": [T("t-ve-water", "fetch water", "You pour water into the trough and the goats crowd in.")],
            "event": [
                S("ve-17-1", f"{G} 17:1"),
                R("ve-17-2", f"{G} 17:2-4", "The LORD said he would make his covenant with Abram and multiply him exceedingly. Abram fell on his face, and was told he would be a father of many nations."),
                S("ve-17-5", f"{G} 17:5"),
                R("ve-17-6", f"{G} 17:6-8", "He would be exceeding fruitful, and kings would come from him. The covenant would be everlasting, to him and his seed after him, and all the land of Canaan would be theirs for an everlasting possession."),
                S("ve-17-15", f"{G} 17:15"),
                R("ve-17-16", f"{G} 17:16", "She would be blessed and would bear him a son, and be a mother of nations."),
                S("ve-17-17", f"{G} 17:17"),
                R("ve-17-18", f"{G} 17:18-19", "Abraham asked that Ishmael might live before God. He was told that Sarah would bear a son indeed, that he should call his name Isaac, and that the covenant would be established with him."),
                R("ve-17-20", f"{G} 17:20-22", "As for Ishmael, he too would be blessed and made fruitful, twelve princes would come from him, and he would be a great nation. But the covenant would be with Isaac, born to Sarah at this set time in the next year. Then God went up from Abraham."),
                D("ve-heard", "That evening the household learns the new names. Abram is Abraham now. Sarai is Sarah. You say them under your breath."),
            ],
            "beats": [
                B("ve-appear", "watch", ["ve-17-1", "ve-17-2", "ve-17-5"], "Watch your master in the open field."),
                B("ve-more", "watch", ["ve-17-6"], "Keep watching."),
                B("ve-sarah", "ask", ["ve-17-15", "ve-17-16"], ask=("Sarai is to have a new name. What is it?", [
                    opt("Sarah", "ve-17-15"), opt("Rebekah"), opt("Hagar")])),
                B("ve-laugh1", "watch", ["ve-17-17", "ve-17-18", "ve-17-20"], "Watch Abraham."),
                B("ve-names-camp", "near tents", ["ve-heard"], "Go back to the tents."),
            ],
            "marks": [
                M("ve-17-1", "Ninety years old and nine"),
                M("ve-17-5", "Thy name shall be Abraham"),
                M("ve-17-17", "Abraham fell upon his face, and laughed"),
                M("ve-17-18", "Thou shalt call his name Isaac"),
            ],
        },
        {
            "id": "ve-oaks", "title": "Three at the oaks",
            "intro": [D("ve-heat", "It is the hottest part of the day. Even the dogs lie in the shade.")],
            "tasks": [
                T("t-ve-bake", "bake bread", "You slap the dough flat and lay it on the hot stones."),
                T("t-ve-wash", "wash feet", "You pour water over dusty feet and dry them with a cloth."),
            ],
            "event": [
                S("ve-18-1", f"{G} 18:1"),
                S("ve-18-2", f"{G} 18:2"),
                R("ve-18-3", f"{G} 18:3-5", "He asked them not to pass by, but to let a little water be fetched to wash their feet, to rest under the tree, and to take a morsel of bread before going on. They said, so do, as thou hast said."),
                D("ve-run", "You run for water and a cloth. Your feet slap the dust."),
                R("ve-18-6", f"{G} 18:6-7", "Abraham hastened into the tent to Sarah to make cakes from three measures of fine meal, and ran to the herd for a calf, tender and good, and gave it to a young man to dress."),
                S("ve-18-8", f"{G} 18:8"),
                R("ve-18-9", f"{G} 18:9-10", "They asked where Sarah was. In the tent, he said. One said he would certainly return at the time of life, and Sarah would have a son. Sarah heard it in the tent door behind him."),
                R("ve-18-11", f"{G} 18:11-12", "Abraham and Sarah were old and well stricken in age, and Sarah laughed within herself."),
                R("ve-18-13", f"{G} 18:13", "The LORD asked Abraham why Sarah laughed, saying, shall I surely bear a child, which am old?"),
                S("ve-18-14", f"{G} 18:14"),
                R("ve-18-15", f"{G} 18:15", "Sarah denied it, saying she did not laugh, for she was afraid. And he said, nay, but thou didst laugh."),
            ],
            "beats": [
                B("ve-arrive", "watch", ["ve-18-1", "ve-18-2", "ve-18-3"], "Watch the road by the oaks."),
                B("ve-water", "near well", ["ve-run"], "Fetch water from the well."),
                B("ve-meal", "near tent", ["ve-18-6"], "Help in the tent."),
                B("ve-serve", "near guests", ["ve-18-8"], "Carry the food to the guests under the tree."),
                B("ve-promise", "watch", ["ve-18-9", "ve-18-11"], "Listen from the shade."),
                B("ve-laugh2", "ask", ["ve-18-13", "ve-18-14", "ve-18-15"], ask=("Sarah heard the promise in the tent door. What did she do?", [
                    opt("She laughed within herself", "ve-18-11"), opt("She ran to the well"), opt("She wept")])),
            ],
            "marks": [
                M("ve-18-2", "Three men stood by him"),
                M("ve-18-8", "Butter, milk and the calf"),
                M("ve-18-14", "Is any thing too hard for the LORD?"),
                M("ve-18-11", "Sarah laughed within herself"),
            ],
        },
        {
            "id": "ve-bargain", "title": "On the road toward Sodom",
            "intro": [D("ve-walk", "The guests rise to go, and Abraham walks with them to show the way. You follow behind with the water skin.")],
            "event": [
                R("ve-18-16", f"{G} 18:16-21", "The men looked toward Sodom. The LORD said the cry of Sodom and Gomorrah was great and their sin very grievous, and that he would go down and see."),
                R("ve-18-22", f"{G} 18:22", "The men turned and went toward Sodom, but Abraham stood yet before the LORD."),
                S("ve-18-23", f"{G} 18:23"),
                R("ve-18-24", f"{G} 18:24-26", "He asked, what if there were fifty righteous within the city, and asked if the Judge of all the earth would not do right. The LORD said that for fifty righteous he would spare all the place."),
                R("ve-18-27", f"{G} 18:27-32", "Abraham, who called himself but dust and ashes, asked again for forty and five, then forty, then thirty, then twenty, then ten. Each time he was answered that for their sake it would not be destroyed. The last answer was, I will not destroy it for ten's sake."),
                S("ve-18-33", f"{G} 18:33"),
            ],
            "beats": [
                B("ve-follow", "near ridge", ["ve-18-16", "ve-18-22"], "Follow them up to the ridge."),
                B("ve-ask", "watch", ["ve-18-23"], "Watch Abraham."),
                B("ve-fifty", "ask", ["ve-18-24", "ve-18-27", "ve-18-33"], ask=("Abraham asks to spare the city. How many righteous does he ask for first?", [
                    opt("Fifty", "ve-18-24"), opt("Ten"), opt("A hundred")])),
            ],
            "marks": [
                M("ve-18-23", "The righteous with the wicked?"),
                M("ve-18-24", "Fifty righteous within the city"),
                M("ve-18-27", "I will not destroy it for ten's sake"),
            ],
        },
        {
            "id": "ve-morning", "title": "Smoke over the plain",
            "intro": [D("ve-told", "Days later, word comes up from the plain. This is how Lot's escape is told at Mamre.")],
            "event": [
                R("ve-19-1", f"{G} 19:1-3", "Two angels came to Sodom at evening, and Lot sat in the gate. He rose and bowed, pressed them to stay in his house, and made them a feast, and baked unleavened bread."),
                R("ve-19-15", f"{G} 19:15-16", "When the morning arose the angels hastened Lot to take his wife and two daughters. While he lingered, the men laid hold on their hands, the LORD being merciful to him, and set them outside the city."),
                R("ve-19-17", f"{G} 19:17", "They were told to escape for their lives, not to look behind, and not to stay in all the plain, but to flee to the mountain."),
                R("ve-19-18", f"{G} 19:18-22", "Lot asked to flee instead to a little city nearby, and it was spared. It was called Zoar."),
                S("ve-19-23", f"{G} 19:23"),
                S("ve-19-24", f"{G} 19:24"),
                R("ve-19-25", f"{G} 19:25", "He overthrew those cities and all the plain, and all who lived there, and what grew on the ground."),
                S("ve-19-26", f"{G} 19:26"),
                D("ve-dawn", "Before dawn you see Abraham walking up the hill. You go after him."),
                R("ve-19-27", f"{G} 19:27", "Abraham got up early in the morning to the place where he stood before the LORD."),
                S("ve-19-28", f"{G} 19:28"),
                R("ve-19-29", f"{G} 19:29", "When God destroyed the cities of the plain, God remembered Abraham, and sent Lot out of the midst of the overthrow."),
            ],
            "beats": [
                B("ve-tale", "rest", ["ve-19-1", "ve-19-15", "ve-19-17", "ve-19-18"], "Rest by the fire and listen."),
                B("ve-fire", "watch", ["ve-19-23", "ve-19-24", "ve-19-25"], "Keep listening."),
                B("ve-wife", "ask", ["ve-19-26"], ask=("Lot's wife looked back. What became of her?", [
                    opt("A pillar of salt", "ve-19-26"), opt("She ran back into the city"), opt("She became a tree")])),
                B("ve-hill", "near hill", ["ve-dawn", "ve-19-27", "ve-19-28"], "Follow Abraham up the hill at dawn."),
                B("ve-remember", "watch", ["ve-19-29"], "Watch the plain."),
            ],
            "marks": [
                M("ve-19-23", "The sun was risen when Lot entered Zoar"),
                M("ve-19-26", "A pillar of salt"),
                M("ve-19-28", "As the smoke of a furnace"),
                M("ve-19-29", "God remembered Abraham"),
            ],
        },
    ],
    "retell": {
        "teller": "The old servant", "listener": "A child",
        "intro": [D("rt-ve", "The servant, gray now, tells of the guests at the oaks. The child tells it back.")],
        "cards": [
            pick("c-ve-names", "What new names were given?", "One for him, one for her.",
                 opt("Abraham and Sarah", "ve-17-5"), opt("Isaac and Rebekah"), opt("Israel and Leah")),
            pick("c-ve-guests", "What did Abraham give the three men under the tree?", "From the tent and from the herd.",
                 opt("Butter, milk, cakes, and a calf", "ve-18-8"), opt("Wine and dates"), opt("Fish and honey")),
            pick("c-ve-question", "When Sarah laughed, what was asked?", "Seven words long.",
                 opt("Is any thing too hard for the LORD?", "ve-18-14"), opt("Who has seen such a thing?"), opt("Why are you afraid?")),
            order("c-ve-numbers", "Put Abraham's numbers in order.", "He starts high and comes down.",
                  ("Fifty", "ve-18-24"), ("Forty and five", "ve-18-27"), ("Forty", "ve-18-27"),
                  ("Thirty", "ve-18-27"), ("Twenty", "ve-18-27"), ("Ten", "ve-18-27")),
            pick("c-ve-smoke", "What did Abraham see from the hill in the morning?", "Like something a potter uses.",
                 opt("Smoke going up as the smoke of a furnace", "ve-19-28"), opt("A city on fire with people running"), opt("A rainbow over the plain")),
        ],
    },
}

household = [
    {"id": "abraham", "kind": "person", "figure": "man", "x": 420, "y": 360},
    {"id": "sarah", "kind": "person", "figure": "woman", "x": 250, "y": 260},
]
oaks = [{"id": f"oak{i}", "kind": "tree", "x": x, "y": y, "w": 120} for i, (x, y) in enumerate([(560, 300), (680, 270), (620, 220)])]
tents = [{"id": "tent", "kind": "tent", "x": 250, "y": 230}, {"id": "tent2", "kind": "tent", "x": 130, "y": 280}]
guests = [{"id": f"guest{i}", "kind": "person", "figure": "man", "x": 600 + i * 40, "y": 360 + (i % 2) * 14} for i in range(3)]

look = {
    "player": "child",
    "spots": {
        "tents": {"x": 250, "y": 270}, "well": {"x": 120, "y": 470}, "tent": {"x": 250, "y": 270},
        "guests": {"x": 640, "y": 380}, "ridge": {"x": 820, "y": 240}, "hill": {"x": 760, "y": 230},
    },
    "scenes": {
        "ve-names": {
            "mode": "land", "biome": "pasture", "player": {"x": 300, "y": 470},
            "props": oaks + tents, "actors": [{**household[0], "x": 760, "y": 420}, household[1]],
            "herd": [["goat", 3], ["lamb", 3]], "herdArea": {"x": 80, "y": 380, "w": 260, "h": 140},
        },
        "ve-oaks": {
            "mode": "land", "biome": "pasture", "light": "evening", "player": {"x": 320, "y": 470},
            "props": oaks + tents + [{"id": "well", "kind": "well", "x": 120, "y": 470},
                                     {"id": "hearth", "kind": "hearth", "x": 300, "y": 300}],
            "actors": [{**household[0], "x": 320, "y": 240}, household[1]],
        },
        "ve-bargain": {
            "mode": "land", "biome": "dry", "player": {"x": 200, "y": 480},
            "props": [{"id": "hill", "kind": "hilltop", "x": 760, "y": 300}],
            "actors": [{**household[0], "x": 300, "y": 440}] + [{**g, "x": 340 + i * 30, "y": 420} for i, g in enumerate(guests)],
        },
        "ve-morning": {
            "mode": "land", "biome": "dry", "light": "night", "player": {"x": 260, "y": 470},
            "props": tents + [{"id": "fire", "kind": "hearth", "x": 300, "y": 430},
                              {"id": "hill", "kind": "hilltop", "x": 740, "y": 300}],
            "actors": [{**household[0], "x": 340, "y": 420}],
        },
    },
    "cues": {
        "ve-17-1": {"wind": True, "set": {"abraham": {"x": 760, "y": 420}}},
        "ve-17-2": {"set": {"abraham": {"x": 760, "y": 440}}},
        "ve-heard": {"set": {"abraham": {"x": 300, "y": 300}}, "wind": False},
        "ve-18-1": {"set": {"abraham": {"x": 300, "y": 260}}},
        "ve-18-2": {"add": guests, "effects": {"presence": [{"x": 640, "y": 340, "r": 70}]}},
        "ve-18-6": {"set": {"abraham": {"x": 260, "y": 290}, "sarah": {"x": 300, "y": 310}}},
        "ve-18-8": {"props": {"id": "meal", "kind": "table", "x": 640, "y": 400, "set": True}, "set": {"abraham": {"x": 560, "y": 400}}},
        "ve-18-16": {"set": {"abraham": {"x": 700, "y": 330}, "guest0": {"x": 760, "y": 300}, "guest1": {"x": 790, "y": 310}, "guest2": {"x": 820, "y": 300}}},
        "ve-18-22": {"set": {"guest0": {"x": 1020, "y": 260}, "guest1": {"x": 1020, "y": 280}}, "effects": {"presence": {"x": 840, "y": 280, "r": 60}}},
        "ve-18-33": {"remove": ["guest2"], "effects": {"presence": False}, "set": {"abraham": {"x": 300, "y": 440}}},
        "ve-19-24": {"effects": {"dim": 0.3}},
        "ve-dawn": {"light": "evening", "effects": {"dim": False}, "set": {"abraham": {"x": 720, "y": 240}}},
        "ve-19-28": {"effects": {"smoke": [{"x": 880, "y": 200}, {"x": 940, "y": 230}]}},
    },
    "lineSounds": {"ve-17-1": "soft_wind_over_waters", "ve-18-2": "soft_light_burst", "ve-19-24": "land_rising"},
    "loops": {"land": [["soft_ambient_garden", 0.25]]},
    "intro": ["You are the servant child from the road, older now, at the oaks of Mamre. Fetch water, bake bread, wash the feet of guests, and watch."],
}

if __name__ == "__main__":
    build(chapter, look)
