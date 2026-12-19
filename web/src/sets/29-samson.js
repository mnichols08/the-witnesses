// Chapter set for 29-samson. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "29-samson",
 "player": "child",
 "spots": {
  "house": {
   "x": 480,
   "y": 360
  },
  "carcase": {
   "x": 640,
   "y": 420
  },
  "ridge": {
   "x": 300,
   "y": 260
  },
  "road": {
   "x": 800,
   "y": 480
  }
 },
 "scenes": {
  "sm-born": {
   "mode": "land",
   "biome": "mountain",
   "player": {
    "x": 200,
    "y": 260
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 480,
     "y": 330
    }
   ],
   "actors": [
    {
     "id": "manoah",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 400
    },
    {
     "id": "wife",
     "kind": "person",
     "figure": "woman",
     "x": 540,
     "y": 420
    }
   ],
   "herd": [
    [
     "goat",
     6
    ]
   ],
   "herdArea": {
    "x": 120,
    "y": 200,
    "w": 260,
    "h": 120
   }
  },
  "sm-riddle": {
   "mode": "land",
   "biome": "pasture",
   "player": {
    "x": 120,
    "y": 500
   },
   "props": [
    {
     "id": "vines",
     "kind": "thicket",
     "x": 640,
     "y": 360
    },
    {
     "id": "vines2",
     "kind": "thicket",
     "x": 760,
     "y": 380
    },
    {
     "id": "table",
     "kind": "table",
     "x": 400,
     "y": 300,
     "w": 220,
     "set": true
    }
   ],
   "actors": [
    {
     "id": "manoah",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 400
    },
    {
     "id": "wife",
     "kind": "person",
     "figure": "woman",
     "x": 540,
     "y": 420
    },
    {
     "id": "samson",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 440
    },
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 270
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "man",
     "x": 340,
     "y": 270
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 270
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 270
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "man",
     "x": 460,
     "y": 270
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 270
    }
   ]
  },
  "sm-foxes": {
   "mode": "land",
   "biome": "grain",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "hill",
     "kind": "hilltop",
     "x": 300,
     "y": 360
    },
    {
     "id": "sheaves",
     "kind": "sheaves",
     "x": 700,
     "y": 400,
     "n": 6
    }
   ]
  },
  "sm-end": {
   "mode": "land",
   "biome": "mountain",
   "light": "evening",
   "player": {
    "x": 300,
    "y": 300
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 200,
     "y": 380
    }
   ]
  }
 },
 "cues": {
  "sm-13-3": {
   "effects": {
    "presence": {
     "x": 540,
     "y": 400,
     "r": 60
    }
   }
  },
  "sm-13-24": {
   "effects": {
    "presence": false
   },
   "add": {
    "id": "baby",
    "kind": "person",
    "figure": "child",
    "x": 500,
    "y": 420
   }
  },
  "sm-14-5": {
   "props": {
    "id": "carcase",
    "kind": "bones",
    "x": 640,
    "y": 440,
    "n": 6,
    "w": 50
   }
  },
  "sm-honey": {
   "effects": {
    "swarm": {
     "n": 30,
     "color": "rgba(220, 170, 40, 0.9)",
     "size": 2
    }
   }
  },
  "sm-14-12": {
   "effects": {
    "swarm": false
   }
  },
  "sm-15-4": {
   "effects": {
    "fireFall": [
     {
      "x": 640,
      "y": 420
     },
     {
      "x": 800,
      "y": 380
     }
    ],
    "smoke": [
     {
      "x": 700,
      "y": 300
     },
     {
      "x": 860,
      "y": 280
     }
    ]
   }
  },
  "sm-16-29": {
   "effects": {
    "smoke": {
     "x": 900,
     "y": 250
    },
    "dim": 0.2
   }
  },
  "sm-home": {
   "effects": {
    "smoke": false,
    "dim": false
   },
   "add": [
    {
     "id": "bro0",
     "kind": "person",
     "figure": "man",
     "x": 860,
     "y": 480
    },
    {
     "id": "bro1",
     "kind": "person",
     "figure": "man",
     "x": 890,
     "y": 480
    },
    {
     "id": "bro2",
     "kind": "person",
     "figure": "man",
     "x": 920,
     "y": 480
    },
    {
     "id": "bro3",
     "kind": "person",
     "figure": "man",
     "x": 950,
     "y": 480
    }
   ]
  }
 },
 "lineSounds": {
  "sm-14-5": "soft_lion",
  "sm-16-29": "land_rising"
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
  "You are a child in Zorah of the tribe of Dan. Tend the goats on the hill, carry grain on the roads, and watch Manoah's son grow up."
 ]
};
