"""Chapter 44: The Market (Amos 1:1, 5:21-24, 7:7-8, 7:14-15, 8:4-6; Hosea 6:6, 11:1-4, 14:1-2). A market child in northern Israel.

The prophets' books are mostly their words, so this chapter is mostly
quoted. The child works a grain stall at Bethel during the feasts.
Amos 2:2 and 3:6 are disputed and are not part of the chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

AM = "Amos"
HO = "Hosea"

chapter = {
    "id": "44-the-market", "number": 44, "title": "The Market", "witness": "A market child in northern Israel",
    "passages": [f"{AM} 1:1", f"{AM} 5:21-24", f"{AM} 7:7-8", f"{AM} 7:14-15", f"{AM} 8:4-6", f"{HO} 6:6", f"{HO} 11:1-4", f"{HO} 14:1-2"],
    "words": [
        W("מִשְׁפָּט", "mishpat", "judgment; justice", f"{AM} 5:24"),
        W("אֲנָךְ", "anakh", "a plumbline", f"{AM} 7:7"),
        W("חֶסֶד", "chesed", "mercy; steadfast love", f"{HO} 6:6"),
    ],
    "scenes": [
        {
            "id": "mk-stall", "title": "The ephah small",
            "intro": [D("mk-you", "You work your uncle's grain stall in the market at Bethel. He has two sets of weights, and he tells you which one to use.")],
            "tasks": [
                T("t-mk-weigh", "weigh grain", "You set the weight on the scale and pour grain into the other pan until it balances."),
                T("t-mk-sweep", "sweep the stall", "You sweep up chaff and refuse wheat into a pile to sell later."),
            ],
            "event": [
                R("mk-1-1", f"{AM} 1:1", "The words of Amos, who was among the herdmen of Tekoa, which he saw concerning Israel in the days of Uzziah king of Judah and Jeroboam the son of Joash king of Israel, two years before the earthquake."),
                D("mk-shouting", "A man from the south stands in the market, dusty, a shepherd by his clothes. He is shouting, and people are stopping to listen."),
                S("mk-8-4", f"{AM} 8:4"),
                S("mk-8-5", f"{AM} 8:5"),
                S("mk-8-6", f"{AM} 8:6"),
            ],
            "beats": [
                B("mk-who", "watch", ["mk-1-1", "mk-shouting"], "Work at the stall."),
                B("mk-listen", "near amos", ["mk-8-4", "mk-8-5"], "Go closer to the shouting man."),
                B("mk-scales", "ask", ["mk-8-6"], ask=("What does he say the sellers do with the refuse of the wheat?", [
                    opt("Sell it", "mk-8-6"), opt("Give it to the poor"), opt("Burn it")])),
            ],
            "marks": [
                M("mk-1-1", "Among the herdmen of Tekoa"),
                M("mk-8-5", "Making the ephah small, and the shekel great"),
                M("mk-8-6", "Buy the poor for silver"),
            ],
        },
        {
            "id": "mk-feast", "title": "Feast days",
            "intro": [D("mk-crowds", "It is the feast. The crowds are thick, there is music from every corner, and the altar smoke never stops.")],
            "tasks": [T("t-mk-sell", "sell", "You sell a measure of barley to a pilgrim and count the silver twice.")],
            "event": [
                S("mk-5-21", f"{AM} 5:21"),
                S("mk-5-22", f"{AM} 5:22"),
                S("mk-5-23", f"{AM} 5:23"),
                S("mk-5-24", f"{AM} 5:24"),
            ],
            "beats": [
                B("mk-hate", "near altar", ["mk-5-21", "mk-5-22"], "Push through the crowd to the altar."),
                B("mk-songs", "watch", ["mk-5-23"], "Listen."),
                B("mk-waters", "ask", ["mk-5-24"], ask=("Instead of noisy songs, what should run down like waters?", [
                    opt("Judgment, and righteousness as a mighty stream", "mk-5-24"), opt("Wine at the feast"), opt("Gold in the treasury")])),
            ],
            "marks": [
                M("mk-5-21", "I hate, I despise your feast days"),
                M("mk-5-24", "Let judgment run down as waters"),
            ],
        },
        {
            "id": "mk-plumb", "title": "A plumbline",
            "intro": [D("mk-wall", "By the city wall, the prophet stands looking at it a long time. A priest comes and tells him to go home to Judah.")],
            "event": [
                S("mk-7-7", f"{AM} 7:7"),
                S("mk-7-8", f"{AM} 7:8"),
                S("mk-7-14", f"{AM} 7:14"),
                S("mk-7-15", f"{AM} 7:15"),
            ],
            "beats": [
                B("mk-line", "near wall", ["mk-7-7", "mk-7-8"], "Go and stand by the wall."),
                B("mk-herdman", "ask", ["mk-7-14", "mk-7-15"], ask=("What does Amos say he was before he was a prophet?", [
                    opt("An herdman, and a gatherer of sycomore fruit", "mk-7-14"), opt("A priest at Bethel"), opt("A prophet's son")])),
            ],
            "marks": [
                M("mk-7-7", "A wall made by a plumbline"),
                M("mk-7-14", "I was no prophet, neither was I a prophet's son"),
            ],
        },
        {
            "id": "mk-hosea", "title": "When Israel was a child",
            "intro": [D("mk-other", "Another prophet speaks in the north in those years, Hosea. His words are not shouted. People go quiet when they hear them.")],
            "tasks": [T("t-mk-pack", "close stall", "You pack the weights away, the honest ones on top.")],
            "event": [
                S("mk-ho-6-6", f"{HO} 6:6"),
                S("mk-ho-11-1", f"{HO} 11:1"),
                R("mk-ho-11-2", f"{HO} 11:2", "As they called them, so they went from them: they sacrificed unto Baalim, and burned incense to graven images."),
                S("mk-ho-11-3", f"{HO} 11:3"),
                S("mk-ho-11-4", f"{HO} 11:4"),
                S("mk-ho-14-1", f"{HO} 14:1"),
                R("mk-ho-14-2", f"{HO} 14:2", "Take with you words, and turn to the LORD: say unto him, take away all iniquity, and receive us graciously."),
            ],
            "beats": [
                B("mk-mercy", "near hosea", ["mk-ho-6-6"], "Go to where the second prophet speaks."),
                B("mk-child", "watch", ["mk-ho-11-1", "mk-ho-11-2", "mk-ho-11-3"], "Listen."),
                B("mk-cords", "ask", ["mk-ho-11-4"], ask=("With what does Hosea say Israel was drawn?", [
                    opt("With cords of a man, with bands of love", "mk-ho-11-4"), opt("With chains of iron"), opt("With ropes of gold")])),
                B("mk-return", "watch", ["mk-ho-14-1", "mk-ho-14-2"], "Listen to the end."),
            ],
            "marks": [
                M("mk-ho-6-6", "I desired mercy, and not sacrifice"),
                M("mk-ho-11-1", "When Israel was a child, then I loved him"),
                M("mk-ho-11-4", "Bands of love"),
                M("mk-ho-14-1", "O Israel, return unto the LORD"),
            ],
        },
    ],
    "retell": {
        "teller": "The old stallkeeper", "listener": "A child",
        "intro": [D("rt-mk", "The old stallkeeper only owns one set of weights now. He tells the child why, and the child tells it back.")],
        "cards": [
            pick("c-mk-who", "Who was Amos?", "From Tekoa.",
                 opt("An herdman and a gatherer of sycomore fruit", "mk-7-14"), opt("A priest of Bethel"), opt("A king's son")),
            pick("c-mk-scales", "What did Amos say about the market?", "Two weights.",
                 opt("Making the ephah small, and the shekel great, and falsifying the balances", "mk-8-5"), opt("Prices are too low"), opt("Sell more on the sabbath")),
            pick("c-mk-river", "What did Amos want to run down like waters?", "A mighty stream.",
                 opt("Judgment and righteousness", "mk-5-24"), opt("Wine and oil"), opt("The river Jordan")),
            order("c-mk-order", "Put these in order.", "As you heard them.",
                  ("Making the ephah small", "mk-8-5"), ("I hate, I despise your feast days", "mk-5-21"),
                  ("A wall made by a plumbline", "mk-7-7"), ("I desired mercy, and not sacrifice", "mk-ho-6-6"),
                  ("O Israel, return unto the LORD", "mk-ho-14-1")),
            pick("c-mk-hosea", "What did Hosea say God desired?", "Not sacrifice.",
                 opt("Mercy, and the knowledge of God", "mk-ho-6-6"), opt("More burnt offerings"), opt("A new temple")),
        ],
    },
}

crowd = [{"id": f"c{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 140 + (i * 83) % 680, "y": 380 + (i * 31) % 160} for i in range(14)]

look = {
    "player": "child",
    "spots": {"altar": {"x": 760, "y": 300}, "wall": {"x": 480, "y": 260}},
    "scenes": {
        "mk-stall": {"mode": "land", "biome": "city", "player": {"x": 240, "y": 400},
                     "props": [{"id": "stall", "kind": "table", "x": 240, "y": 340, "set": True}, {"id": "sacks", "kind": "grainheap", "x": 160, "y": 380, "sacks": True},
                               {"id": "stall2", "kind": "table", "x": 520, "y": 300, "set": True}, {"id": "stall3", "kind": "table", "x": 760, "y": 340}],
                     "actors": crowd + [{"id": "uncle", "kind": "person", "figure": "man", "x": 280, "y": 320}]},
        "mk-feast": {"mode": "land", "biome": "city", "light": "evening", "player": {"x": 240, "y": 500},
                     "props": [{"id": "altar", "kind": "altar", "x": 760, "y": 280}, {"id": "stall", "kind": "table", "x": 240, "y": 440, "set": True}],
                     "actors": crowd + [{"id": f"mus{i}", "kind": "person", "figure": "man", "x": 600 + i * 40, "y": 360, "carry": ["harp", "trumpet"][i % 2]} for i in range(4)],
                     "effects": {"smoke": {"x": 760, "y": 240}}},
        "mk-plumb": {"mode": "land", "biome": "city", "player": {"x": 240, "y": 500},
                     "props": [{"id": "wall", "kind": "wall", "x": 480, "y": 220, "w": 700, "h": 110}],
                     "actors": [{"id": "amos", "kind": "person", "figure": "man", "x": 520, "y": 300, "carry": "staff"}, {"id": "priest", "kind": "person", "figure": "man", "x": 620, "y": 320}]},
        "mk-hosea": {"mode": "land", "biome": "city", "light": "evening", "player": {"x": 240, "y": 500},
                     "props": [{"id": "stall", "kind": "table", "x": 240, "y": 440}],
                     "actors": crowd[:8] + [{"id": "hosea", "kind": "person", "figure": "man", "x": 600, "y": 320}]},
    },
    "cues": {
        "mk-shouting": {"add": {"id": "amos", "kind": "person", "figure": "man", "x": 620, "y": 320, "carry": "staff"}},
        "mk-5-21": {"add": {"id": "amos2", "kind": "person", "figure": "man", "x": 700, "y": 320, "carry": "staff"}},
        "mk-7-7": {"props": {"id": "line", "kind": "stones", "x": 480, "y": 240, "pillar": True}},
    },
    "lineSounds": {},
    "loops": {"land": [["soft_ambient_garden", 0.12]]},
    "intro": ["You work a grain stall in the market at Bethel. Weigh the grain, sweep the stall, and listen to the prophets who come to the market."],
}

if __name__ == "__main__":
    build(chapter, look)
