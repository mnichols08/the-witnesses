"""Chapter 39: The Split (1 Kings 11:4, 11:11, 11:29-31, 12:3-20, 12:28-29). A conscripted laborer.

The laborer works under Jeroboam, who was over the charge of the house of
Joseph (1 Kings 11:28). Ahijah met Jeroboam alone in the field, so the
torn garment is told afterward.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

K = "1 Kings"

chapter = {
    "id": "39-the-split", "number": 39, "title": "The Split", "witness": "A conscripted laborer",
    "passages": [f"{K} 11:4", f"{K} 11:11", f"{K} 11:29-31", f"{K} 12:3-17", f"{K} 12:19-20", f"{K} 12:28-29"],
    "words": [
        W("עֹל", "ol", "yoke", f"{K} 12:4"),
        W("זְקֵנִים", "zekenim", "old men; elders", f"{K} 12:6"),
        W("לְאֹהָלֶיךָ", "le'ohalekha", "to your tents", f"{K} 12:16"),
    ],
    "scenes": [
        {
            "id": "sp-levy", "title": "The heavy yoke",
            "intro": [D("sp-you", "You were taken from your village for the king's work: a month in Lebanon, two months at home, and back again. Your hands are rope burns and splinters.")],
            "tasks": [T("t-sp-haul", "haul timber", "You lean into the rope with twenty others, and the log moves a little.")],
            "event": [
                S("sp-11-4", f"{K} 11:4"),
                R("sp-11-11", f"{K} 11:11", "The LORD said unto Solomon, forasmuch as thou hast not kept my covenant and my statutes, I will surely rend the kingdom from thee, and will give it to thy servant."),
                D("sp-told", "Your overseer, Jeroboam, comes back from the road alone, in a new torn piece of cloth. That night the story goes round the camp."),
                R("sp-11-29", f"{K} 11:29-30", "When Jeroboam went out of Jerusalem, the prophet Ahijah the Shilonite found him in the way, clad with a new garment, and they two were alone in the field. Ahijah caught the new garment that was on him and rent it in twelve pieces."),
                S("sp-11-31", f"{K} 11:31"),
            ],
            "beats": [
                B("sp-old", "watch", ["sp-11-4", "sp-11-11"], "Listen to the laborers talk about the old king."),
                B("sp-cloth", "near jeroboam", ["sp-told", "sp-11-29"], "Go to your overseer at the fire."),
                B("sp-ten", "ask", ["sp-11-31"], ask=("How many pieces was Jeroboam told to take?", [
                    opt("Ten", "sp-11-31"), opt("Twelve"), opt("Two")])),
            ],
            "marks": [
                M("sp-11-4", "His wives turned away his heart"),
                M("sp-11-29", "Rent it in twelve pieces"),
                M("sp-11-31", "Take thee ten pieces"),
            ],
        },
        {
            "id": "sp-shechem", "title": "Three days",
            "intro": [D("sp-new", "Solomon is dead. All Israel goes to Shechem to make his son Rehoboam king. You go too, hoping.")],
            "event": [
                R("sp-12-3", f"{K} 12:3", "They sent and called Jeroboam, and all the congregation of Israel came and spake unto Rehoboam, saying,"),
                S("sp-12-4", f"{K} 12:4"),
                R("sp-12-5", f"{K} 12:5", "He said unto them, depart yet for three days, then come again to me. And the people departed."),
                R("sp-12-6", f"{K} 12:6-7", "Rehoboam consulted with the old men that stood before Solomon. They said, if thou wilt be a servant unto this people this day, and answer them, and speak good words to them, then they will be thy servants for ever."),
                R("sp-12-8", f"{K} 12:8-10", "But he forsook the counsel of the old men and consulted with the young men that were grown up with him, and they told him to say, my little finger shall be thicker than my father's loins."),
                S("sp-12-11", f"{K} 12:11"),
            ],
            "beats": [
                B("sp-ask", "near crowd", ["sp-12-3", "sp-12-4"], "Stand with the crowd before the new king."),
                B("sp-wait", "rest", ["sp-12-5"], "Wait three days."),
                B("sp-counsel", "watch", ["sp-12-6", "sp-12-8"], "Watch the king's two groups of counsellors."),
                B("sp-scorpions", "ask", ["sp-12-11"], ask=("Which counsel did Rehoboam follow?", [
                    opt("The young men's: I will add to your yoke", "sp-12-11"), opt("The old men's: speak good words to them"), opt("Neither")])),
            ],
            "marks": [
                M("sp-12-4", "Make his heavy yoke lighter"),
                M("sp-12-6", "Be a servant unto this people"),
                M("sp-12-11", "I will chastise you with scorpions"),
            ],
        },
        {
            "id": "sp-tents", "title": "To your tents, O Israel",
            "intro": [D("sp-third", "On the third day everyone comes back to hear the answer.")],
            "event": [
                R("sp-12-12", f"{K} 12:12-15", "Jeroboam and all the people came to Rehoboam the third day, and the king answered the people roughly, after the counsel of the young men. The king hearkened not unto the people, for the cause was from the LORD, that he might perform his saying by Ahijah the Shilonite."),
                S("sp-12-16", f"{K} 12:16"),
                R("sp-12-17", f"{K} 12:17", "But as for the children of Israel which dwelt in the cities of Judah, Rehoboam reigned over them."),
                R("sp-12-19", f"{K} 12:19-20", "So Israel rebelled against the house of David unto this day. When all Israel heard that Jeroboam was come again, they called him unto the congregation and made him king over all Israel. There was none that followed the house of David, but the tribe of Judah only."),
            ],
            "beats": [
                B("sp-rough", "watch", ["sp-12-12"], "Listen to the king's answer."),
                B("sp-cry", "ask", ["sp-12-16"], ask=("What did the people cry when the king answered roughly?", [
                    opt("To your tents, O Israel", "sp-12-16"), opt("Long live the king"), opt("Give us Solomon back")])),
                B("sp-home", "near road", ["sp-12-17", "sp-12-19"], "Walk home with the crowd."),
            ],
            "marks": [
                M("sp-12-16", "To your tents, O Israel"),
                M("sp-12-19", "Israel rebelled against the house of David"),
            ],
        },
        {
            "id": "sp-calves", "title": "Bethel and Dan",
            "intro": [D("sp-work", "Under the new king there is work again. This time you haul stone to Bethel.")],
            "tasks": [T("t-sp-stone", "haul stone", "You drag a stone on a sledge up the road to Bethel.")],
            "event": [
                R("sp-12-28", f"{K} 12:28", "The king took counsel and made two calves of gold, and said unto them, it is too much for you to go up to Jerusalem: behold thy gods, O Israel, which brought thee up out of the land of Egypt."),
                S("sp-12-29", f"{K} 12:29"),
                D("sp-heard", "You have heard those words before, in the old stories of the wilderness. You set your stone down and do not pick it up again."),
            ],
            "beats": [
                B("sp-made", "watch", ["sp-12-28"], "Watch at the new altar."),
                B("sp-where", "ask", ["sp-12-29"], ask=("Where did Jeroboam set the two calves?", [
                    opt("One in Bethel, and the other in Dan", "sp-12-29"), opt("Both in Shechem"), opt("In Jerusalem")])),
                B("sp-down", "near altar", ["sp-heard"], "Bring your stone to the altar."),
            ],
            "marks": [
                M("sp-12-28", "Too much for you to go up to Jerusalem"),
                M("sp-12-29", "One in Bethel, and the other in Dan"),
            ],
        },
    ],
    "retell": {
        "teller": "The old laborer", "listener": "A child",
        "intro": [D("rt-sp", "The old laborer still has the rope scars. He tells how the kingdom split, and the child tells it back.")],
        "cards": [
            pick("c-sp-pieces", "Into how many pieces did Ahijah rend the garment?", "One for each tribe.",
                 opt("Twelve", "sp-11-29"), opt("Ten"), opt("Two")),
            pick("c-sp-old", "What did the old men counsel?", "Be a servant.",
                 opt("Speak good words, and they will serve thee for ever", "sp-12-6"), opt("Raise the taxes"), opt("Go to war")),
            pick("c-sp-young", "What did the young men tell Rehoboam to say?", "His finger.",
                 opt("My little finger shall be thicker than my father's loins", "sp-12-8"), opt("I will lighten your yoke"), opt("Go home in peace")),
            order("c-sp-order", "Put these in order.", "From the torn garment to Dan.",
                  ("Ahijah rends the garment", "sp-11-29"), ("Make his heavy yoke lighter", "sp-12-4"),
                  ("I will chastise you with scorpions", "sp-12-11"), ("To your tents, O Israel", "sp-12-16"),
                  ("Calves of gold at Bethel and Dan", "sp-12-29")),
            pick("c-sp-judah", "Which tribe still followed the house of David?", "The southern one.",
                 opt("Judah only", "sp-12-19"), opt("Ephraim"), opt("Dan")),
        ],
    },
}

look = {
    "player": "child",
    "spots": {"crowd": {"x": 480, "y": 400}, "road": {"x": 880, "y": 500}, "altar": {"x": 560, "y": 380}},
    "scenes": {
        "sp-levy": {"mode": "land", "biome": "mountain", "light": "evening", "player": {"x": 200, "y": 500},
                    "props": [{"id": "logs", "kind": "timber", "x": 400, "y": 420}, {"id": "logs2", "kind": "timber", "x": 540, "y": 450},
                              {"id": "fire", "kind": "hearth", "x": 700, "y": 420}],
                    "actors": [{"id": f"lab{i}", "kind": "person", "figure": "man", "x": 300 + i * 60, "y": 470, "carry": "wood"} for i in range(5)]},
        "sp-shechem": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 520},
                       "props": [{"id": "throne", "kind": "throne", "x": 480, "y": 260}],
                       "actors": [{"id": "rehoboam", "kind": "person", "figure": "man", "x": 480, "y": 270}, {"id": "jeroboam", "kind": "person", "figure": "man", "x": 420, "y": 380}]
                       + [{"id": f"old{i}", "kind": "person", "figure": "man", "x": 300 + i * 30, "y": 280} for i in range(3)]
                       + [{"id": f"yng{i}", "kind": "person", "figure": "man", "x": 600 + i * 30, "y": 280} for i in range(3)]
                       + [{"id": f"c{i}", "kind": "person", "figure": ["man", "woman"][i % 2], "x": 300 + (i * 83) % 400, "y": 420 + (i * 31) % 100} for i in range(10)]},
        "sp-tents": {"mode": "land", "biome": "city", "player": {"x": 200, "y": 520},
                     "props": [{"id": "throne", "kind": "throne", "x": 480, "y": 260}],
                     "actors": [{"id": "rehoboam", "kind": "person", "figure": "man", "x": 480, "y": 270}, {"id": "jeroboam", "kind": "person", "figure": "man", "x": 420, "y": 380}]
                     + [{"id": f"c{i}", "kind": "person", "figure": ["man", "woman"][i % 2], "x": 300 + (i * 83) % 400, "y": 420 + (i * 31) % 100} for i in range(10)]},
        "sp-calves": {"mode": "land", "biome": "mountain", "player": {"x": 200, "y": 500},
                      "props": [{"id": "altar", "kind": "altar", "x": 560, "y": 360}, {"id": "sledge", "kind": "stones", "x": 260, "y": 470, "n": 3}],
                      "actors": [{"id": "jeroboam", "kind": "person", "figure": "man", "x": 620, "y": 340}]},
    },
    "cues": {
        "sp-11-11": {"add": {"id": "jeroboam", "kind": "person", "figure": "man", "x": 680, "y": 400}},
        "sp-12-5": {"light": "evening"},
        "sp-12-6": {"light": "day", "set": {"rehoboam": {"x": 360, "y": 290}}},
        "sp-12-8": {"set": {"rehoboam": {"x": 600, "y": 290}}},
        "sp-12-11": {"set": {"rehoboam": {"x": 480, "y": 270}}, "effects": {"dim": 0.15}},
        "sp-12-16": {"set": {f"c{i}": {"x": [-60, 1020][i % 2]} for i in range(10)}},
        "sp-12-19": {"set": {"jeroboam": {"x": 860, "y": 480}}, "effects": {"dim": False}},
        "sp-12-28": {"props": {"id": "calf", "kind": "statue", "x": 640, "y": 380, "h": 40}},
    },
    "lineSounds": {"sp-12-16": "land_rising"},
    "loops": {"land": [["soft_wind_over_waters", 0.1]]},
    "intro": ["You were taken from your village for King Solomon's work. Haul the timber, listen to the camp, and go to Shechem when the new king is crowned."],
}

if __name__ == "__main__":
    build(chapter, look)
