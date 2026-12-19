// Chapter set for 52-esther. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "52-esther",
 "player": "child",
 "spots": {
  "gate": {
   "x": 480,
   "y": 330
  },
  "court": {
   "x": 480,
   "y": 340
  }
 },
 "scenes": {
  "eh-feast": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "palace",
     "kind": "palace",
     "x": 480,
     "y": 230,
     "w": 440
    },
    {
     "id": "table",
     "kind": "table",
     "x": 480,
     "y": 400,
     "w": 300,
     "set": true
    },
    {
     "id": "palm",
     "kind": "palm",
     "x": 820,
     "y": 380
    }
   ],
   "actors": [
    {
     "id": "king",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 360
    },
    {
     "id": "guest0",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 430
    },
    {
     "id": "guest1",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 430
    },
    {
     "id": "guest2",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 430
    },
    {
     "id": "guest3",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 430
    },
    {
     "id": "guest4",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 430
    }
   ]
  },
  "eh-plot": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "gate",
     "kind": "gate",
     "x": 480,
     "y": 280
    }
   ],
   "actors": [
    {
     "id": "mordecai",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 330
    },
    {
     "id": "haman",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 400
    },
    {
     "id": "s0",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 340
    },
    {
     "id": "s1",
     "kind": "person",
     "figure": "man",
     "x": 580,
     "y": 340
    },
    {
     "id": "s2",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 340
    },
    {
     "id": "s3",
     "kind": "person",
     "figure": "man",
     "x": 660,
     "y": 340
    }
   ]
  },
  "eh-sceptre": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "palace",
     "kind": "palace",
     "x": 480,
     "y": 230,
     "w": 440
    },
    {
     "id": "throne",
     "kind": "throne",
     "x": 480,
     "y": 300
    }
   ],
   "actors": [
    {
     "id": "king",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 310
    },
    {
     "id": "esther",
     "kind": "person",
     "figure": "woman",
     "x": 300,
     "y": 420
    },
    {
     "id": "maid0",
     "kind": "person",
     "figure": "woman",
     "x": 200,
     "y": 360
    },
    {
     "id": "maid1",
     "kind": "person",
     "figure": "woman",
     "x": 240,
     "y": 360
    },
    {
     "id": "maid2",
     "kind": "person",
     "figure": "woman",
     "x": 280,
     "y": 360
    }
   ]
  },
  "eh-banquet": {
   "mode": "land",
   "biome": "courtyard",
   "light": "evening",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "table",
     "kind": "table",
     "x": 480,
     "y": 380,
     "w": 260,
     "set": true
    }
   ],
   "actors": [
    {
     "id": "king",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 350
    },
    {
     "id": "esther",
     "kind": "person",
     "figure": "woman",
     "x": 480,
     "y": 340
    },
    {
     "id": "haman",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 350
    }
   ]
  },
  "eh-light": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "gate",
     "kind": "gate",
     "x": 480,
     "y": 280
    },
    {
     "id": "h0",
     "kind": "stonehouse",
     "x": 140,
     "y": 440,
     "lit": true
    },
    {
     "id": "h1",
     "kind": "stonehouse",
     "x": 380,
     "y": 440,
     "lit": true
    },
    {
     "id": "h2",
     "kind": "stonehouse",
     "x": 620,
     "y": 440,
     "lit": true
    },
    {
     "id": "h3",
     "kind": "stonehouse",
     "x": 860,
     "y": 440,
     "lit": true
    }
   ],
   "actors": [
    {
     "id": "mordecai",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 320
    },
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 160,
     "y": 360,
     "carry": "basket"
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 243,
     "y": 397,
     "carry": "basket"
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "child",
     "x": 326,
     "y": 374,
     "carry": "basket"
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 409,
     "y": 411,
     "carry": "basket"
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "woman",
     "x": 492,
     "y": 388,
     "carry": "basket"
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "child",
     "x": 575,
     "y": 365,
     "carry": "basket"
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 658,
     "y": 402,
     "carry": "basket"
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 741,
     "y": 379,
     "carry": "basket"
    },
    {
     "id": "c8",
     "kind": "person",
     "figure": "child",
     "x": 824,
     "y": 416,
     "carry": "basket"
    },
    {
     "id": "c9",
     "kind": "person",
     "figure": "man",
     "x": 227,
     "y": 393,
     "carry": "basket"
    }
   ]
  }
 },
 "cues": {
  "eh-1-12": {
   "effects": {
    "dim": 0.15
   },
   "add": {
    "id": "esther",
    "kind": "person",
    "figure": "woman",
    "x": 300,
    "y": 330
   }
  },
  "eh-2-15": {
   "effects": {
    "dim": false
   }
  },
  "eh-2-17": {
   "set": {
    "esther": {
     "x": 480,
     "y": 370
    }
   }
  },
  "eh-3-5": {
   "set": {
    "haman": {
     "x": 520,
     "y": 340
    }
   }
  },
  "eh-3-13": {
   "add": [
    {
     "id": "post0",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 320
    },
    {
     "id": "post1",
     "kind": "person",
     "figure": "man",
     "x": 510,
     "y": 320
    },
    {
     "id": "post2",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 320
    }
   ]
  },
  "eh-sack": {
   "remove": [
    "post0",
    "post1",
    "post2",
    "haman"
   ]
  },
  "eh-5-1": {
   "set": {
    "esther": {
     "x": 460,
     "y": 340
    }
   }
  },
  "eh-7-6": {
   "effects": {
    "dim": 0.15
   }
  },
  "eh-7-10": {
   "remove": [
    "haman"
   ],
   "effects": {
    "dim": false
   }
  },
  "eh-8-16": {
   "light": "evening"
  }
 },
 "lineSounds": {
  "eh-8-16": "land_rising"
 },
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.12
   ]
  ]
 },
 "intro": [
  "You are a maid in the palace at Shushan. Carry wine, fold the linen, run messages for the queen, and fast with her when she asks."
 ]
};
