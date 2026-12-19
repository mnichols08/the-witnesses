// Chapter set for 05-the-call. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "05-the-call",
 "player": "child",
 "spots": {
  "donkeys": {
   "x": 760,
   "y": 460
  },
  "oak": {
   "x": 300,
   "y": 330
  },
  "altar": {
   "x": 360,
   "y": 360
  },
  "bethel": {
   "x": 820,
   "y": 240
  },
  "herdmen": {
   "x": 640,
   "y": 470
  },
  "mamre": {
   "x": 160,
   "y": 330
  }
 },
 "scenes": {
  "cl-haran": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 480,
    "y": 520
   },
   "props": [
    {
     "id": "tent0",
     "kind": "tent",
     "x": 180,
     "y": 220
    },
    {
     "id": "tent1",
     "kind": "tent",
     "x": 300,
     "y": 190
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 700,
     "y": 200
    },
    {
     "id": "tent3",
     "kind": "tent",
     "x": 820,
     "y": 240
    },
    {
     "id": "well",
     "kind": "well",
     "x": 120,
     "y": 470
    },
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 110,
     "w": 960,
     "h": 70
    }
   ],
   "actors": [
    {
     "id": "abram",
     "kind": "person",
     "figure": "man",
     "x": 470,
     "y": 300
    },
    {
     "id": "sarai",
     "kind": "person",
     "figure": "woman",
     "x": 520,
     "y": 320
    },
    {
     "id": "lot",
     "kind": "person",
     "figure": "man",
     "x": 610,
     "y": 330
    }
   ],
   "herd": [
    [
     "goat",
     4
    ],
    [
     "bird",
     3
    ]
   ],
   "herdArea": {
    "x": 640,
    "y": 420,
    "w": 260,
    "h": 120
   }
  },
  "cl-road": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 80,
    "y": 480
   },
   "props": [
    {
     "id": "oak",
     "kind": "tree",
     "x": 300,
     "y": 300,
     "w": 110
    },
    {
     "id": "hill",
     "kind": "hilltop",
     "x": 820,
     "y": 240
    }
   ],
   "actors": [
    {
     "id": "abram",
     "kind": "person",
     "figure": "man",
     "x": 150,
     "y": 450
    },
    {
     "id": "sarai",
     "kind": "person",
     "figure": "woman",
     "x": 200,
     "y": 470
    },
    {
     "id": "lot",
     "kind": "person",
     "figure": "man",
     "x": 290,
     "y": 480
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
    "x": 100,
    "y": 440,
    "w": 300,
    "h": 120
   }
  },
  "cl-parting": {
   "mode": "land",
   "biome": "pasture",
   "player": {
    "x": 480,
    "y": 520
   },
   "river": {
    "y": 500,
    "width": 26
   },
   "props": [
    {
     "id": "altar",
     "kind": "altar",
     "x": 480,
     "y": 200
    },
    {
     "id": "hill",
     "kind": "hilltop",
     "x": 480,
     "y": 240
    },
    {
     "id": "tent0",
     "kind": "tent",
     "x": 180,
     "y": 220
    },
    {
     "id": "tent1",
     "kind": "tent",
     "x": 300,
     "y": 190
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 700,
     "y": 200
    },
    {
     "id": "tent3",
     "kind": "tent",
     "x": 820,
     "y": 240
    }
   ],
   "actors": [
    {
     "id": "abram",
     "kind": "person",
     "figure": "man",
     "x": 470,
     "y": 300
    },
    {
     "id": "sarai",
     "kind": "person",
     "figure": "woman",
     "x": 520,
     "y": 320
    },
    {
     "id": "lot",
     "kind": "person",
     "figure": "man",
     "x": 610,
     "y": 330
    },
    {
     "id": "herdmen",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 450
    },
    {
     "id": "herd2",
     "kind": "person",
     "figure": "man",
     "x": 690,
     "y": 470
    }
   ],
   "herd": [
    [
     "lamb",
     8
    ],
    [
     "goat",
     4
    ],
    [
     "cow",
     3
    ]
   ],
   "herdArea": {
    "x": 140,
    "y": 300,
    "w": 680,
    "h": 170
   }
  },
  "cl-stars": {
   "mode": "land",
   "biome": "pasture",
   "light": "night",
   "player": {
    "x": 300,
    "y": 420
   },
   "props": [
    {
     "id": "tent0",
     "kind": "tent",
     "x": 180,
     "y": 220
    },
    {
     "id": "tent1",
     "kind": "tent",
     "x": 300,
     "y": 190
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 700,
     "y": 200
    },
    {
     "id": "tent3",
     "kind": "tent",
     "x": 820,
     "y": 240
    },
    {
     "id": "fire",
     "kind": "hearth",
     "x": 260,
     "y": 400
    }
   ],
   "actors": [
    {
     "id": "abram",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 330
    }
   ],
   "effects": {
    "stars": true
   }
  }
 },
 "cues": {
  "cl-alone": {
   "set": {
    "abram": {
     "x": 480,
     "y": 400
    }
   },
   "wind": true
  },
  "cl-12-5": {
   "set": {
    "abram": {
     "x": 1000,
     "y": 440
    },
    "sarai": {
     "x": 1000,
     "y": 470
    },
    "lot": {
     "x": 1000,
     "y": 500
    }
   }
  },
  "cl-12-7": {
   "props": {
    "id": "altar",
    "kind": "altar",
    "x": 360,
    "y": 380
   }
  },
  "cl-12-8": {
   "props": {
    "id": "altar2",
    "kind": "altar",
    "x": 820,
    "y": 190
   }
  },
  "cl-12-10": {
   "biome": "desert"
  },
  "cl-12-11": {
   "effects": {
    "dim": 0.25
   }
  },
  "cl-13-7": {
   "set": {
    "herdmen": {
     "x": 560,
     "y": 440
    },
    "herd2": {
     "x": 600,
     "y": 450
    }
   }
  },
  "cl-13-10": {
   "set": {
    "lot": {
     "x": 1020,
     "y": 380
    },
    "herd2": {
     "x": 1020,
     "y": 420
    }
   }
  },
  "cl-13-14": {
   "set": {
    "abram": {
     "x": 480,
     "y": 250
    }
   }
  },
  "cl-13-18": {
   "set": {
    "abram": {
     "x": 160,
     "y": 320
    },
    "sarai": {
     "x": 190,
     "y": 340
    }
   }
  },
  "cl-out": {
   "set": {
    "abram": {
     "x": 700,
     "y": 260
    }
   }
  },
  "cl-15-5": {
   "effects": {
    "presence": {
     "x": 700,
     "y": 120,
     "r": 40
    }
   }
  }
 },
 "lineSounds": {
  "cl-12-1": "soft_wind_over_waters",
  "cl-15-5": "soft_light_burst"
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
  "You are a servant child in Abram's household at Haran. Carry, pack and walk with the household, and see where the road goes."
 ]
};
