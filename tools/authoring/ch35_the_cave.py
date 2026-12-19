"""Chapter 35: The Cave (1 Samuel 18:1-9, 19:9-12, 20:35-41, 24:1-7, 24:16-17). A harpist's attendant.

The attendant tunes David's strings at court, is the little lad who runs
for Jonathan's arrows (1 Samuel 20:35), and follows David to En-gedi.
1 Samuel 20:42 is disputed and is not part of the chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

SA = "1 Samuel"

chapter = {
    "id": "35-the-cave", "number": 35, "title": "The Cave", "witness": "A harpist's attendant",
    "passages": [f"{SA} 18:1-4", f"{SA} 18:6-9", f"{SA} 19:9-12", f"{SA} 20:35-41", f"{SA} 24:1-7", f"{SA} 24:16-17"],
    "words": [
        W("נֶפֶשׁ", "nefesh", "soul; life, self", f"{SA} 18:1"),
        W("חִצִּים", "chitzim", "arrows", f"{SA} 20:36"),
        W("מְעָרָה", "me'arah", "cave", f"{SA} 24:3"),
    ],
    "scenes": [
        {
            "id": "cv-court", "title": "Knit to his soul",
            "intro": [D("cv-you", "You serve the young harpist at King Saul's court. You tune his strings, carry his scrolls, and keep out of the way.")],
            "tasks": [T("t-cv-tune", "tune strings", "You turn a peg until the string sounds right, the way he showed you.")],
            "event": [
                S("cv-18-1", f"{SA} 18:1"),
                R("cv-18-2", f"{SA} 18:2", "Saul took him that day, and would let him go no more home to his father's house."),
                S("cv-18-3", f"{SA} 18:3"),
                S("cv-18-4", f"{SA} 18:4"),
                R("cv-18-6", f"{SA} 18:6", "As they came home from the slaughter of the Philistine, the women came out of all cities of Israel singing and dancing to meet king Saul, with tabrets, with joy, and with instruments of musick."),
                S("cv-18-7", f"{SA} 18:7"),
                R("cv-18-8", f"{SA} 18:8-9", "Saul was very wroth, and the saying displeased him: they have ascribed unto David ten thousands, and to me but thousands, and what can he have more but the kingdom? Saul eyed David from that day and forward."),
            ],
            "beats": [
                B("cv-knit", "watch", ["cv-18-1", "cv-18-2", "cv-18-3"], "Watch the king's son with your master."),
                B("cv-robe", "ask", ["cv-18-4"], ask=("What did Jonathan give David?", [
                    opt("His robe, garments, sword, bow and girdle", "cv-18-4"), opt("A field in Gibeah"), opt("A gold ring")])),
                B("cv-women", "near gate", ["cv-18-6", "cv-18-7"], "Go to the gate as the army comes home."),
                B("cv-eyed", "watch", ["cv-18-8"], "Watch the king."),
            ],
            "marks": [
                M("cv-18-1", "The soul of Jonathan was knit with the soul of David"),
                M("cv-18-4", "Stripped himself of the robe"),
                M("cv-18-7", "His thousands, and David his ten thousands"),
            ],
        },
        {
            "id": "cv-javelin", "title": "Through a window",
            "intro": [D("cv-night", "An evil night. The king sits in his house with his javelin across his knees, and your master plays.")],
            "tasks": [T("t-cv-hold", "hold the lamp", "You hold the lamp so your master can see the strings.")],
            "event": [
                R("cv-19-9", f"{SA} 19:9", "The evil spirit from the LORD was upon Saul as he sat in his house with his javelin in his hand, and David played with his hand."),
                S("cv-19-10", f"{SA} 19:10"),
                R("cv-19-11", f"{SA} 19:11-12", "Saul sent messengers to David's house to watch him and slay him in the morning. Michal his wife told him, if thou save not thy life to night, to morrow thou shalt be slain. So Michal let David down through a window, and he went, and fled, and escaped."),
            ],
            "beats": [
                B("cv-play", "near david", ["cv-19-9"], "Bring the harp to your master."),
                B("cv-slipped", "ask", ["cv-19-10"], ask=("Saul threw the javelin. What happened?", [
                    opt("David slipped away, and it smote into the wall", "cv-19-10"), opt("It struck the harp"), opt("Jonathan caught it")])),
                B("cv-window", "watch", ["cv-19-11"], "Watch at night."),
            ],
            "marks": [
                M("cv-19-10", "He smote the javelin into the wall"),
                M("cv-19-11", "Let David down through a window"),
            ],
        },
        {
            "id": "cv-arrows", "title": "The arrows",
            "intro": [D("cv-field", "Jonathan takes you out to a field with his bow. You are to run and find the arrows. You do not know why.")],
            "event": [
                R("cv-20-35", f"{SA} 20:35-37", "In the morning Jonathan went out into the field at the time appointed with David, and a little lad with him. He said, run, find out now the arrows which I shoot. As the lad ran, he shot an arrow beyond him, and cried after the lad, is not the arrow beyond thee?"),
                R("cv-20-38", f"{SA} 20:38", "Jonathan cried after the lad, make speed, haste, stay not. The lad gathered up the arrows and came to his master."),
                S("cv-20-39", f"{SA} 20:39"),
                R("cv-20-40", f"{SA} 20:40-41", "Jonathan gave his artillery unto his lad and said, go, carry them to the city. As soon as the lad was gone, David arose out of a place toward the south and bowed himself three times, and they kissed one another and wept one with another, until David exceeded."),
            ],
            "beats": [
                B("cv-run", "near arrow", ["cv-20-35"], "Run and find the arrow."),
                B("cv-haste", "near arrow2", ["cv-20-38"], "Run farther. Make speed."),
                B("cv-knew", "ask", ["cv-20-39"], ask=("What did the lad know about the arrows?", [
                    opt("Nothing; only Jonathan and David knew the matter", "cv-20-39"), opt("That they were a sign of war"), opt("That they were for a hunt")])),
                B("cv-gone", "near city", ["cv-20-40"], "Carry the bow back to the city."),
            ],
            "marks": [
                M("cv-20-35", "Is not the arrow beyond thee?"),
                M("cv-20-39", "The lad knew not any thing"),
                M("cv-20-40", "They kissed one another, and wept"),
            ],
        },
        {
            "id": "cv-engedi", "title": "The cave at En-gedi",
            "intro": [D("cv-hills", "You have gone with David into the wilderness. Now you hide with his men deep in a cave among the rocks of the wild goats.")],
            "tasks": [T("t-cv-still", "keep still", "You hold your breath in the dark of the cave.")],
            "event": [
                R("cv-24-1", f"{SA} 24:1-2", "Saul was told that David was in the wilderness of En-gedi, and took three thousand chosen men to seek David upon the rocks of the wild goats."),
                R("cv-24-3", f"{SA} 24:3", "He came to the sheepcotes by the way, where was a cave, and Saul went in, and David and his men remained in the sides of the cave."),
                R("cv-24-4", f"{SA} 24:4", "David's men said, behold the day of which the LORD said, I will deliver thine enemy into thine hand. Then David arose and cut off the skirt of Saul's robe privily."),
                S("cv-24-5", f"{SA} 24:5"),
                S("cv-24-6", f"{SA} 24:6"),
                R("cv-24-7", f"{SA} 24:7", "David stayed his servants with these words and suffered them not to rise against Saul. Saul rose up out of the cave and went on his way."),
                R("cv-24-16", f"{SA} 24:16", "When David called after him and showed the skirt, Saul said, is this thy voice, my son David? And Saul lifted up his voice and wept."),
                S("cv-24-17", f"{SA} 24:17"),
            ],
            "beats": [
                B("cv-seek", "watch", ["cv-24-1", "cv-24-3"], "Watch the mouth of the cave."),
                B("cv-skirt", "rest", ["cv-24-4", "cv-24-5"], "Keep still in the dark."),
                B("cv-anointed", "ask", ["cv-24-6", "cv-24-7"], ask=("Why did David not harm Saul?", [
                    opt("He is the anointed of the LORD", "cv-24-6"), opt("He was afraid of Saul's men"), opt("Saul was his friend")])),
                B("cv-wept", "near mouth", ["cv-24-16", "cv-24-17"], "Creep to the mouth of the cave."),
            ],
            "marks": [
                M("cv-24-4", "Cut off the skirt of Saul's robe"),
                M("cv-24-6", "The LORD'S anointed"),
                M("cv-24-17", "Thou art more righteous than I"),
            ],
        },
    ],
    "retell": {
        "teller": "The old harpist's attendant", "listener": "A child",
        "intro": [D("rt-cv", "The old attendant tunes a harp while he talks, and tells it. The child tells it back.")],
        "cards": [
            pick("c-cv-knit", "How does the text describe Jonathan's love for David?", "Soul.",
                 opt("He loved him as his own soul", "cv-18-1"), opt("He loved him like a brother in arms"), opt("He feared him")),
            pick("c-cv-song", "What did the women sing?", "Thousands.",
                 opt("Saul hath slain his thousands, and David his ten thousands", "cv-18-7"), opt("Long live king Saul"), opt("The giant is fallen")),
            order("c-cv-order", "Put these in order.", "From the court to the cave.",
                  ("Jonathan makes a covenant with David", "cv-18-3"), ("The women sing of ten thousands", "cv-18-7"),
                  ("The javelin strikes the wall", "cv-19-10"), ("Jonathan shoots the arrows", "cv-20-35"),
                  ("David cuts Saul's skirt in the cave", "cv-24-4")),
            pick("c-cv-lad", "What did the lad know when he ran for the arrows?", "Only two knew.",
                 opt("Nothing at all", "cv-20-39"), opt("That David was hiding"), opt("That Saul was coming")),
            pick("c-cv-righteous", "What did Saul say to David at En-gedi?", "He wept.",
                 opt("Thou art more righteous than I", "cv-24-17"), opt("I will find you yet"), opt("Give me back my robe")),
        ],
    },
}

david = {"id": "david", "kind": "person", "figure": "man", "x": 420, "y": 340, "carry": "harp"}
jonathan = {"id": "jonathan", "kind": "person", "figure": "man", "x": 500, "y": 340}
saul = {"id": "saul", "kind": "person", "figure": "man", "x": 640, "y": 300}

look = {
    "player": "child",
    "spots": {"gate": {"x": 480, "y": 300}, "arrow": {"x": 700, "y": 420}, "arrow2": {"x": 860, "y": 380}, "city": {"x": 80, "y": 480},
              "mouth": {"x": 480, "y": 330}},
    "scenes": {
        "cv-court": {"mode": "land", "biome": "courtyard", "player": {"x": 240, "y": 500},
                     "props": [{"id": "palace", "kind": "palace", "x": 480, "y": 240, "w": 400}, {"id": "throne", "kind": "throne", "x": 640, "y": 310}],
                     "actors": [david, jonathan, saul]},
        "cv-javelin": {"mode": "land", "biome": "courtyard", "light": "night", "player": {"x": 240, "y": 500},
                       "props": [{"id": "throne", "kind": "throne", "x": 640, "y": 310}, {"id": "lamp", "kind": "lamp", "x": 520, "y": 380, "stand": True}],
                       "actors": [{**david, "carry": None, "x": 440, "y": 380}, saul]},
        "cv-arrows": {"mode": "land", "biome": "pasture", "player": {"x": 300, "y": 460},
                      "props": [{"id": "rock", "kind": "rock", "x": 820, "y": 520, "r": 40}, {"id": "wall", "kind": "wall", "x": 120, "y": 200, "w": 260, "h": 80, "gate": True}],
                      "actors": [{**jonathan, "x": 280, "y": 420}]},
        "cv-engedi": {"mode": "land", "biome": "mountain", "light": "night", "player": {"x": 300, "y": 500},
                      "props": [{"id": "cave", "kind": "cave", "x": 480, "y": 360, "w": 420}],
                      "actors": [{**david, "carry": None, "x": 360, "y": 480}] + [{"id": f"men{i}", "kind": "person", "figure": "man", "x": 160 + i * 60, "y": 540} for i in range(5)]},
    },
    "cues": {
        "cv-18-4": {"set": {"david": {"carry": "staff"}}},
        "cv-18-6": {"add": [{"id": f"w{i}", "kind": "person", "figure": "woman", "x": 300 + i * 70, "y": 420, "carry": "harp"} for i in range(5)]},
        "cv-18-8": {"set": {"saul": {"x": 660, "y": 290}}, "effects": {"dim": 0.15}},
        "cv-19-10": {"set": {"david": {"x": 200, "y": 420}}},
        "cv-19-11": {"remove": ["david"]},
        "cv-20-35": {"props": {"id": "arrowA", "kind": "stones", "x": 700, "y": 430, "n": 1}},
        "cv-20-38": {"props": {"id": "arrowB", "kind": "stones", "x": 860, "y": 390, "n": 1}},
        "cv-20-40": {"add": {"id": "david", "kind": "person", "figure": "man", "x": 820, "y": 500}},
        "cv-24-3": {"add": {"id": "saul", "kind": "person", "figure": "man", "x": 480, "y": 340}, "light": "evening"},
        "cv-24-7": {"set": {"saul": {"x": 900, "y": 420}}},
        "cv-24-16": {"set": {"david": {"x": 480, "y": 380}}},
    },
    "lineSounds": {"cv-19-10": "flaming_sword_whoosh"},
    "loops": {"land": [["soft_ambient_garden", 0.12]]},
    "intro": ["You serve the young harpist at King Saul's court. Tune his strings, run where you are sent, and follow him when he has to flee."],
}

if __name__ == "__main__":
    build(chapter, look)
