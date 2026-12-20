"""Chapter 38: The Temple (1 Kings 3:9, 3:16-28, 6:1, 6:7, 8:10-11, 8:22-23, 8:27, 10:1-7). A stonemason's helper.

The helper shapes stone at the quarry, so the temple rises in quiet
(1 Kings 6:7). The glory filling the house is shown as cloud and light.
1 Kings 6:15 is disputed and is not part of the chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

K = "1 Kings"

chapter = {
    "id": "38-the-temple", "number": 38, "title": "The Temple", "witness": "A stonemason's helper",
    "passages": [f"{K} 3:9", f"{K} 3:16-28", f"{K} 6:1", f"{K} 6:7", f"{K} 8:10-11", f"{K} 8:22-23", f"{K} 8:27", f"{K} 10:1-7"],
    "notes": ["The Quran tells of Solomon, Sulaiman, and the Queen of Sheba in Surah 27, verses 15 to 44, and remembers him for wisdom given by God."],
    "words": [
        W("לֵב שֹׁמֵעַ", "lev shomea", "an understanding heart; word for word, a hearing heart", f"{K} 3:9"),
        W("מַקָּבוֹת", "makkavot", "hammers", f"{K} 6:7"),
        W("שְׁבָא", "Sheva", "Sheba", f"{K} 10:1"),
    ],
    "scenes": [
        {
            "id": "tp-judgment", "title": "Two women",
            "intro": [D("tp-you", "You help a stonemason who is repairing the steps of the king's house. Today the king hears cases, and you are close enough to listen.")],
            "tasks": [T("t-tp-chip", "chip stone", "You tap a chisel along a line, and a flake of stone falls away.")],
            "event": [
                S("tp-3-9", f"{K} 3:9"),
                D("tp-court", "Two women come before the king, one holding a baby, both crying."),
                S("tp-3-16", f"{K} 3:16"),
                R("tp-3-17", f"{K} 3:17-22", "The one woman said that they dwelt in one house and each had a son, three days apart. This woman's child died in the night, and she rose at midnight and took my son from beside me and laid her dead child in my bosom. The other woman said, nay, the living is my son and the dead is thy son. Thus they spake before the king."),
                R("tp-3-23", f"{K} 3:23-24", "The king said, the one saith, this is my son that liveth, and the other saith, nay. Bring me a sword. And they brought a sword before the king."),
                S("tp-3-25", f"{K} 3:25"),
                S("tp-3-26", f"{K} 3:26"),
                S("tp-3-27", f"{K} 3:27"),
                S("tp-3-28", f"{K} 3:28"),
            ],
            "beats": [
                B("tp-asked", "watch", ["tp-3-9", "tp-court", "tp-3-16"], "Watch the king's seat."),
                B("tp-claims", "watch", ["tp-3-17", "tp-3-23"], "Listen to both women."),
                B("tp-divide", "ask", ["tp-3-25", "tp-3-26"], ask=("When the king says to divide the child, what does the real mother say?", [
                    opt("O my lord, give her the living child, and in no wise slay it", "tp-3-26"), opt("Divide it"), opt("Let the king keep him")])),
                B("tp-feared", "watch", ["tp-3-27", "tp-3-28"], "Watch the king."),
            ],
            "marks": [
                M("tp-3-9", "An understanding heart"),
                M("tp-3-26", "In no wise slay it"),
                M("tp-3-28", "The wisdom of God was in him"),
            ],
        },
        {
            "id": "tp-quarry", "title": "Made ready before",
            "intro": [D("tp-work", "In the fourth year of the king's reign the work on the house of the LORD begins, and you go up to the quarry.")],
            "tasks": [
                T("t-tp-shape", "shape stone", "You smooth a block's face with a stone rubbed in sand until it is flat."),
                T("t-tp-cedar", "carry cedar", "You and three others carry a cedar beam from the carts. It smells sweet."),
            ],
            "event": [
                R("tp-6-1", f"{K} 6:1", "In the four hundred and eightieth year after the children of Israel came out of Egypt, in the fourth year of Solomon's reign, in the month Zif, he began to build the house of the LORD."),
                D("tp-noise", "At the quarry the noise is so loud you cannot hear yourself. You cut and shape and measure, and the finished blocks go up the hill on sledges."),
                S("tp-6-7", f"{K} 6:7"),
            ],
            "beats": [
                B("tp-begin", "watch", ["tp-6-1"], "Watch the measuring lines on the hill."),
                B("tp-cut", "near quarry", ["tp-noise"], "Work at the quarry."),
                B("tp-quiet", "ask", ["tp-6-7"], ask=("What was not heard at the house while it was building?", [
                    opt("Hammer nor axe nor any tool of iron", "tp-6-7"), opt("Singing"), opt("The voices of the workers")])),
            ],
            "marks": [
                M("tp-6-1", "In the month Zif"),
                M("tp-6-7", "Neither hammer nor axe"),
            ],
        },
        {
            "id": "tp-dedication", "title": "The cloud filled the house",
            "intro": [D("tp-done", "Seven years. The house is finished. You stand far back in the court with the other workmen.")],
            "event": [
                S("tp-8-10", f"{K} 8:10"),
                S("tp-8-11", f"{K} 8:11"),
                R("tp-8-22", f"{K} 8:22-23", "Solomon stood before the altar in the presence of all the congregation, spread forth his hands toward heaven, and said, LORD God of Israel, there is no God like thee, in heaven above or on earth beneath, who keepest covenant and mercy with thy servants."),
                S("tp-8-27", f"{K} 8:27"),
            ],
            "beats": [
                B("tp-cloud", "watch", ["tp-8-10", "tp-8-11"], "Watch the doors of the house."),
                B("tp-hands", "near altar", ["tp-8-22"], "Move forward with the crowd toward the altar."),
                B("tp-contain", "ask", ["tp-8-27"], ask=("In his prayer, what does Solomon say cannot contain God?", [
                    opt("The heaven and heaven of heavens, much less this house", "tp-8-27"), opt("The ark"), opt("The city walls")])),
            ],
            "marks": [
                M("tp-8-10", "The cloud filled the house of the LORD"),
                M("tp-8-27", "The heaven of heavens cannot contain thee"),
            ],
        },
        {
            "id": "tp-sheba", "title": "The half was not told",
            "intro": [D("tp-camels", "A train of camels comes up the road from the south, more than anyone can count, loaded with spices and gold.")],
            "tasks": [T("t-tp-steps", "sweep steps", "You sweep the temple steps again, for the visitors.")],
            "event": [
                R("tp-10-1", f"{K} 10:1-3", "When the queen of Sheba heard of the fame of Solomon concerning the name of the LORD, she came to prove him with hard questions, with a very great train, with camels that bare spices, and very much gold, and precious stones. Solomon told her all her questions, and there was not any thing hid from the king."),
                R("tp-10-4", f"{K} 10:4-5", "When she had seen all his wisdom, the house he had built, the meat of his table, the sitting of his servants and his ascent by which he went up unto the house of the LORD, there was no more spirit in her."),
                R("tp-10-6", f"{K} 10:6", "She said to the king, it was a true report that I heard in mine own land of thy acts and of thy wisdom."),
                S("tp-10-7", f"{K} 10:7"),
            ],
            "beats": [
                B("tp-train", "near camels", ["tp-10-1"], "Go to the road to see the camels."),
                B("tp-seen", "watch", ["tp-10-4", "tp-10-6"], "Watch the queen and the king on the steps."),
                B("tp-half", "ask", ["tp-10-7"], ask=("What did the queen of Sheba say?", [
                    opt("The half was not told me", "tp-10-7"), opt("My country is greater"), opt("I have seen enough")])),
            ],
            "marks": [
                M("tp-10-1", "To prove him with hard questions"),
                M("tp-10-7", "The half was not told me"),
            ],
        },
    ],
    "retell": {
        "teller": "The old stonemason", "listener": "A child",
        "intro": [D("rt-tp", "The old stonemason runs his hand over a block he shaped fifty years ago, and tells it. The child tells it back.")],
        "cards": [
            pick("c-tp-asked", "What did Solomon ask for?", "To judge the people.",
                 opt("An understanding heart, to discern between good and bad", "tp-3-9"), opt("Long life and riches"), opt("Victory over enemies")),
            pick("c-tp-mother", "How did the king know the true mother?", "Her bowels yearned upon her son.",
                 opt("She would give up the child rather than see it slain", "tp-3-26"), opt("She looked like the baby"), opt("She cried louder")),
            pick("c-tp-quiet", "Why were no hammers heard at the house?", "Where the stone was shaped.",
                 opt("The stone was made ready before it was brought thither", "tp-6-7"), opt("Hammers were forbidden in Jerusalem"), opt("It was built at night")),
            order("c-tp-order", "Put these in order.", "From the case to the queen.",
                  ("Two women before the king", "tp-3-16"), ("The building begins in the month Zif", "tp-6-1"),
                  ("The cloud fills the house", "tp-8-10"), ("The queen of Sheba comes with hard questions", "tp-10-1"),
                  ("The half was not told me", "tp-10-7")),
            pick("c-tp-cloud", "Why could the priests not stand to minister?", "The house was filled.",
                 opt("The glory of the LORD had filled the house", "tp-8-11"), opt("The doors were shut"), opt("The king forbade it")),
        ],
    },
}

king = {"id": "solomon", "kind": "person", "figure": "man", "x": 560, "y": 330}

look = {
    "player": "child",
    "spots": {"quarry": {"x": 700, "y": 450}, "altar": {"x": 480, "y": 380}, "camels": {"x": 820, "y": 480}},
    "scenes": {
        "tp-judgment": {"mode": "land", "biome": "courtyard", "player": {"x": 200, "y": 500},
                        "props": [{"id": "palace", "kind": "palace", "x": 560, "y": 220, "w": 420}, {"id": "throne", "kind": "throne", "x": 560, "y": 320},
                                  {"id": "blocks", "kind": "stones", "x": 220, "y": 460, "n": 5}],
                        "actors": [king] + [{"id": f"g{i}", "kind": "person", "figure": "man", "x": 380 + i * 260, "y": 380} for i in range(2)]},
        "tp-quarry": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 500},
                      "props": [{"id": "temple", "kind": "temple", "w": 340, "x": 400, "y": 240, "stage": 1}, {"id": "blocks", "kind": "stones", "x": 700, "y": 460, "n": 10},
                                {"id": "cedar", "kind": "timber", "x": 800, "y": 380}],
                      "actors": [{"id": f"mason{i}", "kind": "person", "figure": "man", "x": 600 + (i % 3) * 70, "y": 420 + (i // 3) * 50, "carry": "stone"} for i in range(6)]},
        "tp-dedication": {"mode": "land", "biome": "courtyard", "player": {"x": 300, "y": 540},
                          "props": [{"id": "temple", "kind": "temple", "w": 340, "x": 480, "y": 250, "stage": 3, "gold": True}, {"id": "altar", "kind": "altar", "x": 480, "y": 360}],
                          "actors": [{**king, "x": 520, "y": 370}] + [{"id": f"pr{i}", "kind": "person", "figure": "man", "x": 400 + i * 40, "y": 290} for i in range(5)]
                          + [{"id": f"c{i}", "kind": "person", "figure": ["man", "woman"][i % 2], "x": 160 + (i * 83) % 680, "y": 440 + (i * 31) % 100} for i in range(12)]},
        "tp-sheba": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 500},
                     "props": [{"id": "temple", "kind": "temple", "w": 340, "x": 380, "y": 250, "stage": 3, "gold": True}],
                     "actors": [{**king, "x": 380, "y": 330}]},
    },
    "cues": {
        "tp-court": {"remove": ["g0", "g1"], "add": [{"id": "w1", "kind": "person", "figure": "woman", "x": 500, "y": 400, "carry": "lamb"},
                                                     {"id": "w2", "kind": "person", "figure": "woman", "x": 620, "y": 400}]},
        "tp-3-27": {"set": {"w1": {"carry": None}, "w2": {"carry": "lamb"}}},
        "tp-6-7": {"props": {"id": "temple", "kind": "temple", "w": 340, "x": 400, "y": 240, "stage": 2}},
        "tp-8-10": {"props": {"id": "temple", "kind": "temple", "w": 340, "x": 480, "y": 250, "stage": 3, "gold": True, "glory": True},
                    "effects": {"mountainCloud": {"x": 480, "y": 100}}},
        "tp-8-11": {"set": {f"pr{i}": {"y": 340} for i in range(5)}},
        "tp-10-1": {"props": [{"id": f"cam{i}", "kind": "beast", "beast": "camel", "x": 640 + i * 60, "y": 470 + (i % 2) * 20, "load": "#c9a24c"} for i in range(5)],
                    "add": {"id": "queen", "kind": "person", "figure": "woman", "x": 600, "y": 430}},
        "tp-10-4": {"set": {"queen": {"x": 440, "y": 340}}},
    },
    "lineSounds": {"tp-8-10": "celestial_appearance"},
    "loops": {"land": [["soft_ambient_garden", 0.12]]},
    "intro": ["You help a stonemason in King Solomon's Jerusalem. Chip and shape stone, carry cedar, and watch the house of the LORD rise without a sound."],
}

if __name__ == "__main__":
    build(chapter, look)
