"""Chapter 15: The Grain (Genesis 42-50, in parts). A worker in Joseph's grain house.

Genesis 45:1 sends every man out before Joseph makes himself known, so the
worker hears the weeping through the door (45:2). Jacob's blessings in
Genesis 49:3-27 are summed up in one retelling and left for the codex.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

G = "Genesis"

chapter = {
    "id": "15-the-grain", "number": 15, "title": "The Grain", "witness": "A grain-house worker",
    "passages": [f"{G} 42:1-8", f"{G} 42:18-25", f"{G} 44:1-13", f"{G} 45:1-15", f"{G} 45:25-28",
                 f"{G} 46:28-30", f"{G} 49:28-33", f"{G} 50:15-26"],
    "words": [
        W("גָּבִיעַ", "gavia", "cup; a goblet", f"{G} 44:2"),
        W("אֲנִי יוֹסֵף", "ani Yosef", "I am Joseph", f"{G} 45:3"),
        W("עַצְמוֹת", "atzmot", "bones", f"{G} 50:25"),
    ],
    "scenes": [
        {
            "id": "gn-first", "title": "Ten brothers",
            "intro": [D("gn-you", "You work in the grain house in Egypt, measuring corn for buyers from every country. You know the sound of many languages.")],
            "tasks": [
                T("t-gn-measure", "measure grain", "You fill the measure, level it with a stick, and tip it into the sack."),
                T("t-gn-load", "load sacks", "You heave a full sack onto a donkey's back and tie it down."),
            ],
            "event": [
                R("gn-42-1", f"{G} 42:1-5", "When Jacob saw there was corn in Egypt, he sent ten of Joseph's brethren down to buy, but Benjamin he kept at home, lest mischief befall him. The sons of Israel came to buy among those that came, for the famine was in the land of Canaan."),
                S("gn-42-6", f"{G} 42:6"),
                R("gn-42-7", f"{G} 42:7", "Joseph saw his brethren and knew them, but made himself strange to them and spake roughly, and asked where they came from. From the land of Canaan, to buy food, they said."),
                S("gn-42-8", f"{G} 42:8"),
                R("gn-42-18", f"{G} 42:18-20", "On the third day Joseph said, this do, and live, for I fear God: let one of you be bound in prison, and the rest carry corn home, and bring your youngest brother to me."),
                S("gn-42-21", f"{G} 42:21"),
                R("gn-42-22", f"{G} 42:22-23", "Reuben said, spake I not unto you, saying, do not sin against the child? They did not know that Joseph understood them, for he spoke to them by an interpreter."),
                S("gn-42-24", f"{G} 42:24"),
                R("gn-42-25", f"{G} 42:25", "Joseph commanded that their sacks be filled with corn, every man's money restored into his sack, and provision given them for the way."),
            ],
            "beats": [
                B("gn-come", "watch", ["gn-42-1", "gn-42-6"], "Watch the line of buyers."),
                B("gn-rough", "near brothers", ["gn-42-7", "gn-42-8"], "Bring the measure to the ten brothers."),
                B("gn-test", "watch", ["gn-42-18", "gn-42-21", "gn-42-22"], "Watch them talk among themselves."),
                B("gn-simeon", "ask", ["gn-42-24"], ask=("Which brother is bound before their eyes?", [
                    opt("Simeon", "gn-42-24"), opt("Reuben"), opt("Judah")])),
                B("gn-money", "near sacks", ["gn-42-25"], "Fill their sacks."),
            ],
            "marks": [
                M("gn-42-6", "Bowed down themselves with their faces to the earth"),
                M("gn-42-8", "But they knew not him"),
                M("gn-42-21", "We are verily guilty concerning our brother"),
                M("gn-42-25", "Every man's money into his sack"),
            ],
        },
        {
            "id": "gn-cup", "title": "The silver cup",
            "intro": [D("gn-again", "Months later the brothers are back, and with them a youngest brother. That night the steward gives you strange orders.")],
            "tasks": [T("t-gn-tie", "tie sacks", "You knot the neck of a sack and set it with the others in a row.")],
            "event": [
                R("gn-44-1", f"{G} 44:1-2", "Joseph commanded the steward of his house to fill the men's sacks with food as much as they could carry, to put every man's money in his sack's mouth, and to put his silver cup in the sack's mouth of the youngest, with his corn money."),
                D("gn-hidden", "You hold the sack open while the steward slides the cup inside. You do not ask why."),
                R("gn-44-3", f"{G} 44:3-5", "As soon as it was light the men were sent away with their asses. When they were not yet far off, Joseph sent his steward after them, to ask why they had rewarded evil for good."),
                R("gn-44-6", f"{G} 44:6-11", "The steward overtook them and spoke these words. They said God forbid, and that whoever was found with the cup should die and the rest be bondmen. The steward said only the one who had it would be his servant. Every man took down his sack and opened it."),
                S("gn-44-12", f"{G} 44:12"),
                S("gn-44-13", f"{G} 44:13"),
            ],
            "beats": [
                B("gn-orders", "watch", ["gn-44-1"], "Listen to the steward."),
                B("gn-pack", "near sacks", ["gn-hidden"], "Go to the youngest brother's sack."),
                B("gn-chase", "near road", ["gn-44-3", "gn-44-6"], "Run after the steward on the road."),
                B("gn-found", "ask", ["gn-44-12", "gn-44-13"], ask=("In whose sack is the cup found?", [
                    opt("Benjamin's", "gn-44-12"), opt("Reuben's"), opt("Simeon's")])),
            ],
            "marks": [
                M("gn-44-1", "My cup, the silver cup"),
                M("gn-44-12", "The cup was found in Benjamin's sack"),
                M("gn-44-13", "They rent their clothes"),
            ],
        },
        {
            "id": "gn-reveal", "title": "Through the door",
            "intro": [D("gn-house", "The brothers are brought back to Joseph's house. Judah begs for Benjamin. Then Joseph shouts for the room to be cleared.")],
            "event": [
                S("gn-45-1", f"{G} 45:1"),
                D("gn-out", "You go out with the others. The door shuts behind you."),
                R("gn-45-2", f"{G} 45:2", "He wept aloud, and the Egyptians and the house of Pharaoh heard."),
                S("gn-45-3", f"{G} 45:3"),
                S("gn-45-4", f"{G} 45:4"),
                R("gn-45-5", f"{G} 45:5-8", "He told them not to be grieved or angry with themselves that they sold him, for God did send him before them to preserve life. Two years of famine had passed and five more were to come. So it was not they that sent him there, but God, who had made him a father to Pharaoh and ruler throughout all Egypt."),
                R("gn-45-9", f"{G} 45:9-13", "He told them to hurry to his father and say, God hath made me lord of all Egypt, come down unto me, tarry not, and dwell in the land of Goshen, near me, with all thou hast, and I will nourish thee."),
                S("gn-45-14", f"{G} 45:14"),
                R("gn-45-15", f"{G} 45:15", "He kissed all his brethren and wept upon them, and after that his brethren talked with him."),
            ],
            "beats": [
                B("gn-clear", "watch", ["gn-45-1"], "Watch Joseph."),
                B("gn-door", "near door", ["gn-out", "gn-45-2"], "Go out the door with the servants."),
                B("gn-iam", "ask", ["gn-45-3", "gn-45-4"], ask=("Through the door you hear Joseph speak. What does he say?", [
                    opt("I am Joseph; doth my father yet live?", "gn-45-3"), opt("Take your brother and go"), opt("You are all spies")])),
                B("gn-sent", "watch", ["gn-45-5", "gn-45-9", "gn-45-14", "gn-45-15"], "Stay by the door and listen."),
            ],
            "marks": [
                M("gn-45-1", "Joseph made himself known"),
                M("gn-45-3", "I am Joseph"),
                M("gn-45-5", "God did send me before you to preserve life"),
                M("gn-45-14", "He fell upon his brother Benjamin's neck"),
            ],
        },
        {
            "id": "gn-goshen", "title": "Wagons to Canaan",
            "intro": [D("gn-wagons", "Pharaoh sends wagons to fetch the family. You drive one of them, all the way up to Canaan and back.")],
            "tasks": [T("t-gn-drive", "drive", "You click your tongue and the oxen lean into the yoke.")],
            "event": [
                R("gn-45-25", f"{G} 45:25-26", "They went up out of Egypt into Canaan to Jacob their father, and told him, Joseph is yet alive, and he is governor over all the land of Egypt. Jacob's heart fainted, for he believed them not."),
                R("gn-45-27", f"{G} 45:27", "They told him all the words of Joseph, and when he saw the wagons Joseph had sent to carry him, the spirit of Jacob their father revived."),
                S("gn-45-28", f"{G} 45:28"),
                D("gn-road", "The long road back down to Egypt. An old man rides in your wagon, looking ahead the whole way."),
                R("gn-46-28", f"{G} 46:28-29", "Judah was sent before to direct the way to Goshen. Joseph made ready his chariot and went up to meet Israel his father, and fell on his neck, and wept on his neck a good while."),
                S("gn-46-30", f"{G} 46:30"),
            ],
            "beats": [
                B("gn-alive", "near jacob", ["gn-45-25", "gn-45-27"], "Drive the wagon to Jacob's tent."),
                B("gn-enough", "ask", ["gn-45-28"], ask=("When Jacob sees the wagons, what does he say?", [
                    opt("It is enough; Joseph my son is yet alive", "gn-45-28"), opt("I am too old to travel"), opt("This is a trick")])),
                B("gn-down", "near goshen", ["gn-road", "gn-46-28", "gn-46-30"], "Drive the wagon down to Goshen."),
            ],
            "marks": [
                M("gn-45-27", "When he saw the wagons"),
                M("gn-45-28", "I will go and see him before I die"),
                M("gn-46-30", "Now let me die, since I have seen thy face"),
            ],
        },
        {
            "id": "gn-last", "title": "The last request",
            "intro": [D("gn-old", "Seventeen years in Goshen. You are not young anymore either.")],
            "event": [
                R("gn-49-28", f"{G} 49:28", "These are the twelve tribes of Israel. Jacob blessed his sons, every one according to his blessing."),
                R("gn-49-29", f"{G} 49:29-32", "He charged them to bury him with his fathers in the cave in the field of Machpelah, before Mamre, which Abraham bought, where Abraham and Sarah, Isaac and Rebekah were buried, and where he buried Leah."),
                R("gn-49-33", f"{G} 49:33", "When Jacob had made an end of commanding his sons, he gathered up his feet into the bed, and yielded up the ghost, and was gathered unto his people."),
                R("gn-50-15", f"{G} 50:15-18", "After their father was dead, Joseph's brethren were afraid he would hate them and requite them the evil they did. They sent word asking him to forgive, and came and fell down before his face, and said, behold, we be thy servants."),
                S("gn-50-19", f"{G} 50:19"),
                S("gn-50-20", f"{G} 50:20"),
                R("gn-50-21", f"{G} 50:21", "He told them not to fear, for he would nourish them and their little ones, and he comforted them and spake kindly unto them."),
                R("gn-50-22", f"{G} 50:22-24", "Joseph dwelt in Egypt, he and his father's house, and lived an hundred and ten years. He told his brethren that he would die, and that God would surely visit them and bring them out of this land unto the land he sware to Abraham, Isaac and Jacob."),
                S("gn-50-25", f"{G} 50:25"),
                S("gn-50-26", f"{G} 50:26"),
            ],
            "beats": [
                B("gn-blessed", "watch", ["gn-49-28", "gn-49-29", "gn-49-33"], "Stand at the edge of the gathered family."),
                B("gn-afraid", "watch", ["gn-50-15"], "Watch the brothers."),
                B("gn-meant", "ask", ["gn-50-19", "gn-50-20", "gn-50-21"], ask=("Joseph says the brothers thought evil against him. What does he say God meant?", [
                    opt("God meant it unto good, to save much people alive", "gn-50-20"), opt("God meant to punish them"), opt("God did not see it")])),
                B("gn-bones", "near joseph", ["gn-50-22", "gn-50-25", "gn-50-26"], "Go to Joseph in his old age."),
            ],
            "marks": [
                M("gn-49-29", "The cave in the field of Machpelah"),
                M("gn-50-19", "Am I in the place of God?"),
                M("gn-50-20", "God meant it unto good"),
                M("gn-50-25", "Ye shall carry up my bones from hence"),
            ],
        },
    ],
    "retell": {
        "teller": "The old grain-house worker", "listener": "A child",
        "intro": [D("rt-gn", "The grain-house worker, very old, still levels every measure with a stick. The child tells the story back.")],
        "cards": [
            pick("c-gn-knew", "When the brothers came to buy corn, who knew whom?", "One knew, the others did not.",
                 opt("Joseph knew them, but they knew not him", "gn-42-8"), opt("They knew him at once"), opt("Neither knew the other")),
            pick("c-gn-cup", "Where was the silver cup found?", "The youngest.",
                 opt("In Benjamin's sack", "gn-44-12"), opt("In Joseph's chariot"), opt("Under the grain house floor")),
            pick("c-gn-iam", "What did Joseph say when the room was cleared?", "Three words, then a question.",
                 opt("I am Joseph; doth my father yet live?", "gn-45-3"), opt("You are free to go"), opt("I forgive you all")),
            order("c-gn-order", "Put these in order.", "From the first visit to the bones.",
                  ("Ten brothers bow before Joseph", "gn-42-6"), ("The cup is found in Benjamin's sack", "gn-44-12"),
                  ("Joseph makes himself known", "gn-45-3"), ("Jacob sees the wagons and revives", "gn-45-27"),
                  ("Joseph asks that his bones be carried up", "gn-50-25")),
            pick("c-gn-end", "What did Joseph ask at the very end?", "When God visits you.",
                 opt("Carry up my bones from hence", "gn-50-25"), opt("Bury me beside Pharaoh"), opt("Make my sons kings")),
        ],
    },
}

brothers = [{"id": f"br{i}", "kind": "person", "figure": "man", "x": 600 + (i % 5) * 50, "y": 400 + (i // 5) * 40} for i in range(10)]

look = {
    "player": "child",
    "spots": {"brothers": {"x": 640, "y": 420}, "sacks": {"x": 300, "y": 380}, "road": {"x": 880, "y": 480},
              "door": {"x": 480, "y": 330}, "goshen": {"x": 120, "y": 480}},
    "scenes": {
        "gn-first": {
            "mode": "land", "biome": "courtyard", "player": {"x": 300, "y": 500},
            "props": [{"id": "store", "kind": "storehouse", "x": 300, "y": 260, "w": 240}, {"id": "sacks", "kind": "grainheap", "x": 300, "y": 360, "sacks": True, "n": 6},
                      {"id": "throne", "kind": "throne", "x": 760, "y": 280}],
            "actors": [{"id": "joseph", "kind": "person", "figure": "man", "x": 760, "y": 300}],
            "herd": [["donkey", 4]], "herdArea": {"x": 120, "y": 440, "w": 300, "h": 100},
        },
        "gn-cup": {
            "mode": "land", "biome": "courtyard", "light": "night", "player": {"x": 300, "y": 500},
            "props": [{"id": "store", "kind": "storehouse", "x": 300, "y": 260, "w": 240}, {"id": "sacks", "kind": "grainheap", "x": 300, "y": 360, "sacks": True, "n": 9}],
            "actors": [{"id": "steward", "kind": "person", "figure": "man", "x": 360, "y": 380}] + brothers + [{"id": "benjamin", "kind": "person", "figure": "man", "x": 560, "y": 470}],
        },
        "gn-reveal": {
            "mode": "land", "biome": "courtyard", "player": {"x": 480, "y": 420},
            "props": [{"id": "house", "kind": "palace", "x": 480, "y": 280, "w": 380}],
            "actors": [{"id": "joseph", "kind": "person", "figure": "man", "x": 480, "y": 380}] + [{**b, "x": b["x"] - 260, "y": b["y"] + 30} for b in brothers]
            + [{"id": f"eg{i}", "kind": "person", "figure": "man", "x": 200 + i * 140, "y": 360} for i in range(4)],
        },
        "gn-goshen": {
            "mode": "land", "biome": "dry", "player": {"x": 860, "y": 500},
            "props": [{"id": "tent", "kind": "tent", "x": 300, "y": 230}, {"id": "wagon", "kind": "cart", "x": 820, "y": 470, "load": True},
                      {"id": "wagon2", "kind": "cart", "x": 720, "y": 500}],
            "actors": [{"id": "jacob", "kind": "person", "figure": "man", "x": 320, "y": 290}] + brothers[:4],
        },
        "gn-last": {
            "mode": "land", "biome": "riverbank", "riverY": 500, "light": "evening", "player": {"x": 160, "y": 420},
            "props": [{"id": "house", "kind": "stonehouse", "x": 480, "y": 240, "w": 180, "lit": True}, {"id": "palm", "kind": "palm", "x": 760, "y": 300}],
            "actors": [{"id": "jacob", "kind": "person", "figure": "man", "x": 480, "y": 300}] + [{**b, "x": 300 + (int(b["id"][2:]) % 5) * 80, "y": 360 + (int(b["id"][2:]) // 5) * 40} for b in brothers]
            + [{"id": "joseph", "kind": "person", "figure": "man", "x": 560, "y": 310}],
        },
    },
    "cues": {
        "gn-42-1": {"add": brothers},
        "gn-42-6": {"set": {f"br{i}": {"y": 360 + (i // 5) * 30} for i in range(10)}},
        "gn-42-24": {"remove": ["br1"]},
        "gn-42-25": {"set": {f"br{i}": {"x": 1020} for i in range(10)}},
        "gn-44-3": {"light": "evening", "set": {**{f"br{i}": {"x": 900 + i * 4, "y": 470} for i in range(10)}, "benjamin": {"x": 920, "y": 500}}},
        "gn-44-6": {"set": {"steward": {"x": 860, "y": 460}}},
        "gn-out": {"remove": [f"eg{i}" for i in range(4)]},
        "gn-45-2": {"set": {"joseph": {"x": 480, "y": 300}}, "effects": {"dim": 0.2}},
        "gn-45-25": {"set": {"br0": {"x": 360, "y": 300}}},
        "gn-45-28": {"set": {"jacob": {"x": 800, "y": 460}}},
        "gn-road": {"biome": "desert", "set": {"jacob": {"x": 140, "y": 470}}},
        "gn-46-28": {"add": {"id": "joseph", "kind": "person", "figure": "man", "x": 100, "y": 440}, "props": {"id": "chariot", "kind": "chariot", "x": 60, "y": 470}},
        "gn-49-33": {"remove": ["jacob"], "effects": {"dim": 0.2}},
        "gn-50-26": {"light": "night"},
    },
    "lineSounds": {"gn-45-2": "soft_wind_over_waters"},
    "loops": {"land": [["soft_ambient_garden", 0.15]]},
    "intro": ["You work in Joseph's grain house in Egypt. Measure the corn, fill the sacks, and watch the buyers who come from Canaan."],
}

if __name__ == "__main__":
    build(chapter, look)
