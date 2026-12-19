"""Chapter 30: Ruth (Ruth 1-4, in parts). A gleaner beside Ruth.

A gentle chapter on purpose, so the act ends on kindness. The night at
the threshing floor is retold as plainly and briefly as the text has it.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

RU = "Ruth"

chapter = {
    "id": "30-ruth", "number": 30, "title": "Ruth", "witness": "A gleaner beside Ruth",
    "passages": [f"{RU} 1:1-5", f"{RU} 1:14-22", f"{RU} 2:1-3", f"{RU} 2:8-12", f"{RU} 2:14-17", f"{RU} 3:6-11",
                 f"{RU} 4:1-2", f"{RU} 4:9-10", f"{RU} 4:13-17"],
    "words": [
        W("מָרָא", "Mara", "bitter", f"{RU} 1:20"),
        W("גֹּאֵל", "go'el", "a near kinsman; one who redeems", f"{RU} 3:9"),
        W("עוֹבֵד", "Oved", "Obed; one who serves", f"{RU} 4:17"),
    ],
    "scenes": [
        {
            "id": "ru-return", "title": "Whither thou goest",
            "intro": [D("ru-you", "You are a poor child of Bethlehem. In harvest you glean behind the reapers, and the rest of the year you watch the road.")],
            "tasks": [T("t-ru-water", "fetch water", "You fill a jar at the well by the gate.")],
            "event": [
                S("ru-1-1", f"{RU} 1:1"),
                R("ru-1-2", f"{RU} 1:2-5", "The man was Elimelech, his wife Naomi, and his sons Mahlon and Chilion. Elimelech died, and the sons took wives of the women of Moab, Orpah and Ruth. After about ten years Mahlon and Chilion died also, and the woman was left of her two sons and her husband."),
                S("ru-1-14", f"{RU} 1:14"),
                R("ru-1-15", f"{RU} 1:15", "Naomi said, thy sister in law is gone back unto her people and unto her gods: return thou after thy sister in law."),
                S("ru-1-16", f"{RU} 1:16"),
                S("ru-1-17", f"{RU} 1:17"),
                R("ru-1-18", f"{RU} 1:18-19", "When she saw that Ruth was stedfastly minded to go with her, she left speaking. The two went until they came to Bethlehem, and all the city was moved about them, and they said, is this Naomi?"),
                S("ru-1-20", f"{RU} 1:20"),
                R("ru-1-21", f"{RU} 1:21", "I went out full, and the LORD hath brought me home again empty."),
                S("ru-1-22", f"{RU} 1:22"),
            ],
            "beats": [
                B("ru-famine", "watch", ["ru-1-1", "ru-1-2"], "Listen to the old women at the well."),
                B("ru-clave", "watch", ["ru-1-14", "ru-1-15"], "The story goes on."),
                B("ru-whither", "ask", ["ru-1-16", "ru-1-17"], ask=("What did Ruth say to Naomi?", [
                    opt("Whither thou goest, I will go", "ru-1-16"), opt("I will go back to Moab"), opt("I will find another husband")])),
                B("ru-arrive", "near gate", ["ru-1-18", "ru-1-20", "ru-1-21", "ru-1-22"], "Run to the gate to see the two women coming."),
            ],
            "marks": [
                M("ru-1-14", "Ruth clave unto her"),
                M("ru-1-16", "Thy people shall be my people, and thy God my God"),
                M("ru-1-20", "Call me Mara"),
                M("ru-1-22", "The beginning of barley harvest"),
            ],
        },
        {
            "id": "ru-field", "title": "The field of Boaz",
            "intro": [D("ru-glean", "Barley harvest. You walk behind the reapers with your basket, and a young woman from Moab walks beside you.")],
            "tasks": [T("t-ru-glean", "glean", "You pick up the stalks the reapers drop, one by one, and add them to your bundle.")],
            "event": [
                S("ru-2-1", f"{RU} 2:1"),
                R("ru-2-2", f"{RU} 2:2", "Ruth asked Naomi to let her go to the field and glean ears of corn after him in whose sight she would find grace. Naomi said, go, my daughter."),
                S("ru-2-3", f"{RU} 2:3"),
                R("ru-2-8", f"{RU} 2:8-9", "Boaz told Ruth not to go to glean in another field, but to stay by his maidens, and when she was thirsty to go and drink of what the young men had drawn."),
                R("ru-2-10", f"{RU} 2:10-11", "She fell on her face and asked why she had found grace in his eyes, seeing she was a stranger. He said it had been fully shewed him all she had done for her mother in law since the death of her husband, and how she had left her father and mother and the land of her birth."),
                S("ru-2-12", f"{RU} 2:12"),
                R("ru-2-14", f"{RU} 2:14", "At mealtime Boaz told her to come and eat of the bread and dip her morsel in the vinegar. She sat beside the reapers, and he reached her parched corn, and she did eat, and was sufficed, and left."),
                R("ru-2-15", f"{RU} 2:15-16", "When she rose to glean, Boaz commanded his young men to let her glean even among the sheaves, and reproach her not, and let fall also some of the handfuls of purpose for her."),
                D("ru-handfuls", "You see a reaper drop a whole handful where she walks, and look away so no one knows you saw."),
                S("ru-2-17", f"{RU} 2:17"),
            ],
            "beats": [
                B("ru-hap", "watch", ["ru-2-1", "ru-2-2", "ru-2-3"], "Follow the reapers."),
                B("ru-boaz", "near boaz", ["ru-2-8", "ru-2-10"], "Glean your way toward the man who owns the field."),
                B("ru-wings", "ask", ["ru-2-12"], ask=("Boaz blesses Ruth. Under whose wings does he say she has come to trust?", [
                    opt("The LORD God of Israel's", "ru-2-12"), opt("Her mother in law's"), opt("The king's")])),
                B("ru-meal", "rest", ["ru-2-14"], "Sit with the reapers at mealtime."),
                B("ru-purpose", "near sheaves", ["ru-2-15", "ru-handfuls", "ru-2-17"], "Glean among the sheaves after the meal."),
            ],
            "marks": [
                M("ru-2-1", "A mighty man of wealth, Boaz"),
                M("ru-2-3", "Her hap was to light on a part of the field belonging unto Boaz"),
                M("ru-2-12", "Under whose wings thou art come to trust"),
                M("ru-2-17", "About an ephah of barley"),
            ],
        },
        {
            "id": "ru-floor", "title": "The threshing floor",
            "intro": [D("ru-winnow", "At the end of harvest the men winnow barley on the threshing floor at night, and sleep beside the heap.")],
            "tasks": [T("t-ru-sweep", "sweep", "You sweep spilled grain into a pile with your hands.")],
            "event": [
                R("ru-3-6", f"{RU} 3:6-9", "Ruth went down unto the floor and did as Naomi bade her. When Boaz had eaten and drunk, he lay down at the end of the heap of corn. At midnight he was afraid and turned himself, and asked, who art thou? She said, I am Ruth thine handmaid: spread therefore thy skirt over thine handmaid, for thou art a near kinsman."),
                R("ru-3-10", f"{RU} 3:10-11", "He said, blessed be thou of the LORD, my daughter, for thou hast shewed more kindness in the latter end than at the beginning. Fear not, I will do to thee all that thou requirest, for all the city of my people doth know that thou art a virtuous woman."),
            ],
            "beats": [
                B("ru-night", "rest", ["ru-3-6"], "Sleep at the edge of the threshing floor."),
                B("ru-virtuous", "ask", ["ru-3-10"], ask=("What does Boaz say all the city knows about Ruth?", [
                    opt("That she is a virtuous woman", "ru-3-10"), opt("That she is from Moab"), opt("That she is poor")])),
            ],
            "marks": [
                M("ru-3-6", "Thou art a near kinsman"),
                M("ru-3-10", "A virtuous woman"),
            ],
        },
        {
            "id": "ru-gate", "title": "At the gate",
            "intro": [D("ru-elders", "Boaz sits down in the gate of the town. People stop to see why.")],
            "event": [
                R("ru-4-1", f"{RU} 4:1-2", "Boaz went up to the gate and sat down there, and the kinsman of whom he spake came by. He took ten men of the elders of the city and said, sit ye down here. And they sat down."),
                R("ru-4-9", f"{RU} 4:9-10", "Boaz said to the elders and all the people, ye are witnesses this day that I have bought all that was Elimelech's, and Ruth the Moabitess, the wife of Mahlon, have I purchased to be my wife, that the name of the dead be not cut off from among his brethren."),
                R("ru-4-13", f"{RU} 4:13", "So Boaz took Ruth, and she was his wife, and the LORD gave her conception, and she bare a son."),
                R("ru-4-14", f"{RU} 4:14-15", "The women said unto Naomi, blessed be the LORD, which hath not left thee this day without a kinsman, and he shall be unto thee a restorer of thy life and a nourisher of thine old age, for thy daughter in law, which loveth thee, is better to thee than seven sons."),
                S("ru-4-16", f"{RU} 4:16"),
                S("ru-4-17", f"{RU} 4:17"),
            ],
            "beats": [
                B("ru-sit", "near gate", ["ru-4-1", "ru-4-9"], "Go and stand at the edge of the gate."),
                B("ru-son", "watch", ["ru-4-13", "ru-4-14", "ru-4-16"], "Watch Naomi."),
                B("ru-david", "ask", ["ru-4-17"], ask=("Obed was the father of Jesse. Who was Jesse's son?", [
                    opt("David", "ru-4-17"), opt("Samuel"), opt("Saul")])),
            ],
            "marks": [
                M("ru-4-9", "Ye are witnesses this day"),
                M("ru-4-14", "Better to thee than seven sons"),
                M("ru-4-17", "The father of Jesse, the father of David"),
            ],
        },
    ],
    "retell": {
        "teller": "The old gleaner", "listener": "A child of Bethlehem",
        "intro": [D("rt-ru", "The old gleaner of Bethlehem still picks up every dropped stalk. She tells it to a child, who tells it back.")],
        "cards": [
            pick("c-ru-words", "What did Ruth say when Naomi told her to go back?", "Whither thou goest.",
                 opt("Thy people shall be my people, and thy God my God", "ru-1-16"), opt("I will go home to Moab"), opt("I will wait here for you")),
            pick("c-ru-mara", "What did Naomi ask to be called?", "It means bitter.",
                 opt("Mara", "ru-1-20"), opt("Ruth"), opt("Orpah")),
            pick("c-ru-kind", "What did Boaz tell his young men to do for Ruth?", "Of purpose.",
                 opt("Let fall some handfuls for her", "ru-2-15"), opt("Send her away"), opt("Make her pay")),
            order("c-ru-order", "Put these in order.", "From Moab to the child.",
                  ("Ruth clave unto Naomi", "ru-1-14"), ("They come to Bethlehem at barley harvest", "ru-1-22"),
                  ("Ruth gleans in the field of Boaz", "ru-2-3"), ("Boaz sits down in the gate", "ru-4-1"),
                  ("Naomi lays the child in her bosom", "ru-4-16")),
            pick("c-ru-line", "Who was Ruth's great grandson?", "A shepherd boy, later a king.",
                 opt("David", "ru-4-17"), opt("Solomon"), opt("Boaz")),
        ],
    },
}

gate = {"id": "gate", "kind": "gate", "x": 480, "y": 260}
reapers = [{"id": f"rp{i}", "kind": "person", "figure": "man", "x": 600 + (i % 3) * 80, "y": 300 + (i // 3) * 80, "carry": "sheaf"} for i in range(6)]

look = {
    "player": "child",
    "spots": {"gate": {"x": 480, "y": 300}, "sheaves": {"x": 700, "y": 470}},
    "scenes": {
        "ru-return": {"mode": "land", "biome": "city", "player": {"x": 300, "y": 500},
                      "props": [gate, {"id": "well", "kind": "well", "x": 220, "y": 420}],
                      "actors": [{"id": f"old{i}", "kind": "person", "figure": "woman", "x": 180 + i * 40, "y": 450} for i in range(3)]},
        "ru-field": {"mode": "land", "biome": "grain", "player": {"x": 200, "y": 520},
                     "props": [{"id": "sheaves", "kind": "sheaves", "x": 700, "y": 480, "n": 5}, {"id": "sheaves2", "kind": "sheaves", "x": 820, "y": 200, "n": 4}],
                     "actors": reapers + [{"id": "ruth", "kind": "person", "figure": "woman", "x": 260, "y": 500},
                                          {"id": "boaz", "kind": "person", "figure": "man", "x": 520, "y": 260}]},
        "ru-floor": {"mode": "land", "biome": "grain", "light": "night", "player": {"x": 200, "y": 470},
                     "props": [{"id": "floor", "kind": "threshing", "x": 480, "y": 360}],
                     "actors": [{"id": "boaz", "kind": "person", "figure": "man", "x": 520, "y": 340}]},
        "ru-gate": {"mode": "land", "biome": "city", "player": {"x": 300, "y": 520}, "props": [gate],
                    "actors": [{"id": "boaz", "kind": "person", "figure": "man", "x": 480, "y": 320}]
                    + [{"id": f"el{i}", "kind": "person", "figure": "man", "x": 300 + i * 40, "y": 360 + (i % 2) * 14} for i in range(10)]},
    },
    "cues": {
        "ru-1-18": {"add": [{"id": "naomi", "kind": "person", "figure": "woman", "x": 860, "y": 520}, {"id": "ruth", "kind": "person", "figure": "woman", "x": 900, "y": 530}]},
        "ru-1-20": {"set": {"naomi": {"x": 480, "y": 330}, "ruth": {"x": 520, "y": 340}}},
        "ru-2-8": {"set": {"ruth": {"x": 500, "y": 300}}},
        "ru-2-15": {"props": {"id": "sheaves", "kind": "sheaves", "x": 700, "y": 480, "n": 8}, "set": {"ruth": {"x": 680, "y": 500}}},
        "ru-3-6": {"add": {"id": "ruth", "kind": "person", "figure": "woman", "x": 560, "y": 360}},
        "ru-4-13": {"add": [{"id": "ruth", "kind": "person", "figure": "woman", "x": 520, "y": 330}, {"id": "naomi", "kind": "person", "figure": "woman", "x": 440, "y": 330}]},
        "ru-4-16": {"set": {"naomi": {"carry": "lamb"}}},
    },
    "lineSounds": {},
    "loops": {"land": [["soft_ambient_garden", 0.2]]},
    "intro": ["You are a poor child of Bethlehem. Glean barley behind the reapers, fetch water at the gate, and watch the woman from Moab who gleans beside you."],
}

if __name__ == "__main__":
    build(chapter, look)
