// Chapter set for 32-the-cart. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "32-the-cart",
 "player": "cow",
 "spots": {
  "bethshemesh": {
   "x": 900,
   "y": 300
  },
  "stone": {
   "x": 600,
   "y": 300
  }
 },
 "scenes": {
  "ct-pens": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 400,
    "y": 420
   },
   "props": [
    {
     "id": "pen",
     "kind": "stones",
     "x": 300,
     "y": 470,
     "n": 10
    },
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 760,
     "y": 240
    }
   ],
   "actors": [
    {
     "id": "herd1",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 400
    },
    {
     "id": "herd2",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 420
    }
   ],
   "herd": [
    [
     "cow",
     3
    ],
    [
     "lamb",
     2
    ]
   ],
   "herdArea": {
    "x": 200,
    "y": 380,
    "w": 260,
    "h": 120
   }
  },
  "ct-yoke": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 400,
    "y": 420
   },
   "props": [
    {
     "id": "pen",
     "kind": "stones",
     "x": 300,
     "y": 470,
     "n": 10
    },
    {
     "id": "cart",
     "kind": "cart",
     "x": 500,
     "y": 430
    }
   ],
   "actors": [
    {
     "id": "pr0",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 400
    },
    {
     "id": "pr1",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 400
    },
    {
     "id": "pr2",
     "kind": "person",
     "figure": "man",
     "x": 680,
     "y": 400
    },
    {
     "id": "pr3",
     "kind": "person",
     "figure": "man",
     "x": 720,
     "y": 400
    }
   ]
  },
  "ct-road": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 100,
    "y": 500
   },
   "tow": "cart",
   "props": [
    {
     "id": "cart",
     "kind": "cart",
     "x": 40,
     "y": 520,
     "ark": true
    },
    {
     "id": "stone",
     "kind": "rock",
     "x": 600,
     "y": 300,
     "r": 40
    }
   ],
   "actors": [
    {
     "id": "lord0",
     "kind": "person",
     "figure": "man",
     "x": 60,
     "y": 560
    },
    {
     "id": "lord1",
     "kind": "person",
     "figure": "man",
     "x": 100,
     "y": 560
    },
    {
     "id": "lord2",
     "kind": "person",
     "figure": "man",
     "x": 140,
     "y": 560
    },
    {
     "id": "lord3",
     "kind": "person",
     "figure": "man",
     "x": 180,
     "y": 560
    },
    {
     "id": "lord4",
     "kind": "person",
     "figure": "man",
     "x": 220,
     "y": 560
    }
   ]
  }
 },
 "cues": {
  "ct-6-7": {
   "props": {
    "id": "cart",
    "kind": "cart",
    "x": 500,
    "y": 430
   }
  },
  "ct-6-11": {
   "props": {
    "id": "cart",
    "kind": "cart",
    "x": 500,
    "y": 430,
    "ark": true
   }
  },
  "ct-6-12": {
   "set": {
    "lord0": {
     "x": 600,
     "y": 520
    },
    "lord1": {
     "x": 640,
     "y": 520
    },
    "lord2": {
     "x": 680,
     "y": 520
    },
    "lord3": {
     "x": 720,
     "y": 520
    },
    "lord4": {
     "x": 760,
     "y": 520
    }
   }
  },
  "ct-wheat": {
   "biome": "grain",
   "add": [
    {
     "id": "reaper0",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 220,
     "carry": "sheaf"
    },
    {
     "id": "reaper1",
     "kind": "person",
     "figure": "man",
     "x": 390,
     "y": 220,
     "carry": "sheaf"
    },
    {
     "id": "reaper2",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 220,
     "carry": "sheaf"
    },
    {
     "id": "reaper3",
     "kind": "person",
     "figure": "man",
     "x": 570,
     "y": 220,
     "carry": "sheaf"
    },
    {
     "id": "reaper4",
     "kind": "person",
     "figure": "man",
     "x": 660,
     "y": 220,
     "carry": "sheaf"
    }
   ]
  },
  "ct-6-13": {
   "set": {
    "reaper0": {
     "x": 520,
     "y": 270
    },
    "reaper1": {
     "x": 560,
     "y": 270
    },
    "reaper2": {
     "x": 600,
     "y": 270
    },
    "reaper3": {
     "x": 640,
     "y": 270
    },
    "reaper4": {
     "x": 680,
     "y": 270
    }
   }
  },
  "ct-6-16": {
   "set": {
    "lord0": {
     "x": -60
    },
    "lord1": {
     "x": -60
    },
    "lord2": {
     "x": -60
    },
    "lord3": {
     "x": -60
    },
    "lord4": {
     "x": -60
    }
   },
   "light": "evening"
  }
 },
 "lineSounds": {
  "ct-6-12": "soft_beasts"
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
  "You are a milch cow in a pen in the land of the Philistines. Graze, low for your calf, and pull the cart where it must go."
 ]
};
