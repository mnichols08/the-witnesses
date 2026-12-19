"""Chapter 9: The Camels (Genesis 24). A camel handler in the servant's caravan.

The long speech in Genesis 24:34-49, where the servant tells Laban all
that happened, is retold in one line, since the player has just seen it.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

G = "Genesis"

chapter = {
    "id": "09-the-camels", "number": 9, "title": "The Camels", "witness": "A camel handler in a caravan",
    "passages": [f"{G} 24:1-67"],
    "words": [
        W("גְּמַלִּים", "gemalim", "camels", f"{G} 24:10"),
        W("חֶסֶד", "chesed", "kindness; steadfast love", f"{G} 24:12"),
        W("כַּד", "kad", "pitcher; a water jar", f"{G} 24:14"),
    ],
    "scenes": [
        {
            "id": "cm-oath", "title": "The oath",
            "intro": [D("cm-you", "You are the youngest camel handler in Abraham's house. Camels bite, and you have the marks to prove it.")],
            "tasks": [T("t-cm-pack", "pack gifts", "You wrap a bracelet in cloth and tuck it deep into a saddlebag.")],
            "event": [
                R("cm-24-1", f"{G} 24:1-4", "Abraham was old and well stricken in age, and the LORD had blessed him in all things. He told his eldest servant, who ruled over all he had, to put his hand under his thigh and swear by the LORD not to take a wife for Isaac from the daughters of the Canaanites, but to go to his own country and kindred and take one from there."),
                R("cm-24-5", f"{G} 24:5-9", "The servant asked what to do if the woman would not follow him. Abraham said not to bring his son back there, for the LORD would send his angel before him, and if she would not come, the servant would be clear of the oath. So the servant swore."),
                D("cm-load", "Ten camels kneel in a row. You go from one to the next with ropes and bags."),
                S("cm-24-10", f"{G} 24:10"),
            ],
            "beats": [
                B("cm-swear", "watch", ["cm-24-1", "cm-24-5"], "Watch Abraham and his eldest servant."),
                B("cm-camels", "near camels", ["cm-load"], "Go to the camels and load them."),
                B("cm-ten", "ask", ["cm-24-10"], ask=("How many camels does the servant take?", [
                    opt("Ten", "cm-24-10"), opt("Two"), opt("Forty")])),
            ],
            "marks": [
                M("cm-24-1", "Not of the daughters of the Canaanites"),
                M("cm-24-10", "Ten camels"),
            ],
        },
        {
            "id": "cm-well", "title": "At the well",
            "intro": [D("cm-arrive", "After many days you reach a city in Mesopotamia. The camels smell water before you see it.")],
            "tasks": [T("t-cm-kneel", "kneel camels", "You tap a camel's knee with your stick and it folds down, groaning.")],
            "event": [
                S("cm-24-11", f"{G} 24:11"),
                R("cm-24-12", f"{G} 24:12-13", "The servant prayed to the LORD God of his master Abraham to send him good speed that day and shew kindness to his master, for he stood by the well and the daughters of the city came out to draw water."),
                S("cm-24-14", f"{G} 24:14"),
                S("cm-24-15", f"{G} 24:15"),
                R("cm-24-16", f"{G} 24:16", "She was very fair to look upon. She went down to the well, filled her pitcher, and came up."),
                S("cm-24-17", f"{G} 24:17"),
                S("cm-24-18", f"{G} 24:18"),
                S("cm-24-19", f"{G} 24:19"),
                D("cm-thirsty", "Ten camels drink a great deal. You run to help her, and she does not stop."),
                S("cm-24-20", f"{G} 24:20"),
                R("cm-24-21", f"{G} 24:21-25", "The man watched her in silence. When the camels had done drinking he gave her a golden earring and two bracelets, and asked whose daughter she was and if there was room to lodge. She said she was the daughter of Bethuel the son of Nahor, and that they had straw and provender enough, and room to lodge in."),
                R("cm-24-26", f"{G} 24:26-27", "The man bowed his head and worshipped the LORD, and blessed the God of his master Abraham, who had not left his master destitute of his mercy and his truth, and had led him to the house of his master's brethren."),
            ],
            "beats": [
                B("cm-evening", "watch", ["cm-24-11", "cm-24-12"], "Watch the servant by the well."),
                B("cm-sign", "ask", ["cm-24-14"], ask=("What sign does the servant ask for?", [
                    opt("That she offers to water his camels too", "cm-24-14"), opt("That she is the tallest at the well"), opt("That she brings him bread")])),
                B("cm-rebekah", "watch", ["cm-24-15", "cm-24-16", "cm-24-17", "cm-24-18", "cm-24-19"], "Watch the woman with the pitcher."),
                B("cm-water", "near trough", ["cm-thirsty", "cm-24-20"], "Help water the camels at the trough."),
                B("cm-gifts", "watch", ["cm-24-21", "cm-24-26"], "Watch the servant."),
            ],
            "marks": [
                M("cm-24-11", "The time that women go out to draw water"),
                M("cm-24-14", "I will give thy camels drink also"),
                M("cm-24-15", "Rebekah, with her pitcher upon her shoulder"),
                M("cm-24-20", "Drew for all his camels"),
            ],
        },
        {
            "id": "cm-house", "title": "Laban's house",
            "intro": [D("cm-gate", "You lead the camels through the gate to a house with a wide yard.")],
            "tasks": [T("t-cm-straw", "spread straw", "You spread straw for the camels and pour out their feed.")],
            "event": [
                R("cm-24-28", f"{G} 24:28-31", "The damsel ran and told her mother's house. Her brother Laban saw the earring and bracelets and ran out to the man at the well, and said, come in, thou blessed of the LORD, for I have prepared the house, and room for the camels."),
                R("cm-24-32", f"{G} 24:32-33", "The camels were ungirded and given straw and provender, and water was brought to wash the men's feet. Food was set before the servant, but he would not eat until he had told his errand."),
                R("cm-24-34", f"{G} 24:34-49", "He told them everything: that he was Abraham's servant, how the LORD had blessed his master, the oath, the prayer at the well, and how Rebekah had done all he had asked. He asked them to tell him if they would deal kindly and truly with his master."),
                S("cm-24-50", f"{G} 24:50"),
                R("cm-24-51", f"{G} 24:51-53", "They said, take her and go. The servant bowed himself to the earth before the LORD, and brought out jewels of silver and gold and raiment for Rebekah, and precious things for her brother and her mother."),
                R("cm-24-54", f"{G} 24:54-56", "They ate and drank and stayed the night. In the morning he asked to be sent away to his master. Her brother and mother asked that she stay a few days, at the least ten, but he asked them not to hinder him."),
                R("cm-24-57", f"{G} 24:57", "They said they would call the damsel and ask her."),
                S("cm-24-58", f"{G} 24:58"),
                R("cm-24-59", f"{G} 24:59-61", "They sent away Rebekah and her nurse with Abraham's servant and his men, and blessed her: be thou the mother of thousands of millions. Rebekah and her damsels rode upon the camels and followed the man."),
            ],
            "beats": [
                B("cm-welcome", "near laban", ["cm-24-28"], "Go to the man running out to meet you."),
                B("cm-feed", "watch", ["cm-24-32", "cm-24-34"], "Watch inside the yard."),
                B("cm-answer", "watch", ["cm-24-50", "cm-24-51"], "Listen to the family."),
                B("cm-morning", "rest", ["cm-24-54", "cm-24-57"], "Sleep in the yard with the camels."),
                B("cm-willgo", "ask", ["cm-24-58", "cm-24-59"], ask=("Rebekah is asked, wilt thou go with this man? What does she say?", [
                    opt("I will go", "cm-24-58"), opt("Wait ten days"), opt("Let my brother decide")])),
            ],
            "marks": [
                M("cm-24-50", "The thing proceedeth from the LORD"),
                M("cm-24-58", "I will go"),
                M("cm-24-59", "The mother of thousands of millions"),
            ],
        },
        {
            "id": "cm-field", "title": "The field at evening",
            "intro": [D("cm-home", "The road home is long. Rebekah rides on the camel you lead, and asks you its name.")],
            "event": [
                R("cm-24-62", f"{G} 24:62", "Isaac came from the way of the well Lahairoi, for he dwelt in the south country."),
                S("cm-24-63", f"{G} 24:63"),
                R("cm-24-64", f"{G} 24:64-65", "Rebekah lifted up her eyes, saw Isaac, and lighted off the camel. She asked the servant who the man was walking in the field to meet them. He said it was his master, and she took a vail and covered herself."),
                D("cm-kneel", "You bring the camel to its knees so she can step down."),
                R("cm-24-66", f"{G} 24:66", "The servant told Isaac all things that he had done."),
                S("cm-24-67", f"{G} 24:67"),
            ],
            "beats": [
                B("cm-meditate", "watch", ["cm-24-62", "cm-24-63", "cm-24-64"], "Watch the field ahead."),
                B("cm-down", "near rebekah", ["cm-kneel"], "Kneel the camel so Rebekah can step down."),
                B("cm-loved", "ask", ["cm-24-66", "cm-24-67"], ask=("Isaac took Rebekah as his wife. What does the text say next?", [
                    opt("He loved her, and was comforted after his mother's death", "cm-24-67"), opt("They left for Egypt"), opt("He built a city")])),
            ],
            "marks": [
                M("cm-24-63", "To meditate in the field at the eventide"),
                M("cm-24-67", "He loved her"),
            ],
        },
    ],
    "retell": {
        "teller": "The old camel handler", "listener": "A child",
        "intro": [D("rt-cm", "The camel handler tells of the ten camels and the woman at the well. The child tells it back.")],
        "cards": [
            pick("c-cm-sign", "What sign did the servant ask for at the well?", "Think of the camels.",
                 opt("A damsel who would offer to water his camels too", "cm-24-14"), opt("A star over the well"), opt("A man who would show him the way")),
            pick("c-cm-who", "Whose daughter was Rebekah?", "The son of Nahor.",
                 opt("Bethuel's", "cm-24-15"), opt("Laban's"), opt("Abimelech's")),
            order("c-cm-order", "Put these in order.", "From Abraham's tent to the field at evening.",
                  ("The servant swears to Abraham", "cm-24-5"), ("Ten camels set out", "cm-24-10"),
                  ("Rebekah waters all the camels", "cm-24-20"), ("Laban and Bethuel say the thing is from the LORD", "cm-24-50"),
                  ("Isaac meets them in the field", "cm-24-63")),
            pick("c-cm-answer", "What did Rebekah say when asked to go?", "Three words.",
                 opt("I will go", "cm-24-58"), opt("Not yet"), opt("Ask my mother")),
            pick("c-cm-end", "How does the story end?", "In Sarah's tent.",
                 opt("Isaac loved Rebekah and was comforted after his mother's death", "cm-24-67"),
                 opt("Rebekah went home to her brother"), opt("The servant became the heir")),
        ],
    },
}

camels = [{"id": f"camel{i}", "kind": "beast", "beast": "camel", "x": 560 + (i % 5) * 70, "y": 420 + (i // 5) * 60, "load": i % 2 == 0} for i in range(10)]

look = {
    "player": "child",
    "spots": {"camels": {"x": 700, "y": 450}, "trough": {"x": 380, "y": 400}},
    "scenes": {
        "cm-oath": {
            "mode": "land", "biome": "dry", "player": {"x": 480, "y": 520},
            "props": [{"id": "tent", "kind": "tent", "x": 260, "y": 220}, {"id": "tent2", "kind": "tent", "x": 140, "y": 270}] + camels,
            "actors": [{"id": "abraham", "kind": "person", "figure": "man", "x": 300, "y": 300},
                       {"id": "steward", "kind": "person", "figure": "man", "x": 350, "y": 310}],
        },
        "cm-well": {
            "mode": "land", "biome": "city", "light": "evening", "player": {"x": 700, "y": 520},
            "props": [{"id": "well", "kind": "well", "x": 300, "y": 380}, {"id": "trough", "kind": "jars", "x": 380, "y": 420, "n": 5},
                      {"id": "wall", "kind": "wall", "x": 480, "y": 110, "w": 960, "h": 70, "gate": True}] + camels,
            "actors": [{"id": "steward", "kind": "person", "figure": "man", "x": 360, "y": 360}],
        },
        "cm-house": {
            "mode": "land", "biome": "courtyard", "player": {"x": 700, "y": 520},
            "props": [{"id": "house", "kind": "stonehouse", "x": 300, "y": 220, "w": 200, "lit": True}] + [{**c, "y": c["y"] + 20} for c in camels[:6]],
            "actors": [{"id": "steward", "kind": "person", "figure": "man", "x": 420, "y": 330},
                       {"id": "laban", "kind": "person", "figure": "man", "x": 260, "y": 280},
                       {"id": "rebekah", "kind": "person", "figure": "woman", "x": 330, "y": 270},
                       {"id": "bethuel", "kind": "person", "figure": "man", "x": 210, "y": 260}],
        },
        "cm-field": {
            "mode": "land", "biome": "pasture", "light": "evening", "player": {"x": 900, "y": 540},
            "props": [{"id": "tent", "kind": "tent", "x": 140, "y": 220}, {"id": "camel-r", "kind": "beast", "beast": "camel", "x": 720, "y": 430}],
            "actors": [{"id": "rebekah", "kind": "person", "figure": "woman", "x": 700, "y": 440},
                       {"id": "steward", "kind": "person", "figure": "man", "x": 760, "y": 410},
                       {"id": "isaac", "kind": "person", "figure": "man", "x": 260, "y": 320}],
        },
    },
    "cues": {
        "cm-24-15": {"add": {"id": "rebekah", "kind": "person", "figure": "woman", "x": 200, "y": 300, "carry": "jar"}},
        "cm-24-16": {"set": {"rebekah": {"x": 270, "y": 380}}},
        "cm-24-17": {"set": {"steward": {"x": 300, "y": 400}}},
        "cm-24-20": {"set": {"rebekah": {"x": 400, "y": 410}}},
        "cm-24-28": {"set": {"laban": {"x": 560, "y": 430}, "rebekah": {"x": 300, "y": 260}}},
        "cm-24-59": {"set": {"rebekah": {"x": 1020, "y": 480}, "steward": {"x": 1020, "y": 440}}},
        "cm-24-63": {"set": {"isaac": {"x": 480, "y": 380}}},
        "cm-24-66": {"set": {"steward": {"x": 500, "y": 380}}},
        "cm-24-67": {"set": {"isaac": {"x": 160, "y": 260}, "rebekah": {"x": 190, "y": 270}}},
    },
    "lineSounds": {"cm-24-20": "gentle_river", "cm-24-12": "soft_wind_over_waters"},
    "loops": {"land": [["soft_ambient_garden", 0.2]]},
    "intro": ["You are the youngest camel handler on a long journey for Abraham. Load ten camels, water them at the well, and see who comes out to draw water."],
}

if __name__ == "__main__":
    build(chapter, look)
