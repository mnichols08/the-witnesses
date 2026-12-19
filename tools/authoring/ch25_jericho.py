"""Chapter 25: Jericho (Joshua 2:1-6, 2:12-21, 6:1-5, 6:12-16, 6:20-25). A child of Rahab's household.

The child lives in Rahab's house on the wall, so is among the household
brought out alive (Joshua 6:23). The fall of the city is seen from the
house and told plainly, without detail beyond the text.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

J = "Joshua"

chapter = {
    "id": "25-jericho", "number": 25, "title": "Jericho", "witness": "A child of Rahab's household",
    "passages": [f"{J} 2:1-6", f"{J} 2:12-21", f"{J} 6:1-5", f"{J} 6:12-16", f"{J} 6:20-25"],
    "words": [
        W("יְרִיחוֹ", "Yericho", "Jericho", f"{J} 2:1"),
        W("תִּקְוָה", "tikvah", "a line or cord; the same word means hope", f"{J} 2:18"),
        W("שׁוֹפָרוֹת", "shofarot", "trumpets of rams' horns", f"{J} 6:4"),
    ],
    "scenes": [
        {
            "id": "jr-spies", "title": "Two strangers",
            "intro": [D("jr-you", "You live in a house built into the town wall of Jericho, with your kin. From the roof you can see the river and the hills beyond.")],
            "tasks": [T("t-jr-flax", "carry flax", "You carry bundles of flax stalks up the stairs to dry on the roof.")],
            "event": [
                S("jr-2-1", f"{J} 2:1"),
                R("jr-2-2", f"{J} 2:2-3", "It was told the king of Jericho that men of Israel had come in that night to search out the country, and he sent to Rahab to bring them forth."),
                R("jr-2-4", f"{J} 2:4-5", "The woman took the two men and hid them, and said there came men unto her, but she knew not whence they were, and about the time of shutting of the gate, when it was dark, they went out, and to pursue after them quickly."),
                S("jr-2-6", f"{J} 2:6"),
            ],
            "beats": [
                B("jr-come", "watch", ["jr-2-1", "jr-2-2"], "Watch the street below."),
                B("jr-hide", "near roof", ["jr-2-4", "jr-2-6"], "Go up to the roof with the flax."),
            ],
            "marks": [
                M("jr-2-1", "Two men to spy secretly"),
                M("jr-2-6", "Hid them with the stalks of flax"),
            ],
        },
        {
            "id": "jr-cord", "title": "The scarlet line",
            "intro": [D("jr-night", "Night. Rahab goes up to the roof and speaks with the two men a long time.")],
            "event": [
                R("jr-2-12", f"{J} 2:12-13", "She asked them to swear by the LORD, since she had shewed them kindness, that they would also shew kindness unto her father's house, and save alive her father and mother, her brethren and sisters, and all that they had."),
                R("jr-2-14", f"{J} 2:14", "The men answered, our life for yours, if ye utter not this our business, and when the LORD hath given us the land we will deal kindly and truly with thee."),
                S("jr-2-15", f"{J} 2:15"),
                R("jr-2-16", f"{J} 2:16", "She told them to get to the mountain, lest the pursuers meet them, and hide there three days, until the pursuers were returned."),
                R("jr-2-17", f"{J} 2:17-20", "The men said she must bind this line of scarlet thread in the window by which she let them down, and bring her father, mother, brethren and all her father's household home to her. Whoever went out of the doors into the street, his blood would be upon his own head."),
                S("jr-2-21", f"{J} 2:21"),
            ],
            "beats": [
                B("jr-swear", "watch", ["jr-2-12", "jr-2-14"], "Listen from the stairs."),
                B("jr-window", "near window", ["jr-2-15", "jr-2-16"], "Go to the window in the wall."),
                B("jr-line", "ask", ["jr-2-17", "jr-2-21"], ask=("What are they to bind in the window?", [
                    opt("A line of scarlet thread", "jr-2-17"), opt("A white cloth"), opt("A lamp")])),
            ],
            "marks": [
                M("jr-2-12", "Shew kindness unto my father's house"),
                M("jr-2-15", "Her house was upon the town wall"),
                M("jr-2-21", "She bound the scarlet line in the window"),
            ],
        },
        {
            "id": "jr-march", "title": "Seven days",
            "intro": [D("jr-shut", "The gates of Jericho are shut. No one goes out and no one comes in. Everyone in the house stays inside, as the men said.")],
            "tasks": [T("t-jr-watch", "keep watch", "You kneel at the window and watch the plain.")],
            "event": [
                S("jr-6-1", f"{J} 6:1"),
                R("jr-6-2", f"{J} 6:2-5", "The LORD told Joshua that the men of war were to go round about the city once a day for six days, with seven priests bearing seven trumpets of rams' horns before the ark. On the seventh day they would compass the city seven times, and when they made a long blast with the ram's horn, all the people would shout with a great shout, and the wall of the city would fall down flat."),
                R("jr-6-12", f"{J} 6:12-14", "Joshua rose early, and the priests took up the ark. Seven priests went on before it blowing with the trumpets, the armed men before them and the rereward after. The second day they compassed the city once and returned into the camp. So they did six days."),
                S("jr-6-15", f"{J} 6:15"),
                S("jr-6-16", f"{J} 6:16"),
            ],
            "beats": [
                B("jr-gates", "watch", ["jr-6-1"], "Look out of the window."),
                B("jr-round", "rest", ["jr-6-2", "jr-6-12"], "Wait through the days. Count them."),
                B("jr-seventh", "ask", ["jr-6-15", "jr-6-16"], ask=("On the seventh day, how many times do they go round the city?", [
                    opt("Seven times", "jr-6-15"), opt("Once"), opt("Forty times")])),
            ],
            "marks": [
                M("jr-6-1", "None went out, and none came in"),
                M("jr-6-2", "Seven trumpets of rams' horns"),
                M("jr-6-15", "Compassed the city seven times"),
            ],
        },
        {
            "id": "jr-fall", "title": "The wall fell down flat",
            "intro": [D("jr-hold", "The trumpets stop. There is a silence. Then the shout.")],
            "event": [
                S("jr-6-20", f"{J} 6:20"),
                R("jr-6-21", f"{J} 6:21", "They utterly destroyed all that was in the city with the edge of the sword."),
                D("jr-dark", "You stay inside the house on the wall with your kin, holding on to one another. Outside you hear it, and do not look."),
                R("jr-6-22", f"{J} 6:22-23", "Joshua told the two men that had spied out the country to go into the harlot's house and bring out the woman and all that she had, as they sware unto her. The young men went in and brought out Rahab, her father, mother, brethren, all that she had, and all her kindred, and left them without the camp of Israel."),
                R("jr-6-24", f"{J} 6:24", "They burnt the city with fire, and all that was in it, but the silver and gold and vessels of brass and iron they put into the treasury of the house of the LORD."),
                S("jr-6-25", f"{J} 6:25"),
            ],
            "beats": [
                B("jr-shout", "watch", ["jr-6-20", "jr-6-21"], "Hold still by the window."),
                B("jr-inside", "rest", ["jr-dark"], "Stay inside the house."),
                B("jr-out", "near spies", ["jr-6-22"], "Go out to the two men at the door."),
                B("jr-dwelt", "ask", ["jr-6-24", "jr-6-25"], ask=("What became of Rahab and her household?", [
                    opt("They were saved alive and dwelt in Israel", "jr-6-25"), opt("They went back into the city"), opt("They fled to Egypt")])),
            ],
            "marks": [
                M("jr-6-20", "The wall fell down flat"),
                M("jr-6-22", "Bring out thence the woman, and all that she hath"),
                M("jr-6-25", "She dwelleth in Israel even unto this day"),
            ],
        },
    ],
    "retell": {
        "teller": "The one from the house on the wall", "listener": "A child of Israel",
        "intro": [D("rt-jr", "Living now among Israel, the one who was a child in Rahab's house tells it to a child, who tells it back.")],
        "cards": [
            pick("c-jr-hid", "Where did Rahab hide the two men?", "On the roof.",
                 opt("Under the stalks of flax on the roof", "jr-2-6"), opt("In the well"), opt("In the king's stable")),
            pick("c-jr-sign", "What was the sign on Rahab's house?", "In the window.",
                 opt("A line of scarlet thread", "jr-2-21"), opt("Blood on the door posts"), opt("A burning lamp")),
            order("c-jr-order", "Put these in order.", "From the spies to the saving.",
                  ("Two spies come to Rahab's house", "jr-2-1"), ("She lets them down by a cord", "jr-2-15"),
                  ("They go round the city for six days", "jr-6-12"), ("Seven times on the seventh day", "jr-6-15"),
                  ("The wall falls down flat", "jr-6-20")),
            pick("c-jr-shout", "What happened when the people shouted with a great shout?", "Flat.",
                 opt("The wall fell down flat", "jr-6-20"), opt("The gates opened"), opt("The king surrendered")),
            pick("c-jr-why", "Why was Rahab saved?", "She hid the messengers.",
                 opt("She hid the messengers which Joshua sent", "jr-6-25"), opt("She paid a ransom of gold"), opt("She was the king's daughter")),
        ],
    },
}

kin = [{"id": f"kin{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 360 + i * 40, "y": 470} for i in range(5)]

look = {
    "player": "child",
    "spots": {"roof": {"x": 300, "y": 380}, "window": {"x": 600, "y": 380}, "spies": {"x": 480, "y": 520}},
    "scenes": {
        "jr-spies": {"mode": "land", "biome": "city", "player": {"x": 480, "y": 520},
                     "props": [{"id": "wall", "kind": "wall", "x": 480, "y": 250, "w": 960, "h": 120, "window": 0.62},
                               {"id": "flax", "kind": "sheaves", "x": 300, "y": 400, "n": 5}, {"id": "house", "kind": "stonehouse", "x": 160, "y": 380}],
                     "actors": [{"id": "rahab", "kind": "person", "figure": "woman", "x": 420, "y": 420}]},
        "jr-cord": {"mode": "land", "biome": "city", "light": "night", "player": {"x": 300, "y": 520},
                    "props": [{"id": "wall", "kind": "wall", "x": 480, "y": 250, "w": 960, "h": 120, "window": 0.62},
                              {"id": "flax", "kind": "sheaves", "x": 300, "y": 400, "n": 5}],
                    "actors": [{"id": "rahab", "kind": "person", "figure": "woman", "x": 420, "y": 420},
                               {"id": "spy1", "kind": "person", "figure": "man", "x": 470, "y": 410}, {"id": "spy2", "kind": "person", "figure": "man", "x": 510, "y": 420}]},
        "jr-march": {"mode": "land", "biome": "city", "player": {"x": 600, "y": 400},
                     "props": [{"id": "wall", "kind": "wall", "x": 480, "y": 250, "w": 960, "h": 120, "window": 0.62, "cord": True}],
                     "actors": kin},
        "jr-fall": {"mode": "land", "biome": "city", "player": {"x": 600, "y": 400},
                    "props": [{"id": "wall", "kind": "wall", "x": 480, "y": 250, "w": 960, "h": 120, "window": 0.62, "cord": True}],
                    "actors": kin + [{"id": "rahab", "kind": "person", "figure": "woman", "x": 560, "y": 440}]},
    },
    "cues": {
        "jr-2-1": {"add": [{"id": "spy1", "kind": "person", "figure": "man", "x": 860, "y": 540}, {"id": "spy2", "kind": "person", "figure": "man", "x": 900, "y": 550}]},
        "jr-2-4": {"set": {"spy1": {"x": 290, "y": 390}, "spy2": {"x": 320, "y": 395}}},
        "jr-2-15": {"set": {"spy1": {"x": 600, "y": 160}, "spy2": {"x": 620, "y": 170}}},
        "jr-2-16": {"remove": ["spy1", "spy2"]},
        "jr-2-21": {"props": {"id": "wall", "kind": "wall", "x": 480, "y": 250, "w": 960, "h": 120, "window": 0.62, "cord": True}},
        "jr-6-12": {"add": [{"id": f"priest{i}", "kind": "person", "figure": "man", "x": 100 + i * 70, "y": 60, "carry": "trumpet"} for i in range(7)]},
        "jr-6-15": {"set": {f"priest{i}": {"x": 300 + i * 70} for i in range(7)}},
        "jr-6-20": {"props": {"id": "wall", "kind": "wall", "x": 480, "y": 250, "w": 960, "fallen": True}, "effects": {"dim": 0.35}},
        "jr-6-21": {"effects": {"smoke": [{"x": 200, "y": 200}, {"x": 760, "y": 180}]}},
        "jr-6-22": {"add": [{"id": "spyA", "kind": "person", "figure": "man", "x": 460, "y": 520}, {"id": "spyB", "kind": "person", "figure": "man", "x": 500, "y": 530}],
                    "effects": {"dim": 0.15}},
        "jr-6-25": {"effects": {"dim": False}, "light": "evening"},
    },
    "lineSounds": {"jr-6-16": "land_rising", "jr-6-20": "land_rising"},
    "loops": {"land": [["soft_wind_over_waters", 0.1]]},
    "intro": ["You live in a house built into the wall of Jericho. Carry the flax, keep watch from the window, and stay inside when you are told."],
}

if __name__ == "__main__":
    build(chapter, look)
