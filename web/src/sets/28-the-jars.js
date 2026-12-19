// Chapter set for 28-the-jars. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "28-the-jars",
 "player": "child",
 "spots": {
  "press": {
   "x": 600,
   "y": 380
  },
  "floor": {
   "x": 480,
   "y": 400
  },
  "water": {
   "x": 480,
   "y": 460
  },
  "men": {
   "x": 520,
   "y": 400
  },
  "hill": {
   "x": 700,
   "y": 300
  }
 },
 "scenes": {
  "jg-press": {
   "mode": "land",
   "biome": "pasture",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "kiln",
     "kind": "kiln",
     "x": 200,
     "y": 400
    },
    {
     "id": "wheel",
     "kind": "wheel",
     "x": 280,
     "y": 440
    },
    {
     "id": "jars",
     "kind": "jars",
     "x": 160,
     "y": 470,
     "n": 5
    },
    {
     "id": "oak",
     "kind": "tree",
     "x": 680,
     "y": 320,
     "w": 130
    },
    {
     "id": "press",
     "kind": "pit",
     "x": 600,
     "y": 400,
     "r": 30
    }
   ],
   "actors": [
    {
     "id": "gideon",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 380
    }
   ]
  },
  "jg-fleece": {
   "mode": "land",
   "biome": "pasture",
   "light": "evening",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "kiln",
     "kind": "kiln",
     "x": 200,
     "y": 400
    },
    {
     "id": "floor",
     "kind": "threshing",
     "x": 480,
     "y": 400
    },
    {
     "id": "fleece",
     "kind": "fleece",
     "x": 480,
     "y": 400
    }
   ],
   "actors": [
    {
     "id": "gideon",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 380
    }
   ]
  },
  "jg-three": {
   "mode": "land",
   "biome": "pasture",
   "player": {
    "x": 200,
    "y": 520
   },
   "river": {
    "y": 470,
    "width": 40
   },
   "props": [
    {
     "id": "well",
     "kind": "well",
     "x": 760,
     "y": 300
    }
   ],
   "actors": [
    {
     "id": "m0",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 360
    },
    {
     "id": "m1",
     "kind": "person",
     "figure": "man",
     "x": 450,
     "y": 360
    },
    {
     "id": "m2",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 360
    },
    {
     "id": "m3",
     "kind": "person",
     "figure": "man",
     "x": 550,
     "y": 360
    },
    {
     "id": "m4",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 360
    },
    {
     "id": "m5",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 410
    },
    {
     "id": "m6",
     "kind": "person",
     "figure": "man",
     "x": 450,
     "y": 410
    },
    {
     "id": "m7",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 410
    },
    {
     "id": "m8",
     "kind": "person",
     "figure": "man",
     "x": 550,
     "y": 410
    },
    {
     "id": "m9",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 410
    },
    {
     "id": "gideon",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 340
    },
    {
     "id": "x0",
     "kind": "person",
     "figure": "man",
     "x": 160,
     "y": 220
    },
    {
     "id": "x1",
     "kind": "person",
     "figure": "man",
     "x": 250,
     "y": 220
    },
    {
     "id": "x2",
     "kind": "person",
     "figure": "man",
     "x": 340,
     "y": 220
    },
    {
     "id": "x3",
     "kind": "person",
     "figure": "man",
     "x": 430,
     "y": 220
    },
    {
     "id": "x4",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 220
    },
    {
     "id": "x5",
     "kind": "person",
     "figure": "man",
     "x": 610,
     "y": 220
    },
    {
     "id": "x6",
     "kind": "person",
     "figure": "man",
     "x": 700,
     "y": 220
    },
    {
     "id": "x7",
     "kind": "person",
     "figure": "man",
     "x": 790,
     "y": 220
    },
    {
     "id": "x8",
     "kind": "person",
     "figure": "man",
     "x": 160,
     "y": 270
    },
    {
     "id": "x9",
     "kind": "person",
     "figure": "man",
     "x": 250,
     "y": 270
    },
    {
     "id": "x10",
     "kind": "person",
     "figure": "man",
     "x": 340,
     "y": 270
    },
    {
     "id": "x11",
     "kind": "person",
     "figure": "man",
     "x": 430,
     "y": 270
    },
    {
     "id": "x12",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 270
    },
    {
     "id": "x13",
     "kind": "person",
     "figure": "man",
     "x": 610,
     "y": 270
    },
    {
     "id": "x14",
     "kind": "person",
     "figure": "man",
     "x": 700,
     "y": 270
    },
    {
     "id": "x15",
     "kind": "person",
     "figure": "man",
     "x": 790,
     "y": 270
    }
   ]
  },
  "jg-night": {
   "mode": "land",
   "biome": "pasture",
   "light": "night",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "jars",
     "kind": "jars",
     "x": 300,
     "y": 470,
     "n": 6
    },
    {
     "id": "hill",
     "kind": "hilltop",
     "x": 700,
     "y": 300
    }
   ],
   "actors": [
    {
     "id": "m0",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 360
    },
    {
     "id": "m1",
     "kind": "person",
     "figure": "man",
     "x": 450,
     "y": 360
    },
    {
     "id": "m2",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 360
    },
    {
     "id": "m3",
     "kind": "person",
     "figure": "man",
     "x": 550,
     "y": 360
    },
    {
     "id": "m4",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 360
    },
    {
     "id": "m5",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 410
    },
    {
     "id": "m6",
     "kind": "person",
     "figure": "man",
     "x": 450,
     "y": 410
    },
    {
     "id": "m7",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 410
    },
    {
     "id": "m8",
     "kind": "person",
     "figure": "man",
     "x": 550,
     "y": 410
    },
    {
     "id": "m9",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 410
    },
    {
     "id": "gideon",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 340
    }
   ]
  }
 },
 "cues": {
  "jg-6-12": {
   "effects": {
    "presence": {
     "x": 680,
     "y": 300,
     "r": 70
    }
   }
  },
  "jg-6-16": {
   "effects": {
    "presence": false
   }
  },
  "jg-6-38": {
   "light": "day",
   "props": {
    "id": "fleece",
    "kind": "fleece",
    "x": 480,
    "y": 400,
    "wet": true
   }
  },
  "jg-6-40": {
   "props": {
    "id": "fleece",
    "kind": "fleece",
    "x": 480,
    "y": 400,
    "wet": false,
    "dewGround": true
   }
  },
  "jg-7-2": {
   "set": {
    "x0": {
     "x": -60
    },
    "x1": {
     "x": -60
    },
    "x2": {
     "x": -60
    },
    "x3": {
     "x": -60
    },
    "x4": {
     "x": -60
    },
    "x5": {
     "x": -60
    },
    "x6": {
     "x": -60
    },
    "x7": {
     "x": -60
    },
    "x8": {
     "x": -60
    },
    "x9": {
     "x": -60
    }
   }
  },
  "jg-7-8": {
   "set": {
    "x10": {
     "x": 1020
    },
    "x11": {
     "x": 1020
    },
    "x12": {
     "x": 1020
    },
    "x13": {
     "x": 1020
    },
    "x14": {
     "x": 1020
    },
    "x15": {
     "x": 1020
    }
   }
  },
  "jg-7-16": {
   "set": {
    "m0": {
     "carry": "jar"
    },
    "m1": {
     "carry": "jar"
    },
    "m2": {
     "carry": "jar"
    },
    "m3": {
     "carry": "jar"
    },
    "m4": {
     "carry": "jar"
    },
    "m5": {
     "carry": "jar"
    },
    "m6": {
     "carry": "jar"
    },
    "m7": {
     "carry": "jar"
    },
    "m8": {
     "carry": "jar"
    },
    "m9": {
     "carry": "jar"
    }
   }
  },
  "jg-7-19": {
   "set": {
    "m0": {
     "x": 620,
     "y": 180
    },
    "m1": {
     "x": 680,
     "y": 180
    },
    "m2": {
     "x": 740,
     "y": 180
    },
    "m3": {
     "x": 800,
     "y": 180
    },
    "m4": {
     "x": 860,
     "y": 180
    },
    "m5": {
     "x": 620,
     "y": 240
    },
    "m6": {
     "x": 680,
     "y": 240
    },
    "m7": {
     "x": 740,
     "y": 240
    },
    "m8": {
     "x": 800,
     "y": 240
    },
    "m9": {
     "x": 860,
     "y": 240
    }
   }
  },
  "jg-7-20": {
   "set": {
    "m0": {
     "carry": "torch"
    },
    "m1": {
     "carry": "torch"
    },
    "m2": {
     "carry": "torch"
    },
    "m3": {
     "carry": "torch"
    },
    "m4": {
     "carry": "torch"
    },
    "m5": {
     "carry": "torch"
    },
    "m6": {
     "carry": "torch"
    },
    "m7": {
     "carry": "torch"
    },
    "m8": {
     "carry": "torch"
    },
    "m9": {
     "carry": "torch"
    }
   },
   "props": {
    "id": "jars",
    "kind": "jars",
    "x": 300,
    "y": 470,
    "n": 6,
    "broken": true
   }
  },
  "jg-shards": {
   "light": "evening",
   "props": {
    "id": "shards",
    "kind": "jars",
    "x": 700,
    "y": 200,
    "n": 7,
    "broken": true
   }
  }
 },
 "lineSounds": {
  "jg-7-20": "land_rising",
  "jg-6-12": "soft_light_burst"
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
  "You are a potter's child in Ophrah. Shape jars, fire the kiln, and watch what Gideon does with them."
 ]
};
