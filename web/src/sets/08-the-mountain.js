// Chapter set for 08-the-mountain. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "08-the-mountain",
 "player": "child",
 "spots": {
  "donkey": {
   "x": 600,
   "y": 470
  },
  "beersheba": {
   "x": 80,
   "y": 500
  }
 },
 "scenes": {
  "mt-road": {
   "mode": "land",
   "biome": "dry",
   "light": "evening",
   "player": {
    "x": 520,
    "y": 500
   },
   "props": [
    {
     "id": "tent",
     "kind": "tent",
     "x": 260,
     "y": 230
    },
    {
     "id": "wood",
     "kind": "timber",
     "x": 420,
     "y": 440
    },
    {
     "id": "donkey",
     "kind": "beast",
     "beast": "donkey",
     "x": 600,
     "y": 450,
     "load": true
    }
   ],
   "actors": [
    {
     "id": "abraham",
     "kind": "person",
     "figure": "man",
     "x": 330,
     "y": 300
    },
    {
     "id": "isaac",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 320
    },
    {
     "id": "servant2",
     "kind": "person",
     "figure": "man",
     "x": 650,
     "y": 480
    }
   ]
  },
  "mt-foot": {
   "mode": "land",
   "biome": "mountain",
   "player": {
    "x": 300,
    "y": 520
   },
   "props": [
    {
     "id": "hill",
     "kind": "hilltop",
     "x": 640,
     "y": 300
    },
    {
     "id": "thorn",
     "kind": "bush",
     "x": 160,
     "y": 430
    },
    {
     "id": "fire",
     "kind": "hearth",
     "x": 260,
     "y": 470
    },
    {
     "id": "donkey",
     "kind": "beast",
     "beast": "donkey",
     "x": 380,
     "y": 500
    }
   ],
   "actors": [
    {
     "id": "abraham",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 430
    },
    {
     "id": "isaac",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 440,
     "carry": "wood"
    },
    {
     "id": "servant2",
     "kind": "person",
     "figure": "man",
     "x": 330,
     "y": 490
    }
   ]
  },
  "mt-home": {
   "mode": "land",
   "biome": "mountain",
   "light": "evening",
   "player": {
    "x": 300,
    "y": 520
   },
   "props": [
    {
     "id": "hill",
     "kind": "hilltop",
     "x": 640,
     "y": 300
    },
    {
     "id": "thorn",
     "kind": "bush",
     "x": 160,
     "y": 430
    },
    {
     "id": "donkey",
     "kind": "beast",
     "beast": "donkey",
     "x": 380,
     "y": 500
    }
   ],
   "actors": [
    {
     "id": "abraham",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 260
    },
    {
     "id": "isaac",
     "kind": "person",
     "figure": "man",
     "x": 630,
     "y": 270
    },
    {
     "id": "servant2",
     "kind": "person",
     "figure": "man",
     "x": 330,
     "y": 490
    }
   ],
   "effects": {
    "smoke": {
     "x": 660,
     "y": 150
    }
   }
  }
 },
 "cues": {
  "mt-22-1": {
   "wind": true
  },
  "mt-22-3": {
   "set": {
    "abraham": {
     "x": 520,
     "y": 420
    },
    "isaac": {
     "x": 560,
     "y": 430
    }
   },
   "wind": false
  },
  "mt-22-6": {
   "set": {
    "abraham": {
     "x": 600,
     "y": 330
    },
    "isaac": {
     "x": 630,
     "y": 340
    }
   }
  },
  "mt-gone": {
   "set": {
    "abraham": {
     "x": 680,
     "y": 150
    },
    "isaac": {
     "x": 700,
     "y": 160
    }
   }
  },
  "mt-wait": {
   "light": "evening"
  },
  "mt-told": {
   "set": {
    "abraham": {
     "x": 380,
     "y": 470
    },
    "isaac": {
     "x": 340,
     "y": 470
    }
   },
   "effects": {
    "smoke": false
   }
  },
  "mt-22-11": {
   "effects": {
    "presence": {
     "x": 680,
     "y": 100,
     "r": 60
    }
   }
  },
  "mt-22-13": {
   "props": {
    "id": "ram",
    "kind": "thicket",
    "x": 700,
    "y": 210,
    "ram": true
   }
  },
  "mt-22-19": {
   "set": {
    "abraham": {
     "x": 60,
     "y": 500
    },
    "isaac": {
     "x": 90,
     "y": 510
    },
    "servant2": {
     "x": 120,
     "y": 500
    }
   }
  }
 },
 "lineSounds": {
  "mt-22-11": "soft_light_burst",
  "mt-22-1": "soft_wind_over_waters"
 },
 "loops": {
  "land": [
   [
    "soft_wind_over_waters",
    0.15
   ]
  ]
 },
 "intro": [
  "You are a young servant in Abraham's house. Saddle the donkey, carry the wood, and wait where you are told."
 ]
};
