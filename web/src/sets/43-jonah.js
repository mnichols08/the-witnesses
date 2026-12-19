// Chapter set for 43-jonah. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "43-jonah",
 "player": "child",
 "spots": {
  "oars": {
   "x": 600,
   "y": 290
  }
 },
 "scenes": {
  "jn-joppa": {
   "mode": "land",
   "biome": "shore",
   "shoreY": 260,
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "ship",
     "kind": "ship",
     "x": 480,
     "y": 250,
     "furled": true
    },
    {
     "id": "jars",
     "kind": "jars",
     "x": 300,
     "y": 360,
     "n": 5
    }
   ],
   "actors": [
    {
     "id": "s0",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 270
    },
    {
     "id": "s1",
     "kind": "person",
     "figure": "man",
     "x": 460,
     "y": 270
    },
    {
     "id": "s2",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 270
    },
    {
     "id": "s3",
     "kind": "person",
     "figure": "man",
     "x": 580,
     "y": 270
    },
    {
     "id": "jonah",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 460
    }
   ]
  },
  "jn-storm": {
   "mode": "land",
   "biome": "sea",
   "player": {
    "x": 300,
    "y": 300
   },
   "props": [
    {
     "id": "ship",
     "kind": "ship",
     "x": 480,
     "y": 330,
     "tossing": true
    }
   ],
   "actors": [
    {
     "id": "s0",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 290
    },
    {
     "id": "s1",
     "kind": "person",
     "figure": "man",
     "x": 460,
     "y": 290
    },
    {
     "id": "s2",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 290
    },
    {
     "id": "s3",
     "kind": "person",
     "figure": "man",
     "x": 580,
     "y": 290
    },
    {
     "id": "jonah",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 300
    }
   ],
   "effects": {
    "storm": true
   }
  },
  "jn-nineveh": {
   "mode": "land",
   "biome": "shore",
   "shoreY": 220,
   "light": "evening",
   "player": {
    "x": 300,
    "y": 470
   },
   "props": [
    {
     "id": "fire",
     "kind": "hearth",
     "x": 460,
     "y": 420
    }
   ],
   "actors": [
    {
     "id": "trader",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 410
    }
   ]
  },
  "jn-gourd": {
   "mode": "land",
   "biome": "desert",
   "player": {
    "x": 300,
    "y": 470
   },
   "props": [
    {
     "id": "city",
     "kind": "wall",
     "x": 220,
     "y": 230,
     "w": 380,
     "h": 100,
     "gate": true
    },
    {
     "id": "booth",
     "kind": "tent",
     "x": 720,
     "y": 330
    }
   ],
   "actors": [
    {
     "id": "jonah",
     "kind": "person",
     "figure": "man",
     "x": 720,
     "y": 370
    }
   ]
  }
 },
 "cues": {
  "jn-1-3": {
   "set": {
    "jonah": {
     "x": 480,
     "y": 240
    }
   }
  },
  "jn-1-6": {
   "set": {
    "s0": {
     "x": 400,
     "y": 300
    }
   }
  },
  "jn-1-15": {
   "remove": [
    "jonah"
   ],
   "effects": {
    "storm": false
   },
   "props": {
    "id": "ship",
    "kind": "ship",
    "x": 480,
    "y": 330,
    "tossing": false
   }
  },
  "jn-1-16": {
   "effects": {
    "smoke": {
     "x": 480,
     "y": 240
    }
   }
  },
  "jn-1-17": {
   "effects": {
    "smoke": false
   }
  },
  "jn-3-5": {
   "effects": {
    "dim": 0.15
   }
  },
  "jn-3-10": {
   "effects": {
    "dim": false
   }
  },
  "jn-4-6": {
   "props": {
    "id": "gourd",
    "kind": "thicket",
    "x": 720,
    "y": 330
   }
  },
  "jn-4-9": {
   "removeProps": "gourd",
   "wind": true
  },
  "jn-4-11": {
   "wind": false
  }
 },
 "lineSounds": {
  "jn-1-4": "soft_wind_over_waters",
  "jn-1-15": "soft_water_creatures",
  "jn-1-17": "soft_water_creatures"
 },
 "loops": {
  "land": [
   [
    "soft_water_creatures",
    0.15
   ]
  ]
 },
 "intro": [
  "You are the youngest sailor on a ship out of Joppa. Haul the ropes, bail the water, and watch the stranger who paid his fare to go to Tarshish."
 ]
};
