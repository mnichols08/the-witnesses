"""Chapter 51: The Den (Daniel 6:1-23, 6:25-28). A lion in the den.

The lion returns, echoing chapter 1: no inner voice, only what it sees
and what the keepers say at the den's mouth. The angel is light. Daniel
6:24 is left for the codex. Daniel 6 is in Aramaic.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chapter_writer import S, R, D, T, B, M, W, opt, pick, order, build

DN = "Daniel"

chapter = {
    "id": "51-the-den", "number": 51, "title": "The Den", "witness": "A lion in the den",
    "passages": [f"{DN} 6:1-23", f"{DN} 6:25-28"],
    "words": [
        W("גֻּבָּא", "gubba", "a den; a pit (Aramaic)", f"{DN} 6:7"),
        W("אַרְיָוָתָא", "aryavata", "the lions (Aramaic)", f"{DN} 6:7"),
        W("כַּוִּין", "kavvin", "windows (Aramaic)", f"{DN} 6:10"),
    ],
    "scenes": [
        {
            "id": "dn-keepers", "title": "The keepers talk",
            "intro": [
                D("dn-you", "You are a lion in a den in Babylon. Stone walls all around, and an opening high above where the keepers look down."),
                D("dn-talk", "The keepers talk while they throw down meat. You listen to the voices, not the words."),
            ],
            "tasks": [
                T("t-dn-pace", "pace", "You walk the length of the den and back, and again."),
                T("t-dn-roar", "roar", "You roar. It fills the stone pit and the keepers jump back."),
            ],
            "event": [
                R("dn-6-1", f"{DN} 6:1-3", "It pleased Darius to set over the kingdom an hundred and twenty princes, and over them three presidents, of whom Daniel was first. Daniel was preferred above them all, because an excellent spirit was in him, and the king thought to set him over the whole realm."),
                R("dn-6-4", f"{DN} 6:4", "The presidents and princes sought to find occasion against Daniel concerning the kingdom, but they could find none occasion nor fault, forasmuch as he was faithful."),
                S("dn-6-5", f"{DN} 6:5"),
                R("dn-6-6", f"{DN} 6:6-9", "They came to the king and asked him to establish a decree that whosoever should ask a petition of any God or man for thirty days, save of the king, should be cast into the den of lions, and to sign it, according to the law of the Medes and Persians, which altereth not. King Darius signed the writing and the decree."),
            ],
            "beats": [
                B("dn-meat", "near opening", ["dn-6-1", "dn-6-4"], "Go to where the keepers throw down meat."),
                B("dn-occasion", "watch", ["dn-6-5"], "Lie in the shade and listen."),
                B("dn-decree", "ask", ["dn-6-6"], ask=("What did the decree forbid for thirty days?", [
                    opt("To ask a petition of any God or man, save of the king", "dn-6-6"), opt("To feed the lions"), opt("To leave Babylon")])),
            ],
            "marks": [
                M("dn-6-1", "An hundred and twenty princes"),
                M("dn-6-5", "Concerning the law of his God"),
                M("dn-6-6", "The law of the Medes and Persians"),
            ],
        },
        {
            "id": "dn-window", "title": "Three times a day",
            "intro": [D("dn-news", "Days later, the keepers' voices are different, low and fast.")],
            "event": [
                S("dn-6-10", f"{DN} 6:10"),
                R("dn-6-11", f"{DN} 6:11-13", "Those men assembled and found Daniel praying and making supplication before his God, and they told the king that Daniel, which is of the children of the captivity of Judah, regarded not the king nor the decree, but maketh his petition three times a day."),
                R("dn-6-14", f"{DN} 6:14-15", "The king was sore displeased with himself and set his heart on Daniel to deliver him, and laboured till the going down of the sun. But the men said, know, O king, that no decree nor statute which the king establisheth may be changed."),
                D("dn-stone", "Above you, the stone over the opening is rolled away. Torches. Someone is let down on ropes into the den."),
                S("dn-6-16", f"{DN} 6:16"),
                S("dn-6-17", f"{DN} 6:17"),
            ],
            "beats": [
                B("dn-praying", "watch", ["dn-6-10", "dn-6-11"], "Listen to the keepers."),
                B("dn-labour", "watch", ["dn-6-14"], "Lie still as the light goes."),
                B("dn-cast", "near opening", ["dn-stone", "dn-6-16"], "Go to the place under the opening."),
                B("dn-sealed", "ask", ["dn-6-17"], ask=("What was laid upon the mouth of the den?", [
                    opt("A stone, sealed with the king's signet", "dn-6-17"), opt("A net"), opt("A wooden door")])),
            ],
            "marks": [
                M("dn-6-10", "His windows being open toward Jerusalem"),
                M("dn-6-16", "Thy God whom thou servest continually"),
                M("dn-6-17", "Sealed it with his own signet"),
            ],
        },
        {
            "id": "dn-night", "title": "The night",
            "intro": [D("dn-dark", "It is dark in the den. There is a man here. He kneels against the wall.")],
            "tasks": [T("t-dn-still", "stay still", "You lie down. You do not move.")],
            "event": [
                R("dn-6-18", f"{DN} 6:18", "The king went to his palace and passed the night fasting. Neither were instruments of musick brought before him, and his sleep went from him."),
                D("dn-light", "Light stands in the den, between you and the man. You put your head down on your paws."),
                S("dn-6-22", f"{DN} 6:22"),
            ],
            "beats": [
                B("dn-fasting", "rest", ["dn-6-18"], "Lie down."),
                B("dn-shut", "watch", ["dn-light", "dn-6-22"], "Watch the light."),
            ],
            "marks": [
                M("dn-6-18", "His sleep went from him"),
                M("dn-6-22", "Hath shut the lions' mouths"),
            ],
        },
        {
            "id": "dn-morning", "title": "Very early in the morning",
            "intro": [D("dn-dawn", "Grey light at the opening. Someone is running toward the den.")],
            "event": [
                R("dn-6-19", f"{DN} 6:19-20", "The king arose very early in the morning and went in haste unto the den of lions, and cried with a lamentable voice unto Daniel: O Daniel, servant of the living God, is thy God, whom thou servest continually, able to deliver thee from the lions?"),
                R("dn-6-21", f"{DN} 6:21", "Then said Daniel unto the king, O king, live for ever."),
                S("dn-6-23", f"{DN} 6:23"),
                R("dn-6-25", f"{DN} 6:25-27", "King Darius wrote unto all people, nations and languages, peace be multiplied unto you: I make a decree that in every dominion of my kingdom men tremble and fear before the God of Daniel, for he is the living God, and stedfast for ever, who delivereth and rescueth, who hath delivered Daniel from the power of the lions."),
                S("dn-6-28", f"{DN} 6:28"),
            ],
            "beats": [
                B("dn-cry", "near opening", ["dn-6-19", "dn-6-21"], "Look up at the voice."),
                B("dn-taken", "ask", ["dn-6-23"], ask=("When Daniel was taken up, what was found on him?", [
                    opt("No manner of hurt", "dn-6-23"), opt("Scratches from the lions"), opt("Burns")])),
                B("dn-prospered", "watch", ["dn-6-25", "dn-6-28"], "Lie in the morning light."),
            ],
            "marks": [
                M("dn-6-19", "Very early in the morning"),
                M("dn-6-23", "No manner of hurt was found upon him"),
                M("dn-6-25", "The living God, stedfast for ever"),
            ],
        },
    ],
    "retell": {
        "teller": "A keeper of the den", "listener": "A child",
        "intro": [D("rt-dn", "An old keeper of the king's lions tells it to a child at the edge of the den, and the child tells it back.")],
        "cards": [
            pick("c-dn-fault", "Why could they find no fault in Daniel?", "He was faithful.",
                 opt("He was faithful, and no error or fault was found in him", "dn-6-4"), opt("He was hidden"), opt("He was the king's son")),
            pick("c-dn-window", "What did Daniel do when he knew the decree was signed?", "Three times a day.",
                 opt("Prayed at his open windows toward Jerusalem, as before", "dn-6-10"), opt("Fled the city"), opt("Stopped praying")),
            order("c-dn-order", "Put these in order.", "From the decree to the morning.",
                  ("The king signs the decree", "dn-6-6"), ("Daniel prays at his window", "dn-6-10"),
                  ("He is cast into the den", "dn-6-16"), ("The lions' mouths are shut", "dn-6-22"),
                  ("He is taken up with no hurt", "dn-6-23")),
            pick("c-dn-shut", "What did Daniel say shut the lions' mouths?", "Sent by God.",
                 opt("His angel", "dn-6-22"), opt("A stone"), opt("The keepers")),
            pick("c-dn-why", "Why was no hurt found upon him?", "The last words of the verse.",
                 opt("Because he believed in his God", "dn-6-23"), opt("Because the lions were old"), opt("Because the king paid them")),
        ],
    },
}

look = {
    "player": "lion",
    "spots": {"opening": {"x": 480, "y": 160}},
    "bounds": {"minX": 120, "maxX": 840, "minY": 140, "maxY": 540},
    "scenes": {
        "dn-keepers": {"mode": "land", "biome": "mountain", "light": "evening", "player": {"x": 300, "y": 420},
                       "props": [{"id": "wallTop", "kind": "wall", "x": 480, "y": 130, "w": 960, "h": 90},
                                 {"id": "rocks", "kind": "stones", "x": 760, "y": 480, "n": 8}],
                       "actors": [{"id": "keeper1", "kind": "person", "figure": "man", "x": 440, "y": 60}, {"id": "keeper2", "kind": "person", "figure": "man", "x": 520, "y": 60}],
                       "effects": {"dim": 0.15}},
        "dn-window": {"mode": "land", "biome": "mountain", "light": "evening", "player": {"x": 300, "y": 420},
                      "props": [{"id": "wallTop", "kind": "wall", "x": 480, "y": 130, "w": 960, "h": 90}],
                      "actors": [{"id": "keeper1", "kind": "person", "figure": "man", "x": 440, "y": 60}, {"id": "keeper2", "kind": "person", "figure": "man", "x": 520, "y": 60}],
                      "effects": {"dim": 0.2}},
        "dn-night": {"mode": "land", "biome": "mountain", "light": "night", "player": {"x": 360, "y": 420},
                     "props": [{"id": "wallTop", "kind": "wall", "x": 480, "y": 130, "w": 960, "h": 90}],
                     "actors": [{"id": "daniel", "kind": "person", "figure": "man", "x": 640, "y": 400}]},
        "dn-morning": {"mode": "land", "biome": "mountain", "light": "evening", "player": {"x": 360, "y": 420},
                       "props": [{"id": "wallTop", "kind": "wall", "x": 480, "y": 130, "w": 960, "h": 90}],
                       "actors": [{"id": "daniel", "kind": "person", "figure": "man", "x": 640, "y": 400}]},
    },
    "cues": {
        "dn-stone": {"light": "night", "effects": {"dim": False}},
        "dn-6-16": {"add": {"id": "daniel", "kind": "person", "figure": "man", "x": 480, "y": 200}},
        "dn-6-17": {"set": {"daniel": {"x": 640, "y": 400}}},
        "dn-light": {"effects": {"presence": {"x": 540, "y": 380, "r": 80}}},
        "dn-6-19": {"add": {"id": "king", "kind": "person", "figure": "man", "x": 480, "y": 60}},
        "dn-6-23": {"remove": ["daniel"], "light": "day"},
    },
    "lineSounds": {"dn-6-22": "celestial_appearance", "dn-light": "soft_light_burst"},
    "loops": {"land": [["soft_wind_over_waters", 0.08]]},
    "intro": ["You are a lion in a den in Babylon. You have no words. Pace, roar, lie still, and watch who is let down into the den."],
}

if __name__ == "__main__":
    build(chapter, look)
