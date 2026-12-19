// Chapter set for 09-the-camels. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "09-the-camels",
 "player": "child",
 "spots": {
  "camels": {
   "x": 700,
   "y": 450
  },
  "trough": {
   "x": 380,
   "y": 400
  }
 },
 "scenes": {
  "cm-oath": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 480,
    "y": 520
   },
   "props": [
    {
     "id": "tent",
     "kind": "tent",
     "x": 260,
     "y": 220
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 140,
     "y": 270
    },
    {
     "id": "camel0",
     "kind": "beast",
     "beast": "camel",
     "x": 560,
     "y": 420,
     "load": true
    },
    {
     "id": "camel1",
     "kind": "beast",
     "beast": "camel",
     "x": 630,
     "y": 420,
     "load": false
    },
    {
     "id": "camel2",
     "kind": "beast",
     "beast": "camel",
     "x": 700,
     "y": 420,
     "load": true
    },
    {
     "id": "camel3",
     "kind": "beast",
     "beast": "camel",
     "x": 770,
     "y": 420,
     "load": false
    },
    {
     "id": "camel4",
     "kind": "beast",
     "beast": "camel",
     "x": 840,
     "y": 420,
     "load": true
    },
    {
     "id": "camel5",
     "kind": "beast",
     "beast": "camel",
     "x": 560,
     "y": 480,
     "load": false
    },
    {
     "id": "camel6",
     "kind": "beast",
     "beast": "camel",
     "x": 630,
     "y": 480,
     "load": true
    },
    {
     "id": "camel7",
     "kind": "beast",
     "beast": "camel",
     "x": 700,
     "y": 480,
     "load": false
    },
    {
     "id": "camel8",
     "kind": "beast",
     "beast": "camel",
     "x": 770,
     "y": 480,
     "load": true
    },
    {
     "id": "camel9",
     "kind": "beast",
     "beast": "camel",
     "x": 840,
     "y": 480,
     "load": false
    }
   ],
   "actors": [
    {
     "id": "abraham",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 300
    },
    {
     "id": "steward",
     "kind": "person",
     "figure": "man",
     "x": 350,
     "y": 310
    }
   ]
  },
  "cm-well": {
   "mode": "land",
   "biome": "city",
   "light": "evening",
   "player": {
    "x": 700,
    "y": 520
   },
   "props": [
    {
     "id": "well",
     "kind": "well",
     "x": 300,
     "y": 380
    },
    {
     "id": "trough",
     "kind": "jars",
     "x": 380,
     "y": 420,
     "n": 5
    },
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 110,
     "w": 960,
     "h": 70,
     "gate": true
    },
    {
     "id": "camel0",
     "kind": "beast",
     "beast": "camel",
     "x": 560,
     "y": 420,
     "load": true
    },
    {
     "id": "camel1",
     "kind": "beast",
     "beast": "camel",
     "x": 630,
     "y": 420,
     "load": false
    },
    {
     "id": "camel2",
     "kind": "beast",
     "beast": "camel",
     "x": 700,
     "y": 420,
     "load": true
    },
    {
     "id": "camel3",
     "kind": "beast",
     "beast": "camel",
     "x": 770,
     "y": 420,
     "load": false
    },
    {
     "id": "camel4",
     "kind": "beast",
     "beast": "camel",
     "x": 840,
     "y": 420,
     "load": true
    },
    {
     "id": "camel5",
     "kind": "beast",
     "beast": "camel",
     "x": 560,
     "y": 480,
     "load": false
    },
    {
     "id": "camel6",
     "kind": "beast",
     "beast": "camel",
     "x": 630,
     "y": 480,
     "load": true
    },
    {
     "id": "camel7",
     "kind": "beast",
     "beast": "camel",
     "x": 700,
     "y": 480,
     "load": false
    },
    {
     "id": "camel8",
     "kind": "beast",
     "beast": "camel",
     "x": 770,
     "y": 480,
     "load": true
    },
    {
     "id": "camel9",
     "kind": "beast",
     "beast": "camel",
     "x": 840,
     "y": 480,
     "load": false
    }
   ],
   "actors": [
    {
     "id": "steward",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 360
    }
   ]
  },
  "cm-house": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 700,
    "y": 520
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 300,
     "y": 220,
     "w": 200,
     "lit": true
    },
    {
     "id": "camel0",
     "kind": "beast",
     "beast": "camel",
     "x": 560,
     "y": 440,
     "load": true
    },
    {
     "id": "camel1",
     "kind": "beast",
     "beast": "camel",
     "x": 630,
     "y": 440,
     "load": false
    },
    {
     "id": "camel2",
     "kind": "beast",
     "beast": "camel",
     "x": 700,
     "y": 440,
     "load": true
    },
    {
     "id": "camel3",
     "kind": "beast",
     "beast": "camel",
     "x": 770,
     "y": 440,
     "load": false
    },
    {
     "id": "camel4",
     "kind": "beast",
     "beast": "camel",
     "x": 840,
     "y": 440,
     "load": true
    },
    {
     "id": "camel5",
     "kind": "beast",
     "beast": "camel",
     "x": 560,
     "y": 500,
     "load": false
    }
   ],
   "actors": [
    {
     "id": "steward",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 330
    },
    {
     "id": "laban",
     "kind": "person",
     "figure": "man",
     "x": 260,
     "y": 280
    },
    {
     "id": "rebekah",
     "kind": "person",
     "figure": "woman",
     "x": 330,
     "y": 270
    },
    {
     "id": "bethuel",
     "kind": "person",
     "figure": "man",
     "x": 210,
     "y": 260
    }
   ]
  },
  "cm-field": {
   "mode": "land",
   "biome": "pasture",
   "light": "evening",
   "player": {
    "x": 900,
    "y": 540
   },
   "props": [
    {
     "id": "tent",
     "kind": "tent",
     "x": 140,
     "y": 220
    },
    {
     "id": "camel-r",
     "kind": "beast",
     "beast": "camel",
     "x": 720,
     "y": 430
    }
   ],
   "actors": [
    {
     "id": "rebekah",
     "kind": "person",
     "figure": "woman",
     "x": 700,
     "y": 440
    },
    {
     "id": "steward",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 410
    },
    {
     "id": "isaac",
     "kind": "person",
     "figure": "man",
     "x": 260,
     "y": 320
    }
   ]
  }
 },
 "cues": {
  "cm-24-15": {
   "add": {
    "id": "rebekah",
    "kind": "person",
    "figure": "woman",
    "x": 200,
    "y": 300,
    "carry": "jar"
   }
  },
  "cm-24-16": {
   "set": {
    "rebekah": {
     "x": 270,
     "y": 380
    }
   }
  },
  "cm-24-17": {
   "set": {
    "steward": {
     "x": 300,
     "y": 400
    }
   }
  },
  "cm-24-20": {
   "set": {
    "rebekah": {
     "x": 400,
     "y": 410
    }
   }
  },
  "cm-24-28": {
   "set": {
    "laban": {
     "x": 560,
     "y": 430
    },
    "rebekah": {
     "x": 300,
     "y": 260
    }
   }
  },
  "cm-24-59": {
   "set": {
    "rebekah": {
     "x": 1020,
     "y": 480
    },
    "steward": {
     "x": 1020,
     "y": 440
    }
   }
  },
  "cm-24-63": {
   "set": {
    "isaac": {
     "x": 480,
     "y": 380
    }
   }
  },
  "cm-24-66": {
   "set": {
    "steward": {
     "x": 500,
     "y": 380
    }
   }
  },
  "cm-24-67": {
   "set": {
    "isaac": {
     "x": 160,
     "y": 260
    },
    "rebekah": {
     "x": 190,
     "y": 270
    }
   }
  }
 },
 "lineSounds": {
  "cm-24-20": "gentle_river",
  "cm-24-12": "soft_wind_over_waters"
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
  "You are the youngest camel handler on a long journey for Abraham. Load ten camels, water them at the well, and see who comes out to draw water."
 ]
};
