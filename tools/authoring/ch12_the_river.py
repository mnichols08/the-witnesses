"""Chapter 12: The River (Genesis 32:3-32 and 33:1-11). A servant in Jacob's camp.

Jacob was left alone by the Jabbok (Genesis 32:24), so the servant does
not see the wrestling: Jacob tells it at sunrise, limping.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

G = "Genesis"

chapter = {
    "id": "12-the-river", "number": 12, "title": "The River", "witness": "A servant in Jacob's camp",
    "passages": [f"{G} 32:3-32", f"{G} 33:1-11"],
    "words": [
        W("מִנְחָה", "minchah", "a present; a gift or offering", f"{G} 32:13"),
        W("יִשְׂרָאֵל", "Yisra'el", "Israel; the text explains it as one who has striven with God and with men", f"{G} 32:28"),
        W("פְּנִיאֵל", "Peni'el", "Peniel; face of God", f"{G} 32:30"),
    ],
    "scenes": [
        {
            "id": "rv-news", "title": "Four hundred men",
            "intro": [D("rv-you", "You are a servant in Jacob's camp, on the long way home from Haran. You walk at the back with the goats.")],
            "tasks": [T("t-rv-herd", "move herd", "You tap the slow goats along with a stick.")],
            "event": [
                R("rv-32-3", f"{G} 32:3-5", "Jacob sent messengers before him to Esau his brother in the land of Seir, the country of Edom, to say that he had sojourned with Laban until now, had oxen, asses, flocks and servants, and hoped to find grace in his sight."),
                S("rv-32-6", f"{G} 32:6"),
                S("rv-32-7", f"{G} 32:7"),
                R("rv-32-8", f"{G} 32:8", "He said that if Esau came to one company and smote it, the other company which was left would escape."),
                R("rv-32-9", f"{G} 32:9-12", "Jacob prayed to the God of his father Abraham and his father Isaac, who had told him to return. He said he was not worthy of the least of all the mercies shown him, for with his staff he had passed over Jordan, and now he was become two bands. He asked to be delivered from the hand of his brother, and remembered the promise that his seed would be as the sand of the sea."),
            ],
            "beats": [
                B("rv-send", "watch", ["rv-32-3"], "Watch the messengers ride out."),
                B("rv-back", "near messengers", ["rv-32-6", "rv-32-7"], "Go to the messengers when they return."),
                B("rv-bands", "ask", ["rv-32-8"], ask=("Jacob is afraid. What does he do with the people and flocks?", [
                    opt("Divides them into two bands", "rv-32-7"), opt("Sends them all back to Laban"), opt("Hides them in a cave")])),
                B("rv-prayer", "watch", ["rv-32-9"], "Watch Jacob."),
            ],
            "marks": [
                M("rv-32-6", "Four hundred men with him"),
                M("rv-32-7", "Greatly afraid and distressed"),
                M("rv-32-9", "Now I am become two bands"),
            ],
        },
        {
            "id": "rv-gifts", "title": "Droves sent ahead",
            "intro": [D("rv-sort", "In the night Jacob sorts the animals. You are given a drove of goats to drive.")],
            "tasks": [T("t-rv-space", "keep space", "You hold your drove back so there is a gap before the next.")],
            "event": [
                R("rv-32-13", f"{G} 32:13", "He lodged there that night, and took of what came to his hand a present for Esau his brother."),
                S("rv-32-14", f"{G} 32:14"),
                S("rv-32-15", f"{G} 32:15"),
                R("rv-32-16", f"{G} 32:16-18", "He gave them to his servants, every drove by itself, and told them to put a space betwixt drove and drove. When Esau asked whose they were, each was to say they were a present from his servant Jacob, sent to my lord Esau, and that Jacob was behind."),
                D("rv-drive", "You drive your goats across the stony ground in the dark, keeping the gap."),
                R("rv-32-19", f"{G} 32:19-21", "He told the second and the third the same, for he said, I will appease him with the present that goeth before me, and afterward I will see his face. So the present went over before him, and he lodged that night in the company."),
            ],
            "beats": [
                B("rv-present", "watch", ["rv-32-13", "rv-32-14", "rv-32-15"], "Watch Jacob choose the present."),
                B("rv-droves", "ask", ["rv-32-16"], ask=("What should each servant say when Esau asks whose the droves are?", [
                    opt("A present sent to my lord Esau from thy servant Jacob", "rv-32-16"), opt("They belong to Laban"), opt("They are for sale")])),
                B("rv-go", "near road", ["rv-drive", "rv-32-19"], "Drive your goats down the road."),
            ],
            "marks": [
                M("rv-32-14", "Two hundred she goats, and twenty he goats"),
                M("rv-32-15", "Thirty milch camels with their colts"),
                M("rv-32-16", "A space betwixt drove and drove"),
            ],
        },
        {
            "id": "rv-jabbok", "title": "The ford of Jabbok",
            "intro": [D("rv-ford", "You come back to the ford. The water is cold and loud over the stones.")],
            "tasks": [T("t-rv-carry", "carry across", "You carry a bundle over the ford on your head, feeling for each stone.")],
            "event": [
                R("rv-32-22", f"{G} 32:22-23", "He rose up that night and took his two wives, his two womenservants and his eleven sons, and passed over the ford Jabbok, and sent them over the brook, and sent over all that he had."),
                S("rv-32-24", f"{G} 32:24"),
                D("rv-wait", "On the far bank you wait with the children. Across the water it is dark, and Jacob is there alone."),
                D("rv-sunrise", "At the breaking of the day Jacob comes across. He is limping. He tells what happened."),
                R("rv-32-25", f"{G} 32:25", "When the man saw that he prevailed not against him, he touched the hollow of Jacob's thigh, and it was out of joint as he wrestled."),
                S("rv-32-26", f"{G} 32:26"),
                S("rv-32-27", f"{G} 32:27"),
                S("rv-32-28", f"{G} 32:28"),
                R("rv-32-29", f"{G} 32:29", "Jacob asked his name. He said, wherefore is it that thou dost ask after my name? And he blessed him there."),
                S("rv-32-30", f"{G} 32:30"),
                S("rv-32-31", f"{G} 32:31"),
                R("rv-32-32", f"{G} 32:32", "Therefore the children of Israel eat not of the sinew which shrank upon the hollow of the thigh unto this day, because he touched the hollow of Jacob's thigh in the sinew that shrank."),
            ],
            "beats": [
                B("rv-cross", "near ford", ["rv-32-22"], "Help everyone over the ford."),
                B("rv-alone", "watch", ["rv-32-24", "rv-wait"], "Look back across the brook."),
                B("rv-dawn", "rest", ["rv-sunrise", "rv-32-25", "rv-32-26", "rv-32-27"], "Rest until morning."),
                B("rv-name", "ask", ["rv-32-28"], ask=("What is Jacob's new name?", [
                    opt("Israel", "rv-32-28"), opt("Edom"), opt("Abraham")])),
                B("rv-face", "watch", ["rv-32-29", "rv-32-30", "rv-32-31", "rv-32-32"], "Listen to the end."),
            ],
            "marks": [
                M("rv-32-24", "Until the breaking of the day"),
                M("rv-32-26", "Except thou bless me"),
                M("rv-32-28", "No more Jacob, but Israel"),
                M("rv-32-30", "I have seen God face to face"),
                M("rv-32-31", "He halted upon his thigh"),
            ],
        },
        {
            "id": "rv-meeting", "title": "The meeting",
            "intro": [D("rv-dust", "A cloud of dust on the road. Many men are coming.")],
            "event": [
                R("rv-33-1", f"{G} 33:1-2", "Jacob lifted up his eyes and saw Esau coming with four hundred men. He divided the children unto Leah, Rachel and the two handmaids, with the handmaids and their children foremost, Leah and her children after, and Rachel and Joseph last."),
                S("rv-33-3", f"{G} 33:3"),
                S("rv-33-4", f"{G} 33:4"),
                R("rv-33-5", f"{G} 33:5-7", "Esau saw the women and children and asked who they were. Jacob said, the children which God hath graciously given thy servant. The handmaids came near and bowed, then Leah and her children, and after came Joseph near and Rachel, and they bowed themselves."),
                R("rv-33-8", f"{G} 33:8-9", "Esau asked what was meant by all the droves he met. Jacob said they were to find grace in the sight of his lord. Esau said, I have enough, my brother, keep that thou hast unto thyself."),
                S("rv-33-10", f"{G} 33:10"),
                R("rv-33-11", f"{G} 33:11", "Jacob asked him to take his blessing, because God had dealt graciously with him and he had enough. He urged him, and Esau took it."),
            ],
            "beats": [
                B("rv-order", "watch", ["rv-33-1", "rv-33-3"], "Stand with the household and watch."),
                B("rv-embrace", "ask", ["rv-33-4"], ask=("Jacob bows seven times. What does Esau do?", [
                    opt("Runs to meet him, embraces him, and they weep", "rv-33-4"), opt("Draws his sword"), opt("Turns his back and leaves")])),
                B("rv-who", "near esau", ["rv-33-5", "rv-33-8"], "Walk forward with the children."),
                B("rv-enough", "watch", ["rv-33-10", "rv-33-11"], "Watch the brothers."),
            ],
            "marks": [
                M("rv-33-3", "Bowed himself to the ground seven times"),
                M("rv-33-4", "Fell on his neck, and kissed him"),
                M("rv-33-10", "As though I had seen the face of God"),
            ],
        },
    ],
    "retell": {
        "teller": "The old servant", "listener": "A child",
        "intro": [D("rt-rv", "The servant who drove the goats across the stones tells the child. The child tells it back.")],
        "cards": [
            pick("c-rv-gift", "What did Jacob send ahead to Esau?", "Droves, with space between.",
                 opt("A present of goats, sheep, camels, cattle and asses", "rv-32-14"), opt("Gold and silver only"), opt("His eldest son")),
            pick("c-rv-alone", "What happened when Jacob was left alone?", "Until the breaking of the day.",
                 opt("A man wrestled with him", "rv-32-24"), opt("He slept and dreamed of a ladder"), opt("He prayed and saw a fire")),
            pick("c-rv-name", "What new name was Jacob given?", "He had power with God and with men.",
                 opt("Israel", "rv-32-28"), opt("Peniel"), opt("Edom")),
            order("c-rv-order", "Put these in order.", "From the messengers to the meeting.",
                  ("The messengers say Esau comes with four hundred men", "rv-32-6"), ("Droves are sent ahead as a present", "rv-32-16"),
                  ("Jacob wrestles until daybreak", "rv-32-24"), ("He limps at sunrise past Penuel", "rv-32-31"),
                  ("Esau runs and embraces him", "rv-33-4")),
            pick("c-rv-esau", "Esau said he had enough. What did Jacob say seeing his face was like?", "Look at the name Peniel.",
                 opt("As though I had seen the face of God", "rv-33-10"), opt("Like coming home"), opt("Like the sun on the hills")),
        ],
    },
}

family = [{"id": "jacob", "kind": "person", "figure": "man", "x": 420, "y": 320},
          {"id": "rachel", "kind": "person", "figure": "woman", "x": 360, "y": 330},
          {"id": "leah", "kind": "person", "figure": "woman", "x": 470, "y": 340}]

look = {
    "player": "child",
    "spots": {"road": {"x": 880, "y": 330}, "ford": {"x": 480, "y": 330}},
    "scenes": {
        "rv-news": {
            "mode": "land", "biome": "dry", "player": {"x": 200, "y": 480},
            "props": [{"id": "tent", "kind": "tent", "x": 280, "y": 220}, {"id": "tent2", "kind": "tent", "x": 560, "y": 210}],
            "actors": family + [{"id": "messengers", "kind": "person", "figure": "man", "x": 560, "y": 360}],
            "herd": [["goat", 5], ["lamb", 5], ["cow", 2]], "herdArea": {"x": 120, "y": 380, "w": 420, "h": 160},
        },
        "rv-gifts": {
            "mode": "land", "biome": "dry", "light": "night", "player": {"x": 220, "y": 460},
            "props": [{"id": "tent", "kind": "tent", "x": 280, "y": 220},
                      {"id": "camels", "kind": "beast", "beast": "camel", "x": 640, "y": 330},
                      {"id": "camels2", "kind": "beast", "beast": "camel", "x": 700, "y": 345},
                      {"id": "ass", "kind": "beast", "beast": "donkey", "x": 560, "y": 450}],
            "actors": family[:1],
            "herd": [["goat", 6], ["lamb", 6], ["cow", 3]], "herdArea": {"x": 200, "y": 380, "w": 500, "h": 160},
        },
        "rv-jabbok": {
            "mode": "land", "biome": "dry", "river": {"y": 330, "width": 70}, "light": "night", "player": {"x": 300, "y": 220},
            "props": [{"id": "rocks", "kind": "rock", "x": 700, "y": 300, "r": 22}],
            "actors": [{**a, "y": a["y"] - 100} for a in family],
        },
        "rv-meeting": {
            "mode": "land", "biome": "dry", "player": {"x": 240, "y": 470},
            "actors": family + [{"id": "joseph", "kind": "person", "figure": "child", "x": 340, "y": 350},
                                {"id": "esau", "kind": "person", "figure": "man", "x": 920, "y": 330}]
            + [{"id": f"men{i}", "kind": "person", "figure": "man", "x": 960 + (i % 3) * 30, "y": 260 + i * 30} for i in range(6)],
        },
    },
    "cues": {
        "rv-32-3": {"set": {"messengers": {"x": 880, "y": 330}}},
        "rv-32-6": {"set": {"messengers": {"x": 520, "y": 380}}},
        "rv-32-19": {"set": {"jacob": {"x": 300, "y": 300}}},
        "rv-32-22": {"set": {"rachel": {"x": 380, "y": 480}, "leah": {"x": 440, "y": 490}}},
        "rv-32-24": {"set": {"jacob": {"x": 640, "y": 200}}, "effects": {"dim": 0.25}},
        "rv-sunrise": {"light": "evening", "effects": {"dim": False}, "set": {"jacob": {"x": 420, "y": 470}}},
        "rv-33-3": {"set": {"jacob": {"x": 600, "y": 340}}},
        "rv-33-4": {"set": {"esau": {"x": 640, "y": 340}}},
    },
    "lineSounds": {"rv-32-24": "soft_wind_over_waters"},
    "loops": {"land": [["soft_ambient_garden", 0.2], ["gentle_river", 0.15]]},
    "intro": ["You are a servant in Jacob's camp on the way home. Drive the herds, carry bundles over the ford, and wait to see who comes down the road."],
}

if __name__ == "__main__":
    build(chapter, look)
