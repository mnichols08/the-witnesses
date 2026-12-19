"""Chapter 55: What Next? (Malachi 3:1, 3:6, 3:16-17, 4:2, 4:4-6). A child at the rebuilt temple.

A quiet scene with no retelling. The game ends on the child's question,
and the codex notes how each tradition reads what comes after, without
choosing between them.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

ML = "Malachi"

chapter = {
    "id": "55-what-next", "number": 55, "title": "What Next?", "witness": "A child at the rebuilt temple",
    "passages": [f"{ML} 3:1", f"{ML} 3:6", f"{ML} 3:16-17", f"{ML} 4:2", f"{ML} 4:4-6"],
    "notes": [
        "In Christian Bibles, Malachi is the last book of the Old Testament, and many Christians read its promised messenger and its Elijah as pointing forward to what comes next.",
        "In the Hebrew Bible, the order ends with Chronicles, whose last words are Cyrus's call to go up and build. At the Passover table many Jewish families pour a cup for Elijah and open the door for him.",
        "Islam honours many of these same prophets, from Adam and Noah to Abraham, Moses, David and Solomon, and holds that God kept sending messengers to every people.",
        "This game ends here, with the question.",
    ],
    "words": [
        W("מַלְאָכִי", "mal'akhi", "Malachi; the name means my messenger", f"{ML} 3:1"),
        W("לֹא שָׁנִיתִי", "lo shaniti", "I change not", f"{ML} 3:6"),
        W("שֶׁמֶשׁ צְדָקָה", "shemesh tzedakah", "the Sun of righteousness", f"{ML} 4:2"),
    ],
    "scenes": [
        {
            "id": "wn-court", "title": "The courtyard",
            "intro": [
                D("wn-you", "You are a child in Jerusalem, a long time after the wall was finished. The temple stands. Its court is quiet in the evening."),
                D("wn-lamp", "An old priest is lighting the lamps. He has a small clay lamp of his own, with many marks scratched on it, one for every story he knows."),
            ],
            "tasks": [
                T("t-wn-walk", "walk", "You walk slowly round the court, counting the stones."),
                T("t-wn-sit", "sit", "You sit on the warm steps and look at the sky."),
            ],
            "event": [
                S("wn-3-1", f"{ML} 3:1"),
                S("wn-3-6", f"{ML} 3:6"),
                S("wn-3-16", f"{ML} 3:16"),
                R("wn-3-17", f"{ML} 3:17", "They shall be mine, saith the LORD of hosts, in that day when I make up my jewels, and I will spare them, as a man spareth his own son that serveth him."),
                S("wn-4-2", f"{ML} 4:2"),
                S("wn-4-4", f"{ML} 4:4"),
                S("wn-4-5", f"{ML} 4:5"),
                S("wn-4-6", f"{ML} 4:6"),
                D("wn-ask", "You ask the old priest what happens next. He looks at you a long time. Then he gives you the little lamp, and goes on lighting the others."),
            ],
            "beats": [
                B("wn-messenger", "near priest", ["wn-3-1"], "Walk over to the old priest with the lamp."),
                B("wn-change", "watch", ["wn-3-6"], "Listen to him read from the scroll."),
                B("wn-book", "watch", ["wn-3-16", "wn-3-17"], "Listen."),
                B("wn-sun", "rest", ["wn-4-2"], "Sit on the steps as the sun goes down."),
                B("wn-remember", "watch", ["wn-4-4", "wn-4-5", "wn-4-6"], "Listen to the last words he reads."),
                B("wn-question", "near priest", ["wn-ask"], "Go and ask him."),
            ],
            "marks": [
                M("wn-3-1", "I will send my messenger"),
                M("wn-3-6", "I am the LORD, I change not"),
                M("wn-3-16", "A book of remembrance"),
                M("wn-4-2", "The Sun of righteousness arise with healing in his wings"),
                M("wn-4-4", "Remember ye the law of Moses"),
                M("wn-4-6", "Turn the heart of the fathers to the children"),
            ],
        },
    ],
    "retell": {"teller": "The old priest", "listener": "A child", "intro": [], "cards": []},
}

look = {
    "player": "child",
    "spots": {"priest": {"x": 560, "y": 360}},
    "scenes": {
        "wn-court": {"mode": "land", "biome": "courtyard", "light": "evening", "player": {"x": 200, "y": 520},
                     "props": [{"id": "temple", "kind": "temple", "x": 480, "y": 230, "stage": 3, "gold": True},
                               {"id": "lamp1", "kind": "lamp", "x": 300, "y": 360, "stand": True}, {"id": "lamp2", "kind": "lamp", "x": 660, "y": 360, "stand": True}],
                     "actors": [{"id": "priest", "kind": "person", "figure": "man", "x": 560, "y": 370, "carry": "scroll"}]},
    },
    "cues": {
        "wn-4-2": {"light": "night", "effects": {"stars": True}},
        "wn-ask": {"set": {"priest": {"x": 700, "y": 370, "carry": None}}},
    },
    "lineSounds": {"wn-ask": "oil_lamp_light"},
    "loops": {"land": [["soft_wind_over_waters", 0.08]]},
    "intro": ["You are a child in Jerusalem, long after the wall was rebuilt. Walk the quiet court of the temple, and ask your question."],
}

if __name__ == "__main__":
    build(chapter, look)
