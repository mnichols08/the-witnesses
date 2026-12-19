"""Chapter 17: The Plagues (Exodus 5-12, in parts). A Hebrew child in Goshen.

The plagues are seen from Goshen, which the text says was spared from
the flies, the hail and the darkness. The death of the firstborn is not
shown: the child is inside, behind the marked door, and hears the cry.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

E = "Exodus"

chapter = {
    "id": "17-the-plagues", "number": 17, "title": "The Plagues", "witness": "A Hebrew child in Goshen",
    "passages": [f"{E} 5:1-2", f"{E} 5:6-9", f"{E} 7:20-21", f"{E} 8:6", f"{E} 8:17", f"{E} 8:22-24", f"{E} 9:6",
                 f"{E} 9:10", f"{E} 9:23-26", f"{E} 10:13-15", f"{E} 10:21-23", f"{E} 12:3-13", f"{E} 12:29-39"],
    "notes": ["The Passover meal the text describes is still kept in Jewish homes every spring, with unleavened bread and bitter herbs, and the story told again to the children at the table."],
    "words": [
        W("מַצּוֹת", "matzot", "unleavened bread", f"{E} 12:8"),
        W("מְרֹרִים", "merorim", "bitter herbs", f"{E} 12:8"),
        W("פֶּסַח", "Pesach", "the passover", f"{E} 12:11"),
    ],
    "scenes": [
        {
            "id": "pl-straw", "title": "No straw",
            "intro": [D("pl-you", "You are a Hebrew child in Goshen. Moses and Aaron have gone in to Pharaoh. Everyone is waiting.")],
            "tasks": [T("t-pl-stubble", "gather stubble", "You pull dry stubble from the field edge, since there is no straw given.")],
            "event": [
                S("pl-5-1", f"{E} 5:1"),
                S("pl-5-2", f"{E} 5:2"),
                R("pl-5-6", f"{E} 5:6-9", "That same day Pharaoh commanded the taskmasters to give the people no more straw to make brick, but to let them go and gather straw for themselves, and yet to lay on them the same tale of bricks, for he said they were idle."),
            ],
            "beats": [
                B("pl-letgo", "watch", ["pl-5-1", "pl-5-2"], "Watch the road from the palace."),
                B("pl-nostraw", "ask", ["pl-5-6"], ask=("What does Pharaoh order after Moses asks?", [
                    opt("No more straw, but the same number of bricks", "pl-5-6"), opt("Three days of rest"), opt("Double wages")])),
            ],
            "marks": [
                M("pl-5-1", "Let my people go"),
                M("pl-5-2", "Who is the LORD, that I should obey his voice?"),
                M("pl-5-6", "Gather straw for themselves"),
            ],
        },
        {
            "id": "pl-signs", "title": "Blood, frogs, lice, flies",
            "intro": [D("pl-river", "You go to the river for water, as you do every day.")],
            "tasks": [T("t-pl-dig", "dig for water", "You dig in the sand beside the river and wait for clear water to seep in.")],
            "event": [
                R("pl-7-20", f"{E} 7:20-21", "Moses and Aaron did as the LORD commanded. He lifted up the rod and smote the waters of the river in the sight of Pharaoh, and all the waters were turned to blood. The fish died, the river stank, and the Egyptians could not drink of it."),
                S("pl-8-6", f"{E} 8:6"),
                R("pl-8-17", f"{E} 8:17", "Aaron stretched out his hand with his rod and smote the dust of the earth, and it became lice in man and in beast throughout all the land of Egypt."),
                R("pl-8-22", f"{E} 8:22-24", "The LORD said he would sever in that day the land of Goshen, in which his people dwelt, that no swarms of flies should be there, and would put a division between his people and Pharaoh's people. There came a grievous swarm of flies into the house of Pharaoh and into all the land of Egypt."),
                D("pl-clear", "In Goshen the air is clear. Across the fields you can see the dark cloud over the Egyptian houses."),
                R("pl-9-6", f"{E} 9:6", "On the morrow all the cattle of Egypt died, but of the cattle of the children of Israel died not one."),
                R("pl-9-10", f"{E} 9:10", "They took ashes of the furnace and stood before Pharaoh, and Moses sprinkled it up toward heaven, and it became a boil breaking forth with blains upon man and beast."),
            ],
            "beats": [
                B("pl-blood", "near river", ["pl-7-20"], "Go down to the river."),
                B("pl-frogs", "watch", ["pl-8-6", "pl-8-17"], "Look at the ground."),
                B("pl-flies", "ask", ["pl-8-22"], ask=("The swarms of flies come. What about Goshen?", [
                    opt("No swarms of flies shall be there", "pl-8-22"), opt("The flies are worse there"), opt("The people must leave it")])),
                B("pl-edge", "near field", ["pl-clear"], "Walk to the edge of Goshen."),
                B("pl-cattle", "watch", ["pl-9-6", "pl-9-10"], "Watch the herds."),
            ],
            "marks": [
                M("pl-7-20", "The waters turned to blood"),
                M("pl-8-6", "The frogs came up"),
                M("pl-8-22", "I will sever the land of Goshen"),
                M("pl-9-6", "Of the cattle of Israel died not one"),
            ],
        },
        {
            "id": "pl-spared", "title": "Hail, locusts, darkness",
            "intro": [D("pl-sky", "The sky over Egypt turns a color you have never seen.")],
            "tasks": [T("t-pl-herd", "bring herd in", "You drive the goats under the roof of the pen.")],
            "event": [
                R("pl-9-23", f"{E} 9:23-25", "Moses stretched forth his rod toward heaven, and the LORD sent thunder and hail, and the fire ran along upon the ground. The hail smote throughout all Egypt all that was in the field, man and beast, every herb, and brake every tree."),
                S("pl-9-26", f"{E} 9:26"),
                R("pl-10-13", f"{E} 10:13-15", "An east wind blew all that day and night, and in the morning it brought the locusts. They covered the face of the whole earth so that the land was darkened, and ate every herb and all the fruit the hail had left, and there remained not any green thing through all the land of Egypt."),
                R("pl-10-21", f"{E} 10:21", "Moses was told to stretch out his hand toward heaven, that there might be darkness over the land of Egypt, even darkness which may be felt."),
                S("pl-10-22", f"{E} 10:22"),
                S("pl-10-23", f"{E} 10:23"),
            ],
            "beats": [
                B("pl-hail", "watch", ["pl-9-23"], "Watch the storm over Egypt."),
                B("pl-nohail", "ask", ["pl-9-26"], ask=("Where was there no hail?", [
                    opt("Only in the land of Goshen", "pl-9-26"), opt("Only in Pharaoh's palace"), opt("Only by the river")])),
                B("pl-locusts", "near pen", ["pl-10-13"], "Bring the goats into the pen."),
                B("pl-dark", "watch", ["pl-10-21", "pl-10-22"], "Look out over the land."),
                B("pl-light", "near house", ["pl-10-23"], "Go home."),
            ],
            "marks": [
                M("pl-9-23", "The fire ran along upon the ground"),
                M("pl-9-26", "In Goshen was there no hail"),
                M("pl-10-13", "The east wind brought the locusts"),
                M("pl-10-23", "Light in their dwellings"),
            ],
        },
        {
            "id": "pl-night", "title": "The night of leaving",
            "intro": [D("pl-tenth", "The family chooses a lamb, as the elders say. You keep it by the door and give it water.")],
            "tasks": [
                T("t-pl-herbs", "gather herbs", "You pull bitter herbs from the edge of the field. They smell sharp."),
                T("t-pl-bake", "bake flat bread", "You press dough flat with no leaven in it and lay it on the hot stone."),
                T("t-pl-pack", "pack", "You tie the kneading trough up in a cloth so it can be carried."),
            ],
            "event": [
                R("pl-12-3", f"{E} 12:3-5", "In the tenth day of the month every man was to take a lamb for a house, without blemish, a male of the first year, from the sheep or the goats."),
                R("pl-12-6", f"{E} 12:6-7", "They were to keep it until the fourteenth day, kill it in the evening, and take of the blood and strike it on the two side posts and on the upper door post of the houses where they ate it."),
                S("pl-12-8", f"{E} 12:8"),
                R("pl-12-9", f"{E} 12:9-10", "It was to be roast with fire, not eaten raw nor sodden with water, and nothing was to remain of it until the morning."),
                S("pl-12-11", f"{E} 12:11"),
                R("pl-12-12", f"{E} 12:12", "That night the LORD would pass through the land of Egypt and smite all the firstborn, and execute judgment against all the gods of Egypt."),
                S("pl-12-13", f"{E} 12:13"),
                D("pl-door", "You eat standing, with your sandals on and a staff in your hand. No one goes out of the door."),
                S("pl-12-29", f"{E} 12:29"),
                R("pl-12-30", f"{E} 12:30", "Pharaoh rose up in the night, he and all his servants and all the Egyptians, and there was a great cry in Egypt, for there was not a house where there was not one dead."),
                R("pl-12-31", f"{E} 12:31-33", "He called for Moses and Aaron by night and said, rise up, get you forth from among my people, both ye and the children of Israel, and go, serve the LORD, and bless me also. The Egyptians were urgent upon the people to send them out in haste."),
                S("pl-12-34", f"{E} 12:34"),
                R("pl-12-35", f"{E} 12:35-36", "The children of Israel asked of the Egyptians jewels of silver and gold and raiment, and the LORD gave the people favour in their sight."),
                R("pl-12-37", f"{E} 12:37-39", "They journeyed from Rameses to Succoth, about six hundred thousand on foot that were men, beside children, and a mixed multitude went up with them, and flocks and herds. They baked unleavened cakes of the dough, for they were thrust out of Egypt and could not tarry."),
            ],
            "beats": [
                B("pl-lamb", "watch", ["pl-12-3", "pl-12-6"], "Listen to the elders' instructions."),
                B("pl-meal", "ask", ["pl-12-8"], ask=("With what is the lamb to be eaten?", [
                    opt("Unleavened bread and bitter herbs", "pl-12-8"), opt("Wine and honey"), opt("Fish and lentils")])),
                B("pl-dress", "watch", ["pl-12-9", "pl-12-11", "pl-12-12"], "Get ready as you are told."),
                B("pl-blood-door", "near door", ["pl-12-13", "pl-door"], "Go to the door of your house."),
                B("pl-midnight", "rest", ["pl-12-29", "pl-12-30"], "Wait inside through the night."),
                B("pl-go", "watch", ["pl-12-31", "pl-12-34"], "Hear the knocking at the door."),
                B("pl-succoth", "near road", ["pl-12-35", "pl-12-37"], "Walk out with everyone on the road."),
            ],
            "marks": [
                M("pl-12-8", "Unleavened bread and bitter herbs"),
                M("pl-12-11", "Your loins girded, your shoes on your feet"),
                M("pl-12-13", "When I see the blood, I will pass over you"),
                M("pl-12-34", "Dough before it was leavened"),
                M("pl-12-37", "From Rameses to Succoth"),
            ],
        },
    ],
    "retell": {
        "teller": "The old one from Goshen", "listener": "A child",
        "intro": [D("rt-pl", "At the passover fire, an old one from Goshen tells it, and the child tells it back.")],
        "cards": [
            order("c-pl-order", "Put the plagues you saw in order.", "The river came first.",
                  ("Water turned to blood", "pl-7-20"), ("Frogs", "pl-8-6"), ("Lice", "pl-8-17"),
                  ("Swarms of flies", "pl-8-22"), ("Hail and fire", "pl-9-23"), ("Locusts", "pl-10-13"), ("Darkness", "pl-10-22")),
            pick("c-pl-goshen", "During the darkness, what did the children of Israel have?", "In their houses.",
                 opt("Light in their dwellings", "pl-10-23"), opt("A fire in the sky"), opt("A pillar of cloud")),
            pick("c-pl-blood", "Where was the blood of the lamb put?", "On the door.",
                 opt("On the two side posts and the upper door post", "pl-12-6"), opt("On the roof"), opt("On the threshold stone only")),
            pick("c-pl-dress", "How were they to eat the passover?", "Ready to go.",
                 opt("In haste, with loins girded, shoes on, staff in hand", "pl-12-11"), opt("Seated, slowly, after sundown"), opt("Outside under the stars")),
            pick("c-pl-dough", "Why was the bread unleavened when they left?", "There was no time.",
                 opt("They took the dough before it was leavened", "pl-12-34"), opt("Leaven was forbidden in Egypt"), opt("The Egyptians took their leaven")),
        ],
    },
}

houses = [{"id": f"h{i}", "kind": "stonehouse", "x": x, "y": y} for i, (x, y) in enumerate([(180, 230), (340, 200), (620, 210), (790, 240)])]
family = [{"id": "mother", "kind": "person", "figure": "woman", "x": 330, "y": 280}, {"id": "father", "kind": "person", "figure": "man", "x": 380, "y": 290}]

look = {
    "player": "child",
    "spots": {"river": {"x": 480, "y": 450}, "field": {"x": 880, "y": 330}, "pen": {"x": 640, "y": 470}, "house": {"x": 340, "y": 260},
              "door": {"x": 340, "y": 260}, "road": {"x": 900, "y": 520}},
    "scenes": {
        "pl-straw": {"mode": "land", "biome": "plain", "player": {"x": 300, "y": 500}, "props": houses + [{"id": "pit", "kind": "claypit", "x": 760, "y": 470}],
                     "actors": family + [{"id": "master", "kind": "person", "figure": "man", "x": 820, "y": 400, "carry": "staff"}]},
        "pl-signs": {"mode": "land", "biome": "riverbank", "riverY": 470, "player": {"x": 300, "y": 360},
                     "props": houses[:2] + [{"id": "palm", "kind": "palm", "x": 860, "y": 330}],
                     "herd": [["cow", 3], ["goat", 3]], "herdArea": {"x": 560, "y": 300, "w": 300, "h": 120}},
        "pl-spared": {"mode": "land", "biome": "pasture", "player": {"x": 300, "y": 480},
                      "props": houses + [{"id": "pen", "kind": "stones", "x": 640, "y": 470, "n": 8}],
                      "actors": family, "herd": [["goat", 4], ["lamb", 3]], "herdArea": {"x": 120, "y": 400, "w": 300, "h": 140}},
        "pl-night": {"mode": "land", "biome": "city", "light": "night", "player": {"x": 300, "y": 470},
                     "props": [{**h, "lit": True} for h in houses] + [{"id": "table", "kind": "table", "x": 340, "y": 360, "set": True}],
                     "actors": family},
    },
    "cues": {
        "pl-5-2": {"effects": {"dim": 0.15}},
        "pl-7-20": {"waterTint": "#7a1f1f"},
        "pl-8-6": {"effects": {"swarm": {"n": 140, "color": "rgba(70, 110, 50, 0.85)", "size": 4, "still": True}}},
        "pl-8-17": {"effects": {"swarm": {"n": 260, "color": "rgba(40, 30, 20, 0.6)", "size": 1.5}}},
        "pl-8-22": {"effects": {"swarm": False, "smoke": [{"x": 900, "y": 160}, {"x": 980, "y": 200}]}},
        "pl-9-6": {"waterTint": None, "effects": {"smoke": False}},
        "pl-9-23": {"effects": {"smoke": [{"x": 900, "y": 120}, {"x": 960, "y": 150}, {"x": 1000, "y": 180}]}},
        "pl-10-13": {"effects": {"smoke": False, "swarm": {"n": 300, "color": "rgba(110, 80, 30, 0.7)", "size": 3}}},
        "pl-10-21": {"effects": {"swarm": False}},
        "pl-10-22": {"effects": {"darkness": {"lightAt": {"x": 340, "y": 250, "r": 260}}}},
        "pl-12-13": {"props": {"id": "h1", "kind": "stonehouse", "x": 340, "y": 200, "lit": True, "color": "#a8543c"}},
        "pl-12-29": {"effects": {"dim": 0.4}},
        "pl-12-31": {"effects": {"dim": False}, "light": "evening"},
        "pl-12-37": {"add": [{"id": f"walker{i}", "kind": "person", "figure": "man" if i % 2 else "woman", "x": 600 + i * 50, "y": 480 + (i % 3) * 20, "carry": "sack"} for i in range(6)]},
    },
    "lineSounds": {"pl-9-23": "land_rising", "pl-10-13": "soft_wind_over_waters", "pl-12-30": "soft_wind_over_waters"},
    "loops": {"land": [["soft_ambient_garden", 0.15]]},
    "intro": ["You are a Hebrew child in Goshen. Fetch water, bring in the herds, gather herbs and bake bread, and watch what happens to Egypt."],
}

if __name__ == "__main__":
    build(chapter, look)
