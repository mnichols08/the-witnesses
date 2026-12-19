"""Chapter 13: The Coat (Genesis 37). A herd boy who works with Jacob's sons.

The pit and the sale are seen from the edge of the flock. The boy is a
hired hand: he does not speak or act in the story.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

G = "Genesis"

chapter = {
    "id": "13-the-coat", "number": 13, "title": "The Coat", "witness": "A herd boy at Dothan",
    "passages": [f"{G} 37:1-36"],
    "words": [
        W("כְּתֹנֶת פַּסִּים", "ketonet passim", "a coat of many colours; perhaps a long coat with sleeves", f"{G} 37:3"),
        W("חֲלוֹם", "chalom", "dream", f"{G} 37:5"),
        W("בּוֹר", "bor", "pit; a cistern", f"{G} 37:24"),
    ],
    "scenes": [
        {
            "id": "ct-dreams", "title": "Two dreams",
            "intro": [D("ct-you", "You are a herd boy hired to help with the flocks of Jacob's sons. They are many brothers, and loud.")],
            "tasks": [T("t-ct-tend", "tend flock", "You walk the edge of the flock, turning back the ones that stray.")],
            "event": [
                R("ct-37-1", f"{G} 37:1-2", "Jacob dwelt in the land of Canaan. Joseph, being seventeen years old, was feeding the flock with his brethren, and brought to his father their evil report."),
                S("ct-37-3", f"{G} 37:3"),
                S("ct-37-4", f"{G} 37:4"),
                S("ct-37-5", f"{G} 37:5"),
                R("ct-37-6", f"{G} 37:6-8", "He told them his dream: they were binding sheaves in the field, and his sheaf arose and stood upright, and their sheaves stood round about and made obeisance to his sheaf. His brethren said, shalt thou indeed reign over us? And they hated him yet the more."),
                S("ct-37-9", f"{G} 37:9"),
                R("ct-37-10", f"{G} 37:10-11", "He told it to his father too, and his father rebuked him, asking, shall I and thy mother and thy brethren indeed come to bow down ourselves to thee to the earth? His brethren envied him, but his father observed the saying."),
            ],
            "beats": [
                B("ct-report", "watch", ["ct-37-1", "ct-37-3", "ct-37-4"], "Watch the brothers in the field."),
                B("ct-sheaves", "near joseph", ["ct-37-5", "ct-37-6"], "Go closer to hear Joseph."),
                B("ct-stars", "ask", ["ct-37-9"], ask=("In the second dream, what bowed to Joseph?", [
                    opt("The sun, the moon and eleven stars", "ct-37-9"), opt("Seven fat cows"), opt("Twelve sheaves")])),
                B("ct-rebuke", "watch", ["ct-37-10"], "Watch Jacob."),
            ],
            "marks": [
                M("ct-37-3", "A coat of many colours"),
                M("ct-37-4", "Could not speak peaceably unto him"),
                M("ct-37-6", "Your sheaves made obeisance to my sheaf"),
                M("ct-37-9", "The sun and the moon and the eleven stars"),
            ],
        },
        {
            "id": "ct-dothan", "title": "Dothan",
            "intro": [D("ct-far", "The brothers take the flocks far north to Shechem, then on to Dothan. You go with them.")],
            "tasks": [T("t-ct-water", "water flock", "You lead the sheep to a muddy pool and wait while they drink.")],
            "event": [
                R("ct-37-12", f"{G} 37:12-14", "His brethren went to feed their father's flock in Shechem, and Israel sent Joseph from the vale of Hebron to see whether it was well with his brethren and with the flocks."),
                R("ct-37-15", f"{G} 37:15-17", "A man found him wandering in the field, and told him the brothers had gone, saying, let us go to Dothan. Joseph went after them, and found them in Dothan."),
                S("ct-37-18", f"{G} 37:18"),
                R("ct-37-19", f"{G} 37:19-20", "They said one to another, behold, this dreamer cometh. Let us slay him and cast him into some pit, and say some evil beast hath devoured him, and we shall see what will become of his dreams."),
                R("ct-37-21", f"{G} 37:21-22", "Reuben heard it and delivered him out of their hands, saying, let us not kill him, shed no blood, but cast him into this pit in the wilderness. He meant to rid him out of their hands and bring him back to his father."),
                R("ct-37-23", f"{G} 37:23", "When Joseph was come to his brethren, they stript Joseph out of his coat, his coat of many colours that was on him."),
                S("ct-37-24", f"{G} 37:24"),
            ],
            "beats": [
                B("ct-sent", "watch", ["ct-37-12", "ct-37-15"], "Watch the road from the south."),
                B("ct-afar", "near ridge", ["ct-37-18", "ct-37-19"], "Go up to the ridge with the brothers."),
                B("ct-reuben", "watch", ["ct-37-21"], "Watch the eldest brother."),
                B("ct-pit", "ask", ["ct-37-23", "ct-37-24"], ask=("What did they do with Joseph?", [
                    opt("Took his coat and cast him into an empty pit", "ct-37-24"), opt("Sent him home to his father"), opt("Tied him to a tree")])),
            ],
            "marks": [
                M("ct-37-18", "When they saw him afar off"),
                M("ct-37-21", "Let us not kill him"),
                M("ct-37-24", "The pit was empty, there was no water in it"),
            ],
        },
        {
            "id": "ct-traders", "title": "Twenty pieces of silver",
            "intro": [D("ct-eat", "The brothers sit down to eat bread. You are given a piece and do not eat it.")],
            "event": [
                S("ct-37-25", f"{G} 37:25"),
                R("ct-37-26", f"{G} 37:26-27", "Judah said, what profit is it if we slay our brother and conceal his blood? Come, let us sell him to the Ishmeelites, and let not our hand be upon him, for he is our brother and our flesh. And his brethren were content."),
                S("ct-37-28", f"{G} 37:28"),
                D("ct-gone", "The camels go on down the road toward Egypt. You watch until they are small."),
                R("ct-37-29", f"{G} 37:29-30", "Reuben returned to the pit, and Joseph was not in it. He rent his clothes, and went to his brethren and said, the child is not, and I, whither shall I go?"),
            ],
            "beats": [
                B("ct-caravan", "near road", ["ct-37-25"], "Look toward the road from Gilead."),
                B("ct-sell", "watch", ["ct-37-26"], "Watch the brothers."),
                B("ct-price", "ask", ["ct-37-28"], ask=("For how much did they sell Joseph?", [
                    opt("Twenty pieces of silver", "ct-37-28"), opt("Thirty pieces of gold"), opt("A camel")])),
                B("ct-empty", "near pit", ["ct-gone", "ct-37-29"], "Go to the pit."),
            ],
            "marks": [
                M("ct-37-25", "Spicery and balm and myrrh"),
                M("ct-37-28", "Twenty pieces of silver"),
                M("ct-37-29", "Joseph was not in the pit"),
            ],
        },
        {
            "id": "ct-father", "title": "The coat brought home",
            "intro": [D("ct-home", "The walk home takes days. No one speaks to you, and you do not ask anything.")],
            "event": [
                R("ct-37-31", f"{G} 37:31-32", "They took Joseph's coat, killed a kid of the goats, and dipped the coat in the blood, and brought it to their father, and said, this have we found: know now whether it be thy son's coat or no."),
                S("ct-37-33", f"{G} 37:33"),
                R("ct-37-34", f"{G} 37:34-35", "Jacob rent his clothes, put sackcloth upon his loins, and mourned for his son many days. All his sons and daughters rose up to comfort him, but he refused to be comforted, and said, I will go down into the grave unto my son mourning. Thus his father wept for him."),
                S("ct-37-36", f"{G} 37:36"),
            ],
            "beats": [
                B("ct-show", "near jacob", ["ct-37-31", "ct-37-33"], "Walk to Jacob's tent behind the brothers."),
                B("ct-mourn", "watch", ["ct-37-34"], "Stay back and watch."),
                B("ct-egypt", "ask", ["ct-37-36"], ask=("Where was Joseph sold at the end?", [
                    opt("Into Egypt, to Potiphar, captain of the guard", "ct-37-36"), opt("To Laban in Haran"), opt("To a king in Edom")])),
            ],
            "marks": [
                M("ct-37-33", "It is my son's coat"),
                M("ct-37-34", "He refused to be comforted"),
                M("ct-37-36", "Potiphar, captain of the guard"),
            ],
        },
    ],
    "retell": {
        "teller": "The old herd boy", "listener": "A child",
        "intro": [D("rt-ct", "The herd boy, an old man now, has never told this story aloud before. The child tells it back.")],
        "cards": [
            pick("c-ct-coat", "What did Israel make for Joseph?", "It made his brothers hate him.",
                 opt("A coat of many colours", "ct-37-3"), opt("A golden ring"), opt("A shepherd's staff")),
            pick("c-ct-dream", "In Joseph's first dream, what bowed to his sheaf?", "In the field.",
                 opt("His brothers' sheaves", "ct-37-6"), opt("The trees"), opt("The flocks")),
            pick("c-ct-reuben", "Who said, let us not kill him?", "The eldest.",
                 opt("Reuben", "ct-37-21"), opt("Judah"), opt("Simeon")),
            order("c-ct-order", "Put these in order.", "From the coat to Egypt.",
                  ("Israel makes Joseph a coat of many colours", "ct-37-3"), ("Joseph dreams of the sun, moon and stars", "ct-37-9"),
                  ("The brothers cast him into a pit", "ct-37-24"), ("He is sold for twenty pieces of silver", "ct-37-28"),
                  ("They bring the coat to their father", "ct-37-31")),
            pick("c-ct-price", "What was the price?", "Silver.",
                 opt("Twenty pieces of silver", "ct-37-28"), opt("Ten shekels of gold"), opt("Seven ewe lambs")),
        ],
    },
}

brothers = [{"id": f"br{i}", "kind": "person", "figure": "man", "x": 380 + (i % 5) * 60, "y": 320 + (i // 5) * 50} for i in range(10)]

look = {
    "player": "child",
    "spots": {"ridge": {"x": 700, "y": 260}, "road": {"x": 860, "y": 220}, "pit": {"x": 480, "y": 420}},
    "scenes": {
        "ct-dreams": {
            "mode": "land", "biome": "pasture", "player": {"x": 200, "y": 480}, "props": [{"id": "sheaves", "kind": "sheaves", "x": 760, "y": 470, "n": 4}],
            "actors": brothers + [{"id": "joseph", "kind": "person", "figure": "man", "x": 520, "y": 440}],
            "herd": [["lamb", 10], ["goat", 4]], "herdArea": {"x": 100, "y": 300, "w": 260, "h": 240},
        },
        "ct-dothan": {
            "mode": "land", "biome": "pasture", "player": {"x": 260, "y": 470},
            "props": [{"id": "hill", "kind": "hilltop", "x": 720, "y": 300}, {"id": "pit", "kind": "pit", "x": 480, "y": 420}],
            "actors": brothers,
            "herd": [["lamb", 10], ["goat", 4]], "herdArea": {"x": 100, "y": 380, "w": 300, "h": 160},
        },
        "ct-traders": {
            "mode": "land", "biome": "pasture", "player": {"x": 300, "y": 500},
            "props": [{"id": "hill", "kind": "hilltop", "x": 720, "y": 300}, {"id": "pit", "kind": "pit", "x": 480, "y": 420}],
            "actors": brothers,
            "herd": [["lamb", 10], ["goat", 4]], "herdArea": {"x": 100, "y": 380, "w": 260, "h": 160},
        },
        "ct-father": {
            "mode": "land", "biome": "dry", "light": "evening", "player": {"x": 860, "y": 500},
            "props": [{"id": "tent", "kind": "tent", "x": 300, "y": 230}, {"id": "tent2", "kind": "tent", "x": 160, "y": 280}],
            "actors": [{"id": "jacob", "kind": "person", "figure": "man", "x": 320, "y": 290}] + [{**b, "x": b["x"] + 280, "y": b["y"] + 100} for b in brothers[:6]],
        },
    },
    "cues": {
        "ct-37-6": {"props": {"id": "sheaves", "kind": "sheaves", "x": 760, "y": 470, "n": 6}},
        "ct-37-15": {"add": {"id": "joseph", "kind": "person", "figure": "man", "x": 900, "y": 560}},
        "ct-37-18": {"set": {"joseph": {"x": 820, "y": 480}}},
        "ct-37-23": {"set": {"joseph": {"x": 520, "y": 410}}},
        "ct-37-24": {"remove": ["joseph"]},
        "ct-37-25": {"props": [{"id": f"tr{i}", "kind": "beast", "beast": "camel", "x": 820 + i * 50, "y": 200 + i * 6, "load": True} for i in range(3)]},
        "ct-37-28": {"add": {"id": "joseph", "kind": "person", "figure": "man", "x": 780, "y": 230}},
        "ct-gone": {"removeProps": ["tr0", "tr1", "tr2"], "remove": ["joseph"]},
        "ct-37-31": {"set": {"br0": {"x": 380, "y": 320}}},
        "ct-37-34": {"effects": {"dim": 0.25}},
    },
    "lineSounds": {},
    "loops": {"land": [["soft_ambient_garden", 0.25]]},
    "intro": ["You are a herd boy hired to help Jacob's sons with the flocks. Tend the sheep, keep to the edge, and watch the brothers."],
}

if __name__ == "__main__":
    build(chapter, look)
