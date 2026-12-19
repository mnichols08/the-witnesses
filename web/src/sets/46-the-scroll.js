// Chapter set for 46-the-scroll. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "46-the-scroll",
 "player": "child",
 "spots": {
  "masons": {
   "x": 640,
   "y": 360
  },
  "room": {
   "x": 300,
   "y": 360
  },
  "door": {
   "x": 480,
   "y": 330
  },
  "pillar": {
   "x": 420,
   "y": 340
  }
 },
 "scenes": {
  "sc-repair": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "temple",
     "kind": "temple",
     "x": 480,
     "y": 240,
     "w": 300
    },
    {
     "id": "rubble",
     "kind": "stones",
     "x": 300,
     "y": 380,
     "n": 10
    },
    {
     "id": "tools",
     "kind": "desk",
     "x": 680,
     "y": 420,
     "scrolls": 0
    }
   ],
   "actors": [
    {
     "id": "mason0",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 360,
     "carry": "stone"
    },
    {
     "id": "mason1",
     "kind": "person",
     "figure": "man",
     "x": 650,
     "y": 360,
     "carry": "stone"
    },
    {
     "id": "mason2",
     "kind": "person",
     "figure": "man",
     "x": 700,
     "y": 360,
     "carry": "stone"
    },
    {
     "id": "father",
     "kind": "person",
     "figure": "man",
     "x": 320,
     "y": 360
    }
   ]
  },
  "sc-read": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "palace",
     "kind": "palace",
     "x": 480,
     "y": 230,
     "w": 380
    },
    {
     "id": "throne",
     "kind": "throne",
     "x": 480,
     "y": 320
    }
   ],
   "actors": [
    {
     "id": "josiah",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 330
    },
    {
     "id": "shaphan",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 460,
     "carry": "scroll"
    }
   ]
  },
  "sc-covenant": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "temple",
     "kind": "temple",
     "x": 480,
     "y": 240,
     "w": 300
    },
    {
     "id": "pillar",
     "kind": "stones",
     "x": 420,
     "y": 330,
     "pillar": true
    }
   ],
   "actors": [
    {
     "id": "josiah",
     "kind": "person",
     "figure": "man",
     "x": 450,
     "y": 340,
     "carry": "scroll"
    },
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 160,
     "y": 420
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 243,
     "y": 451
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "child",
     "x": 326,
     "y": 482
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 409,
     "y": 513
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "woman",
     "x": 492,
     "y": 424
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "child",
     "x": 575,
     "y": 455
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 658,
     "y": 486
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 741,
     "y": 517
    },
    {
     "id": "c8",
     "kind": "person",
     "figure": "child",
     "x": 824,
     "y": 428
    },
    {
     "id": "c9",
     "kind": "person",
     "figure": "man",
     "x": 227,
     "y": 459
    },
    {
     "id": "c10",
     "kind": "person",
     "figure": "woman",
     "x": 310,
     "y": 490
    },
    {
     "id": "c11",
     "kind": "person",
     "figure": "child",
     "x": 393,
     "y": 521
    },
    {
     "id": "c12",
     "kind": "person",
     "figure": "man",
     "x": 476,
     "y": 432
    },
    {
     "id": "c13",
     "kind": "person",
     "figure": "woman",
     "x": 559,
     "y": 463
    }
   ]
  },
  "sc-passover": {
   "mode": "land",
   "biome": "city",
   "light": "evening",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "h0",
     "kind": "stonehouse",
     "x": 160,
     "y": 230,
     "lit": true
    },
    {
     "id": "h1",
     "kind": "stonehouse",
     "x": 380,
     "y": 230,
     "lit": true
    },
    {
     "id": "h2",
     "kind": "stonehouse",
     "x": 600,
     "y": 230,
     "lit": true
    },
    {
     "id": "h3",
     "kind": "stonehouse",
     "x": 820,
     "y": 230,
     "lit": true
    },
    {
     "id": "fire",
     "kind": "hearth",
     "x": 480,
     "y": 420
    },
    {
     "id": "table",
     "kind": "table",
     "x": 640,
     "y": 440,
     "set": true
    }
   ],
   "actors": [
    {
     "id": "f0",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 470
    },
    {
     "id": "f1",
     "kind": "person",
     "figure": "woman",
     "x": 430,
     "y": 470
    },
    {
     "id": "f2",
     "kind": "person",
     "figure": "child",
     "x": 480,
     "y": 470
    },
    {
     "id": "f3",
     "kind": "person",
     "figure": "man",
     "x": 530,
     "y": 470
    },
    {
     "id": "f4",
     "kind": "person",
     "figure": "woman",
     "x": 580,
     "y": 470
    },
    {
     "id": "f5",
     "kind": "person",
     "figure": "child",
     "x": 630,
     "y": 470
    }
   ],
   "herd": [
    [
     "lamb",
     4
    ]
   ],
   "herdArea": {
    "x": 120,
    "y": 400,
    "w": 200,
    "h": 100
   }
  }
 },
 "cues": {
  "sc-22-1": {
   "add": {
    "id": "josiah",
    "kind": "person",
    "figure": "man",
    "x": 820,
    "y": 480
   }
  },
  "sc-22-2": {
   "set": {
    "josiah": {
     "x": 1020
    }
   }
  },
  "sc-22-8": {
   "add": {
    "id": "hilkiah",
    "kind": "person",
    "figure": "man",
    "x": 340,
    "y": 350,
    "carry": "scroll"
   }
  },
  "sc-22-10": {
   "set": {
    "shaphan": {
     "x": 440,
     "y": 360
    }
   }
  },
  "sc-22-11": {
   "effects": {
    "dim": 0.2
   }
  },
  "sc-23-4": {
   "effects": {
    "smoke": {
     "x": 880,
     "y": 300
    }
   }
  }
 },
 "lineSounds": {
  "sc-22-8": "parchment_turn",
  "sc-22-10": "parchment_turn"
 },
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.1
   ]
  ]
 },
 "intro": [
  "You are a mason's child. Carry stone and sort tools for the men repairing the house of the LORD in King Josiah's day."
 ]
};
