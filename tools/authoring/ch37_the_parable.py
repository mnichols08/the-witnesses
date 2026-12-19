"""Chapter 37: The Parable (2 Samuel 11, 12, 15, 18:33, in parts). A scribe's apprentice.

Content note from the design doc: adultery, a death arranged in battle,
and a family's grief. Each is retold briefly and plainly, with nothing
beyond the text, and the chapter turns on Nathan's parable. The witness
sees the letter written that Uriah carries (2 Samuel 11:14). 2 Samuel
13 is left for the codex (13:2 is also disputed).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

SB = "2 Samuel"

chapter = {
    "id": "37-the-parable", "number": 37, "title": "The Parable", "witness": "A scribe's apprentice",
    "passages": [f"{SB} 11:1-5", f"{SB} 11:14-17", f"{SB} 11:26-27", f"{SB} 12:1-7", f"{SB} 12:13", f"{SB} 12:15-23",
                 f"{SB} 15:1-6", f"{SB} 15:13-14", f"{SB} 18:33"],
    "words": [
        W("כִּבְשָׂה", "kivsah", "a ewe lamb", f"{SB} 12:3"),
        W("אַתָּה הָאִישׁ", "atah ha'ish", "thou art the man", f"{SB} 12:7"),
        W("חָטָאתִי", "chatati", "I have sinned", f"{SB} 12:13"),
    ],
    "scenes": [
        {
            "id": "pb-letter", "title": "The letter",
            "intro": [
                D("pb-note", "This story has a wrong done by a king, and a death in battle, and a father's grief. It is told plainly, as the text tells it."),
                D("pb-you", "You grind ink and copy records for the king's scribe in Jerusalem. In spring the army goes out to war, and the king stays home."),
            ],
            "tasks": [
                T("t-pb-ink", "grind ink", "You grind soot and gum with a little water until it is black and smooth."),
                T("t-pb-copy", "copy lines", "You copy a list of names, letter by letter, slowly."),
            ],
            "event": [
                R("pb-11-1", f"{SB} 11:1", "At the time when kings go forth to battle, David sent Joab and all Israel, and they besieged Rabbah. But David tarried still at Jerusalem."),
                R("pb-11-2", f"{SB} 11:2-5", "From the roof of the king's house David saw a woman, Bathsheba, the wife of Uriah the Hittite. He sent messengers and took her, and she conceived, and sent and told David."),
                D("pb-write", "The king calls for a scroll and writes a letter himself. You see the seal pressed on it. It is given to a soldier, Uriah, to carry to Joab."),
                R("pb-11-14", f"{SB} 11:14-15", "David wrote a letter to Joab and sent it by the hand of Uriah. In the letter he wrote, set ye Uriah in the forefront of the hottest battle, and retire ye from him, that he may be smitten, and die."),
                R("pb-11-16", f"{SB} 11:16-17", "Joab assigned Uriah to a place where he knew valiant men were, and the men of the city went out and fought, and there fell some of the servants of David, and Uriah the Hittite died also."),
                R("pb-11-26", f"{SB} 11:26-27", "When Uriah's wife heard that he was dead, she mourned for her husband. When the mourning was past, David sent and fetched her to his house, and she became his wife and bare him a son. But the thing that David had done displeased the LORD."),
            ],
            "beats": [
                B("pb-tarry", "watch", ["pb-11-1", "pb-11-2"], "Copy in the corner of the scribe's room."),
                B("pb-seal", "near desk", ["pb-write"], "Bring ink to the king's table."),
                B("pb-sent", "watch", ["pb-11-14", "pb-11-16"], "Watch the road to Rabbah."),
                B("pb-displeased", "ask", ["pb-11-26"], ask=("What does the text say about what David had done?", [
                    opt("The thing that David had done displeased the LORD", "pb-11-26"), opt("No one ever knew"), opt("It was forgotten")])),
            ],
            "marks": [
                M("pb-11-1", "David tarried still at Jerusalem"),
                M("pb-11-14", "Sent it by the hand of Uriah"),
                M("pb-11-26", "The thing displeased the LORD"),
            ],
        },
        {
            "id": "pb-nathan", "title": "One little ewe lamb",
            "intro": [D("pb-prophet", "The prophet Nathan comes to the king's house. You are copying in the corner and keep your head down.")],
            "tasks": [T("t-pb-quiet", "copy lines", "Your pen stops halfway through a word.")],
            "event": [
                S("pb-12-1", f"{SB} 12:1"),
                S("pb-12-2", f"{SB} 12:2"),
                S("pb-12-3", f"{SB} 12:3"),
                S("pb-12-4", f"{SB} 12:4"),
                R("pb-12-5", f"{SB} 12:5-6", "David's anger was greatly kindled against the man, and he said to Nathan, as the LORD liveth, the man that hath done this thing shall surely die, and he shall restore the lamb fourfold, because he did this thing, and because he had no pity."),
                S("pb-12-7", f"{SB} 12:7"),
                S("pb-12-13", f"{SB} 12:13"),
            ],
            "beats": [
                B("pb-story", "watch", ["pb-12-1", "pb-12-2", "pb-12-3"], "Listen to Nathan's story."),
                B("pb-rich", "ask", ["pb-12-4"], ask=("What did the rich man take for his guest?", [
                    opt("The poor man's one little ewe lamb", "pb-12-4"), opt("One of his own flock"), opt("A calf from the market")])),
                B("pb-anger", "watch", ["pb-12-5"], "Watch the king."),
                B("pb-man", "ask", ["pb-12-7", "pb-12-13"], ask=("What did Nathan say to David?", [
                    opt("Thou art the man", "pb-12-7"), opt("Find the rich man"), opt("Forgive him")])),
            ],
            "marks": [
                M("pb-12-3", "Nothing, save one little ewe lamb"),
                M("pb-12-7", "Thou art the man"),
                M("pb-12-13", "I have sinned against the LORD"),
            ],
        },
        {
            "id": "pb-child", "title": "Seven days",
            "intro": [D("pb-sick", "The child is very sick. The king lies on the ground all night and will not eat.")],
            "tasks": [T("t-pb-bread", "carry bread", "You carry bread to the king. He does not take it.")],
            "event": [
                R("pb-12-15", f"{SB} 12:15-18", "The LORD struck the child that Uriah's wife bare unto David, and it was very sick. David besought God for the child, and fasted, and lay all night upon the earth, and would not eat with the elders. On the seventh day the child died, and the servants feared to tell him."),
                R("pb-12-19", f"{SB} 12:19-22", "When David saw his servants whispering, he perceived that the child was dead. He arose from the earth, washed, changed his apparel, came into the house of the LORD and worshipped, and then did eat. He said, while the child was yet alive, I fasted and wept, for I said, who can tell whether GOD will be gracious to me, that the child may live?"),
                S("pb-12-23", f"{SB} 12:23"),
            ],
            "beats": [
                B("pb-fast", "near king", ["pb-12-15"], "Carry the bread in."),
                B("pb-arose", "rest", ["pb-12-19"], "Wait through the seven days."),
                B("pb-return", "ask", ["pb-12-23"], ask=("What does David say when the child has died?", [
                    opt("I shall go to him, but he shall not return to me", "pb-12-23"), opt("I will fast forever"), opt("Bring the prophet back")])),
            ],
            "marks": [
                M("pb-12-15", "He lay all night upon the earth"),
                M("pb-12-23", "He shall not return to me"),
            ],
        },
        {
            "id": "pb-absalom", "title": "The hearts of the men of Israel",
            "intro": [D("pb-years", "Years later. You are a scribe yourself now, and you work at the gate, writing what people need written.")],
            "tasks": [T("t-pb-run", "run message", "You run a sealed message up the hill to the palace.")],
            "event": [
                R("pb-15-1", f"{SB} 15:1-5", "Absalom prepared him chariots and horses and fifty men to run before him, and rose up early and stood beside the way of the gate. When any man came to the king for judgment, Absalom said, thy matters are good and right, but there is no man deputed of the king to hear thee. Oh that I were made judge in the land."),
                S("pb-15-6", f"{SB} 15:6"),
                R("pb-15-13", f"{SB} 15:13-14", "A messenger came to David saying, the hearts of the men of Israel are after Absalom. David said to his servants, arise, and let us flee, for we shall not else escape from Absalom."),
                D("pb-news", "Much later, a runner comes up from the wood of Ephraim. The battle is over. Absalom is dead. The king goes up to the chamber over the gate."),
                S("pb-18-33", f"{SB} 18:33"),
            ],
            "beats": [
                B("pb-gate", "near absalom", ["pb-15-1"], "Go to the young man standing by the gate."),
                B("pb-stole", "ask", ["pb-15-6"], ask=("What did Absalom steal?", [
                    opt("The hearts of the men of Israel", "pb-15-6"), opt("The king's crown"), opt("The ark of God")])),
                B("pb-flee", "watch", ["pb-15-13"], "Watch the palace."),
                B("pb-weep", "near gate", ["pb-news", "pb-18-33"], "Go to the gate when the runner comes."),
            ],
            "marks": [
                M("pb-15-6", "Absalom stole the hearts of the men of Israel"),
                M("pb-15-13", "Arise, and let us flee"),
                M("pb-18-33", "Would God I had died for thee"),
            ],
        },
    ],
    "retell": {
        "teller": "The old scribe", "listener": "A child",
        "intro": [D("rt-pb", "The old scribe tells the story of the parable to a child learning letters, and the child tells it back.")],
        "cards": [
            pick("c-pb-lamb", "In Nathan's story, what did the poor man have?", "Nothing else.",
                 opt("One little ewe lamb, which he had bought and nourished", "pb-12-3"), opt("A field of barley"), opt("A herd of cattle")),
            pick("c-pb-man", "Who was the rich man in the parable?", "Nathan said it to the king.",
                 opt("Thou art the man", "pb-12-7"), opt("Joab"), opt("Uriah")),
            pick("c-pb-sinned", "What did David say to Nathan?", "Two words in Hebrew.",
                 opt("I have sinned against the LORD", "pb-12-13"), opt("Get out of my house"), opt("It was Joab's doing")),
            order("c-pb-order", "Put these in order.", "From the letter to the gate.",
                  ("David tarries at Jerusalem", "pb-11-1"), ("The letter is sent by Uriah's hand", "pb-11-14"),
                  ("Nathan tells of the ewe lamb", "pb-12-3"), ("Absalom steals the hearts of Israel", "pb-15-6"),
                  ("O my son Absalom", "pb-18-33")),
            pick("c-pb-grief", "What did David cry over Absalom?", "My son, my son.",
                 opt("Would God I had died for thee", "pb-18-33"), opt("You deserved it"), opt("Bury him far away")),
        ],
    },
}

king = {"id": "king", "kind": "person", "figure": "man", "x": 560, "y": 320}

look = {
    "player": "child",
    "spots": {"desk": {"x": 560, "y": 360}, "gate": {"x": 480, "y": 300}},
    "scenes": {
        "pb-letter": {"mode": "land", "biome": "courtyard", "player": {"x": 200, "y": 500},
                      "props": [{"id": "desk", "kind": "desk", "x": 300, "y": 420}, {"id": "table", "kind": "desk", "x": 560, "y": 370, "scrolls": 1},
                                {"id": "palace", "kind": "palace", "x": 560, "y": 230, "w": 380}],
                      "actors": [king, {"id": "scribe", "kind": "person", "figure": "man", "x": 330, "y": 400}]},
        "pb-nathan": {"mode": "land", "biome": "courtyard", "player": {"x": 200, "y": 500},
                      "props": [{"id": "desk", "kind": "desk", "x": 300, "y": 420}, {"id": "throne", "kind": "throne", "x": 560, "y": 300}],
                      "actors": [king, {"id": "nathan", "kind": "person", "figure": "man", "x": 680, "y": 420}]},
        "pb-child": {"mode": "land", "biome": "courtyard", "light": "night", "player": {"x": 200, "y": 500},
                     "props": [{"id": "lamp", "kind": "lamp", "x": 520, "y": 420}],
                     "actors": [{**king, "x": 560, "y": 400, "pose": "lying"}] + [{"id": f"el{i}", "kind": "person", "figure": "man", "x": 700 + i * 40, "y": 380} for i in range(3)]},
        "pb-absalom": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 520},
                       "props": [{"id": "gate", "kind": "gate", "x": 480, "y": 260}, {"id": "desk", "kind": "desk", "x": 260, "y": 440}],
                       "actors": [{"id": "absalom", "kind": "person", "figure": "man", "x": 560, "y": 330}]
                       + [{"id": f"m{i}", "kind": "person", "figure": "man", "x": 620 + i * 50, "y": 400} for i in range(5)]},
    },
    "cues": {
        "pb-11-1": {"add": [{"id": f"sol{i}", "kind": "person", "figure": "man", "x": 860 + i * 20, "y": 500} for i in range(4)]},
        "pb-11-2": {"remove": [f"sol{i}" for i in range(4)], "effects": {"dim": 0.2}},
        "pb-write": {"effects": {"dim": False}, "add": {"id": "uriah", "kind": "person", "figure": "man", "x": 620, "y": 400}},
        "pb-11-14": {"set": {"uriah": {"x": 1020, "y": 520}}},
        "pb-11-16": {"effects": {"dim": 0.25}},
        "pb-11-26": {"effects": {"dim": False}},
        "pb-12-7": {"set": {"nathan": {"x": 600, "y": 340}}},
        "pb-12-13": {"set": {"king": {"pose": "lying"}}},
        "pb-12-19": {"light": "day", "set": {"king": {"pose": None, "x": 560, "y": 340}}},
        "pb-15-6": {"set": {f"m{i}": {"x": 520 + i * 30, "y": 360} for i in range(5)}},
        "pb-15-13": {"light": "evening"},
        "pb-news": {"remove": ["absalom"] + [f"m{i}" for i in range(5)], "add": {"id": "king", "kind": "person", "figure": "man", "x": 480, "y": 200}},
    },
    "lineSounds": {"pb-18-33": "soft_wind_over_waters"},
    "loops": {"land": [["soft_ambient_garden", 0.08]]},
    "intro": ["You are an apprentice to the king's scribe in Jerusalem. Grind the ink, copy the records, and run the messages. This story is a hard one, told plainly."],
}

if __name__ == "__main__":
    build(chapter, look)
