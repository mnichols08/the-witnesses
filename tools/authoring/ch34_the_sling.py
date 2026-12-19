"""Chapter 34: The Sling (1 Samuel 16:6-13, 17:4-51, in parts). A water boy in Saul's camp.

The boy is a Bethlehem child sent to fetch David from the sheep
(1 Samuel 16:11), then a water carrier in the camp at Elah. The fight is
seen from the line, at a distance. 1 Samuel 17:48 is disputed and is not
part of the chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

SA = "1 Samuel"

chapter = {
    "id": "34-the-sling", "number": 34, "title": "The Sling", "witness": "A water boy in Saul's camp",
    "passages": [f"{SA} 16:6-13", f"{SA} 17:4-11", f"{SA} 17:17-18", f"{SA} 17:20", f"{SA} 17:23-26", f"{SA} 17:32-47", f"{SA} 17:49-51"],
    "words": [
        W("לֵבָב", "levav", "heart", f"{SA} 16:7"),
        W("דָּוִד", "David", "David; the name is close to the word for beloved", f"{SA} 16:13"),
        W("קֶלַע", "kela", "sling", f"{SA} 17:40"),
    ],
    "scenes": [
        {
            "id": "sl-bethlehem", "title": "The youngest",
            "intro": [D("sl-you", "You are a Bethlehem child. Today the prophet Samuel has come to a sacrifice, and everyone has washed.")],
            "tasks": [T("t-sl-water", "carry water", "You carry water to the elders at the sacrifice.")],
            "event": [
                R("sl-16-6", f"{SA} 16:6", "When they were come, Samuel looked on Eliab, the eldest son of Jesse, and said, surely the LORD'S anointed is before him."),
                S("sl-16-7", f"{SA} 16:7"),
                R("sl-16-8", f"{SA} 16:8-10", "Jesse made Abinadab and Shammah and seven of his sons pass before Samuel, and Samuel said, the LORD hath not chosen these."),
                S("sl-16-11", f"{SA} 16:11"),
                D("sl-fetch", "Someone points at you. Run, they say. You run all the way to the sheep on the hill."),
                S("sl-16-12", f"{SA} 16:12"),
                R("sl-16-13", f"{SA} 16:13", "Samuel took the horn of oil and anointed him in the midst of his brethren, and the Spirit of the LORD came upon David from that day forward."),
            ],
            "beats": [
                B("sl-eliab", "watch", ["sl-16-6", "sl-16-7"], "Watch Samuel and the sons of Jesse."),
                B("sl-seven", "watch", ["sl-16-8", "sl-16-11"], "Keep watching."),
                B("sl-run", "near david", ["sl-fetch"], "Run to the hill and fetch the youngest son."),
                B("sl-heart", "ask", ["sl-16-12", "sl-16-13"], ask=("Why was Eliab not chosen, though he was tall?", [
                    opt("Man looketh on the outward appearance, but the LORD looketh on the heart", "sl-16-7"), opt("He was too old"), opt("He was not at the sacrifice")])),
            ],
            "marks": [
                M("sl-16-7", "The LORD looketh on the heart"),
                M("sl-16-11", "He keepeth the sheep"),
                M("sl-16-13", "Anointed him in the midst of his brethren"),
            ],
        },
        {
            "id": "sl-elah", "title": "The valley of Elah",
            "intro": [D("sl-camp", "Now you carry water in Saul's camp on one side of the valley of Elah. The Philistines are on the other.")],
            "tasks": [T("t-sl-carry", "carry water", "You carry water skins along the line of soldiers.")],
            "event": [
                S("sl-17-4", f"{SA} 17:4"),
                R("sl-17-5", f"{SA} 17:5-7", "He had an helmet of brass, a coat of mail weighing five thousand shekels of brass, greaves of brass on his legs, and a target of brass between his shoulders. The staff of his spear was like a weaver's beam, and one bearing a shield went before him."),
                R("sl-17-8", f"{SA} 17:8-10", "He stood and cried unto the armies of Israel, choose you a man for you, and let him come down to me. If he be able to kill me, we will be your servants, and if I prevail, ye shall be our servants. I defy the armies of Israel this day."),
                S("sl-17-11", f"{SA} 17:11"),
                R("sl-17-17", f"{SA} 17:17-18", "Jesse told David to take for his brethren an ephah of parched corn and ten loaves and run to the camp, and to carry ten cheeses to the captain of their thousand."),
                R("sl-17-20", f"{SA} 17:20", "David rose up early, left the sheep with a keeper, and came to the trench as the host was going forth to the fight and shouted for the battle."),
            ],
            "beats": [
                B("sl-champion", "near line", ["sl-17-4", "sl-17-5"], "Carry water to the front of the line."),
                B("sl-defy", "watch", ["sl-17-8", "sl-17-11"], "Look across the valley."),
                B("sl-loaves", "near david", ["sl-17-17", "sl-17-20"], "Go to the young man arriving with loaves and cheeses."),
            ],
            "marks": [
                M("sl-17-4", "Goliath, of Gath"),
                M("sl-17-5", "A spear like a weaver's beam"),
                M("sl-17-11", "They were dismayed, and greatly afraid"),
            ],
        },
        {
            "id": "sl-who", "title": "Who is this Philistine?",
            "intro": [D("sl-again", "The giant comes out again, as he does every morning and evening.")],
            "event": [
                R("sl-17-23", f"{SA} 17:23-25", "As David talked with his brethren, the champion came up and spake the same words, and David heard them. All the men of Israel fled from him and were sore afraid, and said the king would enrich the man who killed him."),
                S("sl-17-26", f"{SA} 17:26"),
                S("sl-17-32", f"{SA} 17:32"),
                R("sl-17-33", f"{SA} 17:33", "Saul said, thou art not able to go against this Philistine to fight with him, for thou art but a youth, and he a man of war from his youth."),
                R("sl-17-34", f"{SA} 17:34-36", "David said he kept his father's sheep, and when a lion and a bear came and took a lamb out of the flock, he went after it and delivered it out of its mouth. Both the lion and the bear he had slain, and this Philistine would be as one of them."),
                S("sl-17-37", f"{SA} 17:37"),
                R("sl-17-38", f"{SA} 17:38-39", "Saul armed David with his armour, an helmet of brass and a coat of mail, and David girded his sword and tried to go, but said, I cannot go with these, for I have not proved them. And he put them off."),
                S("sl-17-40", f"{SA} 17:40"),
            ],
            "beats": [
                B("sl-heard", "watch", ["sl-17-23", "sl-17-26"], "Watch the young man from Bethlehem."),
                B("sl-saul", "near saul", ["sl-17-32", "sl-17-33", "sl-17-34", "sl-17-37"], "Carry water to the king's tent."),
                B("sl-armour", "watch", ["sl-17-38"], "Watch David try on the armour."),
                B("sl-stones", "ask", ["sl-17-40"], ask=("What does David take instead of the armour?", [
                    opt("His staff, five smooth stones, and his sling", "sl-17-40"), opt("A sword and shield"), opt("A bow and arrows")])),
            ],
            "marks": [
                M("sl-17-26", "Defy the armies of the living God"),
                M("sl-17-34", "A lion, and a bear"),
                M("sl-17-37", "The LORD will deliver me"),
                M("sl-17-40", "Five smooth stones out of the brook"),
            ],
        },
        {
            "id": "sl-stone", "title": "The stone",
            "intro": [D("sl-brook", "David goes down to the brook and kneels. You are close enough to hear the stones click in his bag.")],
            "event": [
                R("sl-17-41", f"{SA} 17:41-44", "The Philistine came on and drew near, and when he looked about and saw David, he disdained him, for he was but a youth, and said, am I a dog, that thou comest to me with staves? He cursed David by his gods."),
                S("sl-17-45", f"{SA} 17:45"),
                R("sl-17-46", f"{SA} 17:46", "This day will the LORD deliver thee into mine hand, that all the earth may know that there is a God in Israel."),
                S("sl-17-47", f"{SA} 17:47"),
                S("sl-17-49", f"{SA} 17:49"),
                S("sl-17-50", f"{SA} 17:50"),
                R("sl-17-51", f"{SA} 17:51", "David ran and stood upon the Philistine, and when the Philistines saw their champion was dead, they fled."),
            ],
            "beats": [
                B("sl-near", "near brook", ["sl-17-41"], "Go down toward the brook behind David, but no farther."),
                B("sl-name", "ask", ["sl-17-45"], ask=("In whose name does David say he comes?", [
                    opt("In the name of the LORD of hosts", "sl-17-45"), opt("In the name of King Saul"), opt("In his father's name")])),
                B("sl-battle", "watch", ["sl-17-46", "sl-17-47"], "Watch from the brook."),
                B("sl-fell", "watch", ["sl-17-49", "sl-17-50", "sl-17-51"], "Watch."),
            ],
            "marks": [
                M("sl-17-45", "In the name of the LORD of hosts"),
                M("sl-17-47", "The battle is the LORD'S"),
                M("sl-17-50", "There was no sword in the hand of David"),
            ],
        },
    ],
    "retell": {
        "teller": "The old water carrier of Elah", "listener": "A child",
        "intro": [D("rt-sl", "The old water carrier keeps a smooth stone from the brook of Elah in his pocket. He tells it, and the child tells it back.")],
        "cards": [
            pick("c-sl-heart", "What does the LORD look on?", "Not the outward appearance.",
                 opt("The heart", "sl-16-7"), opt("The height"), opt("The family")),
            pick("c-sl-where", "Where was David when Samuel came?", "The youngest.",
                 opt("Keeping the sheep", "sl-16-11"), opt("In the king's court"), opt("At the battle")),
            pick("c-sl-armour", "Why did David put off Saul's armour?", "He had not tried it.",
                 opt("He said, I cannot go with these, for I have not proved them", "sl-17-38"), opt("It was too small"), opt("Saul took it back")),
            order("c-sl-order", "Put these in order.", "From Bethlehem to the brook.",
                  ("Samuel anoints David", "sl-16-13"), ("Goliath defies Israel", "sl-17-8"),
                  ("David brings loaves to his brothers", "sl-17-20"), ("He chooses five smooth stones", "sl-17-40"),
                  ("The stone sinks into his forehead", "sl-17-49")),
            pick("c-sl-battle", "What did David say the battle is?", "Whose battle.",
                 opt("The LORD'S", "sl-17-47"), opt("Saul's"), opt("Israel's alone")),
        ],
    },
}

saul = {"id": "saul", "kind": "person", "figure": "man", "x": 260, "y": 280}
soldiers = [{"id": f"s{i}", "kind": "person", "figure": "man", "x": 120 + i * 60, "y": 360} for i in range(8)]
goliath = {"id": "goliath", "kind": "person", "figure": "man", "x": 760, "y": 240, "size": 1.6}

look = {
    "player": "child",
    "spots": {"line": {"x": 400, "y": 380}, "brook": {"x": 420, "y": 460}},
    "scenes": {
        "sl-bethlehem": {"mode": "land", "biome": "pasture", "player": {"x": 300, "y": 480},
                         "props": [{"id": "altar", "kind": "altar", "x": 300, "y": 260}, {"id": "hill", "kind": "hilltop", "x": 800, "y": 300}],
                         "actors": [{"id": "samuel", "kind": "person", "figure": "man", "x": 320, "y": 300}]
                         + [{"id": f"son{i}", "kind": "person", "figure": "man", "x": 200 + i * 40, "y": 360} for i in range(7)]
                         + [{"id": "david", "kind": "person", "figure": "man", "x": 820, "y": 170, "carry": "staff"}],
                         "herd": [["lamb", 8]], "herdArea": {"x": 700, "y": 120, "w": 220, "h": 120}},
        "sl-elah": {"mode": "land", "biome": "pasture", "player": {"x": 200, "y": 520}, "river": {"y": 470, "width": 26},
                    "props": [{"id": "tent", "kind": "tent", "x": 200, "y": 230}, {"id": "hill2", "kind": "hilltop", "x": 780, "y": 280}],
                    "actors": soldiers + [saul, goliath]},
        "sl-who": {"mode": "land", "biome": "pasture", "player": {"x": 200, "y": 520}, "river": {"y": 470, "width": 26},
                   "props": [{"id": "tent", "kind": "tent", "x": 200, "y": 230}, {"id": "hill2", "kind": "hilltop", "x": 780, "y": 280}],
                   "actors": soldiers + [saul, goliath, {"id": "david", "kind": "person", "figure": "man", "x": 420, "y": 400}]},
        "sl-stone": {"mode": "land", "biome": "pasture", "player": {"x": 200, "y": 380}, "river": {"y": 470, "width": 26},
                     "props": [{"id": "hill2", "kind": "hilltop", "x": 780, "y": 280}],
                     "actors": soldiers + [goliath, {"id": "david", "kind": "person", "figure": "man", "x": 440, "y": 470, "carry": "sling"}]},
    },
    "cues": {
        "sl-16-6": {"set": {"son0": {"x": 300, "y": 330}}},
        "sl-16-12": {"set": {"david": {"x": 320, "y": 340}}},
        "sl-17-4": {"set": {"goliath": {"x": 640, "y": 380}}},
        "sl-17-11": {"set": {f"s{i}": {"y": 320} for i in range(8)},
                     "add": {"id": "david", "kind": "person", "figure": "man", "x": 80, "y": 520, "carry": "bread"}},
        "sl-17-20": {"set": {"david": {"x": 300, "y": 400}}},
        "sl-17-38": {"set": {"david": {"x": 300, "y": 320}}},
        "sl-17-41": {"set": {"goliath": {"x": 620, "y": 440}, "david": {"x": 520, "y": 470}}},
        "sl-17-49": {"set": {"goliath": {"x": 640, "y": 470, "pose": "lying"}}},
        "sl-17-51": {"set": {"s0": {"x": 700}}, "add": [{"id": f"ph{i}", "kind": "person", "figure": "man", "x": 780 + i * 30, "y": 300} for i in range(4)]},
    },
    "lineSounds": {"sl-17-49": "flaming_sword_whoosh"},
    "loops": {"land": [["soft_ambient_garden", 0.15]]},
    "intro": ["You are a child of Bethlehem, and later a water boy in Saul's camp. Carry water, run when you are sent, and watch the youngest son of Jesse."],
}

if __name__ == "__main__":
    build(chapter, look)
