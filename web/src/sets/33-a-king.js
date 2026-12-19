// Chapter set for 33-a-king. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "33-a-king",
 "player": "child",
 "spots": {
  "elders": {
   "x": 640,
   "y": 400
  },
  "pen": {
   "x": 260,
   "y": 450
  },
  "pile": {
   "x": 300,
   "y": 440
  }
 },
 "scenes": {
  "kg-ramah": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 140,
    "y": 520
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 480,
     "y": 240
    }
   ],
   "actors": [
    {
     "id": "samuel",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 300
    },
    {
     "id": "el0",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 400
    },
    {
     "id": "el1",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 400
    },
    {
     "id": "el2",
     "kind": "person",
     "figure": "man",
     "x": 680,
     "y": 400
    },
    {
     "id": "el3",
     "kind": "person",
     "figure": "man",
     "x": 720,
     "y": 400
    },
    {
     "id": "el4",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 400
    },
    {
     "id": "el5",
     "kind": "person",
     "figure": "man",
     "x": 800,
     "y": 400
    }
   ],
   "herd": [
    [
     "donkey",
     3
    ]
   ],
   "herdArea": {
    "x": 60,
    "y": 440,
    "w": 180,
    "h": 100
   }
  },
  "kg-lost": {
   "mode": "land",
   "biome": "mountain",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "pen",
     "kind": "stones",
     "x": 260,
     "y": 470,
     "n": 10
    },
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 600,
     "y": 260
    }
   ],
   "actors": [
    {
     "id": "saul",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 330
    },
    {
     "id": "kish",
     "kind": "person",
     "figure": "man",
     "x": 570,
     "y": 320
    }
   ]
  },
  "kg-mizpeh": {
   "mode": "land",
   "biome": "pasture",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "pile",
     "kind": "grainheap",
     "x": 300,
     "y": 460,
     "sacks": true,
     "n": 9
    }
   ],
   "actors": [
    {
     "id": "samuel",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 300
    },
    {
     "id": "t0",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 360
    },
    {
     "id": "t1",
     "kind": "person",
     "figure": "woman",
     "x": 440,
     "y": 360
    },
    {
     "id": "t2",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 360
    },
    {
     "id": "t3",
     "kind": "person",
     "figure": "woman",
     "x": 560,
     "y": 360
    },
    {
     "id": "t4",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 360
    },
    {
     "id": "t5",
     "kind": "person",
     "figure": "woman",
     "x": 680,
     "y": 360
    },
    {
     "id": "t6",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 420
    },
    {
     "id": "t7",
     "kind": "person",
     "figure": "woman",
     "x": 440,
     "y": 420
    },
    {
     "id": "t8",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 420
    },
    {
     "id": "t9",
     "kind": "person",
     "figure": "woman",
     "x": 560,
     "y": 420
    },
    {
     "id": "t10",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 420
    },
    {
     "id": "t11",
     "kind": "person",
     "figure": "woman",
     "x": 680,
     "y": 420
    }
   ]
  }
 },
 "cues": {
  "kg-8-4": {
   "set": {
    "el0": {
     "x": 400,
     "y": 340
    },
    "el1": {
     "x": 440,
     "y": 340
    },
    "el2": {
     "x": 480,
     "y": 340
    },
    "el3": {
     "x": 520,
     "y": 340
    },
    "el4": {
     "x": 560,
     "y": 340
    },
    "el5": {
     "x": 600,
     "y": 340
    }
   }
  },
  "kg-9-3": {
   "set": {
    "saul": {
     "x": 1020,
     "y": 300
    }
   }
  },
  "kg-back": {
   "herd": [
    [
     "donkey",
     4
    ]
   ]
  },
  "kg-10-1": {
   "effects": {
    "presence": {
     "x": 900,
     "y": 200,
     "r": 40,
     "color": "255, 220, 140"
    }
   }
  },
  "kg-pile": {
   "add": {
    "id": "saul",
    "kind": "person",
    "figure": "man",
    "x": 330,
    "y": 470
   }
  },
  "kg-10-23": {
   "set": {
    "saul": {
     "x": 480,
     "y": 330
    }
   }
  }
 },
 "lineSounds": {
  "kg-10-24": "land_rising"
 },
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.15
   ]
  ]
 },
 "intro": [
  "You herd donkeys for Kish, a man of Benjamin. Keep the herd together, search the hills, and carry the family's baggage to Mizpeh."
 ]
};
