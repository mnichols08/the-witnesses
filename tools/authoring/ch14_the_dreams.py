"""Chapter 14: The Dreams (Genesis 39, 40, 41:1-49, 41:53-57). A prison keeper's child in Egypt.

What happened in Potiphar's house reaches the prison as talk, and is
retold briefly. The child carries food in the prison and later stacks
grain in the storehouses. Genesis 41:50-52 is left for the codex.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

G = "Genesis"

chapter = {
    "id": "14-the-dreams", "number": 14, "title": "The Dreams", "witness": "A prison keeper's child in Egypt",
    "passages": [f"{G} 39:1-23", f"{G} 40:1-23", f"{G} 41:1-49", f"{G} 41:53-57"],
    "words": [
        W("מִצְרַיִם", "Mitzrayim", "Egypt", f"{G} 39:1"),
        W("פִּתְרֹנִים", "pitronim", "interpretations", f"{G} 40:8"),
        W("בָּר", "bar", "corn; grain", f"{G} 41:35"),
    ],
    "scenes": [
        {
            "id": "dr-prison", "title": "The prison",
            "intro": [
                D("dr-you", "You are the child of the keeper of the prison, where the king's prisoners are bound. You carry bread and water down the steps each day."),
                D("dr-talk", "A Hebrew slave from Potiphar's house is brought in. The guards tell his story at the gate, and this is how it goes."),
            ],
            "tasks": [T("t-dr-bread", "carry bread", "You set a loaf and a cup inside each door and step back.")],
            "event": [
                R("dr-39-1", f"{G} 39:1-6", "Joseph was brought down to Egypt and bought by Potiphar, captain of the guard. The LORD was with Joseph, and his master saw it, made him overseer over his house, and left all he had in Joseph's hand. Joseph was a goodly person, and well favoured."),
                R("dr-39-7", f"{G} 39:7-20", "His master's wife cast her eyes upon Joseph, and day by day he refused her, saying, how then can I do this great wickedness, and sin against God? One day she caught him by his garment, and he left it in her hand and fled. She showed the garment and accused him falsely, and his master put him into the prison, a place where the king's prisoners were bound."),
                S("dr-39-21", f"{G} 39:21"),
                S("dr-39-22", f"{G} 39:22"),
                R("dr-39-23", f"{G} 39:23", "The keeper of the prison did not look to anything under Joseph's hand, because the LORD was with him and made all he did to prosper."),
                R("dr-40-1", f"{G} 40:1-4", "The king's butler and his baker offended their lord, and Pharaoh put them in ward in the prison where Joseph was bound, and Joseph was charged with them."),
                R("dr-40-5", f"{G} 40:5-7", "They dreamed a dream both of them, each his own, in one night. Joseph came in the morning and saw that they were sad, and asked why they looked so sadly today."),
                S("dr-40-8", f"{G} 40:8"),
                R("dr-40-9", f"{G} 40:9-11", "The butler told of a vine with three branches that budded and brought forth ripe grapes, and he pressed them into Pharaoh's cup and gave it into his hand."),
                R("dr-40-12", f"{G} 40:12-15", "Joseph said the three branches are three days, and within three days Pharaoh would restore him to his place. He asked the butler to remember him and make mention of him to Pharaoh, for he was stolen away out of the land of the Hebrews and had done nothing to be put in the dungeon."),
                R("dr-40-16", f"{G} 40:16-19", "The baker told of three white baskets on his head, with bakemeats for Pharaoh in the uppermost, and the birds ate them out of the basket. Joseph said the three baskets are three days, and within three days Pharaoh would lift up his head from off him and hang him on a tree."),
                R("dr-40-20", f"{G} 40:20-22", "On the third day, Pharaoh's birthday, he made a feast. He restored the chief butler to his butlership, and he hanged the chief baker, as Joseph had interpreted."),
                S("dr-40-23", f"{G} 40:23"),
            ],
            "beats": [
                B("dr-story", "watch", ["dr-39-1", "dr-39-7"], "Listen to the guards at the gate."),
                B("dr-keeper", "near keeper", ["dr-39-21", "dr-39-22", "dr-39-23"], "Go to your father, the keeper."),
                B("dr-two", "watch", ["dr-40-1", "dr-40-5"], "Carry the morning bread to the new prisoners."),
                B("dr-belong", "ask", ["dr-40-8"], ask=("The two men have dreamed. What does Joseph say about interpretations?", [
                    opt("Do not interpretations belong to God?", "dr-40-8"), opt("Only wise men can read dreams"), opt("Dreams mean nothing")])),
                B("dr-vine", "near butler", ["dr-40-9", "dr-40-12"], "Take water to the butler."),
                B("dr-baskets", "near baker", ["dr-40-16"], "Take bread to the baker."),
                B("dr-third", "rest", ["dr-40-20", "dr-40-23"], "Three days go by."),
            ],
            "marks": [
                M("dr-39-21", "The LORD was with Joseph"),
                M("dr-40-8", "Do not interpretations belong to God?"),
                M("dr-40-12", "The three branches are three days"),
                M("dr-40-23", "Yet did not the chief butler remember Joseph"),
            ],
        },
        {
            "id": "dr-court", "title": "Pharaoh's dreams",
            "intro": [D("dr-years", "Two full years pass. Then one morning soldiers come running down the prison steps.")],
            "tasks": [T("t-dr-shave", "fetch water", "You bring a bowl of water and a razor, and hold the cloth.")],
            "event": [
                R("dr-41-1", f"{G} 41:1-7", "At the end of two full years Pharaoh dreamed he stood by the river, and out of it came seven kine well favoured and fatfleshed, and after them seven ill favoured and leanfleshed, and the lean ate up the fat. He slept and dreamed again: seven ears of corn came up on one stalk, rank and good, and after them seven thin ears, blasted with the east wind, and the thin ears devoured the good."),
                R("dr-41-8", f"{G} 41:8-13", "In the morning his spirit was troubled, and none of the magicians or wise men of Egypt could interpret. Then the chief butler said, I do remember my faults this day, and told of the young Hebrew in the prison who interpreted their dreams, and it was as he said."),
                S("dr-41-14", f"{G} 41:14"),
                R("dr-41-15", f"{G} 41:15", "Pharaoh said he had heard that Joseph could understand a dream to interpret it."),
                S("dr-41-16", f"{G} 41:16"),
                R("dr-41-17", f"{G} 41:17-24", "Pharaoh told both dreams, the seven fat kine and the seven lean, the seven good ears and the seven thin ears, and said none of the magicians could declare it."),
                R("dr-41-25", f"{G} 41:25-32", "Joseph said the dream of Pharaoh is one: God hath shewed Pharaoh what he is about to do. The seven good kine and the seven good ears are seven years of great plenty in all the land of Egypt, and after them shall arise seven years of famine, and the plenty shall be forgotten. It was doubled because the thing is established by God."),
                R("dr-41-33", f"{G} 41:33-36", "He said Pharaoh should look out a man discreet and wise and set him over Egypt, appoint officers to take up the fifth part of the land in the seven plenteous years, and lay up corn in the cities as a store against the seven years of famine."),
                R("dr-41-37", f"{G} 41:37-41", "The thing was good in Pharaoh's eyes, and he said, can we find such a one as this is, a man in whom the Spirit of God is? He set Joseph over all the land of Egypt, saying, only in the throne will I be greater than thou."),
                S("dr-41-42", f"{G} 41:42"),
                R("dr-41-43", f"{G} 41:43-45", "He made him ride in the second chariot, and they cried before him, bow the knee. Pharaoh called his name Zaphnathpaaneah, and gave him to wife Asenath the daughter of Potipherah priest of On."),
            ],
            "beats": [
                B("dr-pharaoh", "watch", ["dr-41-1", "dr-41-8"], "Watch the soldiers at the prison."),
                B("dr-shaved", "near joseph", ["dr-41-14"], "Help make Joseph ready."),
                B("dr-not-me", "ask", ["dr-41-15", "dr-41-16"], ask=("Pharaoh says Joseph can interpret. What does Joseph answer?", [
                    opt("It is not in me: God shall give Pharaoh an answer of peace", "dr-41-16"), opt("I am the wisest in Egypt"), opt("Tell me and I will try")])),
                B("dr-told", "watch", ["dr-41-17", "dr-41-25"], "Watch from the side of the court."),
                B("dr-plan", "ask", ["dr-41-33", "dr-41-37"], ask=("What should be done in the seven good years?", [
                    opt("Lay up corn in the cities against the famine", "dr-41-33"), opt("Feast and sell the corn abroad"), opt("Build a great tower")])),
                B("dr-ring", "watch", ["dr-41-42", "dr-41-43"], "Watch Pharaoh."),
            ],
            "marks": [
                M("dr-41-1", "Seven fat kine and seven lean"),
                M("dr-41-14", "Shaved himself, and changed his raiment"),
                M("dr-41-16", "It is not in me"),
                M("dr-41-25", "The dream of Pharaoh is one"),
                M("dr-41-42", "His ring, fine linen, and a gold chain"),
            ],
        },
        {
            "id": "dr-stores", "title": "As the sand of the sea",
            "intro": [D("dr-work", "You leave the prison for work in the storehouses. The grain comes in by the cartload.")],
            "tasks": [
                T("t-dr-stack", "stack grain", "You stack sacks against the wall until you can only just reach the top."),
                T("t-dr-tally", "tally", "You scratch a mark on a shard for every load, and run out of shard."),
            ],
            "event": [
                R("dr-41-46", f"{G} 41:46-48", "Joseph was thirty years old when he stood before Pharaoh, and went throughout all the land of Egypt. In the seven plenteous years the earth brought forth by handfuls, and he gathered up all the food and laid it up in the cities."),
                S("dr-41-49", f"{G} 41:49"),
                R("dr-41-53", f"{G} 41:53-54", "The seven years of plenteousness ended, and the seven years of dearth began to come, as Joseph had said. The dearth was in all lands, but in all the land of Egypt there was bread."),
                R("dr-41-55", f"{G} 41:55-56", "When the people cried to Pharaoh for bread, he said, go unto Joseph, what he saith to you, do. Joseph opened all the storehouses and sold unto the Egyptians."),
                S("dr-41-57", f"{G} 41:57"),
            ],
            "beats": [
                B("dr-plenty", "near storehouse", ["dr-41-46", "dr-41-49"], "Carry sacks into the storehouse."),
                B("dr-dearth", "watch", ["dr-41-53"], "Watch the fields."),
                B("dr-open", "ask", ["dr-41-55", "dr-41-57"], ask=("The people cry for bread. What does Pharaoh tell them?", [
                    opt("Go unto Joseph", "dr-41-55"), opt("Go to the priests of On"), opt("Go home and wait")])),
            ],
            "marks": [
                M("dr-41-49", "Corn as the sand of the sea"),
                M("dr-41-53", "The seven years of dearth"),
                M("dr-41-57", "All countries came into Egypt"),
            ],
        },
    ],
    "retell": {
        "teller": "The old keeper's child", "listener": "A child",
        "intro": [D("rt-dr", "The keeper's child, gray now, still knows the prison steps by heart. The listener tells it back.")],
        "cards": [
            pick("c-dr-butler", "What did the butler dream?", "Pharaoh's cup.",
                 opt("A vine with three branches", "dr-40-9"), opt("Three white baskets"), opt("Seven ears of corn")),
            pick("c-dr-forgot", "What did the chief butler do after he was restored?", "Two full years.",
                 opt("He did not remember Joseph", "dr-40-23"), opt("He went straight to Pharaoh about Joseph"), opt("He came back with gifts")),
            pick("c-dr-meaning", "What did the fat and lean kine mean?", "Plenty, then famine.",
                 opt("Seven years of plenty, then seven of famine", "dr-41-25"), opt("Seven good kings, then seven bad"), opt("A war in seven days")),
            order("c-dr-order", "Put these in order.", "Prison first, storehouses last.",
                  ("Joseph is put in the prison", "dr-39-7"), ("He interprets the butler's and baker's dreams", "dr-40-12"),
                  ("Pharaoh dreams of kine and ears of corn", "dr-41-1"), ("Pharaoh sets him over the land", "dr-41-37"),
                  ("He gathers corn as the sand of the sea", "dr-41-49")),
            pick("c-dr-gifts", "What did Pharaoh give Joseph?", "On his hand, on his body, about his neck.",
                 opt("His ring, vestures of fine linen, a gold chain", "dr-41-42"), opt("A crown and a sword"), opt("A coat of many colours")),
        ],
    },
}

look = {
    "player": "child",
    "spots": {"keeper": {"x": 300, "y": 360}, "butler": {"x": 600, "y": 360}, "baker": {"x": 760, "y": 360}, "storehouse": {"x": 480, "y": 330}},
    "scenes": {
        "dr-prison": {
            "mode": "land", "biome": "courtyard", "light": "evening", "player": {"x": 480, "y": 520},
            "props": [{"id": "cell1", "kind": "prison", "x": 600, "y": 300, "w": 140}, {"id": "cell2", "kind": "prison", "x": 780, "y": 300, "w": 140},
                      {"id": "lamp", "kind": "lamp", "x": 420, "y": 330, "stand": True}],
            "actors": [{"id": "keeper", "kind": "person", "figure": "man", "x": 300, "y": 340},
                       {"id": "guard", "kind": "person", "figure": "man", "x": 180, "y": 420}],
        },
        "dr-court": {
            "mode": "land", "biome": "courtyard", "player": {"x": 200, "y": 520},
            "props": [{"id": "palace", "kind": "palace", "x": 560, "y": 240, "w": 420}, {"id": "throne", "kind": "throne", "x": 560, "y": 330}],
            "actors": [{"id": "pharaoh", "kind": "person", "figure": "man", "x": 560, "y": 340},
                       {"id": "butler", "kind": "person", "figure": "man", "x": 700, "y": 380}]
            + [{"id": f"wise{i}", "kind": "person", "figure": "man", "x": 400 + i * 40, "y": 420} for i in range(4)],
        },
        "dr-stores": {
            "mode": "land", "biome": "grain", "player": {"x": 300, "y": 500},
            "props": [{"id": "store", "kind": "storehouse", "x": 480, "y": 300, "w": 260}, {"id": "store2", "kind": "storehouse", "x": 820, "y": 260, "w": 180},
                      {"id": "sacks", "kind": "grainheap", "x": 300, "y": 360, "sacks": True, "n": 6},
                      {"id": "cart", "kind": "cart", "x": 640, "y": 440, "load": True}],
            "actors": [{"id": "joseph", "kind": "person", "figure": "man", "x": 560, "y": 360}]
            + [{"id": f"w{i}", "kind": "person", "figure": "man", "x": 180 + i * 90, "y": 430, "carry": "sack"} for i in range(3)],
        },
    },
    "cues": {
        "dr-40-1": {"add": [{"id": "butler", "kind": "person", "figure": "man", "x": 600, "y": 350},
                            {"id": "baker", "kind": "person", "figure": "man", "x": 760, "y": 350},
                            {"id": "joseph", "kind": "person", "figure": "man", "x": 480, "y": 360}]},
        "dr-40-20": {"remove": ["butler", "baker"]},
        "dr-41-8": {"add": {"id": "joseph", "kind": "person", "figure": "man", "x": 240, "y": 470}},
        "dr-41-17": {"set": {"joseph": {"x": 560, "y": 400}}},
        "dr-41-43": {"props": {"id": "chariot", "kind": "chariot", "x": 300, "y": 450}},
        "dr-41-53": {"biome": "desert", "removeProps": ["cart"]},
        "dr-41-57": {"add": [{"id": f"buyer{i}", "kind": "person", "figure": "man" if i % 2 else "woman", "x": 900 - i * 60, "y": 500} for i in range(5)]},
    },
    "lineSounds": {"dr-41-16": "soft_light_burst"},
    "loops": {"land": [["soft_ambient_garden", 0.15]]},
    "intro": ["You are the child of the keeper of Pharaoh's prison. Carry bread and water, keep the lamps, and listen to the prisoners."],
}

if __name__ == "__main__":
    build(chapter, look)
