"""Chapter 45: The Tunnel (2 Kings 18-20 and 2 Chronicles 32, in parts). A child in the tunnel crew.

The child carries rubble for the conduit that brought water into the
city (2 Kings 20:20). The night the Assyrian camp fell silent is told
plainly and seen only from the wall. 2 Kings 19:26 is disputed and is not
part of the chapter.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

K = "2 Kings"
CH = "2 Chronicles"

chapter = {
    "id": "45-the-tunnel", "number": 45, "title": "The Tunnel", "witness": "A child in the tunnel crew",
    "passages": [f"{K} 18:13", f"{K} 18:17", f"{K} 18:26-28", f"{K} 18:36", f"{K} 19:14-15", f"{K} 19:19", f"{K} 19:35-36",
                 f"{K} 20:20", f"{CH} 32:2-4", f"{CH} 32:30"],
    "notes": ["In 1880 an inscription was found carved inside this tunnel, under Jerusalem. It tells how two crews dug toward each other from either end, heard each other's voices through the rock, and met."],
    "words": [
        W("יְהוּדִית", "Yehudit", "in the Jews' language; the Hebrew of Judah", f"{K} 18:26"),
        W("בְּרֵכָה", "berekhah", "a pool", f"{K} 20:20"),
        W("תְּעָלָה", "te'alah", "a conduit; a water channel", f"{K} 20:20"),
    ],
    "scenes": [
        {
            "id": "tu-dig", "title": "Stop the fountains",
            "intro": [D("tu-you", "You are a child of Jerusalem. The Assyrians have taken the fenced cities of Judah one by one, and the city is getting ready.")],
            "tasks": [
                T("t-tu-rubble", "carry rubble", "You carry a basket of broken rock out of the tunnel and tip it on the heap."),
                T("t-tu-lamp", "hold the lamp", "You hold the clay lamp up for the diggers, inside the rock."),
            ],
            "event": [
                S("tu-18-13", f"{K} 18:13"),
                R("tu-c32-2", f"{CH} 32:2-3", "When Hezekiah saw that Sennacherib was come and purposed to fight against Jerusalem, he took counsel with his princes and his mighty men to stop the waters of the fountains which were without the city."),
                S("tu-c32-4", f"{CH} 32:4"),
                D("tu-voices", "Deep in the rock you hear knocking that is not your crew's. You put your ear to the stone. Voices. Then a pick breaks through, and light comes from the other side."),
                S("tu-c32-30", f"{CH} 32:30"),
            ],
            "beats": [
                B("tu-taken", "watch", ["tu-18-13", "tu-c32-2"], "Listen to the men at the spring."),
                B("tu-stop", "ask", ["tu-c32-4"], ask=("Why did they stop the fountains outside the city?", [
                    opt("Why should the kings of Assyria come, and find much water?", "tu-c32-4"), opt("To make a lake"), opt("Because the water was bitter")])),
                B("tu-meet", "near tunnel", ["tu-voices", "tu-c32-30"], "Go into the tunnel with the lamp."),
            ],
            "marks": [
                M("tu-18-13", "Sennacherib came up against all the fenced cities"),
                M("tu-c32-4", "Find much water"),
                M("tu-c32-30", "Brought it straight down to the west side"),
            ],
        },
        {
            "id": "tu-wall", "title": "On the wall",
            "intro": [D("tu-army", "The Assyrian host is camped all around. A great officer rides up to the conduit of the upper pool and calls up to the wall.")],
            "tasks": [T("t-tu-water", "bring water", "You carry water along the wall to the men keeping watch.")],
            "event": [
                R("tu-18-17", f"{K} 18:17", "The king of Assyria sent Tartan and Rabsaris and Rabshakeh from Lachish to king Hezekiah with a great host against Jerusalem, and they stood by the conduit of the upper pool."),
                R("tu-18-26", f"{K} 18:26", "Hezekiah's men said unto Rabshakeh, speak, I pray thee, to thy servants in the Syrian language, for we understand it, and talk not with us in the Jews' language in the ears of the people that are on the wall."),
                R("tu-18-27", f"{K} 18:27", "Rabshakeh said his master had sent him to speak to the men that sat on the wall too, who would suffer the worst of the siege with them."),
                R("tu-18-28", f"{K} 18:28", "Then Rabshakeh stood and cried with a loud voice in the Jews' language, and said, hear the word of the great king, the king of Assyria."),
                S("tu-18-36", f"{K} 18:36"),
            ],
            "beats": [
                B("tu-come", "near wall", ["tu-18-17"], "Carry water up onto the wall."),
                B("tu-language", "watch", ["tu-18-26", "tu-18-27", "tu-18-28"], "Listen from the wall."),
                B("tu-silent", "ask", ["tu-18-36"], ask=("What did the people on the wall answer?", [
                    opt("Not a word, for the king said, answer him not", "tu-18-36"), opt("They shouted back"), opt("They opened the gate")])),
            ],
            "marks": [
                M("tu-18-17", "By the conduit of the upper pool"),
                M("tu-18-26", "Talk not with us in the Jews' language"),
                M("tu-18-36", "The people held their peace"),
            ],
        },
        {
            "id": "tu-night", "title": "The night",
            "intro": [D("tu-letter", "A letter comes from the king of Assyria. Hezekiah takes it up into the house of the LORD.")],
            "event": [
                R("tu-19-14", f"{K} 19:14", "Hezekiah received the letter of the hand of the messengers and read it, and went up into the house of the LORD and spread it before the LORD."),
                R("tu-19-15", f"{K} 19:15", "Hezekiah prayed before the LORD and said, O LORD God of Israel, which dwellest between the cherubims, thou art the God, even thou alone, of all the kingdoms of the earth; thou hast made heaven and earth."),
                S("tu-19-19", f"{K} 19:19"),
                D("tu-dark", "That night the Assyrian camp is noisy with fires and shouting. Then, sometime before dawn, it goes quiet."),
                S("tu-19-35", f"{K} 19:35"),
                R("tu-19-36", f"{K} 19:36", "So Sennacherib king of Assyria departed, and went and returned, and dwelt at Nineveh."),
            ],
            "beats": [
                B("tu-spread", "near temple", ["tu-19-14", "tu-19-15"], "Follow the king's servants toward the house of the LORD."),
                B("tu-thou", "watch", ["tu-19-19"], "Listen to the king's prayer."),
                B("tu-quiet", "rest", ["tu-dark", "tu-19-35"], "Keep watch on the wall through the night."),
                B("tu-gone", "ask", ["tu-19-36"], ask=("What did Sennacherib do?", [
                    opt("Departed, and returned to Nineveh", "tu-19-36"), opt("Took the city"), opt("Made a treaty and stayed")])),
            ],
            "marks": [
                M("tu-19-14", "Spread it before the LORD"),
                M("tu-19-19", "Thou art the LORD God, even thou only"),
                M("tu-19-35", "When they arose early in the morning"),
            ],
        },
        {
            "id": "tu-pool", "title": "The pool",
            "intro": [D("tu-after", "Years later. You bring your own children to the pool inside the walls and show them where the water comes out of the rock.")],
            "tasks": [T("t-tu-fill", "fill jar", "You fill a jar at the pool. The water is cold from the rock.")],
            "event": [S("tu-20-20", f"{K} 20:20")],
            "beats": [
                B("tu-made", "near pool", ["tu-20-20"], "Walk to the pool."),
            ],
            "marks": [M("tu-20-20", "He made a pool, and a conduit")],
        },
    ],
    "retell": {
        "teller": "The old tunneler", "listener": "A child at the pool",
        "intro": [D("rt-tu", "At the pool, the old tunneler tells it to a child, and the child tells it back.")],
        "cards": [
            pick("c-tu-why", "Why did Hezekiah stop the fountains outside the city?", "Think of the enemy's thirst.",
                 opt("So the kings of Assyria would not find much water", "tu-c32-4"), opt("To flood the valley"), opt("To build a bath")),
            pick("c-tu-answer", "What did the people on the wall say to Rabshakeh?", "The king commanded it.",
                 opt("Nothing; they held their peace", "tu-18-36"), opt("We surrender"), opt("Go home")),
            order("c-tu-order", "Put these in order.", "From the fenced cities to the pool.",
                  ("Sennacherib takes the fenced cities", "tu-18-13"), ("The fountains are stopped", "tu-c32-4"),
                  ("Rabshakeh calls up to the wall", "tu-18-28"), ("Hezekiah spreads the letter before the LORD", "tu-19-14"),
                  ("Sennacherib returns to Nineveh", "tu-19-36")),
            pick("c-tu-prayer", "What did Hezekiah ask in his prayer?", "That all the kingdoms may know.",
                 opt("Save us, that all the kingdoms may know thou art the LORD God", "tu-19-19"), opt("Give us gold to pay them"), opt("Let us flee to Egypt")),
            pick("c-tu-water", "Where did the conduit bring the water?", "Inside the walls.",
                 opt("Into the city", "tu-20-20"), opt("To the king's garden only"), opt("Out to the Assyrian camp")),
        ],
    },
}

look = {
    "player": "child",
    "spots": {"tunnel": {"x": 600, "y": 360}, "wall": {"x": 480, "y": 330}, "temple": {"x": 300, "y": 300}, "pool": {"x": 560, "y": 420}},
    "scenes": {
        "tu-dig": {"mode": "land", "biome": "mountain", "player": {"x": 240, "y": 500},
                   "props": [{"id": "tunnel", "kind": "tunnel", "x": 600, "y": 360}, {"id": "heap", "kind": "stones", "x": 340, "y": 470, "n": 12},
                             {"id": "spring", "kind": "pool", "x": 760, "y": 470, "r": 50}],
                   "actors": [{"id": f"dig{i}", "kind": "person", "figure": "man", "x": 480 + i * 60, "y": 400, "carry": "stone"} for i in range(3)]},
        "tu-wall": {"mode": "land", "biome": "city", "player": {"x": 240, "y": 520},
                    "props": [{"id": "wall", "kind": "wall", "x": 480, "y": 300, "w": 960, "h": 110}],
                    "actors": [{"id": f"w{i}", "kind": "person", "figure": "man", "x": 200 + i * 120, "y": 200} for i in range(6)]
                    + [{"id": "rab", "kind": "person", "figure": "man", "x": 760, "y": 450}],
                    "effects": {"smoke": [{"x": 880, "y": 500}, {"x": 120, "y": 520}]}},
        "tu-night": {"mode": "land", "biome": "city", "light": "night", "player": {"x": 600, "y": 520},
                     "props": [{"id": "temple", "kind": "temple", "x": 300, "y": 250, "w": 220}, {"id": "wall", "kind": "wall", "x": 720, "y": 300, "w": 480, "h": 90}],
                     "actors": [{"id": "hezekiah", "kind": "person", "figure": "man", "x": 360, "y": 320}],
                     "effects": {"smoke": [{"x": 880, "y": 200}, {"x": 760, "y": 180}]}},
        "tu-pool": {"mode": "land", "biome": "city", "player": {"x": 240, "y": 520},
                    "props": [{"id": "pool", "kind": "pool", "x": 560, "y": 420, "r": 90}, {"id": "tunnel", "kind": "tunnel", "x": 700, "y": 360, "water": True}],
                    "actors": [{"id": "kid", "kind": "person", "figure": "child", "x": 300, "y": 500}]},
    },
    "cues": {
        "tu-c32-4": {"props": {"id": "spring", "kind": "stones", "x": 760, "y": 470, "n": 8}},
        "tu-c32-30": {"props": {"id": "tunnel", "kind": "tunnel", "x": 600, "y": 360, "water": True}},
        "tu-18-28": {"set": {"rab": {"x": 620, "y": 420}}},
        "tu-19-15": {"effects": {"presence": {"x": 300, "y": 180, "r": 50}}},
        "tu-dark": {"effects": {"presence": False}},
        "tu-19-35": {"effects": {"smoke": False, "dim": 0.2}},
        "tu-19-36": {"effects": {"dim": False}, "light": "evening"},
    },
    "lineSounds": {"tu-c32-30": "gentle_river", "tu-20-20": "gentle_river"},
    "loops": {"land": [["soft_wind_over_waters", 0.1]]},
    "intro": ["You are a child of Jerusalem in the days of King Hezekiah. Carry rubble out of the tunnel, hold the lamp for the diggers, and bring water to the wall."],
}

if __name__ == "__main__":
    build(chapter, look)
