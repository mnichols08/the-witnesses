"""Chapter 3: The flood (Genesis 6:5-9:17). The witness is a dove.

The dove of Genesis 8 is the player: sent out, finding no rest, sent again
and coming back with an olive leaf. The deaths of Genesis 7:21-23 are told,
not shown. Genesis 6:1-4 and 9:18-29 are not in this chapter yet.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, opt, write, ROOT

G = "Genesis"
chapter = {
    "id": "03-the-flood", "number": 3, "title": "The Flood", "witness": "A dove",
    "passages": [f"{G} 6:5-9:17"],
    "words": [
        {"hebrew": "תֵּבָה", "translit": "tevah", "meaning": "ark, box; the same word is used for the basket of Moses", "ref": f"{G} 6:14"},
        {"hebrew": "יוֹנָה", "translit": "yonah", "meaning": "dove; also the name Jonah", "ref": f"{G} 8:8"},
        {"hebrew": "קֶשֶׁת", "translit": "keshet", "meaning": "bow; the same word as a warrior's bow", "ref": f"{G} 9:13"},
    ],
    "scenes": [
        {
            "id": "fl-telling", "title": "Noah",
            "intro": [D("fl-fire", "The old woman's voice is low tonight. She says this story is a long one, and a dove remembers it best.")],
            "event": [
                S("fl-6-5", f"{G} 6:5"),
                R("fl-6-6", f"{G} 6:6-7", "It grieved the LORD at his heart that he had made man, and he said he would destroy man, beast, creeping thing and fowl from the face of the earth."),
                S("fl-6-8", f"{G} 6:8"),
                R("fl-6-9", f"{G} 6:9-10", "Noah was a just man, perfect in his generations, and he walked with God. He had three sons: Shem, Ham and Japheth."),
                R("fl-6-11", f"{G} 6:11-12", "The earth was corrupt before God and filled with violence, for all flesh had corrupted his way."),
            ],
            "beats": [
                {"id": "fl-wicked", "when": "watch", "hint": "Listen to the old woman.", "lines": ["fl-6-5", "fl-6-6"]},
                {"id": "fl-grace", "when": "ask", "lines": ["fl-6-8", "fl-6-9", "fl-6-11"], "ask": ("Who found grace in the eyes of the LORD?", [
                    opt("Noah", "fl-6-8"), opt("Cain"), opt("Lamech")])},
            ],
            "marks": [
                {"id": "m-fl-grace", "label": "Noah found grace", "line": "fl-6-8"},
                {"id": "m-fl-sons", "label": "Shem, Ham and Japheth", "line": "fl-6-9"},
            ],
        },
        {
            "id": "fl-building", "title": "The ark",
            "intro": [D("fl-perch", "You are a dove. You perch on a beam of new wood and watch people work below you, day after day.")],
            "tasks": [
                {"id": "t-fl-coo", "verb": "coo", "lines": [D("tk-fl-coo", "You coo softly. A man below looks up, then goes back to his work.")]},
                {"id": "t-fl-preen", "verb": "preen", "lines": [D("tk-fl-preen", "You smooth your feathers with your beak.")]},
            ],
            "event": [
                R("fl-6-13", f"{G} 6:13", "God told Noah that the end of all flesh had come before him, for the earth was filled with violence, and he would destroy them with the earth."),
                S("fl-6-14", f"{G} 6:14"),
                S("fl-6-15", f"{G} 6:15"),
                S("fl-6-16", f"{G} 6:16"),
                R("fl-6-17", f"{G} 6:17-18", "God would bring a flood of waters to destroy all flesh, but with Noah he would establish his covenant: Noah, his sons, his wife and his sons' wives would come into the ark."),
                R("fl-6-19", f"{G} 6:19-21", "Two of every sort of living thing, male and female, would come to keep them alive, and Noah was to gather all food that is eaten, for them and for himself."),
                S("fl-6-22", f"{G} 6:22"),
            ],
            "beats": [
                {"id": "fl-near-ark", "when": "near ark", "hint": "Fly to the ark.", "lines": ["fl-6-13", "fl-6-14"]},
                {"id": "fl-size", "when": "ask", "lines": ["fl-6-15", "fl-6-16"], "ask": ("How long is the ark to be?", [
                    opt("Three hundred cubits", "fl-6-15"), opt("Forty cubits"), opt("A thousand cubits")])},
                {"id": "fl-covenant", "when": "watch", "hint": "Watch them build.", "lines": ["fl-6-17", "fl-6-19", "fl-6-22"]},
            ],
            "marks": [
                {"id": "m-fl-gopher", "label": "An ark of gopher wood", "line": "fl-6-14"},
                {"id": "m-fl-size", "label": "Three hundred cubits long", "line": "fl-6-15"},
            ],
        },
        {
            "id": "fl-boarding", "title": "Two and two",
            "intro": [D("fl-line", "The animals come out of the hills and fields. They walk toward the ark in a long, quiet line.")],
            "event": [
                R("fl-7-1", f"{G} 7:1-4", "The LORD told Noah to come into the ark with all his house: clean beasts by sevens, beasts not clean by two, fowls of the air by sevens. In seven days the rain would come, forty days and forty nights."),
                R("fl-7-5", f"{G} 7:5-6", "Noah did all that the LORD commanded. He was six hundred years old when the flood came."),
                R("fl-7-7", f"{G} 7:7-8", "Noah went in with his sons, his wife and his sons' wives, and the clean and unclean beasts, the fowls and every creeping thing came too."),
                S("fl-7-9", f"{G} 7:9"),
                R("fl-7-10", f"{G} 7:10-11", "After seven days the waters came. In Noah's six hundredth year, in the second month, on the seventeenth day, the fountains of the great deep were broken up and the windows of heaven were opened."),
                S("fl-7-12", f"{G} 7:12"),
                R("fl-7-13", f"{G} 7:13-15", "That same day Noah, Shem, Ham, Japheth, Noah's wife and his sons' three wives went into the ark, with every beast, cattle, creeping thing and bird of every sort, two and two of all flesh."),
                S("fl-7-16", f"{G} 7:16"),
            ],
            "beats": [
                {"id": "fl-come", "when": "watch", "hint": "Watch the animals.", "lines": ["fl-7-1", "fl-7-5", "fl-7-7", "fl-7-9"]},
                {"id": "fl-rain", "when": "ask", "lines": ["fl-7-10", "fl-7-12"], "ask": ("How long does the rain fall?", [
                    opt("Forty days and forty nights", "fl-7-12"), opt("Seven days"), opt("A hundred and fifty days")])},
                {"id": "fl-in", "when": "near ark", "hint": "Fly into the ark.", "lines": ["fl-7-13", "fl-7-16"]},
            ],
            "marks": [
                {"id": "m-fl-two", "label": "Two and two, male and female", "line": "fl-7-9"},
                {"id": "m-fl-forty", "label": "Forty days and forty nights", "line": "fl-7-12"},
                {"id": "m-fl-shut", "label": "The LORD shut him in", "line": "fl-7-16"},
            ],
        },
        {
            "id": "fl-waters", "title": "The waters",
            "intro": [D("fl-dark", "Inside the ark it is dark and close. Rain drums on the roof. You tuck your head under your wing.")],
            "event": [
                R("fl-7-17", f"{G} 7:17-20", "The waters increased and bore up the ark above the earth. They prevailed until every high hill under heaven was covered. Fifteen cubits upward the waters prevailed, and the mountains were covered."),
                R("fl-7-21", f"{G} 7:21-23", "All flesh that moved upon the earth died, fowl and cattle and beast and every man. Only Noah remained alive, and those with him in the ark."),
                S("fl-7-24", f"{G} 7:24"),
                S("fl-8-1", f"{G} 8:1"),
                R("fl-8-2", f"{G} 8:2-3", "The fountains of the deep and the windows of heaven were stopped, the rain was restrained, and after a hundred and fifty days the waters were abated."),
                S("fl-8-4", f"{G} 8:4"),
                R("fl-8-5", f"{G} 8:5", "The waters went down until the tenth month, and on its first day the tops of the mountains were seen."),
            ],
            "beats": [
                {"id": "fl-rest", "when": "rest", "hint": "Rest in the dark of the ark.", "lines": ["fl-7-17", "fl-7-21", "fl-7-24"]},
                {"id": "fl-wind", "when": "watch", "hint": "Listen.", "lines": ["fl-8-1", "fl-8-2"]},
                {"id": "fl-ararat", "when": "ask", "lines": ["fl-8-4", "fl-8-5"], "ask": ("Where does the ark come to rest?", [
                    opt("Upon the mountains of Ararat", "fl-8-4"), opt("In the land of Nod"), opt("On the plain of Shinar")])},
            ],
            "marks": [
                {"id": "m-fl-remembered", "label": "God remembered Noah", "line": "fl-8-1"},
                {"id": "m-fl-ararat", "label": "The mountains of Ararat", "line": "fl-8-4"},
            ],
        },
        {
            "id": "fl-sent", "title": "Sent out",
            "intro": [D("fl-window", "Light at the window. Cool air comes in, smelling of water and wet stone.")],
            "event": [
                S("fl-8-6", f"{G} 8:6"),
                S("fl-8-7", f"{G} 8:7"),
                S("fl-8-8", f"{G} 8:8"),
                D("fl-norest", "You fly out over the water. It stretches flat and grey in every direction, and there is nowhere to land."),
                S("fl-8-9", f"{G} 8:9"),
                S("fl-8-10", f"{G} 8:10"),
                D("fl-tree", "Far out, a dark green shape breaks the water. Leaves. You land on a branch and take a leaf in your beak."),
                S("fl-8-11", f"{G} 8:11"),
                S("fl-8-12", f"{G} 8:12"),
            ],
            "beats": [
                {"id": "fl-raven", "when": "watch", "hint": "Watch the window.", "lines": ["fl-8-6", "fl-8-7", "fl-8-8"]},
                {"id": "fl-out1", "when": "near west", "hint": "Fly out over the waters.", "lines": ["fl-norest"]},
                {"id": "fl-back1", "when": "near ark", "hint": "There is nowhere to land. Fly back to the ark.", "lines": ["fl-8-9", "fl-8-10"]},
                {"id": "fl-out2", "when": "near olive", "hint": "Fly out again, toward the green.", "lines": ["fl-tree"]},
                {"id": "fl-back2", "when": "near ark", "hint": "Bring the leaf back to the ark.", "lines": ["fl-8-11"]},
                {"id": "fl-free", "when": "watch", "hint": "Watch.", "lines": ["fl-8-12"]},
            ],
            "marks": [
                {"id": "m-fl-raven", "label": "First a raven, to and fro", "line": "fl-8-7"},
                {"id": "m-fl-norest", "label": "No rest for the sole of her foot", "line": "fl-8-9"},
                {"id": "m-fl-olive", "label": "An olive leaf pluckt off", "line": "fl-8-11"},
            ],
        },
        {
            "id": "fl-bow", "title": "The bow in the cloud",
            "intro": [D("fl-dry", "The ground below the mountain is dry and pale. The door of the ark stands open.")],
            "event": [
                S("fl-8-13", f"{G} 8:13"),
                R("fl-8-14", f"{G} 8:14-17", "In the second month, on the twenty-seventh day, the earth was dried. God told Noah to go out of the ark with his wife, his sons and his sons' wives, and to bring out every living thing, to be fruitful and multiply upon the earth."),
                R("fl-8-18", f"{G} 8:18-19", "Noah went out with his family, and every beast, creeping thing and fowl went out after their kinds."),
                S("fl-8-20", f"{G} 8:20"),
                R("fl-8-21", f"{G} 8:21", "The LORD smelled a sweet savour, and said in his heart he would not again curse the ground for man's sake, nor smite every living thing as he had done."),
                S("fl-8-22", f"{G} 8:22"),
                S("fl-9-1", f"{G} 9:1"),
                R("fl-9-2", f"{G} 9:2-7", "The fear of man would be upon every beast, every moving thing would be food as the green herb had been, but flesh with its blood was not to be eaten. Whoever shed man's blood, by man his blood would be shed, for God made man in his image. And again: be fruitful and multiply."),
                R("fl-9-8", f"{G} 9:8-12", "God spoke to Noah and his sons: he would establish his covenant with them, their seed after them and every living creature from the ark, that never again would all flesh be cut off by a flood. And he named a token of the covenant for all generations."),
                S("fl-9-13", f"{G} 9:13"),
                R("fl-9-14", f"{G} 9:14-16", "When a cloud came over the earth, the bow would be seen in it, and God would remember the everlasting covenant with every living creature."),
                S("fl-9-17", f"{G} 9:17"),
            ],
            "beats": [
                {"id": "fl-dried", "when": "watch", "hint": "Watch the door of the ark.", "lines": ["fl-8-13", "fl-8-14", "fl-8-18"]},
                {"id": "fl-altar", "when": "near altar", "hint": "Fly down to where Noah has gone.", "lines": ["fl-8-20", "fl-8-21", "fl-8-22"]},
                {"id": "fl-bless", "when": "watch", "hint": "Listen.", "lines": ["fl-9-1", "fl-9-2"]},
                {"id": "fl-token", "when": "ask", "lines": ["fl-9-8", "fl-9-13", "fl-9-14", "fl-9-17"], "ask": ("What is the token of the covenant?", [
                    opt("A bow set in the cloud", "fl-9-13"), opt("A mark on the forehead"), opt("An olive leaf")])},
            ],
            "marks": [
                {"id": "m-fl-seasons", "label": "Seedtime and harvest shall not cease", "line": "fl-8-22"},
                {"id": "m-fl-bow", "label": "My bow in the cloud", "line": "fl-9-13"},
            ],
        },
    ],
    "retell": {
        "teller": "The old woman", "listener": "The child",
        "intro": [D("rt-fl", "The rain outside the tent has stopped. The child asks to tell it back, and you tell it together.")],
        "cards": [
            {"id": "c-fl-order", "kind": "order", "prompt": "Put these in order.", "hint": "What had to be built before anyone went inside?", "items": [
                {"text": "Noah makes the ark of gopher wood", "line": "fl-6-14"},
                {"text": "The rain falls forty days and forty nights", "line": "fl-7-12"},
                {"text": "The ark rests on the mountains of Ararat", "line": "fl-8-4"},
                {"text": "The dove brings an olive leaf", "line": "fl-8-11"},
                {"text": "God sets his bow in the cloud", "line": "fl-9-13"},
            ]},
            {"id": "c-fl-sons", "kind": "pick", "prompt": "Who were the three sons of Noah?", "hint": "One of their names sounds like the Hebrew word for name.", "options": [
                opt("Cain, Abel and Seth"), opt("Shem, Ham and Japheth", "fl-6-9"), opt("Jabal, Jubal and Tubalcain")]},
            {"id": "c-fl-wood", "kind": "pick", "prompt": "What was the ark made of?", "hint": "The story names one kind of wood.", "options": [
                opt("Cedar wood"), opt("Gopher wood", "fl-6-14"), opt("Olive wood"), opt("Reeds and pitch only")]},
            {"id": "c-fl-forty", "kind": "pick", "prompt": "How long was the rain upon the earth?", "hint": "Count both the days and the nights.", "options": [
                opt("Seven days"), opt("Forty days and forty nights", "fl-7-12"), opt("A whole year")]},
            {"id": "c-fl-ararat", "kind": "pick", "prompt": "Where did the ark rest?", "hint": "The name is a range of mountains.", "options": [
                opt("Upon the mountains of Ararat", "fl-8-4"), opt("On the plain of Shinar"), opt("By the river Euphrates")]},
            {"id": "c-fl-first", "kind": "pick", "prompt": "Which bird did Noah send out first?", "hint": "It went to and fro until the waters dried.", "options": [
                opt("A dove"), opt("A raven", "fl-8-7"), opt("An eagle")]},
            {"id": "c-fl-leaf", "kind": "pick", "prompt": "What did the dove bring back the second time?", "hint": "You carried it in your beak.", "options": [
                opt("A twig of cedar"), opt("An olive leaf", "fl-8-11"), opt("Nothing at all")]},
            {"id": "c-fl-token", "kind": "pick", "prompt": "What was the token of the covenant?", "hint": "Look up at the cloud.", "options": [
                opt("A bow in the cloud", "fl-9-13"), opt("A star in the night"), opt("A pillar of fire")]},
        ],
    },
}

if __name__ == "__main__":
    write(ROOT / "chapters" / "03-the-flood.toml", chapter)
