"""Chapter 11: Laban's Wells (Genesis 28:10-22, 29:1-30, 30:25-43, 31:17-21). A young shepherd.

The shepherd is at the well when Jacob arrives, and hears the dream at
Bethel when Jacob tells it. Genesis 30:37 is disputed between KJV copies
and is retold. The births of Genesis 29:31-30:24 are left for the codex.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

G = "Genesis"

chapter = {
    "id": "11-labans-wells", "number": 11, "title": "Laban's Wells", "witness": "A young shepherd at Laban's wells",
    "passages": [f"{G} 28:10-22", f"{G} 29:1-30", f"{G} 30:25-43", f"{G} 31:17-21"],
    "words": [
        W("סֻלָּם", "sulam", "ladder; a stairway", f"{G} 28:12"),
        W("בֵּית־אֵל", "Beit El", "Bethel; house of God", f"{G} 28:19"),
        W("נָקֹד", "nakod", "speckled", f"{G} 30:32"),
    ],
    "scenes": [
        {
            "id": "lb-well", "title": "The stone on the well",
            "intro": [
                D("lb-you", "You are a young shepherd in the land of the people of the east. Your flock waits with the others at the well."),
                D("lb-rule", "The stone over the well is too big for one. Every day you wait until all the flocks are gathered."),
            ],
            "tasks": [T("t-lb-count", "count", "You count your sheep as they bunch at the trough: twelve, and one lame.")],
            "event": [
                R("lb-29-1", f"{G} 29:1", "Jacob went on his journey and came into the land of the people of the east."),
                S("lb-29-2", f"{G} 29:2"),
                R("lb-29-3", f"{G} 29:3", "There all the flocks were gathered, and they rolled the stone from the well's mouth and watered the sheep, and put the stone again in its place."),
                R("lb-29-4", f"{G} 29:4-6", "Jacob asked the shepherds where they were from. Of Haran, they said. He asked if they knew Laban the son of Nahor. We know him, they said, and he is well, and here is Rachel his daughter coming with the sheep."),
                R("lb-29-7", f"{G} 29:7-8", "He said it was still high day, and told them to water the sheep and go feed them. They said they could not, until all the flocks were gathered and the stone was rolled away."),
                S("lb-29-9", f"{G} 29:9"),
                S("lb-29-10", f"{G} 29:10"),
                S("lb-29-11", f"{G} 29:11"),
                R("lb-29-12", f"{G} 29:12-14", "Jacob told Rachel he was her father's kinsman, Rebekah's son, and she ran and told her father. Laban ran to meet him, embraced and kissed him, and brought him to his house, and said, surely thou art my bone and my flesh. Jacob stayed with him the space of a month."),
                D("lb-dream", "One night at the fire Jacob tells of a dream he had on the road from Beersheba. You sit close to hear."),
                S("lb-28-10", f"{G} 28:10"),
                R("lb-28-11", f"{G} 28:11", "He lighted on a certain place and stayed the night because the sun was set, and took of the stones of that place for his pillows."),
                S("lb-28-12", f"{G} 28:12"),
                R("lb-28-13", f"{G} 28:13-15", "The LORD stood above it and said he was the God of Abraham and Isaac, that the land he lay on would be given to him and his seed, his seed would be as the dust of the earth, in him all families would be blessed, and he would be kept wherever he went and brought again into this land."),
                S("lb-28-16", f"{G} 28:16"),
                S("lb-28-17", f"{G} 28:17"),
                S("lb-28-18", f"{G} 28:18"),
                R("lb-28-19", f"{G} 28:19", "He called the name of that place Bethel, but the city was called Luz at the first."),
                R("lb-28-20", f"{G} 28:20-22", "Jacob vowed that if God would be with him, give him bread and raiment, and bring him again to his father's house in peace, then the LORD would be his God, the stone would be God's house, and he would give a tenth of all he was given."),
            ],
            "beats": [
                B("lb-arrive", "watch", ["lb-29-1", "lb-29-2", "lb-29-3"], "Wait at the well with the other shepherds."),
                B("lb-ask", "near jacob", ["lb-29-4", "lb-29-7"], "Go to the stranger."),
                B("lb-rachel", "watch", ["lb-29-9"], "Watch the shepherdess come."),
                B("lb-stone", "ask", ["lb-29-10", "lb-29-11", "lb-29-12"], ask=("Jacob sees Rachel. What does he do?", [
                    opt("Rolls the stone from the well and waters her flock", "lb-29-10"), opt("Waits for the other shepherds"), opt("Runs to Laban's house")])),
                B("lb-night", "rest", ["lb-dream", "lb-28-10", "lb-28-11", "lb-28-12"], "Sit by the fire and rest."),
                B("lb-above", "watch", ["lb-28-13", "lb-28-16", "lb-28-17"], "Keep listening."),
                B("lb-pillar", "ask", ["lb-28-18", "lb-28-19", "lb-28-20"], ask=("What did Jacob do with the stone he slept on?", [
                    opt("Set it up for a pillar and poured oil on it", "lb-28-18"), opt("Threw it into the well"), opt("Carried it with him")])),
            ],
            "marks": [
                M("lb-29-2", "A great stone upon the well's mouth"),
                M("lb-29-10", "Rolled the stone from the well's mouth"),
                M("lb-28-12", "A ladder set up on the earth"),
                M("lb-28-17", "The gate of heaven"),
                M("lb-28-18", "Set it up for a pillar"),
            ],
        },
        {
            "id": "lb-years", "title": "Seven years",
            "intro": [D("lb-work", "Jacob works with the flocks now. He is up before you are, every day.")],
            "tasks": [T("t-lb-water", "water flock", "You pour water into the trough and pull the greedy ram back by the horn.")],
            "event": [
                R("lb-29-15", f"{G} 29:15", "Laban asked Jacob what his wages should be, for he should not serve him for nothing."),
                S("lb-29-16", f"{G} 29:16"),
                S("lb-29-17", f"{G} 29:17"),
                S("lb-29-18", f"{G} 29:18"),
                R("lb-29-19", f"{G} 29:19", "Laban said it was better to give her to him than to another man, and told him to abide."),
                S("lb-29-20", f"{G} 29:20"),
                R("lb-29-21", f"{G} 29:21-24", "When the days were fulfilled, Laban made a feast. In the evening he brought Leah his daughter to Jacob, and gave her Zilpah his handmaid."),
                S("lb-29-25", f"{G} 29:25"),
                R("lb-29-26", f"{G} 29:26-27", "Laban said it must not be done in their country to give the younger before the firstborn, and told him to fulfil her week, and Rachel would be given too, for seven more years of service."),
                R("lb-29-28", f"{G} 29:28-30", "Jacob did so. Laban gave him Rachel his daughter also, with Bilhah her handmaid. Jacob loved Rachel more than Leah, and served with Laban seven other years."),
            ],
            "beats": [
                B("lb-wages", "near laban", ["lb-29-15", "lb-29-16", "lb-29-17"], "Go to Laban's tent with the evening count."),
                B("lb-seven", "ask", ["lb-29-18"], ask=("How long will Jacob serve for Rachel?", [
                    opt("Seven years", "lb-29-18"), opt("One year"), opt("Forty days")])),
                B("lb-few", "rest", ["lb-29-19", "lb-29-20"], "Rest as the years go by."),
                B("lb-feast", "near feast", ["lb-29-21"], "Carry water to the wedding feast."),
                B("lb-morning", "watch", ["lb-29-25", "lb-29-26", "lb-29-28"], "Watch in the morning."),
            ],
            "marks": [
                M("lb-29-17", "Leah was tender eyed; Rachel was beautiful"),
                M("lb-29-20", "But a few days, for the love he had to her"),
                M("lb-29-25", "In the morning, behold, it was Leah"),
                M("lb-29-28", "Seven other years"),
            ],
        },
        {
            "id": "lb-flocks", "title": "Speckled and spotted",
            "intro": [D("lb-grown", "You are grown now too. Fourteen years have gone, and Jacob has children of his own.")],
            "tasks": [
                T("t-lb-shear", "shear", "You hold a ewe still between your knees while the wool comes away."),
                T("t-lb-sort", "sort flock", "You push the speckled goats one way and the plain ones the other."),
            ],
            "event": [
                R("lb-30-25", f"{G} 30:25-30", "When Rachel had born Joseph, Jacob asked Laban to send him away to his own place. Laban said he had learned that the LORD had blessed him for Jacob's sake, and told him to name his wages. Jacob said that Laban's little had increased to a multitude since he came."),
                R("lb-30-31", f"{G} 30:31-34", "Jacob asked for nothing but this: he would pass through the flock and take out every speckled and spotted one, and every brown one among the sheep, and of such would be his hire. Laban said, behold, I would it might be according to thy word."),
                R("lb-30-35", f"{G} 30:35-36", "That day Laban removed the ringstraked and spotted he goats and the speckled and spotted she goats and the brown sheep, gave them to his sons, and set three days' journey between himself and Jacob. Jacob fed the rest of Laban's flocks."),
                R("lb-30-37", f"{G} 30:37-42", "Jacob took rods of green poplar, hazel and chestnut and peeled white streaks in them, and set them in the watering troughs before the flocks. The flocks brought forth cattle ringstraked, speckled and spotted. He set the rods before the stronger cattle, and not before the feeble, so the feebler were Laban's and the stronger Jacob's."),
                S("lb-30-43", f"{G} 30:43"),
            ],
            "beats": [
                B("lb-ask-go", "watch", ["lb-30-25"], "Watch Jacob go to Laban."),
                B("lb-hire", "ask", ["lb-30-31", "lb-30-35"], ask=("What does Jacob ask for as his hire?", [
                    opt("Every speckled and spotted one", "lb-30-31"), opt("Half of Laban's gold"), opt("The best camel")])),
                B("lb-rods", "near troughs", ["lb-30-37"], "Go to the watering troughs."),
                B("lb-rich", "watch", ["lb-30-43"], "Watch the flocks grow."),
            ],
            "marks": [
                M("lb-30-31", "Speckled and spotted"),
                M("lb-30-37", "Peeled rods in the troughs"),
                M("lb-30-43", "The man increased exceedingly"),
            ],
        },
        {
            "id": "lb-flight", "title": "Gone at night",
            "intro": [D("lb-quiet", "Laban has gone off to shear his sheep, three days away. The camp is quiet, and then it is not.")],
            "tasks": [T("t-lb-help", "help load", "You tie a bundle to a camel with a knot your father taught you.")],
            "event": [
                R("lb-31-17", f"{G} 31:17-18", "Jacob rose up and set his sons and his wives upon camels, and carried away all his cattle and his goods that he had gotten in Padanaram, to go to Isaac his father in the land of Canaan."),
                R("lb-31-19", f"{G} 31:19", "Laban went to shear his sheep, and Rachel had stolen the images that were her father's."),
                R("lb-31-20", f"{G} 31:20-21", "Jacob stole away unawares to Laban, in that he told him not that he fled. He fled with all that he had, passed over the river, and set his face toward mount Gilead."),
                D("lb-left", "By morning the tents are gone. Only the troughs and the peeled rods are left, and the big stone on the well."),
            ],
            "beats": [
                B("lb-camels", "near camels", ["lb-31-17"], "Go to the camels."),
                B("lb-images", "watch", ["lb-31-19", "lb-31-20"], "Watch the camp."),
                B("lb-empty", "near well", ["lb-left"], "Walk back to the well in the morning."),
            ],
            "marks": [
                M("lb-31-19", "Rachel had stolen the images"),
                M("lb-31-20", "Set his face toward mount Gilead"),
            ],
        },
    ],
    "retell": {
        "teller": "The old shepherd", "listener": "A child",
        "intro": [D("rt-lb", "The shepherd, old now, still waits for the stone to be rolled away. He tells the child, and the child tells it back.")],
        "cards": [
            pick("c-lb-stone", "What did Jacob do when he first saw Rachel at the well?", "The other shepherds could not do it alone.",
                 opt("Rolled the stone away and watered her flock", "lb-29-10"), opt("Asked her for water"), opt("Ran to tell Laban")),
            pick("c-lb-ladder", "What did Jacob dream of on the way?", "Angels went up and down it.",
                 opt("A ladder whose top reached to heaven", "lb-28-12"), opt("Seven fat cows"), opt("Stars bowing down")),
            pick("c-lb-name", "What did he call the place of the dream?", "House of God.",
                 opt("Bethel", "lb-28-19"), opt("Beersheba"), opt("Gilead")),
            order("c-lb-order", "Put these in order.", "From the well to the night he fled.",
                  ("Jacob rolls the stone from the well", "lb-29-10"), ("He serves seven years for Rachel", "lb-29-20"),
                  ("In the morning, it was Leah", "lb-29-25"), ("He asks for the speckled and spotted", "lb-30-31"),
                  ("He flees toward mount Gilead", "lb-31-20")),
            pick("c-lb-years", "How did the seven years seem to Jacob?", "Because of love.",
                 opt("But a few days", "lb-29-20"), opt("Like forty years"), opt("Long and bitter")),
        ],
    },
}

shepherds = [{"id": f"sh{i}", "kind": "person", "figure": "man", "x": x, "y": y} for i, (x, y) in enumerate([(380, 340), (560, 330), (620, 380)])]

look = {
    "player": "child",
    "spots": {"feast": {"x": 480, "y": 380}, "troughs": {"x": 470, "y": 420}, "camels": {"x": 720, "y": 420}, "well": {"x": 480, "y": 330}},
    "scenes": {
        "lb-well": {
            "mode": "land", "biome": "pasture", "player": {"x": 300, "y": 470},
            "props": [{"id": "well", "kind": "well", "x": 480, "y": 330, "rope": False}, {"id": "stone", "kind": "rock", "x": 480, "y": 322, "r": 30}],
            "actors": shepherds + [{"id": "jacob", "kind": "person", "figure": "man", "x": 860, "y": 420, "carry": "staff"}],
            "herd": [["lamb", 10], ["goat", 3]], "herdArea": {"x": 160, "y": 380, "w": 640, "h": 160},
        },
        "lb-years": {
            "mode": "land", "biome": "pasture", "player": {"x": 300, "y": 470},
            "props": [{"id": "house", "kind": "stonehouse", "x": 300, "y": 230, "w": 160},
                      {"id": "tent", "kind": "tent", "x": 620, "y": 220}, {"id": "well", "kind": "well", "x": 760, "y": 420}],
            "actors": [{"id": "laban", "kind": "person", "figure": "man", "x": 360, "y": 270},
                       {"id": "jacob", "kind": "person", "figure": "man", "x": 560, "y": 380, "carry": "staff"},
                       {"id": "leah", "kind": "person", "figure": "woman", "x": 300, "y": 280},
                       {"id": "rachel", "kind": "person", "figure": "woman", "x": 640, "y": 260}],
            "herd": [["lamb", 8], ["goat", 4]], "herdArea": {"x": 500, "y": 380, "w": 380, "h": 160},
        },
        "lb-flocks": {
            "mode": "land", "biome": "pasture", "player": {"x": 220, "y": 470},
            "props": [{"id": "troughs", "kind": "jars", "x": 470, "y": 440, "n": 6}],
            "actors": [{"id": "jacob", "kind": "person", "figure": "man", "x": 420, "y": 400, "carry": "staff"},
                       {"id": "laban", "kind": "person", "figure": "man", "x": 760, "y": 300}],
            "herd": [["goat", 8], ["lamb", 8]], "herdArea": {"x": 160, "y": 300, "w": 700, "h": 230},
        },
        "lb-flight": {
            "mode": "land", "biome": "pasture", "light": "night", "player": {"x": 300, "y": 470},
            "props": [{"id": "tent", "kind": "tent", "x": 620, "y": 220}, {"id": "well", "kind": "well", "x": 480, "y": 330, "rope": False},
                      {"id": "stone", "kind": "rock", "x": 480, "y": 322, "r": 30}]
            + [{"id": f"camel{i}", "kind": "beast", "beast": "camel", "x": 660 + i * 60, "y": 420, "load": True} for i in range(4)],
            "actors": [{"id": "jacob", "kind": "person", "figure": "man", "x": 640, "y": 380},
                       {"id": "rachel", "kind": "person", "figure": "woman", "x": 600, "y": 300}],
        },
    },
    "cues": {
        "lb-29-3": {"removeProps": "stone"},
        "lb-29-4": {"props": {"id": "stone", "kind": "rock", "x": 480, "y": 322, "r": 30}, "set": {"jacob": {"x": 420, "y": 370}}},
        "lb-29-9": {"add": {"id": "rachel", "kind": "person", "figure": "woman", "x": 200, "y": 300, "carry": "staff"}},
        "lb-29-10": {"props": {"id": "stone", "kind": "rock", "x": 560, "y": 360, "r": 30}, "set": {"rachel": {"x": 430, "y": 320}}},
        "lb-dream": {"light": "night", "props": {"id": "fire", "kind": "hearth", "x": 300, "y": 420}},
        "lb-28-12": {"effects": {"ladder": {"x": 700, "y": 400}}},
        "lb-28-16": {"effects": {"ladder": False}},
        "lb-29-21": {"light": "evening", "props": {"id": "feast", "kind": "table", "x": 480, "y": 400, "w": 200, "set": True}},
        "lb-29-25": {"light": "day"},
        "lb-31-17": {"set": {"jacob": {"x": 1020, "y": 400}, "rachel": {"x": 1020, "y": 430}}},
        "lb-left": {"light": "evening", "removeProps": ["tent", "camel0", "camel1", "camel2", "camel3"]},
    },
    "lineSounds": {"lb-28-12": "celestial_appearance", "lb-29-10": "land_rising"},
    "loops": {"land": [["soft_ambient_garden", 0.25]]},
    "intro": ["You are a young shepherd at the wells near Haran. Water the flocks, count them, and watch a stranger arrive from the west."],
}

if __name__ == "__main__":
    build(chapter, look)
