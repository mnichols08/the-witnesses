"""Chapter 29: Samson (Judges 13-16, in parts). A child in Zorah.

The child grows up beside Samson's family in Zorah. Gaza is far away:
the end there is told by those who brought his body home (Judges 16:31).
Judges 13:19 is disputed and is not part of the chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

JG = "Judges"

chapter = {
    "id": "29-samson", "number": 29, "title": "Samson", "witness": "A child in Zorah",
    "passages": [f"{JG} 13:2-5", f"{JG} 13:24-25", f"{JG} 14:5-6", f"{JG} 14:12-14", f"{JG} 14:18", f"{JG} 15:4-5",
                 f"{JG} 16:15-17", f"{JG} 16:19-22", f"{JG} 16:28-31"],
    "words": [
        W("נָזִיר", "nazir", "a Nazarite; one set apart", f"{JG} 13:5"),
        W("שִׁמְשׁוֹן", "Shimshon", "Samson; it sounds like the word for sun", f"{JG} 13:24"),
        W("חִידָה", "chidah", "a riddle", f"{JG} 14:12"),
    ],
    "scenes": [
        {
            "id": "sm-born", "title": "No razor",
            "intro": [D("sm-you", "You are a child in Zorah of the tribe of Dan. You tend goats on the hill above Manoah's house.")],
            "tasks": [T("t-sm-goats", "tend goats", "You drive the goats up the hill to the good grass.")],
            "event": [
                S("sm-13-2", f"{JG} 13:2"),
                S("sm-13-3", f"{JG} 13:3"),
                R("sm-13-4", f"{JG} 13:4-5", "She was to drink no wine nor strong drink and eat no unclean thing, for she would bear a son, and no razor would come on his head, for the child would be a Nazarite unto God from the womb, and he would begin to deliver Israel out of the hand of the Philistines."),
                S("sm-13-24", f"{JG} 13:24"),
                R("sm-13-25", f"{JG} 13:25", "The Spirit of the LORD began to move him at times in the camp of Dan between Zorah and Eshtaol."),
            ],
            "beats": [
                B("sm-angel", "watch", ["sm-13-2", "sm-13-3"], "Look down at the field by Manoah's house."),
                B("sm-razor", "ask", ["sm-13-4"], ask=("What must never come upon the child's head?", [
                    opt("A razor", "sm-13-4"), opt("A crown"), opt("Oil")])),
                B("sm-grew", "near house", ["sm-13-24", "sm-13-25"], "Go down to Manoah's house."),
            ],
            "marks": [
                M("sm-13-3", "Thou shalt conceive, and bear a son"),
                M("sm-13-4", "A Nazarite unto God from the womb"),
                M("sm-13-24", "The child grew, and the LORD blessed him"),
            ],
        },
        {
            "id": "sm-riddle", "title": "Out of the strong",
            "intro": [D("sm-grown", "Samson is a man now. You walk behind his family on the road to Timnath, carrying grain.")],
            "tasks": [T("t-sm-grain", "carry grain", "You shift the sack of grain to your other shoulder.")],
            "event": [
                R("sm-14-5", f"{JG} 14:5-6", "At the vineyards of Timnath a young lion roared against him, and the Spirit of the LORD came mightily upon him, and he rent the lion as he would have rent a kid, with nothing in his hand. He told not his father or his mother what he had done."),
                D("sm-honey", "Later, on the same road, you see bees going in and out of the lion's bones."),
                R("sm-14-12", f"{JG} 14:12-13", "At the wedding feast Samson put forth a riddle to the thirty companions: if they could declare it within the seven days of the feast he would give them thirty sheets and thirty changes of garments, and if not, they would give him the same."),
                S("sm-14-14", f"{JG} 14:14"),
                S("sm-14-18", f"{JG} 14:18"),
            ],
            "beats": [
                B("sm-lion", "watch", ["sm-14-5"], "Walk on toward the vineyards of Timnath."),
                B("sm-bees", "near carcase", ["sm-honey"], "Look at the place by the vineyard."),
                B("sm-feast", "watch", ["sm-14-12", "sm-14-14"], "Listen at the wedding feast."),
                B("sm-answer", "ask", ["sm-14-18"], ask=("The men answer the riddle. What do they say?", [
                    opt("What is sweeter than honey? and what is stronger than a lion?", "sm-14-18"), opt("A bear and its cub"), opt("Bread from the oven")])),
            ],
            "marks": [
                M("sm-14-5", "A young lion roared against him"),
                M("sm-14-14", "Out of the strong came forth sweetness"),
                M("sm-14-18", "If ye had not plowed with my heifer"),
            ],
        },
        {
            "id": "sm-foxes", "title": "Firebrands",
            "intro": [D("sm-harvest", "Wheat harvest. The fields of the Philistines below the hills are gold.")],
            "event": [
                R("sm-15-4", f"{JG} 15:4-5", "Samson caught three hundred foxes, took firebrands and turned them tail to tail, and put a firebrand between two tails. He set the brands on fire and let them go into the standing corn of the Philistines, and burnt up the shocks and the standing corn, with the vineyards and olives."),
            ],
            "beats": [
                B("sm-fire", "near ridge", ["sm-15-4"], "Go up to the ridge and look down at the fields."),
            ],
            "marks": [M("sm-15-4", "Three hundred foxes, and firebrands")],
        },
        {
            "id": "sm-end", "title": "The house of Dagon",
            "intro": [D("sm-years", "Years go by. Samson judges Israel. Then he goes down to the valley of Sorek, and stays.")],
            "tasks": [T("t-sm-wait", "wait", "You sit on the hill above Zorah and watch the road from the coast.")],
            "event": [
                R("sm-16-15", f"{JG} 16:15-16", "Delilah said, how canst thou say, I love thee, when thine heart is not with me? She pressed him daily with her words, so that his soul was vexed unto death."),
                S("sm-16-17", f"{JG} 16:17"),
                R("sm-16-19", f"{JG} 16:19", "She made him sleep upon her knees, called for a man, and caused him to shave off the seven locks of his head, and his strength went from him."),
                S("sm-16-20", f"{JG} 16:20"),
                R("sm-16-21", f"{JG} 16:21", "The Philistines took him and put out his eyes, and brought him down to Gaza, and bound him with fetters of brass, and he did grind in the prison house."),
                S("sm-16-22", f"{JG} 16:22"),
                R("sm-16-28", f"{JG} 16:28", "At the feast of Dagon in Gaza, Samson called unto the LORD: O Lord GOD, remember me, I pray thee, and strengthen me only this once."),
                R("sm-16-29", f"{JG} 16:29-30", "He took hold of the two middle pillars upon which the house stood, and said, let me die with the Philistines, and bowed himself with all his might, and the house fell upon the lords and upon all the people therein."),
                D("sm-home", "You are on the road when his brothers come home from Gaza, slowly, carrying him."),
                R("sm-16-31", f"{JG} 16:31", "His brethren and all the house of his father came down and took him, and buried him between Zorah and Eshtaol in the buryingplace of Manoah his father. He judged Israel twenty years."),
            ],
            "beats": [
                B("sm-news", "rest", ["sm-16-15", "sm-16-17"], "Wait for news from Sorek."),
                B("sm-shorn", "watch", ["sm-16-19", "sm-16-20", "sm-16-21"], "Listen to the travellers on the road."),
                B("sm-hair", "ask", ["sm-16-22"], ask=("In the prison at Gaza, what began to happen?", [
                    opt("The hair of his head began to grow again", "sm-16-22"), opt("His eyes began to see"), opt("The walls began to crack")])),
                B("sm-pillars", "watch", ["sm-16-28", "sm-16-29"], "Look toward the coast, far off."),
                B("sm-buried", "near road", ["sm-home", "sm-16-31"], "Go down to the road to meet his brothers."),
            ],
            "marks": [
                M("sm-16-17", "There hath not come a razor upon mine head"),
                M("sm-16-20", "He wist not that the LORD was departed from him"),
                M("sm-16-22", "The hair of his head began to grow again"),
                M("sm-16-31", "Between Zorah and Eshtaol"),
            ],
        },
    ],
    "retell": {
        "teller": "The old goatherd of Zorah", "listener": "A child",
        "intro": [D("rt-sm", "On the hill above Zorah, the old goatherd tells it, and the child tells it back.")],
        "cards": [
            pick("c-sm-vow", "What was Samson, from his birth?", "No razor.",
                 opt("A Nazarite unto God", "sm-13-4"), opt("A priest"), opt("A king's son")),
            pick("c-sm-riddle", "What was Samson's riddle about?", "The lion and the bees.",
                 opt("Out of the eater came forth meat, out of the strong came forth sweetness", "sm-14-14"), opt("What has four legs at dawn"), opt("Who is the strongest man")),
            order("c-sm-order", "Put these in order.", "From Zorah to Zorah.",
                  ("The angel appears to Manoah's wife", "sm-13-3"), ("A young lion at Timnath", "sm-14-5"),
                  ("Three hundred foxes and firebrands", "sm-15-4"), ("The seven locks are shaved", "sm-16-19"),
                  ("He is buried between Zorah and Eshtaol", "sm-16-31")),
            pick("c-sm-secret", "What did Samson tell Delilah?", "All his heart.",
                 opt("No razor had come upon his head", "sm-16-17"), opt("Where the treasure was"), opt("The answer to the riddle")),
            pick("c-sm-prayer", "What did Samson pray in the house of Dagon?", "Only this once.",
                 opt("Remember me, and strengthen me only this once", "sm-16-28"), opt("Give me back my eyes"), opt("Let me go home")),
        ],
    },
}

family = [{"id": "manoah", "kind": "person", "figure": "man", "x": 480, "y": 400}, {"id": "wife", "kind": "person", "figure": "woman", "x": 540, "y": 420}]

look = {
    "player": "child",
    "spots": {"house": {"x": 480, "y": 360}, "carcase": {"x": 640, "y": 420}, "ridge": {"x": 300, "y": 260}, "road": {"x": 800, "y": 480}},
    "scenes": {
        "sm-born": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 260},
                    "props": [{"id": "house", "kind": "stonehouse", "x": 480, "y": 330}], "actors": family,
                    "herd": [["goat", 6]], "herdArea": {"x": 120, "y": 200, "w": 260, "h": 120}},
        "sm-riddle": {"mode": "land", "biome": "pasture", "player": {"x": 120, "y": 500},
                      "props": [{"id": "vines", "kind": "thicket", "x": 640, "y": 360}, {"id": "vines2", "kind": "thicket", "x": 760, "y": 380},
                                {"id": "table", "kind": "table", "x": 400, "y": 300, "w": 220, "set": True}],
                      "actors": family + [{"id": "samson", "kind": "person", "figure": "man", "x": 560, "y": 440}]
                      + [{"id": f"c{i}", "kind": "person", "figure": "man", "x": 300 + i * 40, "y": 270} for i in range(6)]},
        "sm-foxes": {"mode": "land", "biome": "grain", "player": {"x": 200, "y": 520},
                     "props": [{"id": "hill", "kind": "hilltop", "x": 300, "y": 360}, {"id": "sheaves", "kind": "sheaves", "x": 700, "y": 400, "n": 6}]},
        "sm-end": {"mode": "land", "biome": "mountain", "light": "evening", "player": {"x": 300, "y": 300},
                   "props": [{"id": "house", "kind": "stonehouse", "x": 200, "y": 380}]},
    },
    "cues": {
        "sm-13-3": {"effects": {"presence": {"x": 540, "y": 400, "r": 60}}},
        "sm-13-24": {"effects": {"presence": False}, "add": {"id": "baby", "kind": "person", "figure": "child", "x": 500, "y": 420}},
        "sm-14-5": {"props": {"id": "carcase", "kind": "bones", "x": 640, "y": 440, "n": 6, "w": 50}},
        "sm-honey": {"effects": {"swarm": {"n": 30, "color": "rgba(220, 170, 40, 0.9)", "size": 2}}},
        "sm-14-12": {"effects": {"swarm": False}},
        "sm-15-4": {"effects": {"fireFall": [{"x": 640, "y": 420}, {"x": 800, "y": 380}], "smoke": [{"x": 700, "y": 300}, {"x": 860, "y": 280}]}},
        "sm-16-29": {"effects": {"smoke": {"x": 900, "y": 250}, "dim": 0.2}},
        "sm-home": {"effects": {"smoke": False, "dim": False},
                    "add": [{"id": f"bro{i}", "kind": "person", "figure": "man", "x": 860 + i * 30, "y": 480} for i in range(4)]},
    },
    "lineSounds": {"sm-14-5": "soft_lion", "sm-16-29": "land_rising"},
    "loops": {"land": [["soft_ambient_garden", 0.15]]},
    "intro": ["You are a child in Zorah of the tribe of Dan. Tend the goats on the hill, carry grain on the roads, and watch Manoah's son grow up."],
}

if __name__ == "__main__":
    build(chapter, look)
