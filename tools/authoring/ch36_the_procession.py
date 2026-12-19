"""Chapter 36: The Procession (2 Samuel 5:3-7, 6:3-7, 6:12-17, 7:1-3, 7:12-16, 7:18). A Levite's child.

The child carries a timbrel in the procession that brings the ark up to
Jerusalem. 2 Samuel 5:14 and 6:2 are disputed and are not part of the
chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

SB = "2 Samuel"

chapter = {
    "id": "36-the-procession", "number": 36, "title": "The Procession", "witness": "A Levite's child in a procession",
    "passages": [f"{SB} 5:3-4", f"{SB} 5:6-7", f"{SB} 6:3-7", f"{SB} 6:12-17", f"{SB} 7:1-3", f"{SB} 7:12-16", f"{SB} 7:18"],
    "words": [
        W("צִיּוֹן", "Tziyon", "Zion", f"{SB} 5:7"),
        W("תְּרוּעָה", "teruah", "shouting; a trumpet blast", f"{SB} 6:15"),
        W("בַּיִת", "bayit", "house; also a family line", f"{SB} 7:13"),
    ],
    "scenes": [
        {
            "id": "pr-zion", "title": "The strong hold of Zion",
            "intro": [D("pr-you", "You are the child of a Levite, and you can already play the timbrel better than your brother.")],
            "tasks": [T("t-pr-carry", "carry instruments", "You carry the harps wrapped in cloth, one under each arm.")],
            "event": [
                R("pr-5-3", f"{SB} 5:3", "All the elders of Israel came to the king to Hebron, and king David made a league with them before the LORD, and they anointed David king over Israel."),
                S("pr-5-4", f"{SB} 5:4"),
                R("pr-5-6", f"{SB} 5:6", "The king and his men went to Jerusalem unto the Jebusites, who said, except thou take away the blind and the lame, thou shalt not come in hither, thinking David could not come in."),
                S("pr-5-7", f"{SB} 5:7"),
            ],
            "beats": [
                B("pr-king", "watch", ["pr-5-3", "pr-5-4"], "Watch the elders at Hebron."),
                B("pr-city", "ask", ["pr-5-6", "pr-5-7"], ask=("What was the strong hold David took called?", [
                    opt("Zion, the city of David", "pr-5-7"), opt("Shiloh"), opt("Bethel")])),
            ],
            "marks": [
                M("pr-5-4", "Thirty years old when he began to reign"),
                M("pr-5-7", "The strong hold of Zion"),
            ],
        },
        {
            "id": "pr-cart", "title": "A new cart",
            "intro": [D("pr-first", "The first time, the ark is set on a new cart from the house of Abinadab. You walk behind, playing.")],
            "tasks": [T("t-pr-play", "play timbrel", "You beat the timbrel with the heel of your hand, in time with the cymbals.")],
            "event": [
                R("pr-6-3", f"{SB} 6:3-4", "They set the ark of God upon a new cart and brought it out of the house of Abinadab in Gibeah, and Uzzah and Ahio, the sons of Abinadab, drave the new cart, and Ahio went before the ark."),
                S("pr-6-5", f"{SB} 6:5"),
                R("pr-6-6", f"{SB} 6:6-7", "When they came to Nachon's threshingfloor, Uzzah put forth his hand to the ark of God and took hold of it, for the oxen shook it. The anger of the LORD was kindled against Uzzah, and God smote him there, and there he died by the ark of God."),
                D("pr-stop", "The music stops all at once. You stand in the road holding your timbrel, and no one moves."),
            ],
            "beats": [
                B("pr-out", "near cart", ["pr-6-3"], "Walk behind the cart."),
                B("pr-music", "ask", ["pr-6-5"], ask=("What did David and all Israel play before the LORD?", [
                    opt("Harps, psalteries, timbrels, cornets and cymbals", "pr-6-5"), opt("Only trumpets"), opt("Nothing; they walked in silence")])),
                B("pr-uzzah", "watch", ["pr-6-6", "pr-stop"], "Watch the cart at the threshingfloor."),
            ],
            "marks": [
                M("pr-6-3", "A new cart"),
                M("pr-6-5", "On all manner of instruments"),
                M("pr-6-6", "Uzzah put forth his hand"),
            ],
        },
        {
            "id": "pr-dance", "title": "With all his might",
            "intro": [D("pr-again", "Three months later they go again. This time the Levites carry the ark on their shoulders. Your father is one of them.")],
            "tasks": [T("t-pr-dance", "dance", "You dance in the road until your timbrel is a blur.")],
            "event": [
                R("pr-6-12", f"{SB} 6:12", "It was told king David that the LORD had blessed the house of Obededom because of the ark of God. So David went and brought up the ark of God from the house of Obededom into the city of David with gladness."),
                R("pr-6-13", f"{SB} 6:13", "When they that bare the ark of the LORD had gone six paces, he sacrificed oxen and fatlings."),
                S("pr-6-14", f"{SB} 6:14"),
                S("pr-6-15", f"{SB} 6:15"),
                R("pr-6-16", f"{SB} 6:16", "As the ark came into the city, Michal Saul's daughter looked through a window and saw king David leaping and dancing before the LORD, and she despised him in her heart."),
                S("pr-6-17", f"{SB} 6:17"),
            ],
            "beats": [
                B("pr-six", "near ark", ["pr-6-12", "pr-6-13"], "Walk beside the bearers of the ark."),
                B("pr-might", "watch", ["pr-6-14", "pr-6-15"], "Dance with the procession."),
                B("pr-window", "ask", ["pr-6-16", "pr-6-17"], ask=("Who looked through a window and despised David?", [
                    opt("Michal, Saul's daughter", "pr-6-16"), opt("Bathsheba"), opt("The Jebusite king")])),
            ],
            "marks": [
                M("pr-6-13", "Six paces"),
                M("pr-6-14", "David danced before the LORD with all his might"),
                M("pr-6-15", "With shouting, and with the sound of the trumpet"),
                M("pr-6-17", "In the midst of the tabernacle that David had pitched"),
            ],
        },
        {
            "id": "pr-house", "title": "An house of cedar",
            "intro": [D("pr-quiet", "Years later, the king lives in a house of cedar. You carry instruments up to the palace for the evening.")],
            "tasks": [T("t-pr-wrap", "wrap harps", "You wrap each harp in its cloth and lay it down gently.")],
            "event": [
                R("pr-7-1", f"{SB} 7:1-2", "When the king sat in his house and the LORD had given him rest round about, he said to Nathan the prophet, see now, I dwell in an house of cedar, but the ark of God dwelleth within curtains."),
                S("pr-7-3", f"{SB} 7:3"),
                R("pr-7-12", f"{SB} 7:12-15", "The word of the LORD came to Nathan that night for David: when thy days be fulfilled, I will set up thy seed after thee, and he shall build an house for my name, and I will stablish the throne of his kingdom for ever. I will be his father, and he shall be my son, and my mercy shall not depart away from him."),
                S("pr-7-16", f"{SB} 7:16"),
                S("pr-7-18", f"{SB} 7:18"),
            ],
            "beats": [
                B("pr-cedar", "near king", ["pr-7-1", "pr-7-3"], "Carry the harps to the king's house."),
                B("pr-seed", "watch", ["pr-7-12"], "Listen to Nathan in the morning."),
                B("pr-ever", "ask", ["pr-7-16", "pr-7-18"], ask=("What was promised about David's house?", [
                    opt("Thy throne shall be established for ever", "pr-7-16"), opt("It would be burned"), opt("It would move to Egypt")])),
            ],
            "marks": [
                M("pr-7-1", "An house of cedar"),
                M("pr-7-12", "He shall build an house for my name"),
                M("pr-7-16", "Established for ever"),
                M("pr-7-18", "Who am I, O Lord GOD?"),
            ],
        },
    ],
    "retell": {
        "teller": "The old Levite", "listener": "A child",
        "intro": [D("rt-pr", "The old Levite still keeps his timbrel. He tells of the procession, and the child tells it back.")],
        "cards": [
            pick("c-pr-age", "How old was David when he began to reign?", "He reigned forty years.",
                 opt("Thirty years old", "pr-5-4"), opt("Twenty"), opt("Forty")),
            pick("c-pr-uzzah", "What happened to Uzzah?", "He touched the ark.",
                 opt("He took hold of the ark, and died by it", "pr-6-6"), opt("He drove the cart home"), opt("He became a priest")),
            pick("c-pr-dance", "How did David dance before the LORD?", "Linen ephod.",
                 opt("With all his might, girded with a linen ephod", "pr-6-14"), opt("Quietly, in a crown"), opt("He did not dance")),
            order("c-pr-order", "Put these in order.", "From Hebron to the house of cedar.",
                  ("David is anointed king at Hebron", "pr-5-3"), ("He takes the strong hold of Zion", "pr-5-7"),
                  ("The ark on a new cart", "pr-6-3"), ("Six paces, and sacrifice", "pr-6-13"),
                  ("Thy throne shall be established for ever", "pr-7-16")),
            pick("c-pr-who", "When the promise came, what did David ask?", "He sat before the LORD.",
                 opt("Who am I, O Lord GOD, and what is my house?", "pr-7-18"), opt("When will I build?"), opt("Why not me?")),
        ],
    },
}

levites = [{"id": f"lv{i}", "kind": "person", "figure": "man", "x": 300 + i * 50, "y": 380, "carry": ["harp", "trumpet"][i % 2]} for i in range(6)]
david = {"id": "david", "kind": "person", "figure": "man", "x": 480, "y": 320}

look = {
    "player": "child",
    "spots": {"cart": {"x": 360, "y": 420}, "ark": {"x": 380, "y": 420}, "king": {"x": 480, "y": 320}},
    "scenes": {
        "pr-zion": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 520},
                    "props": [{"id": "wall", "kind": "wall", "x": 600, "y": 200, "w": 600, "h": 110, "gate": True}],
                    "actors": [david] + [{"id": f"el{i}", "kind": "person", "figure": "man", "x": 300 + i * 50, "y": 400} for i in range(6)]},
        "pr-cart": {"mode": "land", "biome": "dry", "player": {"x": 200, "y": 470},
                    "props": [{"id": "cart", "kind": "cart", "x": 360, "y": 420, "ark": True}, {"id": "floor", "kind": "threshing", "x": 760, "y": 420}],
                    "actors": levites + [{"id": "uzzah", "kind": "person", "figure": "man", "x": 400, "y": 410}]},
        "pr-dance": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 470},
                     "props": [{"id": "ark", "kind": "arkchest", "x": 380, "y": 420}, {"id": "house", "kind": "stonehouse", "x": 760, "y": 240, "w": 160}],
                     "actors": levites + [{**david, "x": 460, "y": 440}]},
        "pr-house": {"mode": "land", "biome": "courtyard", "light": "evening", "player": {"x": 200, "y": 500},
                     "props": [{"id": "palace", "kind": "palace", "x": 560, "y": 230, "w": 380}, {"id": "tent", "kind": "tabernacle", "x": 220, "y": 300, "stage": 3}],
                     "actors": [david, {"id": "nathan", "kind": "person", "figure": "man", "x": 560, "y": 330}]},
    },
    "cues": {
        "pr-5-3": {"effects": {"presence": {"x": 480, "y": 300, "r": 40, "color": "255, 220, 140"}}},
        "pr-5-7": {"effects": {"presence": False}, "set": {"david": {"x": 600, "y": 230}}},
        "pr-6-5": {"props": {"id": "cart", "kind": "cart", "x": 700, "y": 420, "ark": True}, "set": {f"lv{i}": {"x": 520 + i * 30} for i in range(6)}},
        "pr-6-6": {"set": {"uzzah": {"x": 700, "y": 430, "pose": "lying"}}, "effects": {"dim": 0.25}},
        "pr-6-13": {"props": {"id": "ark", "kind": "arkchest", "x": 560, "y": 400}, "effects": {"smoke": {"x": 300, "y": 400}}},
        "pr-6-14": {"set": {"david": {"x": 620, "y": 430}}},
        "pr-6-17": {"props": {"id": "tent", "kind": "tabernacle", "x": 700, "y": 400, "stage": 3}, "effects": {"smoke": False}},
        "pr-7-12": {"light": "day"},
    },
    "lineSounds": {"pr-6-15": "land_rising", "pr-6-6": "soft_wind_over_waters"},
    "loops": {"land": [["soft_ambient_garden", 0.15]]},
    "intro": ["You are the child of a Levite. Carry the instruments, play the timbrel, and walk in the procession that brings the ark up to Jerusalem."],
}

if __name__ == "__main__":
    build(chapter, look)
