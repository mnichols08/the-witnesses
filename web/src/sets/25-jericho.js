// Chapter set for 25-jericho. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "25-jericho",
 "player": "child",
 "spots": {
  "roof": {
   "x": 300,
   "y": 380
  },
  "window": {
   "x": 600,
   "y": 380
  },
  "spies": {
   "x": 480,
   "y": 520
  }
 },
 "scenes": {
  "jr-spies": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 480,
    "y": 520
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 250,
     "w": 960,
     "h": 120,
     "window": 0.62
    },
    {
     "id": "flax",
     "kind": "sheaves",
     "x": 300,
     "y": 400,
     "n": 5
    },
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 160,
     "y": 380
    }
   ],
   "actors": [
    {
     "id": "rahab",
     "kind": "person",
     "figure": "woman",
     "x": 420,
     "y": 420
    }
   ]
  },
  "jr-cord": {
   "mode": "land",
   "biome": "city",
   "light": "night",
   "player": {
    "x": 300,
    "y": 520
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 250,
     "w": 960,
     "h": 120,
     "window": 0.62
    },
    {
     "id": "flax",
     "kind": "sheaves",
     "x": 300,
     "y": 400,
     "n": 5
    }
   ],
   "actors": [
    {
     "id": "rahab",
     "kind": "person",
     "figure": "woman",
     "x": 420,
     "y": 420
    },
    {
     "id": "spy1",
     "kind": "person",
     "figure": "man",
     "x": 470,
     "y": 410
    },
    {
     "id": "spy2",
     "kind": "person",
     "figure": "man",
     "x": 510,
     "y": 420
    }
   ]
  },
  "jr-march": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 600,
    "y": 400
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 250,
     "w": 960,
     "h": 120,
     "window": 0.62,
     "cord": true
    }
   ],
   "actors": [
    {
     "id": "kin0",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 470
    },
    {
     "id": "kin1",
     "kind": "person",
     "figure": "woman",
     "x": 400,
     "y": 470
    },
    {
     "id": "kin2",
     "kind": "person",
     "figure": "child",
     "x": 440,
     "y": 470
    },
    {
     "id": "kin3",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 470
    },
    {
     "id": "kin4",
     "kind": "person",
     "figure": "woman",
     "x": 520,
     "y": 470
    }
   ]
  },
  "jr-fall": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 600,
    "y": 400
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 250,
     "w": 960,
     "h": 120,
     "window": 0.62,
     "cord": true
    }
   ],
   "actors": [
    {
     "id": "kin0",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 470
    },
    {
     "id": "kin1",
     "kind": "person",
     "figure": "woman",
     "x": 400,
     "y": 470
    },
    {
     "id": "kin2",
     "kind": "person",
     "figure": "child",
     "x": 440,
     "y": 470
    },
    {
     "id": "kin3",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 470
    },
    {
     "id": "kin4",
     "kind": "person",
     "figure": "woman",
     "x": 520,
     "y": 470
    },
    {
     "id": "rahab",
     "kind": "person",
     "figure": "woman",
     "x": 560,
     "y": 440
    }
   ]
  }
 },
 "cues": {
  "jr-2-1": {
   "add": [
    {
     "id": "spy1",
     "kind": "person",
     "figure": "man",
     "x": 860,
     "y": 540
    },
    {
     "id": "spy2",
     "kind": "person",
     "figure": "man",
     "x": 900,
     "y": 550
    }
   ]
  },
  "jr-2-4": {
   "set": {
    "spy1": {
     "x": 290,
     "y": 390
    },
    "spy2": {
     "x": 320,
     "y": 395
    }
   }
  },
  "jr-2-15": {
   "set": {
    "spy1": {
     "x": 600,
     "y": 160
    },
    "spy2": {
     "x": 620,
     "y": 170
    }
   }
  },
  "jr-2-16": {
   "remove": [
    "spy1",
    "spy2"
   ]
  },
  "jr-2-21": {
   "props": {
    "id": "wall",
    "kind": "wall",
    "x": 480,
    "y": 250,
    "w": 960,
    "h": 120,
    "window": 0.62,
    "cord": true
   }
  },
  "jr-6-12": {
   "add": [
    {
     "id": "priest0",
     "kind": "person",
     "figure": "man",
     "x": 100,
     "y": 60,
     "carry": "trumpet"
    },
    {
     "id": "priest1",
     "kind": "person",
     "figure": "man",
     "x": 170,
     "y": 60,
     "carry": "trumpet"
    },
    {
     "id": "priest2",
     "kind": "person",
     "figure": "man",
     "x": 240,
     "y": 60,
     "carry": "trumpet"
    },
    {
     "id": "priest3",
     "kind": "person",
     "figure": "man",
     "x": 310,
     "y": 60,
     "carry": "trumpet"
    },
    {
     "id": "priest4",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 60,
     "carry": "trumpet"
    },
    {
     "id": "priest5",
     "kind": "person",
     "figure": "man",
     "x": 450,
     "y": 60,
     "carry": "trumpet"
    },
    {
     "id": "priest6",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 60,
     "carry": "trumpet"
    }
   ]
  },
  "jr-6-15": {
   "set": {
    "priest0": {
     "x": 300
    },
    "priest1": {
     "x": 370
    },
    "priest2": {
     "x": 440
    },
    "priest3": {
     "x": 510
    },
    "priest4": {
     "x": 580
    },
    "priest5": {
     "x": 650
    },
    "priest6": {
     "x": 720
    }
   }
  },
  "jr-6-20": {
   "props": {
    "id": "wall",
    "kind": "wall",
    "x": 480,
    "y": 250,
    "w": 960,
    "fallen": true
   },
   "effects": {
    "dim": 0.35
   }
  },
  "jr-6-21": {
   "effects": {
    "smoke": [
     {
      "x": 200,
      "y": 200
     },
     {
      "x": 760,
      "y": 180
     }
    ]
   }
  },
  "jr-6-22": {
   "add": [
    {
     "id": "spyA",
     "kind": "person",
     "figure": "man",
     "x": 460,
     "y": 520
    },
    {
     "id": "spyB",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 530
    }
   ],
   "effects": {
    "dim": 0.15
   }
  },
  "jr-6-25": {
   "effects": {
    "dim": false
   },
   "light": "evening"
  }
 },
 "lineSounds": {
  "jr-6-16": "land_rising",
  "jr-6-20": "land_rising"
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
  "You live in a house built into the wall of Jericho. Carry the flax, keep watch from the window, and stay inside when you are told."
 ]
};
