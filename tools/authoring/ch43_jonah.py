"""Chapter 43: Jonah (Jonah 1, 2:10, 3, 4). A sailor on the ship to Tarshish.

Jonah 1:9 and 1:16 are disputed between KJV copies and are retold.
Jonah's prayer in the fish (2:1-9) is left for the codex. Nineveh and
the gourd are told later by a trader who was there.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

JN = "Jonah"

chapter = {
    "id": "43-jonah", "number": 43, "title": "Jonah", "witness": "A sailor on Jonah's ship",
    "passages": [f"{JN} 1:1-17", f"{JN} 2:10", f"{JN} 3:1-10", f"{JN} 4:1-11"],
    "notes": ["The Quran also tells of Jonah, Yunus, who is called the companion of the fish, and of his people who believed (Surah 10, verse 98, and Surah 37, verses 139 to 148)."],
    "words": [
        W("גּוֹרָלוֹת", "goralot", "lots", f"{JN} 1:7"),
        W("דָּג גָּדוֹל", "dag gadol", "a great fish", f"{JN} 1:17"),
        W("קִיקָיוֹן", "kikayon", "a gourd; a quick growing plant", f"{JN} 4:6"),
    ],
    "scenes": [
        {
            "id": "jn-joppa", "title": "The ship to Tarshish",
            "intro": [D("jn-you", "You are the youngest sailor on a ship at Joppa, loading wares for Tarshish, far to the west.")],
            "tasks": [
                T("t-jn-rope", "haul rope", "You haul on the rope until the sail goes up and snaps full."),
                T("t-jn-stow", "stow wares", "You roll a jar of oil into the hold and wedge it tight."),
            ],
            "event": [
                R("jn-1-1", f"{JN} 1:1-2", "The word of the LORD came unto Jonah the son of Amittai, saying, arise, go to Nineveh, that great city, and cry against it, for their wickedness is come up before me."),
                S("jn-1-3", f"{JN} 1:3"),
            ],
            "beats": [
                B("jn-word", "watch", ["jn-1-1"], "Work on the dock at Joppa."),
                B("jn-fare", "near jonah", ["jn-1-3"], "Go to the man paying his fare."),
            ],
            "marks": [
                M("jn-1-1", "Arise, go to Nineveh"),
                M("jn-1-3", "From the presence of the LORD"),
            ],
        },
        {
            "id": "jn-storm", "title": "A mighty tempest",
            "intro": [D("jn-sea", "Two days out, the sky goes black. The waves come over the side.")],
            "tasks": [
                T("t-jn-bail", "bail water", "You bail with a bucket as fast as you can. It does no good."),
                T("t-jn-throw", "lighten ship", "You heave a jar of wares over the side."),
            ],
            "event": [
                S("jn-1-4", f"{JN} 1:4"),
                R("jn-1-5", f"{JN} 1:5", "The mariners were afraid and cried every man unto his god, and cast forth the wares that were in the ship to lighten it. But Jonah was gone down into the sides of the ship, and he lay, and was fast asleep."),
                R("jn-1-6", f"{JN} 1:6", "The shipmaster came to him and said, what meanest thou, O sleeper? Arise, call upon thy God, if so be that God will think upon us, that we perish not."),
                S("jn-1-7", f"{JN} 1:7"),
                R("jn-1-8", f"{JN} 1:8", "They asked him, tell us, for whose cause is this evil upon us? What is thine occupation, and whence comest thou? What is thy country, and of what people art thou?"),
                R("jn-1-9", f"{JN} 1:9", "He said unto them, I am an Hebrew, and I fear the LORD, the God of heaven, which hath made the sea and the dry land."),
                R("jn-1-10", f"{JN} 1:10", "The men were exceedingly afraid, and asked, why hast thou done this? For they knew he fled from the presence of the LORD, because he had told them."),
                R("jn-1-11", f"{JN} 1:11-12", "They asked what they should do to him, that the sea may be calm, for the sea wrought and was tempestuous. He said, take me up, and cast me forth into the sea, so shall the sea be calm, for I know that for my sake this great tempest is upon you."),
                R("jn-1-13", f"{JN} 1:13-14", "The men rowed hard to bring it to the land, but they could not, for the sea wrought against them. They cried unto the LORD, and said, we beseech thee, let us not perish for this man's life, and lay not upon us innocent blood."),
                S("jn-1-15", f"{JN} 1:15"),
                R("jn-1-16", f"{JN} 1:16", "Then the men feared the LORD exceedingly, and offered a sacrifice unto the LORD, and made vows."),
                S("jn-1-17", f"{JN} 1:17"),
            ],
            "beats": [
                B("jn-tempest", "watch", ["jn-1-4", "jn-1-5"], "Hold on to the rail."),
                B("jn-sleeper", "near jonah", ["jn-1-6"], "Go below to the sleeping man with the shipmaster."),
                B("jn-lots", "ask", ["jn-1-7"], ask=("The sailors cast lots. On whom does the lot fall?", [
                    opt("Jonah", "jn-1-7"), opt("The shipmaster"), opt("You")])),
                B("jn-whence", "watch", ["jn-1-8", "jn-1-9", "jn-1-10"], "Listen to the man."),
                B("jn-row", "near oars", ["jn-1-11", "jn-1-13"], "Take an oar and row for the land."),
                B("jn-cast", "watch", ["jn-1-15", "jn-1-16", "jn-1-17"], "Watch."),
            ],
            "marks": [
                M("jn-1-4", "A mighty tempest in the sea"),
                M("jn-1-7", "The lot fell upon Jonah"),
                M("jn-1-9", "Which hath made the sea and the dry land"),
                M("jn-1-15", "The sea ceased from her raging"),
                M("jn-1-17", "Three days and three nights"),
            ],
        },
        {
            "id": "jn-nineveh", "title": "Forty days",
            "intro": [D("jn-trader", "Years later, in a port, you meet a trader from Nineveh. When you tell him about the man thrown overboard, he stares at you, and then he tells you the rest.")],
            "event": [
                S("jn-2-10", f"{JN} 2:10"),
                R("jn-3-1", f"{JN} 3:1-3", "The word of the LORD came unto Jonah the second time, arise, go unto Nineveh. So Jonah arose and went unto Nineveh, an exceeding great city of three days' journey."),
                S("jn-3-4", f"{JN} 3:4"),
                S("jn-3-5", f"{JN} 3:5"),
                R("jn-3-6", f"{JN} 3:6-9", "Word came unto the king of Nineveh, and he arose from his throne, laid his robe from him, covered him with sackcloth, and sat in ashes. He proclaimed a fast for man and beast, that every one turn from his evil way, saying, who can tell if God will turn and repent, that we perish not?"),
                S("jn-3-10", f"{JN} 3:10"),
            ],
            "beats": [
                B("jn-dry", "rest", ["jn-2-10", "jn-3-1"], "Sit with the trader by the harbour."),
                B("jn-cry", "ask", ["jn-3-4"], ask=("What did Jonah cry in Nineveh?", [
                    opt("Yet forty days, and Nineveh shall be overthrown", "jn-3-4"), opt("Repent tomorrow"), opt("Your king has fallen")])),
                B("jn-fast", "watch", ["jn-3-5", "jn-3-6", "jn-3-10"], "Listen."),
            ],
            "marks": [
                M("jn-2-10", "It vomited out Jonah upon the dry land"),
                M("jn-3-4", "Yet forty days"),
                M("jn-3-5", "The people of Nineveh believed God"),
                M("jn-3-10", "God saw their works"),
            ],
        },
        {
            "id": "jn-gourd", "title": "The gourd",
            "intro": [D("jn-east", "The trader says Jonah went out and sat on the east side of the city, under a booth, to see what would happen.")],
            "event": [
                R("jn-4-1", f"{JN} 4:1-3", "It displeased Jonah exceedingly, and he was very angry. He prayed, saying, I knew that thou art a gracious God, and merciful, slow to anger, and of great kindness. Therefore now, O LORD, take, I beseech thee, my life from me."),
                S("jn-4-4", f"{JN} 4:4"),
                R("jn-4-5", f"{JN} 4:5", "Jonah went out of the city and sat on the east side, made him a booth, and sat under it in the shadow, till he might see what would become of the city."),
                R("jn-4-6", f"{JN} 4:6-8", "The LORD God prepared a gourd to come up over Jonah, to be a shadow over his head, and Jonah was exceeding glad of the gourd. But God prepared a worm when the morning rose, and it smote the gourd that it withered. When the sun did arise, a vehement east wind beat upon Jonah's head, and he fainted."),
                R("jn-4-9", f"{JN} 4:9-10", "God asked Jonah, doest thou well to be angry for the gourd? He said, I do well to be angry, even unto death. The LORD said, thou hast had pity on the gourd, for which thou hast not laboured, which came up in a night and perished in a night."),
                S("jn-4-11", f"{JN} 4:11"),
            ],
            "beats": [
                B("jn-angry", "watch", ["jn-4-1", "jn-4-4"], "Listen to the trader."),
                B("jn-booth", "watch", ["jn-4-5", "jn-4-6"], "Keep listening."),
                B("jn-pity", "ask", ["jn-4-9", "jn-4-11"], ask=("How does the book of Jonah end?", [
                    opt("With a question: should not I spare Nineveh?", "jn-4-11"), opt("With Jonah going home happy"), opt("With the city overthrown")])),
            ],
            "marks": [
                M("jn-4-1", "Slow to anger, and of great kindness"),
                M("jn-4-6", "A gourd, to be a shadow over his head"),
                M("jn-4-11", "Should not I spare Nineveh?"),
            ],
        },
    ],
    "retell": {
        "teller": "The old sailor", "listener": "A child at the harbour",
        "intro": [D("rt-jn", "On the harbour wall at Joppa, the old sailor tells it to a child, who tells it back.")],
        "cards": [
            pick("c-jn-flee", "Where did Jonah try to go instead of Nineveh?", "Far to the west.",
                 opt("Tarshish", "jn-1-3"), opt("Egypt"), opt("Babylon")),
            pick("c-jn-sea", "What did Jonah tell the sailors to do?", "So the sea would be calm.",
                 opt("Take me up, and cast me forth into the sea", "jn-1-11"), opt("Row harder"), opt("Go back to Joppa")),
            order("c-jn-order", "Put these in order.", "From Joppa to the gourd.",
                  ("Jonah pays his fare at Joppa", "jn-1-3"), ("The lot falls upon Jonah", "jn-1-7"),
                  ("The sea ceases from her raging", "jn-1-15"), ("Yet forty days, and Nineveh shall be overthrown", "jn-3-4"),
                  ("A gourd grows over his head", "jn-4-6")),
            pick("c-jn-city", "What did the people of Nineveh do?", "From the greatest to the least.",
                 opt("They believed God, proclaimed a fast, and put on sackcloth", "jn-3-5"), opt("They laughed at Jonah"), opt("They left the city")),
            pick("c-jn-question", "What is the last question in the book?", "About a great city.",
                 opt("Should not I spare Nineveh, that great city?", "jn-4-11"), opt("Why did you run?"), opt("Where is the gourd?")),
        ],
    },
}

jonah = {"id": "jonah", "kind": "person", "figure": "man", "x": 360, "y": 380}
sailors = [{"id": f"s{i}", "kind": "person", "figure": "man", "x": 400 + i * 60, "y": 270} for i in range(4)]

look = {
    "player": "child",
    "spots": {"oars": {"x": 600, "y": 290}},
    "scenes": {
        "jn-joppa": {"mode": "land", "biome": "shore", "shoreY": 260, "player": {"x": 200, "y": 500},
                     "props": [{"id": "ship", "kind": "ship", "x": 480, "y": 250, "furled": True}, {"id": "jars", "kind": "jars", "x": 300, "y": 360, "n": 5}],
                     "actors": sailors + [{**jonah, "x": 760, "y": 460}]},
        "jn-storm": {"mode": "land", "biome": "sea", "player": {"x": 300, "y": 300},
                     "props": [{"id": "ship", "kind": "ship", "x": 480, "y": 330, "tossing": True}],
                     "actors": [{**s, "y": 290} for s in sailors] + [{**jonah, "x": 380, "y": 300}], "effects": {"storm": True}},
        "jn-nineveh": {"mode": "land", "biome": "shore", "shoreY": 220, "light": "evening", "player": {"x": 300, "y": 470},
                       "props": [{"id": "fire", "kind": "hearth", "x": 460, "y": 420}],
                       "actors": [{"id": "trader", "kind": "person", "figure": "man", "x": 520, "y": 410}]},
        "jn-gourd": {"mode": "land", "biome": "desert", "player": {"x": 300, "y": 470},
                     "props": [{"id": "city", "kind": "wall", "x": 220, "y": 230, "w": 380, "h": 100, "gate": True}, {"id": "booth", "kind": "tent", "x": 720, "y": 330}],
                     "actors": [{**jonah, "x": 720, "y": 370}]},
    },
    "cues": {
        "jn-1-3": {"set": {"jonah": {"x": 480, "y": 240}}},
        "jn-1-6": {"set": {"s0": {"x": 400, "y": 300}}},
        "jn-1-15": {"remove": ["jonah"], "effects": {"storm": False}, "props": {"id": "ship", "kind": "ship", "x": 480, "y": 330, "tossing": False}},
        "jn-1-16": {"effects": {"smoke": {"x": 480, "y": 240}}},
        "jn-1-17": {"effects": {"smoke": False}},
        "jn-3-5": {"effects": {"dim": 0.15}},
        "jn-3-10": {"effects": {"dim": False}},
        "jn-4-6": {"props": {"id": "gourd", "kind": "thicket", "x": 720, "y": 330}},
        "jn-4-9": {"removeProps": "gourd", "wind": True},
        "jn-4-11": {"wind": False},
    },
    "lineSounds": {"jn-1-4": "soft_wind_over_waters", "jn-1-15": "soft_water_creatures", "jn-1-17": "soft_water_creatures"},
    "loops": {"land": [["soft_water_creatures", 0.15]]},
    "intro": ["You are the youngest sailor on a ship out of Joppa. Haul the ropes, bail the water, and watch the stranger who paid his fare to go to Tarshish."],
}

if __name__ == "__main__":
    build(chapter, look)
