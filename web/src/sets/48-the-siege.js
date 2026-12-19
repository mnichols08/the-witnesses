// Chapter set for 48-the-siege. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "48-the-siege",
 "player": "child",
 "spots": {
  "wall": {
   "x": 480,
   "y": 300
  },
  "door": {
   "x": 300,
   "y": 350
  },
  "road": {
   "x": 880,
   "y": 470
  }
 },
 "scenes": {
  "sg-siege": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 260,
     "w": 960,
     "h": 100
    },
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 200,
     "y": 380
    }
   ],
   "actors": [
    {
     "id": "mother",
     "kind": "person",
     "figure": "woman",
     "x": 360,
     "y": 420
    },
    {
     "id": "sister",
     "kind": "person",
     "figure": "child",
     "x": 320,
     "y": 440
    }
   ],
   "effects": {
    "smoke": [
     {
      "x": 200,
      "y": 120
     },
     {
      "x": 760,
      "y": 110
     }
    ]
   }
  },
  "sg-fall": {
   "mode": "land",
   "biome": "city",
   "light": "night",
   "player": {
    "x": 240,
    "y": 480
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 300,
     "y": 320,
     "w": 160
    },
    {
     "id": "temple",
     "kind": "temple",
     "x": 700,
     "y": 220,
     "w": 220
    }
   ],
   "actors": [
    {
     "id": "mother",
     "kind": "person",
     "figure": "woman",
     "x": 360,
     "y": 420
    },
    {
     "id": "sister",
     "kind": "person",
     "figure": "child",
     "x": 320,
     "y": 440
    }
   ]
  },
  "sg-march": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 200,
    "y": 480
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 240,
     "y": 200,
     "w": 460,
     "fallen": true
    }
   ],
   "actors": [
    {
     "id": "mother",
     "kind": "person",
     "figure": "woman",
     "x": 360,
     "y": 420
    },
    {
     "id": "sister",
     "kind": "person",
     "figure": "child",
     "x": 320,
     "y": 440
    },
    {
     "id": "cap0",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 470
    },
    {
     "id": "cap1",
     "kind": "person",
     "figure": "woman",
     "x": 360,
     "y": 470
    },
    {
     "id": "cap2",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 470
    },
    {
     "id": "cap3",
     "kind": "person",
     "figure": "woman",
     "x": 480,
     "y": 470
    },
    {
     "id": "cap4",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 470
    },
    {
     "id": "cap5",
     "kind": "person",
     "figure": "woman",
     "x": 600,
     "y": 470
    },
    {
     "id": "cap6",
     "kind": "person",
     "figure": "man",
     "x": 660,
     "y": 470
    },
    {
     "id": "cap7",
     "kind": "person",
     "figure": "woman",
     "x": 720,
     "y": 470
    },
    {
     "id": "sol0",
     "kind": "person",
     "figure": "man",
     "x": 260,
     "y": 420,
     "carry": "staff"
    },
    {
     "id": "sol1",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 420,
     "carry": "staff"
    },
    {
     "id": "sol2",
     "kind": "person",
     "figure": "man",
     "x": 580,
     "y": 420,
     "carry": "staff"
    },
    {
     "id": "sol3",
     "kind": "person",
     "figure": "man",
     "x": 740,
     "y": 420,
     "carry": "staff"
    }
   ],
   "effects": {
    "smoke": [
     {
      "x": 200,
      "y": 150
     },
     {
      "x": 300,
      "y": 160
     }
    ]
   }
  },
  "sg-morning": {
   "mode": "land",
   "biome": "desert",
   "light": "evening",
   "player": {
    "x": 200,
    "y": 470
   },
   "actors": [
    {
     "id": "old",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 450,
     "carry": "staff"
    },
    {
     "id": "cap0",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 470
    },
    {
     "id": "cap1",
     "kind": "person",
     "figure": "woman",
     "x": 540,
     "y": 470
    },
    {
     "id": "cap2",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 470
    },
    {
     "id": "cap3",
     "kind": "person",
     "figure": "woman",
     "x": 660,
     "y": 470
    },
    {
     "id": "cap4",
     "kind": "person",
     "figure": "man",
     "x": 720,
     "y": 470
    },
    {
     "id": "cap5",
     "kind": "person",
     "figure": "woman",
     "x": 780,
     "y": 470
    }
   ]
  }
 },
 "cues": {
  "sg-25-2": {
   "light": "evening"
  },
  "sg-25-3": {
   "light": "day",
   "effects": {
    "dim": 0.15
   }
  },
  "sg-25-9": {
   "effects": {
    "smoke": [
     {
      "x": 700,
      "y": 160
     },
     {
      "x": 760,
      "y": 180
     },
     {
      "x": 640,
      "y": 190
     }
    ],
    "fireFall": false
   }
  },
  "sg-25-10": {
   "effects": {
    "dim": 0.2
   }
  },
  "sg-25-11": {
   "set": {
    "cap0": {
     "x": 700
    },
    "cap1": {
     "x": 725
    },
    "cap2": {
     "x": 750
    },
    "cap3": {
     "x": 775
    },
    "cap4": {
     "x": 800
    },
    "cap5": {
     "x": 825
    },
    "cap6": {
     "x": 850
    },
    "cap7": {
     "x": 875
    }
   }
  },
  "sg-lam-3-23": {
   "light": "day"
  }
 },
 "lineSounds": {
  "sg-25-9": "land_rising"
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
  "You are a child in Jerusalem during the siege of Babylon. Share your bread, fetch water, and hide when your mother tells you."
 ]
};
