"""Chapter 41: Carmel (1 Kings 18:19-39, 18:41-46, 19:8-13, in parts). A child in the crowd at Carmel.

The child carries water for the altar (1 Kings 18:33-35). The fire is
shown as fire from above, as the text says. What followed at the brook
Kishon (18:40) is left for the codex. Horeb is told later, and the still
small voice is shown as quiet.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

K = "1 Kings"

chapter = {
    "id": "41-carmel", "number": 41, "title": "Carmel", "witness": "A crowd member at Mount Carmel",
    "passages": [f"{K} 18:19-24", f"{K} 18:26-39", f"{K} 18:41-46", f"{K} 19:8-13"],
    "words": [
        W("פֹּסְחִים", "poschim", "halting; limping between two", f"{K} 18:21"),
        W("כַּף־אִישׁ", "kaf ish", "like a man's hand", f"{K} 18:44"),
        W("קוֹל דְּמָמָה דַקָּה", "kol demamah dakah", "a still small voice; also a sound of thin silence", f"{K} 19:12"),
    ],
    "scenes": [
        {
            "id": "cr-choose", "title": "How long halt ye?",
            "intro": [D("cr-you", "Three years without rain. All Israel has been called up mount Carmel, and you have come with your father.")],
            "tasks": [T("t-cr-wood", "gather wood", "You gather dry branches. There are plenty: nothing has grown in three years.")],
            "event": [
                R("cr-18-19", f"{K} 18:19-20", "Elijah told Ahab to gather all Israel unto mount Carmel, and the prophets of Baal four hundred and fifty. Ahab sent and gathered them together."),
                S("cr-18-21", f"{K} 18:21"),
                R("cr-18-22", f"{K} 18:22-24", "Elijah said he alone remained a prophet of the LORD, but Baal's prophets were four hundred and fifty men. Let them choose one bullock and lay it on wood with no fire under, and he would dress the other. The God that answereth by fire, let him be God. And all the people said, it is well spoken."),
            ],
            "beats": [
                B("cr-gather", "watch", ["cr-18-19"], "Climb with the crowd."),
                B("cr-halt", "ask", ["cr-18-21"], ask=("Elijah asks the people how long they will halt between two opinions. What do they answer?", [
                    opt("They answered him not a word", "cr-18-21"), opt("We choose the LORD"), opt("We choose Baal")])),
                B("cr-fire", "near elijah", ["cr-18-22"], "Bring your wood to where Elijah stands."),
            ],
            "marks": [
                M("cr-18-21", "How long halt ye between two opinions?"),
                M("cr-18-22", "The God that answereth by fire"),
            ],
        },
        {
            "id": "cr-baal", "title": "No voice",
            "intro": [D("cr-morning", "The prophets of Baal go first. They call from morning until noon.")],
            "event": [
                R("cr-18-26", f"{K} 18:26", "They took the bullock and dressed it and called on the name of Baal from morning even until noon, saying, O Baal, hear us. But there was no voice, nor any that answered, and they leaped upon the altar which was made."),
                S("cr-18-27", f"{K} 18:27"),
                R("cr-18-28", f"{K} 18:28-29", "They cried aloud and cut themselves after their manner, and prophesied until the time of the evening sacrifice, but there was neither voice, nor any to answer, nor any that regarded."),
            ],
            "beats": [
                B("cr-noon", "rest", ["cr-18-26"], "Sit on the rocks and wait."),
                B("cr-mock", "watch", ["cr-18-27", "cr-18-28"], "Watch."),
            ],
            "marks": [
                M("cr-18-26", "From morning even until noon"),
                M("cr-18-28", "Neither voice, nor any to answer"),
            ],
        },
        {
            "id": "cr-altar", "title": "Twelve stones and four barrels",
            "intro": [D("cr-evening", "Evening. Elijah calls the people near. You stand right at the front.")],
            "tasks": [T("t-cr-carry", "carry water", "You carry a barrel of water from the spring below. It sloshes on your feet.")],
            "event": [
                R("cr-18-30", f"{K} 18:30-32", "Elijah repaired the altar of the LORD that was broken down. He took twelve stones, according to the number of the tribes of the sons of Jacob, and built an altar in the name of the LORD, and made a trench about it."),
                S("cr-18-33", f"{K} 18:33"),
                D("cr-pour", "You and others haul the barrels up. You pour. The wood darkens and drips."),
                S("cr-18-34", f"{K} 18:34"),
                S("cr-18-35", f"{K} 18:35"),
                R("cr-18-36", f"{K} 18:36-37", "At the time of the evening sacrifice Elijah came near and said, LORD God of Abraham, Isaac, and of Israel, let it be known this day that thou art God in Israel. Hear me, O LORD, that this people may know that thou art the LORD God, and that thou hast turned their heart back again."),
                S("cr-18-38", f"{K} 18:38"),
                S("cr-18-39", f"{K} 18:39"),
            ],
            "beats": [
                B("cr-stones", "watch", ["cr-18-30", "cr-18-33"], "Watch Elijah build."),
                B("cr-water", "near altar", ["cr-pour", "cr-18-34"], "Carry your barrel to the altar and pour."),
                B("cr-thrice", "ask", ["cr-18-35"], ask=("How many times did they pour the four barrels?", [
                    opt("Three times", "cr-18-34"), opt("Once"), opt("Seven times")])),
                B("cr-prayer", "watch", ["cr-18-36", "cr-18-38"], "Watch."),
                B("cr-fell", "ask", ["cr-18-39"], ask=("When the fire fell, what did all the people say?", [
                    opt("The LORD, he is the God", "cr-18-39"), opt("Baal has answered"), opt("Nothing at all")])),
            ],
            "marks": [
                M("cr-18-30", "Twelve stones"),
                M("cr-18-35", "The water ran round about the altar"),
                M("cr-18-38", "The fire of the LORD fell"),
                M("cr-18-39", "The LORD, he is the God"),
            ],
        },
        {
            "id": "cr-rain", "title": "A little cloud",
            "intro": [D("cr-top", "Elijah climbs to the top of Carmel and bows down with his face between his knees. His servant goes up and down, looking out to sea.")],
            "tasks": [T("t-cr-look", "look out", "You look out at the sea too. It is flat and empty.")],
            "event": [
                R("cr-18-41", f"{K} 18:41-43", "Elijah told Ahab to get up, eat and drink, for there was a sound of abundance of rain. He went up to the top of Carmel and told his servant to look toward the sea. The servant said, there is nothing. Seven times Elijah said, go again."),
                S("cr-18-44", f"{K} 18:44"),
                R("cr-18-45", f"{K} 18:45-46", "In the mean while the heaven was black with clouds and wind, and there was a great rain. Ahab rode to Jezreel, and the hand of the LORD was on Elijah, and he girded up his loins and ran before Ahab to the entrance of Jezreel."),
            ],
            "beats": [
                B("cr-seven", "near servant", ["cr-18-41"], "Go up near the servant looking out to sea."),
                B("cr-hand", "ask", ["cr-18-44"], ask=("The seventh time, what did the servant see?", [
                    opt("A little cloud out of the sea, like a man's hand", "cr-18-44"), opt("A ship"), opt("Nothing again")])),
                B("cr-storm", "watch", ["cr-18-45"], "Watch the sky."),
            ],
            "marks": [
                M("cr-18-44", "A little cloud, like a man's hand"),
                M("cr-18-45", "There was a great rain"),
            ],
        },
        {
            "id": "cr-horeb", "title": "Horeb",
            "intro": [D("cr-later", "Long after, a traveller from the south comes to your village and tells what became of Elijah when he fled from Jezebel.")],
            "event": [
                R("cr-19-8", f"{K} 19:8-10", "He went in the strength of that meat forty days and forty nights unto Horeb the mount of God, and lodged in a cave. The word of the LORD asked, what doest thou here, Elijah? He said he had been very jealous for the LORD, and he only was left, and they sought his life."),
                S("cr-19-11", f"{K} 19:11"),
                S("cr-19-12", f"{K} 19:12"),
                R("cr-19-13", f"{K} 19:13", "When Elijah heard it, he wrapped his face in his mantle and went out and stood in the entering in of the cave, and there came a voice unto him, and said, what doest thou here, Elijah?"),
            ],
            "beats": [
                B("cr-cave", "rest", ["cr-19-8"], "Sit by the fire and listen."),
                B("cr-wind", "watch", ["cr-19-11"], "Listen."),
                B("cr-still", "ask", ["cr-19-12", "cr-19-13"], ask=("After the wind, the earthquake and the fire, what came?", [
                    opt("A still small voice", "cr-19-12"), opt("A great flood"), opt("A chariot of fire")])),
            ],
            "marks": [
                M("cr-19-8", "Forty days and forty nights"),
                M("cr-19-11", "The LORD was not in the wind"),
                M("cr-19-12", "A still small voice"),
            ],
        },
    ],
    "retell": {
        "teller": "The one who carried water at Carmel", "listener": "A child",
        "intro": [D("rt-cr", "The one who poured water on the altar as a child tells it, and the listener tells it back.")],
        "cards": [
            pick("c-cr-test", "What was the test on Carmel?", "Answer by fire.",
                 opt("The God that answereth by fire, let him be God", "cr-18-22"), opt("Who could bring rain"), opt("Who had more prophets")),
            pick("c-cr-stones", "How many stones did Elijah use for the altar?", "One for each tribe.",
                 opt("Twelve", "cr-18-30"), opt("Seven"), opt("Four")),
            pick("c-cr-water", "What did Elijah have them pour on the altar?", "Four barrels.",
                 opt("Water, three times, until the trench was full", "cr-18-35"), opt("Oil"), opt("Wine")),
            order("c-cr-order", "Put these in order.", "From the question to the cave.",
                  ("How long halt ye between two opinions?", "cr-18-21"), ("No voice from morning until noon", "cr-18-26"),
                  ("The fire of the LORD fell", "cr-18-38"), ("A little cloud like a man's hand", "cr-18-44"),
                  ("A still small voice", "cr-19-12")),
            pick("c-cr-voice", "On Horeb, in which did the LORD come?", "Not the wind, quake, or fire.",
                 opt("A still small voice", "cr-19-12"), opt("The wind"), opt("The fire")),
        ],
    },
}

elijah = {"id": "elijah", "kind": "person", "figure": "man", "x": 480, "y": 330}
crowd = [{"id": f"c{i}", "kind": "person", "figure": ["man", "woman", "child"][i % 3], "x": 160 + (i * 83) % 640, "y": 440 + (i * 31) % 110} for i in range(14)]
baal = [{"id": f"b{i}", "kind": "person", "figure": "man", "x": 700 + (i % 4) * 40, "y": 300 + (i // 4) * 40} for i in range(8)]

look = {
    "player": "child",
    "spots": {"altar": {"x": 400, "y": 370}, "servant": {"x": 700, "y": 220}},
    "scenes": {
        "cr-choose": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 520},
                      "props": [{"id": "altarB", "kind": "altar", "x": 760, "y": 280}], "actors": crowd + baal + [elijah]},
        "cr-baal": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 520},
                    "props": [{"id": "altarB", "kind": "altar", "x": 760, "y": 280}], "actors": crowd + baal + [elijah]},
        "cr-altar": {"mode": "land", "biome": "mountain", "light": "evening", "player": {"x": 200, "y": 520},
                     "props": [{"id": "altarB", "kind": "altar", "x": 760, "y": 280}, {"id": "ruin", "kind": "stones", "x": 400, "y": 370, "n": 6},
                               {"id": "barrels", "kind": "jars", "x": 220, "y": 460, "n": 4}],
                     "actors": crowd + baal + [{**elijah, "x": 440, "y": 350}]},
        "cr-rain": {"mode": "land", "biome": "mountain", "light": "evening", "player": {"x": 300, "y": 500},
                    "props": [{"id": "hill", "kind": "hilltop", "x": 600, "y": 300}],
                    "actors": [{**elijah, "x": 560, "y": 180}, {"id": "servant", "kind": "person", "figure": "man", "x": 700, "y": 200}]},
        "cr-horeb": {"mode": "land", "biome": "pasture", "light": "night", "player": {"x": 300, "y": 470},
                     "props": [{"id": "fire", "kind": "hearth", "x": 480, "y": 400}],
                     "actors": [{"id": "traveller", "kind": "person", "figure": "man", "x": 540, "y": 380}]},
    },
    "cues": {
        "cr-18-26": {"set": {f"b{i}": {"x": 720 + (i % 4) * 30, "y": 270 + (i // 4) * 30} for i in range(8)}},
        "cr-18-30": {"props": {"id": "ruin", "kind": "altar", "x": 400, "y": 370}},
        "cr-pour": {"props": {"id": "trench", "kind": "pool", "x": 400, "y": 380, "r": 44}},
        "cr-18-35": {"props": {"id": "trench", "kind": "pool", "x": 400, "y": 380, "r": 56}},
        "cr-18-38": {"effects": {"fireFall": {"x": 400, "y": 370}}, "removeProps": "trench"},
        "cr-18-39": {"effects": {"fireFall": False, "smoke": {"x": 400, "y": 340}}, "set": {f"c{i}": {"y": 480} for i in range(14)}},
        "cr-18-44": {"effects": {"smallCloud": {"x": 860, "y": 60}}},
        "cr-18-45": {"effects": {"smallCloud": False, "storm": True}, "set": {"elijah": {"x": 1020, "y": 500}}},
        "cr-19-11": {"wind": True},
        "cr-19-12": {"wind": False, "effects": {"dim": 0.2}},
        "cr-19-13": {"effects": {"dim": False}},
    },
    "lineSounds": {"cr-18-38": "flaming_sword_whoosh", "cr-18-45": "soft_wind_over_waters", "cr-19-11": "soft_wind_over_waters"},
    "loops": {"land": [["soft_wind_over_waters", 0.1]]},
    "intro": ["You are a child in the crowd on mount Carmel, after three years without rain. Gather wood, carry water, and see who answers."],
}

if __name__ == "__main__":
    build(chapter, look)
