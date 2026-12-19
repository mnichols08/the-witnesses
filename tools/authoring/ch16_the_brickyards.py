"""Chapter 16: The Brickyards (Exodus 1:8-14, 1:22, 2:1-10, 2:23-25, 3:1-14, 4:29-31).
A child in the brickyards of Goshen.

The bush in Midian is far from Goshen, so the child hears of it when
Aaron tells the elders all the words (Exodus 4:30). The basket on the
river is watched from the reeds.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

E = "Exodus"

chapter = {
    "id": "16-the-brickyards", "number": 16, "title": "The Brickyards", "witness": "A child in the brickyards of Goshen",
    "passages": [f"{E} 1:8-14", f"{E} 1:22", f"{E} 2:1-10", f"{E} 2:23-25", f"{E} 3:1-14", f"{E} 4:29-31"],
    "words": [
        W("מֹשֶׁה", "Moshe", "Moses; the text ties it to drawing out of the water", f"{E} 2:10"),
        W("סְנֶה", "seneh", "bush; a thorn bush", f"{E} 3:2"),
        W("אֶהְיֶה אֲשֶׁר אֶהְיֶה", "Ehyeh asher ehyeh", "I AM THAT I AM; also read as I will be what I will be", f"{E} 3:14"),
    ],
    "scenes": [
        {
            "id": "bk-yards", "title": "Brick and mortar",
            "intro": [D("bk-you", "You are a Hebrew child in Goshen. Before the sun is high your hands are gray with clay.")],
            "tasks": [
                T("t-bk-mix", "mix clay", "You tread straw into wet clay until your legs ache."),
                T("t-bk-carry", "carry bricks", "You carry two bricks at a time to the stack. A taskmaster counts."),
            ],
            "event": [
                S("bk-1-8", f"{E} 1:8"),
                R("bk-1-9", f"{E} 1:9-10", "He said to his people that the children of Israel were more and mightier than they, and that they should deal wisely with them, lest they multiply and join their enemies in a war."),
                S("bk-1-11", f"{E} 1:11"),
                R("bk-1-12", f"{E} 1:12", "But the more they afflicted them, the more they multiplied and grew, and the Egyptians were grieved because of the children of Israel."),
                S("bk-1-13", f"{E} 1:13"),
                S("bk-1-14", f"{E} 1:14"),
            ],
            "beats": [
                B("bk-king", "watch", ["bk-1-8", "bk-1-9"], "Watch the overseers at the edge of the yard."),
                B("bk-stack", "near stack", ["bk-1-11", "bk-1-12"], "Carry bricks to the stack."),
                B("bk-hard", "ask", ["bk-1-13", "bk-1-14"], ask=("What did the Egyptians make the work like?", [
                    opt("Bitter, with hard bondage, in mortar and brick", "bk-1-14"), opt("Light, with rest each noon"), opt("Paid in silver")])),
            ],
            "marks": [
                M("bk-1-8", "A new king, which knew not Joseph"),
                M("bk-1-11", "Treasure cities, Pithom and Raamses"),
                M("bk-1-14", "Their lives bitter with hard bondage"),
            ],
        },
        {
            "id": "bk-river", "title": "A basket in the flags",
            "intro": [D("bk-order", "Word goes through the houses in a whisper. No one says it out loud near the Egyptians.")],
            "tasks": [T("t-bk-reeds", "cut reeds", "You cut reeds at the water's edge and bundle them for roofs.")],
            "event": [
                S("bk-1-22", f"{E} 1:22"),
                R("bk-2-1", f"{E} 2:1-2", "A man of the house of Levi took a daughter of Levi to wife. She bare a son, saw that he was a goodly child, and hid him three months."),
                S("bk-2-3", f"{E} 2:3"),
                S("bk-2-4", f"{E} 2:4"),
                D("bk-hide", "You crouch in the reeds a little way off. You are not the only one watching the basket."),
                S("bk-2-5", f"{E} 2:5"),
                S("bk-2-6", f"{E} 2:6"),
                R("bk-2-7", f"{E} 2:7-9", "His sister asked Pharaoh's daughter if she should call a nurse of the Hebrew women. Go, she said. The maid went and called the child's mother, and Pharaoh's daughter told her to nurse the child, and she would give her wages."),
                S("bk-2-10", f"{E} 2:10"),
            ],
            "beats": [
                B("bk-command", "watch", ["bk-1-22", "bk-2-1"], "Watch the houses of Goshen."),
                B("bk-ark", "near reeds", ["bk-2-3", "bk-2-4"], "Go down to the reeds by the river."),
                B("bk-crouch", "rest", ["bk-hide"], "Keep still in the reeds."),
                B("bk-found", "watch", ["bk-2-5", "bk-2-6"], "Watch the women coming to wash."),
                B("bk-nurse", "ask", ["bk-2-7", "bk-2-10"], ask=("Who is called to nurse the child?", [
                    opt("The child's own mother", "bk-2-7"), opt("An Egyptian maid"), opt("Pharaoh's wife")])),
            ],
            "marks": [
                M("bk-2-3", "An ark of bulrushes"),
                M("bk-2-4", "His sister stood afar off"),
                M("bk-2-6", "The babe wept"),
                M("bk-2-10", "I drew him out of the water"),
            ],
        },
        {
            "id": "bk-cry", "title": "The cry",
            "intro": [D("bk-grown", "Years go by. You are grown, and your own children mix the clay now.")],
            "tasks": [T("t-bk-work", "work", "You shape bricks in a frame, row after row, until the light goes.")],
            "event": [
                R("bk-2-23", f"{E} 2:23", "In process of time the king of Egypt died. The children of Israel sighed by reason of the bondage, and they cried, and their cry came up unto God."),
                S("bk-2-24", f"{E} 2:24"),
                S("bk-2-25", f"{E} 2:25"),
            ],
            "beats": [
                B("bk-sigh", "rest", ["bk-2-23"], "Rest at the end of the day."),
                B("bk-heard", "ask", ["bk-2-24", "bk-2-25"], ask=("Their cry came up. What did God remember?", [
                    opt("His covenant with Abraham, Isaac and Jacob", "bk-2-24"), opt("The bricks of Pithom"), opt("The basket in the river")])),
            ],
            "marks": [
                M("bk-2-23", "Their cry came up unto God"),
                M("bk-2-24", "God remembered his covenant"),
            ],
        },
        {
            "id": "bk-elders", "title": "What was seen in Midian",
            "intro": [D("bk-strangers", "Two men come to Goshen and call the elders together. One is an old Hebrew, Aaron. The other has lived far away.")],
            "event": [
                R("bk-4-29", f"{E} 4:29-30", "Moses and Aaron gathered together all the elders of the children of Israel. Aaron spake all the words which the LORD had spoken unto Moses, and did the signs in the sight of the people."),
                D("bk-tell", "You stand at the back. This is what Aaron tells."),
                S("bk-3-1", f"{E} 3:1"),
                S("bk-3-2", f"{E} 3:2"),
                R("bk-3-3", f"{E} 3:3-4", "Moses said he would turn aside and see this great sight, why the bush was not burnt. When the LORD saw that he turned aside to see, God called to him out of the midst of the bush, Moses, Moses. And he said, here am I."),
                S("bk-3-5", f"{E} 3:5"),
                R("bk-3-6", f"{E} 3:6", "He said, I am the God of thy father, the God of Abraham, the God of Isaac, and the God of Jacob. And Moses hid his face, for he was afraid to look upon God."),
                R("bk-3-7", f"{E} 3:7-10", "The LORD said he had seen the affliction of his people in Egypt and heard their cry by reason of their taskmasters, and was come down to deliver them and bring them to a good land and a large, a land flowing with milk and honey. He would send Moses to Pharaoh, to bring forth his people out of Egypt."),
                S("bk-3-11", f"{E} 3:11"),
                R("bk-3-12", f"{E} 3:12-13", "He said, certainly I will be with thee, and when thou hast brought forth the people, ye shall serve God upon this mountain. Moses asked what he should say when the people asked the name of the God of their fathers."),
                S("bk-3-14", f"{E} 3:14"),
                S("bk-4-31", f"{E} 4:31"),
            ],
            "beats": [
                B("bk-gather", "near elders", ["bk-4-29"], "Go to where the elders gather."),
                B("bk-bush", "watch", ["bk-tell", "bk-3-1", "bk-3-2"], "Listen to Aaron."),
                B("bk-ground", "ask", ["bk-3-3", "bk-3-5"], ask=("Why must Moses take off his shoes?", [
                    opt("The place whereon he stood was holy ground", "bk-3-5"), opt("The fire would burn them"), opt("He was going to wade the river")])),
                B("bk-sent", "watch", ["bk-3-6", "bk-3-7", "bk-3-11", "bk-3-12"], "Keep listening."),
                B("bk-name", "ask", ["bk-3-14", "bk-4-31"], ask=("What name was Moses given to tell the people?", [
                    opt("I AM THAT I AM", "bk-3-14"), opt("The Lord of the Mountain"), opt("The God of Egypt")])),
            ],
            "marks": [
                M("bk-3-2", "The bush was not consumed"),
                M("bk-3-5", "Holy ground"),
                M("bk-3-11", "Who am I, that I should go unto Pharaoh?"),
                M("bk-3-14", "I AM THAT I AM"),
                M("bk-4-31", "They bowed their heads and worshipped"),
            ],
        },
    ],
    "retell": {
        "teller": "The old brickmaker", "listener": "A child",
        "intro": [D("rt-bk", "The old brickmaker shows the child the clay still in the lines of her hands, and tells the story. The child tells it back.")],
        "cards": [
            pick("c-bk-cities", "What cities did the Hebrews build for Pharaoh?", "Two treasure cities.",
                 opt("Pithom and Raamses", "bk-1-11"), opt("Babel and Nineveh"), opt("Sodom and Gomorrah")),
            pick("c-bk-ark", "What was the baby's basket made of?", "Daubed with slime and pitch.",
                 opt("Bulrushes", "bk-2-3"), opt("Cedar wood"), opt("Woven wool")),
            pick("c-bk-name", "Why was he called Moses?", "Pharaoh's daughter said it.",
                 opt("Because I drew him out of the water", "bk-2-10"), opt("Because he was born in a brickyard"), opt("Because he was a prince")),
            order("c-bk-order", "Put these in order.", "From the new king to the elders bowing.",
                  ("A new king who knew not Joseph", "bk-1-8"), ("A basket among the flags", "bk-2-3"),
                  ("Their cry came up unto God", "bk-2-23"), ("A bush burns and is not consumed", "bk-3-2"),
                  ("The people believe and bow their heads", "bk-4-31")),
            pick("c-bk-bush", "What was strange about the bush?", "It burned.",
                 opt("It burned with fire and was not consumed", "bk-3-2"), opt("It spoke in Egyptian"), opt("It grew in a night")),
        ],
    },
}

workers = [{"id": f"w{i}", "kind": "person", "figure": "man" if i % 3 else "woman", "x": 200 + (i % 4) * 150, "y": 330 + (i // 4) * 120, "carry": "brick" if i % 2 else None} for i in range(8)]

look = {
    "player": "child",
    "spots": {"stack": {"x": 760, "y": 300}, "reeds": {"x": 600, "y": 430}, "elders": {"x": 480, "y": 330}},
    "scenes": {
        "bk-yards": {
            "mode": "land", "biome": "plain", "player": {"x": 300, "y": 520}, "river": {"y": 570, "width": 36},
            "props": [{"id": "pit", "kind": "claypit", "x": 220, "y": 470}, {"id": "stack", "kind": "bricks", "x": 760, "y": 300, "rows": 3, "cols": 8},
                      {"id": "city", "kind": "palace", "x": 480, "y": 150, "w": 420}],
            "actors": workers + [{"id": "master", "kind": "person", "figure": "man", "x": 860, "y": 420, "carry": "staff"}],
        },
        "bk-river": {
            "mode": "land", "biome": "riverbank", "riverY": 470, "player": {"x": 200, "y": 380},
            "props": [{"id": "reeds1", "kind": "bush", "x": 520, "y": 470}, {"id": "reeds2", "kind": "bush", "x": 680, "y": 470},
                      {"id": "house", "kind": "stonehouse", "x": 200, "y": 210}, {"id": "palm", "kind": "palm", "x": 860, "y": 320}],
            "actors": [{"id": "mother", "kind": "person", "figure": "woman", "x": 240, "y": 260},
                       {"id": "sister", "kind": "person", "figure": "child", "x": 300, "y": 280}],
        },
        "bk-cry": {
            "mode": "land", "biome": "plain", "light": "evening", "player": {"x": 300, "y": 500},
            "props": [{"id": "pit", "kind": "claypit", "x": 220, "y": 470}, {"id": "stack", "kind": "bricks", "x": 760, "y": 300, "rows": 4, "cols": 8}],
            "actors": workers,
        },
        "bk-elders": {
            "mode": "land", "biome": "city", "light": "evening", "player": {"x": 480, "y": 540},
            "props": [{"id": "house", "kind": "stonehouse", "x": 200, "y": 210}, {"id": "house2", "kind": "stonehouse", "x": 760, "y": 200},
                      {"id": "fire", "kind": "hearth", "x": 480, "y": 380}],
            "actors": [{"id": "aaron", "kind": "person", "figure": "man", "x": 440, "y": 330}, {"id": "moses", "kind": "person", "figure": "man", "x": 520, "y": 330, "carry": "staff"}]
            + [{"id": f"el{i}", "kind": "person", "figure": "man", "x": 320 + i * 64, "y": 420 + (i % 2) * 20} for i in range(6)],
        },
    },
    "cues": {
        "bk-2-3": {"props": {"id": "basket", "kind": "basket", "x": 600, "y": 490}, "set": {"mother": {"x": 560, "y": 450}}},
        "bk-2-4": {"set": {"mother": {"x": 200, "y": 250}, "sister": {"x": 760, "y": 430}}},
        "bk-2-5": {"add": [{"id": "daughter", "kind": "person", "figure": "woman", "x": 820, "y": 440},
                           {"id": "maid1", "kind": "person", "figure": "woman", "x": 880, "y": 450}]},
        "bk-2-6": {"set": {"daughter": {"x": 630, "y": 455}}, "removeProps": "basket"},
        "bk-2-7": {"set": {"sister": {"x": 680, "y": 440}}},
        "bk-2-10": {"set": {"mother": {"x": 640, "y": 440}}},
        "bk-3-2": {"effects": {"presence": {"x": 480, "y": 360, "r": 70, "color": "255, 190, 110"}}},
        
    },
    "lineSounds": {"bk-3-2": "celestial_appearance", "bk-2-6": "soft_water_creatures"},
    "loops": {"land": [["soft_ambient_garden", 0.15], ["gentle_river", 0.2]]},
    "intro": ["You are a Hebrew child in the brickyards of Goshen. Mix the clay, carry the bricks, and keep your eyes on the river."],
}

if __name__ == "__main__":
    build(chapter, look)
