// Chapter set for 06-the-visitors. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "06-the-visitors",
 "player": "child",
 "spots": {
  "tents": {
   "x": 250,
   "y": 270
  },
  "well": {
   "x": 120,
   "y": 470
  },
  "tent": {
   "x": 250,
   "y": 270
  },
  "guests": {
   "x": 640,
   "y": 380
  },
  "ridge": {
   "x": 820,
   "y": 240
  },
  "hill": {
   "x": 760,
   "y": 230
  }
 },
 "scenes": {
  "ve-names": {
   "mode": "land",
   "biome": "pasture",
   "player": {
    "x": 300,
    "y": 470
   },
   "props": [
    {
     "id": "oak0",
     "kind": "tree",
     "x": 560,
     "y": 300,
     "w": 120
    },
    {
     "id": "oak1",
     "kind": "tree",
     "x": 680,
     "y": 270,
     "w": 120
    },
    {
     "id": "oak2",
     "kind": "tree",
     "x": 620,
     "y": 220,
     "w": 120
    },
    {
     "id": "tent",
     "kind": "tent",
     "x": 250,
     "y": 230
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 130,
     "y": 280
    }
   ],
   "actors": [
    {
     "id": "abraham",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 420
    },
    {
     "id": "sarah",
     "kind": "person",
     "figure": "woman",
     "x": 250,
     "y": 260
    }
   ],
   "herd": [
    [
     "goat",
     3
    ],
    [
     "lamb",
     3
    ]
   ],
   "herdArea": {
    "x": 80,
    "y": 380,
    "w": 260,
    "h": 140
   }
  },
  "ve-oaks": {
   "mode": "land",
   "biome": "pasture",
   "light": "evening",
   "player": {
    "x": 320,
    "y": 470
   },
   "props": [
    {
     "id": "oak0",
     "kind": "tree",
     "x": 560,
     "y": 300,
     "w": 120
    },
    {
     "id": "oak1",
     "kind": "tree",
     "x": 680,
     "y": 270,
     "w": 120
    },
    {
     "id": "oak2",
     "kind": "tree",
     "x": 620,
     "y": 220,
     "w": 120
    },
    {
     "id": "tent",
     "kind": "tent",
     "x": 250,
     "y": 230
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 130,
     "y": 280
    },
    {
     "id": "well",
     "kind": "well",
     "x": 120,
     "y": 470
    },
    {
     "id": "hearth",
     "kind": "hearth",
     "x": 300,
     "y": 300
    }
   ],
   "actors": [
    {
     "id": "abraham",
     "kind": "person",
     "figure": "man",
     "x": 320,
     "y": 240
    },
    {
     "id": "sarah",
     "kind": "person",
     "figure": "woman",
     "x": 250,
     "y": 260
    }
   ]
  },
  "ve-bargain": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 200,
    "y": 480
   },
   "props": [
    {
     "id": "hill",
     "kind": "hilltop",
     "x": 760,
     "y": 300
    }
   ],
   "actors": [
    {
     "id": "abraham",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 440
    },
    {
     "id": "guest0",
     "kind": "person",
     "figure": "man",
     "x": 340,
     "y": 420
    },
    {
     "id": "guest1",
     "kind": "person",
     "figure": "man",
     "x": 370,
     "y": 420
    },
    {
     "id": "guest2",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 420
    }
   ]
  },
  "ve-morning": {
   "mode": "land",
   "biome": "dry",
   "light": "night",
   "player": {
    "x": 260,
    "y": 470
   },
   "props": [
    {
     "id": "tent",
     "kind": "tent",
     "x": 250,
     "y": 230
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 130,
     "y": 280
    },
    {
     "id": "fire",
     "kind": "hearth",
     "x": 300,
     "y": 430
    },
    {
     "id": "hill",
     "kind": "hilltop",
     "x": 740,
     "y": 300
    }
   ],
   "actors": [
    {
     "id": "abraham",
     "kind": "person",
     "figure": "man",
     "x": 340,
     "y": 420
    }
   ]
  }
 },
 "cues": {
  "ve-17-1": {
   "wind": true,
   "set": {
    "abraham": {
     "x": 760,
     "y": 420
    }
   }
  },
  "ve-17-2": {
   "set": {
    "abraham": {
     "x": 760,
     "y": 440
    }
   }
  },
  "ve-heard": {
   "set": {
    "abraham": {
     "x": 300,
     "y": 300
    }
   },
   "wind": false
  },
  "ve-18-1": {
   "set": {
    "abraham": {
     "x": 300,
     "y": 260
    }
   }
  },
  "ve-18-2": {
   "add": [
    {
     "id": "guest0",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 360
    },
    {
     "id": "guest1",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 374
    },
    {
     "id": "guest2",
     "kind": "person",
     "figure": "man",
     "x": 680,
     "y": 360
    }
   ],
   "effects": {
    "presence": [
     {
      "x": 640,
      "y": 340,
      "r": 70
     }
    ]
   }
  },
  "ve-18-6": {
   "set": {
    "abraham": {
     "x": 260,
     "y": 290
    },
    "sarah": {
     "x": 300,
     "y": 310
    }
   }
  },
  "ve-18-8": {
   "props": {
    "id": "meal",
    "kind": "table",
    "x": 640,
    "y": 400,
    "set": true
   },
   "set": {
    "abraham": {
     "x": 560,
     "y": 400
    }
   }
  },
  "ve-18-16": {
   "set": {
    "abraham": {
     "x": 700,
     "y": 330
    },
    "guest0": {
     "x": 760,
     "y": 300
    },
    "guest1": {
     "x": 790,
     "y": 310
    },
    "guest2": {
     "x": 820,
     "y": 300
    }
   }
  },
  "ve-18-22": {
   "set": {
    "guest0": {
     "x": 1020,
     "y": 260
    },
    "guest1": {
     "x": 1020,
     "y": 280
    }
   },
   "effects": {
    "presence": {
     "x": 840,
     "y": 280,
     "r": 60
    }
   }
  },
  "ve-18-33": {
   "remove": [
    "guest2"
   ],
   "effects": {
    "presence": false
   },
   "set": {
    "abraham": {
     "x": 300,
     "y": 440
    }
   }
  },
  "ve-19-24": {
   "effects": {
    "dim": 0.3
   }
  },
  "ve-dawn": {
   "light": "evening",
   "effects": {
    "dim": false
   },
   "set": {
    "abraham": {
     "x": 720,
     "y": 240
    }
   }
  },
  "ve-19-28": {
   "effects": {
    "smoke": [
     {
      "x": 880,
      "y": 200
     },
     {
      "x": 940,
      "y": 230
     }
    ]
   }
  }
 },
 "lineSounds": {
  "ve-17-1": "soft_wind_over_waters",
  "ve-18-2": "soft_light_burst",
  "ve-19-24": "land_rising"
 },
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.25
   ]
  ]
 },
 "intro": [
  "You are the servant child from the road, older now, at the oaks of Mamre. Fetch water, bake bread, wash the feet of guests, and watch."
 ]
};
