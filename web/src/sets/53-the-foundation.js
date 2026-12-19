// Chapter set for 53-the-foundation. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "53-the-foundation",
 "player": "child",
 "spots": {
  "herald": {
   "x": 600,
   "y": 360
  },
  "builders": {
   "x": 480,
   "y": 330
  },
  "temple": {
   "x": 480,
   "y": 330
  }
 },
 "scenes": {
  "fd-decree": {
   "mode": "land",
   "biome": "riverbank",
   "riverY": 480,
   "player": {
    "x": 200,
    "y": 420
   },
   "props": [
    {
     "id": "h0",
     "kind": "stonehouse",
     "x": 160,
     "y": 230
    },
    {
     "id": "h1",
     "kind": "stonehouse",
     "x": 400,
     "y": 230
    },
    {
     "id": "h2",
     "kind": "stonehouse",
     "x": 640,
     "y": 230
    },
    {
     "id": "h3",
     "kind": "stonehouse",
     "x": 880,
     "y": 230
    }
   ],
   "actors": [
    {
     "id": "herald",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 360,
     "carry": "scroll"
    },
    {
     "id": "granny",
     "kind": "person",
     "figure": "woman",
     "x": 260,
     "y": 400
    }
   ]
  },
  "fd-stones": {
   "mode": "land",
   "biome": "mountain",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "rubble",
     "kind": "stones",
     "x": 260,
     "y": 470,
     "n": 12
    },
    {
     "id": "found",
     "kind": "temple",
     "x": 480,
     "y": 300,
     "stage": 0
    }
   ],
   "actors": [
    {
     "id": "granny",
     "kind": "person",
     "figure": "woman",
     "x": 300,
     "y": 440
    },
    {
     "id": "pr0",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 340,
     "carry": "trumpet"
    },
    {
     "id": "pr1",
     "kind": "person",
     "figure": "man",
     "x": 410,
     "y": 340,
     "carry": "harp"
    },
    {
     "id": "pr2",
     "kind": "person",
     "figure": "man",
     "x": 460,
     "y": 340,
     "carry": "trumpet"
    },
    {
     "id": "pr3",
     "kind": "person",
     "figure": "man",
     "x": 510,
     "y": 340,
     "carry": "harp"
    },
    {
     "id": "pr4",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 340,
     "carry": "trumpet"
    },
    {
     "id": "pr5",
     "kind": "person",
     "figure": "man",
     "x": 610,
     "y": 340,
     "carry": "harp"
    },
    {
     "id": "old0",
     "kind": "person",
     "figure": "man",
     "x": 680,
     "y": 420
    },
    {
     "id": "old1",
     "kind": "person",
     "figure": "man",
     "x": 720,
     "y": 420
    },
    {
     "id": "old2",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 420
    }
   ]
  },
  "fd-wait": {
   "mode": "land",
   "biome": "grain",
   "player": {
    "x": 300,
    "y": 480
   },
   "props": [
    {
     "id": "found",
     "kind": "temple",
     "x": 640,
     "y": 260,
     "stage": 0
    },
    {
     "id": "sheaves",
     "kind": "sheaves",
     "x": 300,
     "y": 400,
     "n": 4
    }
   ]
  },
  "fd-finished": {
   "mode": "land",
   "biome": "mountain",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "temple",
     "kind": "temple",
     "x": 480,
     "y": 280,
     "stage": 2
    }
   ],
   "actors": [
    {
     "id": "b0",
     "kind": "person",
     "figure": "man",
     "x": 320,
     "y": 380,
     "carry": "stone"
    },
    {
     "id": "b1",
     "kind": "person",
     "figure": "man",
     "x": 390,
     "y": 380,
     "carry": "stone"
    },
    {
     "id": "b2",
     "kind": "person",
     "figure": "man",
     "x": 460,
     "y": 380,
     "carry": "stone"
    },
    {
     "id": "b3",
     "kind": "person",
     "figure": "man",
     "x": 530,
     "y": 380,
     "carry": "stone"
    },
    {
     "id": "b4",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 380,
     "carry": "stone"
    }
   ]
  }
 },
 "cues": {
  "fd-1-5": {
   "add": [
    {
     "id": "go0",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 420,
     "carry": "sack"
    },
    {
     "id": "go1",
     "kind": "person",
     "figure": "woman",
     "x": 450,
     "y": 420,
     "carry": "sack"
    },
    {
     "id": "go2",
     "kind": "person",
     "figure": "child",
     "x": 500,
     "y": 420,
     "carry": "sack"
    },
    {
     "id": "go3",
     "kind": "person",
     "figure": "man",
     "x": 550,
     "y": 420,
     "carry": "sack"
    },
    {
     "id": "go4",
     "kind": "person",
     "figure": "woman",
     "x": 600,
     "y": 420,
     "carry": "sack"
    },
    {
     "id": "go5",
     "kind": "person",
     "figure": "child",
     "x": 650,
     "y": 420,
     "carry": "sack"
    }
   ]
  },
  "fd-3-10": {
   "props": {
    "id": "found",
    "kind": "temple",
    "x": 480,
    "y": 300,
    "stage": 1
   }
  },
  "fd-6-15": {
   "props": {
    "id": "temple",
    "kind": "temple",
    "x": 480,
    "y": 280,
    "stage": 3
   }
  },
  "fd-6-16": {
   "add": [
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 180,
     "y": 440
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 263,
     "y": 471
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "child",
     "x": 346,
     "y": 502
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 429,
     "y": 533
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "woman",
     "x": 512,
     "y": 464
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "child",
     "x": 595,
     "y": 495
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 678,
     "y": 526
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 761,
     "y": 457
    },
    {
     "id": "c8",
     "kind": "person",
     "figure": "child",
     "x": 244,
     "y": 488
    },
    {
     "id": "c9",
     "kind": "person",
     "figure": "man",
     "x": 327,
     "y": 519
    }
   ]
  }
 },
 "lineSounds": {
  "fd-3-13": "land_rising"
 },
 "loops": {
  "land": [
   [
    "soft_wind_over_waters",
    0.1
   ]
  ]
 },
 "intro": [
  "You were born in Babylon. Pack your family's things, walk the long road home, and carry stones for the house of the LORD."
 ]
};
