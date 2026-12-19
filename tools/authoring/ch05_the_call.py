"""Chapter 5: The Call (Genesis 12, 13 and 15:1-6). A servant child in Abram's camp.

The child is one of the souls gotten in Haran (Genesis 12:5). Genesis 14,
the war of the kings, is left for the codex; the chapter follows the road.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

G = "Genesis"

chapter = {
    "id": "05-the-call", "number": 5, "title": "The Call", "witness": "A servant child in Abram's camp",
    "passages": [f"{G} 12:1-20", f"{G} 13:1-18", f"{G} 15:1-6"],
    "words": [
        W("לֶךְ־לְךָ", "lekh-lekha", "go forth; word for word, go for yourself", f"{G} 12:1"),
        W("מִזְבֵּחַ", "mizbeach", "altar", f"{G} 12:7"),
        W("כּוֹכָבִים", "kokhavim", "stars", f"{G} 15:5"),
    ],
    "scenes": [
        {
            "id": "cl-haran", "title": "Haran",
            "intro": [
                D("cl-wake", "You are a servant child in a household at Haran. You carry water, mind the goats, and sleep near the tents."),
                D("cl-master", "Your master is Abram. His wife is Sarai, and his brother's son Lot lives with them."),
            ],
            "tasks": [
                T("t-cl-water", "fetch water", "You fill a skin at the well and carry it back on your shoulder."),
                T("t-cl-goats", "mind goats", "You count the goats twice. One has wandered to the wall."),
            ],
            "event": [
                D("cl-alone", "One morning Abram stands alone outside the tents. The wind moves the cloth, and he does not move."),
                S("cl-12-1", f"{G} 12:1"),
                R("cl-12-2", f"{G} 12:2-3", "The LORD said he would make of Abram a great nation and bless him and make his name great, and that in him all families of the earth would be blessed."),
                S("cl-12-4", f"{G} 12:4"),
                D("cl-pack", "Tents come down. You help tie bundles onto the donkeys until your fingers ache."),
                S("cl-12-5", f"{G} 12:5"),
            ],
            "beats": [
                B("cl-call", "watch", ["cl-alone", "cl-12-1", "cl-12-2"], "Watch Abram outside the tents."),
                B("cl-age", "ask", ["cl-12-4"], ask=("How old is Abram when he leaves Haran?", [
                    opt("Seventy and five years old", "cl-12-4"), opt("Twenty years old"), opt("A hundred years old")])),
                B("cl-load", "near donkeys", ["cl-pack", "cl-12-5"], "Help load the donkeys."),
            ],
            "marks": [
                M("cl-12-1", "Get thee out of thy country"),
                M("cl-12-2", "In thee all families of the earth blessed"),
                M("cl-12-4", "Seventy and five years old"),
                M("cl-12-5", "The souls gotten in Haran"),
            ],
        },
        {
            "id": "cl-road", "title": "The road south",
            "intro": [D("cl-walk", "Day after day you walk. The hills of Canaan are stony, with oaks in the valleys.")],
            "tasks": [T("t-cl-tent", "pitch tent", "You hold a pole straight while a man drives the peg.")],
            "event": [
                S("cl-12-6", f"{G} 12:6"),
                S("cl-12-7", f"{G} 12:7"),
                D("cl-stones", "You carry stones for the altar. Abram sets them one on another."),
                R("cl-12-8", f"{G} 12:8-9", "He moved on to a mountain east of Bethel, with Hai to the east, pitched his tent and built another altar there, and called upon the name of the LORD. Then he went on, still going toward the south."),
                S("cl-12-10", f"{G} 12:10"),
                R("cl-12-11", f"{G} 12:11-16", "Near Egypt, Abram asked Sarai to say she was his sister, for he feared the Egyptians would kill him because she was fair. The princes of Pharaoh praised her, and she was taken into Pharaoh's house, and Abram was given sheep, oxen, asses, servants and camels."),
                R("cl-12-17", f"{G} 12:17-20", "The LORD plagued Pharaoh and his house with great plagues because of Sarai. Pharaoh called Abram and asked why he had not said she was his wife, gave her back, and sent him away with all that he had."),
            ],
            "beats": [
                B("cl-moreh", "near oak", ["cl-12-6", "cl-12-7"], "Walk to the oak at Moreh."),
                B("cl-altar", "near altar", ["cl-stones"], "Carry stones to the altar."),
                B("cl-bethel", "near bethel", ["cl-12-8"], "Walk on toward Bethel."),
                B("cl-famine", "watch", ["cl-12-10"], "Watch the land."),
                B("cl-egypt", "ask", ["cl-12-11", "cl-12-17"], ask=("There is famine in the land. Where does Abram go?", [
                    opt("Down into Egypt", "cl-12-10"), opt("Back to Haran"), opt("Over the sea")])),
            ],
            "marks": [
                M("cl-12-6", "The plain of Moreh"),
                M("cl-12-7", "Unto thy seed will I give this land"),
                M("cl-12-10", "A grievous famine"),
                M("cl-12-17", "Great plagues on Pharaoh's house"),
            ],
        },
        {
            "id": "cl-parting", "title": "Room for two",
            "intro": [D("cl-back", "The household comes back up out of Egypt with more flocks than you can count. You count anyway.")],
            "tasks": [
                T("t-cl-shear", "tend sheep", "You lead three ewes to a patch of grass no one else has found."),
                T("t-cl-count", "count", "You count Lot's flocks and lose your place at forty."),
            ],
            "event": [
                R("cl-13-1", f"{G} 13:1-4", "Abram went up out of Egypt into the south, very rich in cattle, in silver and in gold, and came back to Bethel, to the place where he had built the altar at the first, and called on the name of the LORD."),
                R("cl-13-5", f"{G} 13:5-6", "Lot also had flocks and herds and tents, and the land could not bear them both, for their substance was great."),
                S("cl-13-7", f"{G} 13:7"),
                S("cl-13-8", f"{G} 13:8"),
                S("cl-13-9", f"{G} 13:9"),
                R("cl-13-10", f"{G} 13:10-11", "Lot lifted up his eyes and saw that all the plain of Jordan was well watered everywhere, like the garden of the LORD. He chose all the plain of Jordan and journeyed east, and they separated from each other."),
                R("cl-13-12", f"{G} 13:12-13", "Abram dwelled in the land of Canaan, and Lot in the cities of the plain, and pitched his tent toward Sodom. The men of Sodom were wicked and sinners before the LORD exceedingly."),
                R("cl-13-14", f"{G} 13:14-15", "After Lot had gone, the LORD told Abram to lift up his eyes and look north and south and east and west, for all the land he saw would be given to him and to his seed for ever."),
                S("cl-13-16", f"{G} 13:16"),
                S("cl-13-17", f"{G} 13:17"),
                S("cl-13-18", f"{G} 13:18"),
            ],
            "beats": [
                B("cl-return", "watch", ["cl-13-1", "cl-13-5"], "Watch the herds at Bethel."),
                B("cl-strife", "near herdmen", ["cl-13-7"], "Go to the herdsmen at the water."),
                B("cl-offer", "watch", ["cl-13-8", "cl-13-9"], "Watch Abram and Lot."),
                B("cl-choice", "ask", ["cl-13-10", "cl-13-12"], ask=("Which land does Lot choose?", [
                    opt("The plain of Jordan, well watered", "cl-13-10"), opt("The hills of Bethel"), opt("The land of Egypt")])),
                B("cl-look", "near abram", ["cl-13-14", "cl-13-16"], "Stand near Abram on the hill."),
                B("cl-mamre", "near mamre", ["cl-13-17", "cl-13-18"], "Walk with the household to Mamre."),
            ],
            "marks": [
                M("cl-13-7", "Strife between the herdmen"),
                M("cl-13-8", "Let there be no strife, for we be brethren"),
                M("cl-13-10", "Well watered everywhere"),
                M("cl-13-16", "Thy seed as the dust of the earth"),
                M("cl-13-18", "The plain of Mamre, in Hebron"),
            ],
        },
        {
            "id": "cl-stars", "title": "The night of the stars",
            "intro": [D("cl-night", "The fires are low at Mamre. You cannot sleep, so you sit at the edge of the tents and look up.")],
            "tasks": [T("t-cl-fire", "tend fire", "You add a stick to the fire and watch the sparks climb.")],
            "event": [
                S("cl-15-1", f"{G} 15:1"),
                R("cl-15-2", f"{G} 15:2-4", "Abram said he went childless, and that a servant born in his house, Eliezer of Damascus, would be his heir. The word of the LORD came to him that this man would not be his heir, but one who would come out of his own body."),
                D("cl-out", "Abram walks out past the tents into the open. You follow at a distance, quiet."),
                S("cl-15-5", f"{G} 15:5"),
                S("cl-15-6", f"{G} 15:6"),
            ],
            "beats": [
                B("cl-vision", "rest", ["cl-15-1", "cl-15-2"], "Rest by the fire."),
                B("cl-follow", "near abram", ["cl-out"], "Follow Abram out under the sky."),
                B("cl-count", "ask", ["cl-15-5", "cl-15-6"], ask=("What is Abram told to count?", [
                    opt("The stars", "cl-15-5"), opt("The sheep"), opt("The sand of the sea")])),
            ],
            "marks": [
                M("cl-15-1", "I am thy shield"),
                M("cl-15-5", "Tell the stars, if thou be able"),
                M("cl-15-6", "Counted it to him for righteousness"),
            ],
        },
    ],
    "retell": {
        "teller": "The old servant", "listener": "A child",
        "intro": [D("rt-cl", "Years later, the servant is old and tells the road to a child at the fire. The child tells it back.")],
        "cards": [
            order("c-cl-order", "Put the journey in order.", "Start in Haran and end under the stars.",
                  ("Abram leaves Haran", "cl-12-4"), ("An altar at Sichem, by Moreh", "cl-12-7"),
                  ("Famine, and the trip into Egypt", "cl-12-10"), ("Lot chooses the plain of Jordan", "cl-13-10"),
                  ("Abram is told to count the stars", "cl-15-5")),
            pick("c-cl-age", "How old was Abram when he left Haran?", "Older than most travelers.",
                 opt("Seventy and five", "cl-12-4"), opt("Forty"), opt("Ninety and nine")),
            pick("c-cl-why", "Why did Abram and Lot part?", "Think of the flocks.",
                 opt("The land could not bear them both, and their herdmen quarreled", "cl-13-7"),
                 opt("Lot wanted to go back to Egypt"), opt("Abram sent Lot away for a wrong he did")),
            pick("c-cl-dust", "Abram's seed would be as many as what, on the hill at Bethel?", "Something under your feet.",
                 opt("The dust of the earth", "cl-13-16"), opt("The leaves of the oak"), opt("The drops of rain")),
            pick("c-cl-believe", "What happened when Abram believed?", "The last line of the night.",
                 opt("The LORD counted it to him for righteousness", "cl-15-6"), opt("The stars fell"), opt("He became king of Canaan")),
        ],
    },
}

camp = [
    {"id": "abram", "kind": "person", "figure": "man", "x": 470, "y": 300},
    {"id": "sarai", "kind": "person", "figure": "woman", "x": 520, "y": 320},
    {"id": "lot", "kind": "person", "figure": "man", "x": 610, "y": 330},
]
tents = [{"id": f"tent{i}", "kind": "tent", "x": x, "y": y} for i, (x, y) in enumerate([(180, 220), (300, 190), (700, 200), (820, 240)])]

look = {
    "player": "child",
    "spots": {
        "donkeys": {"x": 760, "y": 460}, "oak": {"x": 300, "y": 330}, "altar": {"x": 360, "y": 360},
        "bethel": {"x": 820, "y": 240}, "herdmen": {"x": 640, "y": 470}, "mamre": {"x": 160, "y": 330},
    },
    "scenes": {
        "cl-haran": {
            "mode": "land", "biome": "city", "player": {"x": 480, "y": 520},
            "props": tents + [{"id": "well", "kind": "well", "x": 120, "y": 470},
                              {"id": "wall", "kind": "wall", "x": 480, "y": 110, "w": 960, "h": 70}],
            "actors": camp, "herd": [["goat", 4], ["bird", 3]],
            "herdArea": {"x": 640, "y": 420, "w": 260, "h": 120},
        },
        "cl-road": {
            "mode": "land", "biome": "dry", "player": {"x": 80, "y": 480},
            "props": [{"id": "oak", "kind": "tree", "x": 300, "y": 300, "w": 110},
                      {"id": "hill", "kind": "hilltop", "x": 820, "y": 240}],
            "actors": [{**a, "x": a["x"] - 320, "y": a["y"] + 150} for a in camp],
            "herd": [["lamb", 4], ["goat", 2]], "herdArea": {"x": 100, "y": 440, "w": 300, "h": 120},
        },
        "cl-parting": {
            "mode": "land", "biome": "pasture", "player": {"x": 480, "y": 520}, "river": {"y": 500, "width": 26},
            "props": [{"id": "altar", "kind": "altar", "x": 480, "y": 200}, {"id": "hill", "kind": "hilltop", "x": 480, "y": 240}] + tents,
            "actors": camp + [{"id": "herdmen", "kind": "person", "figure": "man", "x": 640, "y": 450},
                              {"id": "herd2", "kind": "person", "figure": "man", "x": 690, "y": 470}],
            "herd": [["lamb", 8], ["goat", 4], ["cow", 3]], "herdArea": {"x": 140, "y": 300, "w": 680, "h": 170},
        },
        "cl-stars": {
            "mode": "land", "biome": "pasture", "light": "night", "player": {"x": 300, "y": 420},
            "props": tents + [{"id": "fire", "kind": "hearth", "x": 260, "y": 400}],
            "actors": [{"id": "abram", "kind": "person", "figure": "man", "x": 520, "y": 330}],
            "effects": {"stars": True},
        },
    },
    "cues": {
        "cl-alone": {"set": {"abram": {"x": 480, "y": 400}}, "wind": True},
        "cl-12-5": {"set": {"abram": {"x": 1000, "y": 440}, "sarai": {"x": 1000, "y": 470}, "lot": {"x": 1000, "y": 500}}},
        "cl-12-7": {"props": {"id": "altar", "kind": "altar", "x": 360, "y": 380}},
        "cl-12-8": {"props": {"id": "altar2", "kind": "altar", "x": 820, "y": 190}},
        "cl-12-10": {"biome": "desert"},
        "cl-12-11": {"effects": {"dim": 0.25}},
        "cl-13-7": {"set": {"herdmen": {"x": 560, "y": 440}, "herd2": {"x": 600, "y": 450}}},
        "cl-13-10": {"set": {"lot": {"x": 1020, "y": 380}, "herd2": {"x": 1020, "y": 420}}},
        "cl-13-14": {"set": {"abram": {"x": 480, "y": 250}}},
        "cl-13-18": {"set": {"abram": {"x": 160, "y": 320}, "sarai": {"x": 190, "y": 340}}},
        "cl-out": {"set": {"abram": {"x": 700, "y": 260}}},
        "cl-15-5": {"effects": {"presence": {"x": 700, "y": 120, "r": 40}}},
    },
    "lineSounds": {"cl-12-1": "soft_wind_over_waters", "cl-15-5": "soft_light_burst"},
    "loops": {"land": [["soft_ambient_garden", 0.25]]},
    "intro": ["You are a servant child in Abram's household at Haran. Carry, pack and walk with the household, and see where the road goes."],
}

if __name__ == "__main__":
    build(chapter, look)
