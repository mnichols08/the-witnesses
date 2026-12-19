// Chapter set for 44-the-market. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "44-the-market",
 "player": "child",
 "spots": {
  "altar": {
   "x": 760,
   "y": 300
  },
  "wall": {
   "x": 480,
   "y": 260
  }
 },
 "scenes": {
  "mk-stall": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 240,
    "y": 400
   },
   "props": [
    {
     "id": "stall",
     "kind": "table",
     "x": 240,
     "y": 340,
     "set": true
    },
    {
     "id": "sacks",
     "kind": "grainheap",
     "x": 160,
     "y": 380,
     "sacks": true
    },
    {
     "id": "stall2",
     "kind": "table",
     "x": 520,
     "y": 300,
     "set": true
    },
    {
     "id": "stall3",
     "kind": "table",
     "x": 760,
     "y": 340
    }
   ],
   "actors": [
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 140,
     "y": 380
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 223,
     "y": 411
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "child",
     "x": 306,
     "y": 442
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 389,
     "y": 473
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "woman",
     "x": 472,
     "y": 504
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "child",
     "x": 555,
     "y": 535
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 638,
     "y": 406
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 721,
     "y": 437
    },
    {
     "id": "c8",
     "kind": "person",
     "figure": "child",
     "x": 804,
     "y": 468
    },
    {
     "id": "c9",
     "kind": "person",
     "figure": "man",
     "x": 207,
     "y": 499
    },
    {
     "id": "c10",
     "kind": "person",
     "figure": "woman",
     "x": 290,
     "y": 530
    },
    {
     "id": "c11",
     "kind": "person",
     "figure": "child",
     "x": 373,
     "y": 401
    },
    {
     "id": "c12",
     "kind": "person",
     "figure": "man",
     "x": 456,
     "y": 432
    },
    {
     "id": "c13",
     "kind": "person",
     "figure": "woman",
     "x": 539,
     "y": 463
    },
    {
     "id": "uncle",
     "kind": "person",
     "figure": "man",
     "x": 280,
     "y": 320
    }
   ]
  },
  "mk-feast": {
   "mode": "land",
   "biome": "city",
   "light": "evening",
   "player": {
    "x": 240,
    "y": 500
   },
   "props": [
    {
     "id": "altar",
     "kind": "altar",
     "x": 760,
     "y": 280
    },
    {
     "id": "stall",
     "kind": "table",
     "x": 240,
     "y": 440,
     "set": true
    }
   ],
   "actors": [
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 140,
     "y": 380
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 223,
     "y": 411
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "child",
     "x": 306,
     "y": 442
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 389,
     "y": 473
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "woman",
     "x": 472,
     "y": 504
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "child",
     "x": 555,
     "y": 535
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 638,
     "y": 406
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 721,
     "y": 437
    },
    {
     "id": "c8",
     "kind": "person",
     "figure": "child",
     "x": 804,
     "y": 468
    },
    {
     "id": "c9",
     "kind": "person",
     "figure": "man",
     "x": 207,
     "y": 499
    },
    {
     "id": "c10",
     "kind": "person",
     "figure": "woman",
     "x": 290,
     "y": 530
    },
    {
     "id": "c11",
     "kind": "person",
     "figure": "child",
     "x": 373,
     "y": 401
    },
    {
     "id": "c12",
     "kind": "person",
     "figure": "man",
     "x": 456,
     "y": 432
    },
    {
     "id": "c13",
     "kind": "person",
     "figure": "woman",
     "x": 539,
     "y": 463
    },
    {
     "id": "mus0",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 360,
     "carry": "harp"
    },
    {
     "id": "mus1",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 360,
     "carry": "trumpet"
    },
    {
     "id": "mus2",
     "kind": "person",
     "figure": "man",
     "x": 680,
     "y": 360,
     "carry": "harp"
    },
    {
     "id": "mus3",
     "kind": "person",
     "figure": "man",
     "x": 720,
     "y": 360,
     "carry": "trumpet"
    }
   ],
   "effects": {
    "smoke": {
     "x": 760,
     "y": 240
    }
   }
  },
  "mk-plumb": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 240,
    "y": 500
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 220,
     "w": 700,
     "h": 110
    }
   ],
   "actors": [
    {
     "id": "amos",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 300,
     "carry": "staff"
    },
    {
     "id": "priest",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 320
    }
   ]
  },
  "mk-hosea": {
   "mode": "land",
   "biome": "city",
   "light": "evening",
   "player": {
    "x": 240,
    "y": 500
   },
   "props": [
    {
     "id": "stall",
     "kind": "table",
     "x": 240,
     "y": 440
    }
   ],
   "actors": [
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 140,
     "y": 380
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 223,
     "y": 411
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "child",
     "x": 306,
     "y": 442
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 389,
     "y": 473
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "woman",
     "x": 472,
     "y": 504
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "child",
     "x": 555,
     "y": 535
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 638,
     "y": 406
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 721,
     "y": 437
    },
    {
     "id": "hosea",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 320
    }
   ]
  }
 },
 "cues": {
  "mk-shouting": {
   "add": {
    "id": "amos",
    "kind": "person",
    "figure": "man",
    "x": 620,
    "y": 320,
    "carry": "staff"
   }
  },
  "mk-5-21": {
   "add": {
    "id": "amos2",
    "kind": "person",
    "figure": "man",
    "x": 700,
    "y": 320,
    "carry": "staff"
   }
  },
  "mk-7-7": {
   "props": {
    "id": "line",
    "kind": "stones",
    "x": 480,
    "y": 240,
    "pillar": true
   }
  }
 },
 "lineSounds": {},
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.12
   ]
  ]
 },
 "intro": [
  "You work a grain stall in the market at Bethel. Weigh the grain, sweep the stall, and listen to the prophets who come to the market."
 ]
};
