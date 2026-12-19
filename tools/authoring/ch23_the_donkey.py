"""Chapter 23: The Donkey (Numbers 22:2-6, 22:21-35, 23:7-12, 24:5-6, 24:10). Balaam's ass.

The player is the ass, which sees what Balaam does not: the angel in the
way, shown only as light (Numbers 22:23). The ass's words are the text's.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

N = "Numbers"

chapter = {
    "id": "23-the-donkey", "number": 23, "title": "The Donkey", "witness": "Balaam's donkey",
    "passages": [f"{N} 22:2-6", f"{N} 22:21-35", f"{N} 23:7-12", f"{N} 24:5-6", f"{N} 24:10"],
    "notes": ["The words How goodly are thy tents, O Jacob (Numbers 24:5), in Hebrew Ma tovu, open the morning prayers in many synagogues to this day."],
    "words": [
        W("אָתוֹן", "aton", "a she ass", f"{N} 22:23"),
        W("בָּרֵךְ", "barekh", "bless", f"{N} 23:11"),
        W("מַה־טֹּבוּ", "ma tovu", "how goodly", f"{N} 24:5"),
    ],
    "scenes": [
        {
            "id": "dk-sent", "title": "Princes from Moab",
            "intro": [D("dk-you", "You are a she ass. You have carried the same man for as long as you remember. You know his weight and his moods.")],
            "tasks": [
                T("t-dk-graze", "graze", "You crop the dry grass by the wall."),
                T("t-dk-bray", "bray", "You bray at the strangers' horses. They stamp."),
            ],
            "event": [
                R("dk-22-2", f"{N} 22:2-4", "Balak the son of Zippor, king of Moab, saw all that Israel had done to the Amorites, and Moab was sore afraid of the people, because they were many."),
                R("dk-22-5", f"{N} 22:5-6", "He sent messengers to Balaam the son of Beor at Pethor, by the river, to say that a people had come out of Egypt and covered the face of the earth, and to ask him to come and curse them, for he knew that he whom Balaam blessed was blessed, and he whom he cursed was cursed."),
            ],
            "beats": [
                B("dk-messengers", "watch", ["dk-22-2", "dk-22-5"], "Watch the strangers at your master's door."),
            ],
            "marks": [M("dk-22-5", "Come, curse me this people")],
        },
        {
            "id": "dk-road", "title": "Three times",
            "intro": [D("dk-saddle", "Early in the morning a saddle goes on your back, and Balaam's weight after it.")],
            "event": [
                S("dk-22-21", f"{N} 22:21"),
                R("dk-22-22", f"{N} 22:22", "God's anger was kindled because he went, and the angel of the LORD stood in the way for an adversary against him. He was riding upon his ass, and his two servants were with him."),
                D("dk-light", "Ahead in the road there is a light standing, and something in it like a drawn sword. Balaam does not see it. You do."),
                S("dk-22-23", f"{N} 22:23"),
                S("dk-22-24", f"{N} 22:24"),
                S("dk-22-25", f"{N} 22:25"),
                S("dk-22-26", f"{N} 22:26"),
                S("dk-22-27", f"{N} 22:27"),
            ],
            "beats": [
                B("dk-out", "watch", ["dk-22-21", "dk-22-22"], "Carry Balaam down the road."),
                B("dk-see", "watch", ["dk-light"], "Look at the road ahead."),
                B("dk-field", "near field", ["dk-22-23"], "Turn aside out of the way, into the field."),
                B("dk-wall", "near wall", ["dk-22-24", "dk-22-25"], "Go on, between the vineyard walls."),
                B("dk-narrow", "rest", ["dk-22-26", "dk-22-27"], "There is no way to turn. Lie down."),
            ],
            "marks": [
                M("dk-22-23", "The ass saw the angel standing in the way"),
                M("dk-22-25", "Crushed Balaam's foot against the wall"),
                M("dk-22-27", "She fell down under Balaam"),
            ],
        },
        {
            "id": "dk-speaks", "title": "What have I done?",
            "intro": [D("dk-down", "You lie in the narrow place with the stick coming down on you.")],
            "event": [
                S("dk-22-28", f"{N} 22:28"),
                S("dk-22-29", f"{N} 22:29"),
                S("dk-22-30", f"{N} 22:30"),
                S("dk-22-31", f"{N} 22:31"),
                R("dk-22-32", f"{N} 22:32-33", "The angel asked why he had smitten his ass these three times, and said he had gone out to withstand him, because his way was perverse. The ass saw him and turned from him these three times, and unless she had turned, surely he had slain Balaam and saved her alive."),
                R("dk-22-34", f"{N} 22:34-35", "Balaam said, I have sinned, for I knew not that thou stoodest in the way, and if it displease thee I will get me back again. The angel told him to go with the men, but only the word that he spoke to him, that he should speak. So Balaam went with the princes of Balak."),
            ],
            "beats": [
                B("dk-mouth", "watch", ["dk-22-28", "dk-22-29"], "Lie still."),
                B("dk-asks", "ask", ["dk-22-30"], ask=("The ass asks Balaam a question. What is it about?", [
                    opt("Whether she was ever wont to do so unto him", "dk-22-30"), opt("Why he goes to Moab"), opt("Where the water is")])),
                B("dk-eyes", "watch", ["dk-22-31", "dk-22-32", "dk-22-34"], "Watch your master."),
            ],
            "marks": [
                M("dk-22-28", "The LORD opened the mouth of the ass"),
                M("dk-22-30", "Am not I thine ass, upon which thou hast ridden?"),
                M("dk-22-31", "The LORD opened the eyes of Balaam"),
            ],
        },
        {
            "id": "dk-heights", "title": "From the top of the rocks",
            "intro": [D("dk-tied", "On a high place in Moab you are tied to a post. Below you, in the plain, the tents of Israel go on and on.")],
            "tasks": [T("t-dk-wait", "graze", "You find a little grass between the stones and eat it slowly.")],
            "event": [
                R("dk-23-7", f"{N} 23:7", "Balaam took up his parable and said that Balak had brought him from Aram, out of the mountains of the east, saying, come, curse me Jacob, and come, defy Israel."),
                S("dk-23-8", f"{N} 23:8"),
                R("dk-23-9", f"{N} 23:9-10", "From the top of the rocks I see him, and from the hills I behold him: lo, the people shall dwell alone. Who can count the dust of Jacob? Let me die the death of the righteous."),
                R("dk-23-11", f"{N} 23:11-12", "Balak said, I took thee to curse mine enemies, and behold, thou hast blessed them altogether. Balaam said, must I not take heed to speak that which the LORD hath put in my mouth?"),
                S("dk-24-5", f"{N} 24:5"),
                S("dk-24-6", f"{N} 24:6"),
                R("dk-24-10", f"{N} 24:10", "Balak's anger was kindled against Balaam, and he smote his hands together, and said, I called thee to curse mine enemies, and behold, thou hast altogether blessed them these three times."),
            ],
            "beats": [
                B("dk-parable", "near post", ["dk-23-7", "dk-23-8"], "Stand by your post on the height."),
                B("dk-blessed", "ask", ["dk-23-9", "dk-23-11"], ask=("Balak wanted a curse. What did Balaam give?", [
                    opt("A blessing", "dk-23-11"), opt("A curse"), opt("Nothing at all")])),
                B("dk-tents", "watch", ["dk-24-5", "dk-24-6", "dk-24-10"], "Look down at the tents in the plain."),
            ],
            "marks": [
                M("dk-23-8", "How shall I curse, whom God hath not cursed?"),
                M("dk-23-9", "The people shall dwell alone"),
                M("dk-24-5", "How goodly are thy tents, O Jacob"),
            ],
        },
    ],
    "retell": {
        "teller": "A shepherd of Moab", "listener": "A child",
        "intro": [D("rt-dk", "A shepherd of Moab who was there that day tells of the ass that saw, and the child tells it back.")],
        "cards": [
            pick("c-dk-saw", "What did the ass see that Balaam did not?", "In the way, with a sword.",
                 opt("The angel of the LORD standing in the way", "dk-22-23"), opt("A lion in the field"), opt("Israel's camp")),
            order("c-dk-order", "Put the three turnings in order.", "Each place was narrower.",
                  ("She turned aside into the field", "dk-22-23"), ("She crushed his foot against the wall", "dk-22-25"),
                  ("She fell down under Balaam", "dk-22-27")),
            pick("c-dk-ask", "What did the ass say first when her mouth was opened?", "Three times.",
                 opt("What have I done unto thee, that thou hast smitten me these three times?", "dk-22-28"), opt("Turn back to Pethor"), opt("I am tired")),
            pick("c-dk-curse", "What did Balaam say about cursing Israel?", "God had not cursed them.",
                 opt("How shall I curse, whom God hath not cursed?", "dk-23-8"), opt("I will curse them tomorrow"), opt("Pay me more")),
            pick("c-dk-tents", "What did Balaam say of the tents of Jacob?", "Ma tovu.",
                 opt("How goodly are thy tents", "dk-24-5"), opt("How few are thy tents"), opt("Thy tents shall fall")),
        ],
    },
}

look = {
    "player": "donkey",
    "spots": {"field": {"x": 760, "y": 470}, "wall": {"x": 480, "y": 330}, "post": {"x": 300, "y": 460}},
    "scenes": {
        "dk-sent": {"mode": "land", "biome": "dry", "player": {"x": 300, "y": 500},
                    "props": [{"id": "house", "kind": "stonehouse", "x": 300, "y": 260, "w": 150}, {"id": "palm", "kind": "palm", "x": 620, "y": 280}],
                    "actors": [{"id": "balaam", "kind": "person", "figure": "man", "x": 340, "y": 310}]
                    + [{"id": f"prince{i}", "kind": "person", "figure": "man", "x": 520 + i * 40, "y": 340} for i in range(4)]},
        "dk-road": {"mode": "land", "biome": "dry", "player": {"x": 120, "y": 520}, "rider": True,
                    "props": [{"id": "wall1", "kind": "wall", "x": 480, "y": 290, "w": 260, "h": 50},
                              {"id": "wall2", "kind": "wall", "x": 480, "y": 400, "w": 260, "h": 50},
                              {"id": "vines", "kind": "thicket", "x": 480, "y": 250}],
                    "actors": [{"id": "serv1", "kind": "person", "figure": "man", "x": 80, "y": 500}, {"id": "serv2", "kind": "person", "figure": "man", "x": 60, "y": 530}]},
        "dk-speaks": {"mode": "land", "biome": "dry", "player": {"x": 480, "y": 350},
                      "props": [{"id": "wall1", "kind": "wall", "x": 480, "y": 290, "w": 260, "h": 50},
                                {"id": "wall2", "kind": "wall", "x": 480, "y": 400, "w": 260, "h": 50}],
                      "actors": [{"id": "balaam", "kind": "person", "figure": "man", "x": 440, "y": 360, "carry": "staff"}],
                      "effects": {"presence": {"x": 640, "y": 340, "r": 60}}},
        "dk-heights": {"mode": "land", "biome": "mountain", "player": {"x": 300, "y": 480},
                       "props": [{"id": "post", "kind": "stones", "x": 300, "y": 470, "pillar": True},
                                 {"id": "alt", "kind": "altar", "x": 540, "y": 300}, {"id": "alt2", "kind": "altar", "x": 620, "y": 320}]
                       + [{"id": f"tent{i}", "kind": "tent", "x": 640 + (i % 4) * 80, "y": 470 + (i // 4) * 60} for i in range(8)],
                       "actors": [{"id": "balaam", "kind": "person", "figure": "man", "x": 500, "y": 340}, {"id": "balak", "kind": "person", "figure": "man", "x": 600, "y": 360}]},
    },
    "cues": {
        "dk-22-21": {"set": {f"prince{i}": {"x": 1020, "y": 400} for i in range(4)}},
        "dk-light": {"effects": {"presence": {"x": 300, "y": 470, "r": 70}}},
        "dk-22-23": {"effects": {"presence": {"x": 480, "y": 350, "r": 60}}},
        "dk-22-25": {"effects": {"presence": {"x": 640, "y": 350, "r": 60}}},
        "dk-22-31": {"effects": {"presence": {"x": 640, "y": 340, "r": 90}}},
        "dk-22-34": {"effects": {"presence": False}},
        "dk-23-9": {"light": "evening"},
        "dk-24-10": {"set": {"balak": {"x": 700, "y": 300}}},
    },
    "lineSounds": {"dk-22-28": "celestial_appearance", "dk-22-31": "soft_light_burst"},
    "loops": {"land": [["soft_wind_over_waters", 0.12]]},
    "intro": ["You are Balaam's donkey. Carry your master down the road. You will see what he does not."],
}

if __name__ == "__main__":
    build(chapter, look)
