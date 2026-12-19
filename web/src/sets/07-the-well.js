// Chapter set for 07-the-well. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "07-the-well",
 "player": "child",
 "spots": {
  "feast": {
   "x": 480,
   "y": 380
  },
  "well": {
   "x": 140,
   "y": 470
  },
  "lambs": {
   "x": 760,
   "y": 460
  }
 },
 "scenes": {
  "we-born": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 160,
    "y": 500
   },
   "props": [
    {
     "id": "tent",
     "kind": "tent",
     "x": 300,
     "y": 220
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 160,
     "y": 270
    },
    {
     "id": "tent3",
     "kind": "tent",
     "x": 620,
     "y": 200
    },
    {
     "id": "well",
     "kind": "well",
     "x": 140,
     "y": 470
    },
    {
     "id": "jars",
     "kind": "jars",
     "x": 360,
     "y": 330,
     "n": 4
    }
   ],
   "actors": [
    {
     "id": "abraham",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 300
    },
    {
     "id": "sarah",
     "kind": "person",
     "figure": "woman",
     "x": 330,
     "y": 290
    },
    {
     "id": "hagar",
     "kind": "person",
     "figure": "woman",
     "x": 640,
     "y": 260
    },
    {
     "id": "ishmael",
     "kind": "person",
     "figure": "man",
     "x": 690,
     "y": 280
    }
   ],
   "herd": [
    [
     "lamb",
     4
    ],
    [
     "goat",
     2
    ]
   ],
   "herdArea": {
    "x": 640,
    "y": 400,
    "w": 260,
    "h": 140
   }
  },
  "we-sent": {
   "mode": "land",
   "biome": "dry",
   "light": "evening",
   "player": {
    "x": 220,
    "y": 500
   },
   "props": [
    {
     "id": "tent",
     "kind": "tent",
     "x": 300,
     "y": 220
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 160,
     "y": 270
    },
    {
     "id": "tent3",
     "kind": "tent",
     "x": 620,
     "y": 200
    },
    {
     "id": "well",
     "kind": "well",
     "x": 140,
     "y": 470
    }
   ],
   "actors": [
    {
     "id": "abraham",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 300
    },
    {
     "id": "sarah",
     "kind": "person",
     "figure": "woman",
     "x": 330,
     "y": 290
    },
    {
     "id": "hagar",
     "kind": "person",
     "figure": "woman",
     "x": 640,
     "y": 260
    },
    {
     "id": "ishmael",
     "kind": "person",
     "figure": "man",
     "x": 690,
     "y": 280
    }
   ]
  },
  "we-wild": {
   "mode": "land",
   "biome": "desert",
   "light": "night",
   "player": {
    "x": 420,
    "y": 460
   },
   "props": [
    {
     "id": "fire",
     "kind": "hearth",
     "x": 480,
     "y": 420
    },
    {
     "id": "bush1",
     "kind": "bush",
     "x": 760,
     "y": 300
    },
    {
     "id": "bush2",
     "kind": "bush",
     "x": 200,
     "y": 260
    },
    {
     "id": "well",
     "kind": "well",
     "x": 800,
     "y": 480
    }
   ],
   "actors": [
    {
     "id": "herdsman",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 430
    },
    {
     "id": "herdsman2",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 400
    }
   ],
   "herd": [
    [
     "goat",
     3
    ]
   ],
   "herdArea": {
    "x": 600,
    "y": 380,
    "w": 200,
    "h": 120
   }
  },
  "we-oath": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 260,
    "y": 480
   },
   "props": [
    {
     "id": "well",
     "kind": "well",
     "x": 480,
     "y": 330
    },
    {
     "id": "palm",
     "kind": "palm",
     "x": 700,
     "y": 260
    }
   ],
   "actors": [
    {
     "id": "abraham",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 360
    },
    {
     "id": "abimelech",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 350
    },
    {
     "id": "phichol",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 370
    }
   ],
   "herd": [
    [
     "lamb",
     10
    ],
    [
     "cow",
     2
    ]
   ],
   "herdArea": {
    "x": 640,
    "y": 420,
    "w": 280,
    "h": 130
   }
  }
 },
 "cues": {
  "we-21-2": {
   "add": {
    "id": "baby",
    "kind": "person",
    "figure": "child",
    "x": 360,
    "y": 300,
    "carry": "lamb"
   }
  },
  "we-21-8": {
   "props": {
    "id": "feast",
    "kind": "table",
    "x": 480,
    "y": 400,
    "w": 200,
    "set": true
   }
  },
  "we-21-14": {
   "set": {
    "hagar": {
     "x": 1020,
     "y": 480
    },
    "ishmael": {
     "x": 1040,
     "y": 500
    }
   }
  },
  "we-21-19": {
   "effects": {
    "presence": {
     "x": 800,
     "y": 460,
     "r": 50
    }
   }
  },
  "we-21-32": {
   "props": {
    "id": "grove",
    "kind": "tree",
    "x": 300,
    "y": 300,
    "w": 100
   },
   "set": {
    "abimelech": {
     "x": 1020,
     "y": 320
    },
    "phichol": {
     "x": 1040,
     "y": 340
    }
   }
  }
 },
 "lineSounds": {
  "we-21-17": "soft_light_burst",
  "we-21-19": "gentle_river"
 },
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.2
   ]
  ]
 },
 "intro": [
  "You are a water carrier in Abraham's household. Carry jars, fill the skins, and look after the wells."
 ]
};
