"""Chapter 31: Shiloh (1 Samuel 1:9-20, 1:24-28, 2:18-19, 3:1-21). A temple child at Shiloh.

The voice in the night is heard only as the lines the text gives: no
figure, no light beyond the lamp. 1 Samuel 3:7 is disputed and retold.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

SA = "1 Samuel"

chapter = {
    "id": "31-shiloh", "number": 31, "title": "Shiloh", "witness": "A temple child at Shiloh",
    "passages": [f"{SA} 1:9-20", f"{SA} 1:24-28", f"{SA} 2:18-19", f"{SA} 3:1-21"],
    "words": [
        W("שְׁמוּאֵל", "Shmuel", "Samuel; the text ties it to asking of the LORD", f"{SA} 1:20"),
        W("נֵר", "ner", "lamp", f"{SA} 3:3"),
        W("דַּבֵּר", "dabber", "speak", f"{SA} 3:9"),
    ],
    "scenes": [
        {
            "id": "sh-prayer", "title": "Hannah",
            "intro": [D("sh-you", "You sweep the floor of the house of the LORD at Shiloh, trim the lamps, and carry water for the priests.")],
            "tasks": [
                T("t-sh-sweep", "sweep", "You sweep the steps. Pilgrims bring a great deal of dust."),
                T("t-sh-water", "carry water", "You carry water to the basin by the door."),
            ],
            "event": [
                R("sh-1-9", f"{SA} 1:9", "After they had eaten in Shiloh, Hannah rose up. Eli the priest sat upon a seat by a post of the temple of the LORD."),
                S("sh-1-10", f"{SA} 1:10"),
                S("sh-1-11", f"{SA} 1:11"),
                R("sh-1-12", f"{SA} 1:12-14", "As she prayed, Eli marked her mouth. She spake in her heart, only her lips moved, but her voice was not heard, and Eli thought she had been drunken, and asked how long she would be drunken."),
                R("sh-1-15", f"{SA} 1:15-16", "Hannah answered, no, my lord, I am a woman of a sorrowful spirit. I have drunk neither wine nor strong drink, but have poured out my soul before the LORD."),
                S("sh-1-17", f"{SA} 1:17"),
                R("sh-1-18", f"{SA} 1:18-19", "She went her way and did eat, and her countenance was no more sad. They rose up early, worshipped, and returned to their house to Ramah, and the LORD remembered her."),
                S("sh-1-20", f"{SA} 1:20"),
            ],
            "beats": [
                B("sh-eli", "watch", ["sh-1-9", "sh-1-10"], "Watch the woman by the door."),
                B("sh-vow", "watch", ["sh-1-11", "sh-1-12"], "Keep sweeping, quietly."),
                B("sh-soul", "near eli", ["sh-1-15", "sh-1-17"], "Bring water to Eli's seat."),
                B("sh-named", "ask", ["sh-1-18", "sh-1-20"], ask=("Why did Hannah call her son Samuel?", [
                    opt("Because I have asked him of the LORD", "sh-1-20"), opt("After her father"), opt("Because he was born at Shiloh")])),
            ],
            "marks": [
                M("sh-1-10", "She was in bitterness of soul"),
                M("sh-1-11", "There shall no razor come upon his head"),
                M("sh-1-17", "Go in peace"),
                M("sh-1-20", "Because I have asked him of the LORD"),
            ],
        },
        {
            "id": "sh-lent", "title": "Lent to the LORD",
            "intro": [D("sh-back", "A few years later Hannah comes back up to Shiloh with a small boy holding her hand.")],
            "tasks": [T("t-sh-show", "show around", "You show the new boy where the brooms are kept.")],
            "event": [
                R("sh-1-24", f"{SA} 1:24-25", "When she had weaned him, she brought him to the house of the LORD in Shiloh with three bullocks, an ephah of flour and a bottle of wine, and the child was young. They brought the child to Eli."),
                R("sh-1-26", f"{SA} 1:26", "She said, oh my lord, I am the woman that stood by thee here, praying unto the LORD."),
                S("sh-1-27", f"{SA} 1:27"),
                R("sh-1-28", f"{SA} 1:28", "Therefore also I have lent him to the LORD; as long as he liveth he shall be lent to the LORD. And he worshipped the LORD there."),
                R("sh-2-18", f"{SA} 2:18-19", "Samuel ministered before the LORD, being a child, girded with a linen ephod. His mother made him a little coat and brought it to him from year to year, when she came up with her husband to offer the yearly sacrifice."),
            ],
            "beats": [
                B("sh-come", "near hannah", ["sh-1-24", "sh-1-26"], "Go to the woman at the gate with the boy."),
                B("sh-lent-ask", "ask", ["sh-1-27", "sh-1-28"], ask=("What does Hannah say she has done with the child?", [
                    opt("Lent him to the LORD as long as he liveth", "sh-1-28"), opt("Sold him to Eli"), opt("Brought him only for a feast")])),
                B("sh-coat", "rest", ["sh-2-18"], "The years go by."),
            ],
            "marks": [
                M("sh-1-27", "For this child I prayed"),
                M("sh-1-28", "Lent to the LORD"),
                M("sh-2-18", "A linen ephod, a little coat"),
            ],
        },
        {
            "id": "sh-night", "title": "Speak, LORD",
            "intro": [D("sh-dark", "Night in the house of the LORD. You and Samuel sleep near the lamp. Your job is to keep it from going out.")],
            "tasks": [T("t-sh-trim", "trim lamp", "You trim the wick and add a little oil. The flame stands up straight.")],
            "event": [
                S("sh-3-1", f"{SA} 3:1"),
                R("sh-3-2", f"{SA} 3:2-3", "At that time Eli's eyes began to wax dim, that he could not see, and he lay down in his place, and ere the lamp of God went out in the temple of the LORD, where the ark of God was, Samuel was laid down to sleep."),
                S("sh-3-4", f"{SA} 3:4"),
                S("sh-3-5", f"{SA} 3:5"),
                R("sh-3-6", f"{SA} 3:6", "The LORD called yet again, Samuel. Samuel arose and went to Eli and said, here am I, for thou didst call me. He answered, I called not, my son, lie down again."),
                R("sh-3-7", f"{SA} 3:7", "Samuel did not yet know the LORD, and the word of the LORD was not yet revealed unto him."),
                R("sh-3-8", f"{SA} 3:8", "The LORD called Samuel again the third time, and he went to Eli, and Eli perceived that the LORD had called the child."),
                S("sh-3-9", f"{SA} 3:9"),
                S("sh-3-10", f"{SA} 3:10"),
                R("sh-3-11", f"{SA} 3:11-14", "The LORD told Samuel he would do a thing in Israel at which both the ears of every one that heareth it shall tingle, and that he would judge the house of Eli, because his sons made themselves vile and he restrained them not."),
            ],
            "beats": [
                B("sh-rare", "watch", ["sh-3-1", "sh-3-2"], "Lie down by the lamp."),
                B("sh-first", "rest", ["sh-3-4", "sh-3-5"], "Sleep."),
                B("sh-again", "watch", ["sh-3-6", "sh-3-7", "sh-3-8"], "Listen in the dark."),
                B("sh-answer", "ask", ["sh-3-9", "sh-3-10"], ask=("What does Eli tell Samuel to say?", [
                    opt("Speak, LORD; for thy servant heareth", "sh-3-9"), opt("Who is there?"), opt("Let me sleep")])),
                B("sh-tingle", "near lamp", ["sh-3-11"], "Keep the lamp burning."),
            ],
            "marks": [
                M("sh-3-1", "The word of the LORD was precious in those days"),
                M("sh-3-4", "Here am I"),
                M("sh-3-9", "Speak, LORD; for thy servant heareth"),
                M("sh-3-10", "Samuel, Samuel"),
            ],
        },
        {
            "id": "sh-morning", "title": "Morning",
            "intro": [D("sh-doors", "In the morning Samuel opens the doors of the house of the LORD, as he does every day. He does not look at Eli.")],
            "tasks": [T("t-sh-doors", "open doors", "You help push the heavy doors open to the morning.")],
            "event": [
                S("sh-3-15", f"{SA} 3:15"),
                R("sh-3-16", f"{SA} 3:16-17", "Eli called Samuel, my son, and asked him what the thing was that the LORD had said, and told him to hide nothing from him."),
                R("sh-3-18", f"{SA} 3:18", "Samuel told him every whit and hid nothing. And Eli said, it is the LORD: let him do what seemeth him good."),
                S("sh-3-19", f"{SA} 3:19"),
                S("sh-3-20", f"{SA} 3:20"),
                R("sh-3-21", f"{SA} 3:21", "The LORD appeared again in Shiloh, for he revealed himself to Samuel in Shiloh by the word of the LORD."),
            ],
            "beats": [
                B("sh-open", "near doors", ["sh-3-15"], "Go to the doors with Samuel."),
                B("sh-told", "watch", ["sh-3-16", "sh-3-18"], "Watch Eli and Samuel."),
                B("sh-grew", "ask", ["sh-3-19", "sh-3-20", "sh-3-21"], ask=("As Samuel grew, what happened to his words?", [
                    opt("The LORD let none of his words fall to the ground", "sh-3-19"), opt("No one listened"), opt("He wrote them on the walls")])),
            ],
            "marks": [
                M("sh-3-15", "Samuel feared to shew Eli the vision"),
                M("sh-3-18", "It is the LORD"),
                M("sh-3-20", "From Dan even to Beersheba"),
            ],
        },
    ],
    "retell": {
        "teller": "The old temple servant", "listener": "A child",
        "intro": [D("rt-sh", "The old temple servant still trims lamps, though his hands shake. He tells it, and the child tells it back.")],
        "cards": [
            pick("c-sh-vow", "What did Hannah vow?", "If she were given a son.",
                 opt("To give him unto the LORD all the days of his life", "sh-1-11"), opt("To build a new altar"), opt("To make a pilgrimage every year")),
            pick("c-sh-eli", "What did Eli first think of Hannah praying?", "Her lips moved, but no sound.",
                 opt("That she was drunken", "sh-1-12"), opt("That she was sick"), opt("That she was a prophetess")),
            order("c-sh-order", "Put the night in order.", "How many times was he called?",
                  ("The LORD called Samuel", "sh-3-4"), ("He ran to Eli, here am I", "sh-3-5"),
                  ("He was called yet again", "sh-3-6"), ("The third time, Eli perceived", "sh-3-8"),
                  ("Speak; for thy servant heareth", "sh-3-10")),
            pick("c-sh-lamp", "Where was Samuel laid down to sleep?", "Near the ark.",
                 opt("In the temple of the LORD, where the ark of God was", "sh-3-2"), opt("In his mother's house"), opt("Outside the gate")),
            pick("c-sh-known", "Who knew Samuel was a prophet?", "From the north to the south.",
                 opt("All Israel from Dan even to Beersheba", "sh-3-20"), opt("Only Eli"), opt("Only his mother")),
        ],
    },
}

house = {"id": "house", "kind": "temple", "x": 480, "y": 260, "w": 300}
eli = {"id": "eli", "kind": "person", "figure": "man", "x": 620, "y": 300}

look = {
    "player": "child",
    "spots": {"lamp": {"x": 480, "y": 380}, "doors": {"x": 480, "y": 270}},
    "scenes": {
        "sh-prayer": {"mode": "land", "biome": "courtyard", "player": {"x": 200, "y": 520},
                      "props": [house, {"id": "seat", "kind": "throne", "x": 640, "y": 300}],
                      "actors": [eli, {"id": "hannah", "kind": "person", "figure": "woman", "x": 420, "y": 330}]},
        "sh-lent": {"mode": "land", "biome": "courtyard", "player": {"x": 300, "y": 520}, "props": [house],
                    "actors": [eli, {"id": "hannah", "kind": "person", "figure": "woman", "x": 820, "y": 460}, {"id": "samuel", "kind": "person", "figure": "child", "x": 850, "y": 470}]},
        "sh-night": {"mode": "land", "biome": "courtyard", "light": "night", "player": {"x": 420, "y": 420},
                     "props": [{"id": "lamp", "kind": "lamp", "x": 480, "y": 380, "stand": True}, {"id": "ark", "kind": "arkchest", "x": 480, "y": 170}],
                     "actors": [{"id": "samuel", "kind": "person", "figure": "child", "x": 540, "y": 420}, {**eli, "x": 820, "y": 380}]},
        "sh-morning": {"mode": "land", "biome": "courtyard", "player": {"x": 300, "y": 500}, "props": [house],
                       "actors": [{"id": "samuel", "kind": "person", "figure": "child", "x": 480, "y": 330}, eli]},
    },
    "cues": {
        "sh-1-10": {"set": {"hannah": {"x": 460, "y": 300}}},
        "sh-1-18": {"set": {"hannah": {"x": 1020, "y": 500}}},
        "sh-1-24": {"set": {"hannah": {"x": 580, "y": 330}, "samuel": {"x": 600, "y": 340}}},
        "sh-2-18": {"remove": ["hannah"]},
        "sh-3-4": {"wind": True},
        "sh-3-5": {"set": {"samuel": {"x": 800, "y": 390}}, "wind": False},
        "sh-3-6": {"set": {"samuel": {"x": 800, "y": 390}}, "wind": True},
        "sh-3-7": {"set": {"samuel": {"x": 540, "y": 420}}},
        "sh-3-9": {"set": {"samuel": {"x": 540, "y": 420}}},
        "sh-3-10": {"wind": True},
        "sh-3-11": {"wind": False},
        "sh-3-16": {"set": {"samuel": {"x": 600, "y": 310}}},
    },
    "lineSounds": {"sh-3-4": "soft_wind_over_waters", "sh-3-10": "soft_wind_over_waters", "sh-3-2": "oil_lamp_light"},
    "loops": {"land": [["soft_ambient_garden", 0.1]]},
    "intro": ["You are a child who serves in the house of the LORD at Shiloh. Sweep, carry water, and keep the lamp of God from going out."],
}

if __name__ == "__main__":
    build(chapter, look)
