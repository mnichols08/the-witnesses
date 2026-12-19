// Chapter set for 36-the-procession. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "36-the-procession",
 "player": "child",
 "spots": {
  "cart": {
   "x": 360,
   "y": 420
  },
  "ark": {
   "x": 380,
   "y": 420
  },
  "king": {
   "x": 480,
   "y": 320
  }
 },
 "scenes": {
  "pr-zion": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 600,
     "y": 200,
     "w": 600,
     "h": 110,
     "gate": true
    }
   ],
   "actors": [
    {
     "id": "david",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 320
    },
    {
     "id": "el0",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 400
    },
    {
     "id": "el1",
     "kind": "person",
     "figure": "man",
     "x": 350,
     "y": 400
    },
    {
     "id": "el2",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 400
    },
    {
     "id": "el3",
     "kind": "person",
     "figure": "man",
     "x": 450,
     "y": 400
    },
    {
     "id": "el4",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 400
    },
    {
     "id": "el5",
     "kind": "person",
     "figure": "man",
     "x": 550,
     "y": 400
    }
   ]
  },
  "pr-cart": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 200,
    "y": 470
   },
   "props": [
    {
     "id": "cart",
     "kind": "cart",
     "x": 360,
     "y": 420,
     "ark": true
    },
    {
     "id": "floor",
     "kind": "threshing",
     "x": 760,
     "y": 420
    }
   ],
   "actors": [
    {
     "id": "lv0",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 380,
     "carry": "harp"
    },
    {
     "id": "lv1",
     "kind": "person",
     "figure": "man",
     "x": 350,
     "y": 380,
     "carry": "trumpet"
    },
    {
     "id": "lv2",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 380,
     "carry": "harp"
    },
    {
     "id": "lv3",
     "kind": "person",
     "figure": "man",
     "x": 450,
     "y": 380,
     "carry": "trumpet"
    },
    {
     "id": "lv4",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 380,
     "carry": "harp"
    },
    {
     "id": "lv5",
     "kind": "person",
     "figure": "man",
     "x": 550,
     "y": 380,
     "carry": "trumpet"
    },
    {
     "id": "uzzah",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 410
    }
   ]
  },
  "pr-dance": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 200,
    "y": 470
   },
   "props": [
    {
     "id": "ark",
     "kind": "arkchest",
     "x": 380,
     "y": 420
    },
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 760,
     "y": 240,
     "w": 160
    }
   ],
   "actors": [
    {
     "id": "lv0",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 380,
     "carry": "harp"
    },
    {
     "id": "lv1",
     "kind": "person",
     "figure": "man",
     "x": 350,
     "y": 380,
     "carry": "trumpet"
    },
    {
     "id": "lv2",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 380,
     "carry": "harp"
    },
    {
     "id": "lv3",
     "kind": "person",
     "figure": "man",
     "x": 450,
     "y": 380,
     "carry": "trumpet"
    },
    {
     "id": "lv4",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 380,
     "carry": "harp"
    },
    {
     "id": "lv5",
     "kind": "person",
     "figure": "man",
     "x": 550,
     "y": 380,
     "carry": "trumpet"
    },
    {
     "id": "david",
     "kind": "person",
     "figure": "man",
     "x": 460,
     "y": 440
    }
   ]
  },
  "pr-house": {
   "mode": "land",
   "biome": "courtyard",
   "light": "evening",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "palace",
     "kind": "palace",
     "x": 560,
     "y": 230,
     "w": 380
    },
    {
     "id": "tent",
     "kind": "tabernacle",
     "x": 220,
     "y": 300,
     "stage": 3
    }
   ],
   "actors": [
    {
     "id": "david",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 320
    },
    {
     "id": "nathan",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 330
    }
   ]
  }
 },
 "cues": {
  "pr-5-3": {
   "effects": {
    "presence": {
     "x": 480,
     "y": 300,
     "r": 40,
     "color": "255, 220, 140"
    }
   }
  },
  "pr-5-7": {
   "effects": {
    "presence": false
   },
   "set": {
    "david": {
     "x": 600,
     "y": 230
    }
   }
  },
  "pr-6-5": {
   "props": {
    "id": "cart",
    "kind": "cart",
    "x": 700,
    "y": 420,
    "ark": true
   },
   "set": {
    "lv0": {
     "x": 520
    },
    "lv1": {
     "x": 550
    },
    "lv2": {
     "x": 580
    },
    "lv3": {
     "x": 610
    },
    "lv4": {
     "x": 640
    },
    "lv5": {
     "x": 670
    }
   }
  },
  "pr-6-6": {
   "set": {
    "uzzah": {
     "x": 700,
     "y": 430,
     "pose": "lying"
    }
   },
   "effects": {
    "dim": 0.25
   }
  },
  "pr-6-13": {
   "props": {
    "id": "ark",
    "kind": "arkchest",
    "x": 560,
    "y": 400
   },
   "effects": {
    "smoke": {
     "x": 300,
     "y": 400
    }
   }
  },
  "pr-6-14": {
   "set": {
    "david": {
     "x": 620,
     "y": 430
    }
   }
  },
  "pr-6-17": {
   "props": {
    "id": "tent",
    "kind": "tabernacle",
    "x": 700,
    "y": 400,
    "stage": 3
   },
   "effects": {
    "smoke": false
   }
  },
  "pr-7-12": {
   "light": "day"
  }
 },
 "lineSounds": {
  "pr-6-15": "land_rising",
  "pr-6-6": "soft_wind_over_waters"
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
  "You are the child of a Levite. Carry the instruments, play the timbrel, and walk in the procession that brings the ark up to Jerusalem."
 ]
};
