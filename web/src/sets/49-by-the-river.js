// Chapter set for 49-by-the-river. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "49-by-the-river",
 "player": "child",
 "spots": {
  "guards": {
   "x": 720,
   "y": 360
  }
 },
 "scenes": {
  "rv-willows": {
   "mode": "land",
   "biome": "riverbank",
   "riverY": 430,
   "light": "evening",
   "player": {
    "x": 200,
    "y": 380
   },
   "props": [
    {
     "id": "willow0",
     "kind": "tree",
     "x": 140,
     "y": 400,
     "w": 110
    },
    {
     "id": "willow1",
     "kind": "tree",
     "x": 370,
     "y": 400,
     "w": 110
    },
    {
     "id": "willow2",
     "kind": "tree",
     "x": 600,
     "y": 400,
     "w": 110
    },
    {
     "id": "willow3",
     "kind": "tree",
     "x": 830,
     "y": 400,
     "w": 110
    }
   ],
   "actors": [
    {
     "id": "cap0",
     "kind": "person",
     "figure": "man",
     "x": 260,
     "y": 400
    },
    {
     "id": "cap1",
     "kind": "person",
     "figure": "woman",
     "x": 330,
     "y": 400
    },
    {
     "id": "cap2",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 400
    },
    {
     "id": "cap3",
     "kind": "person",
     "figure": "woman",
     "x": 470,
     "y": 400
    },
    {
     "id": "guard1",
     "kind": "person",
     "figure": "man",
     "x": 720,
     "y": 340,
     "carry": "staff"
    },
    {
     "id": "guard2",
     "kind": "person",
     "figure": "man",
     "x": 770,
     "y": 350,
     "carry": "staff"
    }
   ]
  },
  "rv-chebar": {
   "mode": "land",
   "biome": "riverbank",
   "riverY": 460,
   "player": {
    "x": 200,
    "y": 400
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 200,
     "y": 240
    },
    {
     "id": "house2",
     "kind": "stonehouse",
     "x": 360,
     "y": 220
    }
   ],
   "actors": [
    {
     "id": "ezekiel",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 400
    }
   ]
  },
  "rv-bones": {
   "mode": "land",
   "biome": "courtyard",
   "light": "evening",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "lamp",
     "kind": "lamp",
     "x": 480,
     "y": 380,
     "stand": true
    }
   ],
   "actors": [
    {
     "id": "ezekiel",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 330
    },
    {
     "id": "el0",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 420
    },
    {
     "id": "el1",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 420
    },
    {
     "id": "el2",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 420
    },
    {
     "id": "el3",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 420
    },
    {
     "id": "el4",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 460
    },
    {
     "id": "el5",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 460
    },
    {
     "id": "el6",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 460
    },
    {
     "id": "el7",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 460
    }
   ]
  }
 },
 "cues": {
  "bv-137-2": {
   "set": {
    "cap0": {
     "carry": "harp"
    },
    "cap1": {
     "carry": "harp"
    },
    "cap2": {
     "carry": "harp"
    },
    "cap3": {
     "carry": "harp"
    }
   }
  },
  "bv-137-3": {
   "set": {
    "guard1": {
     "x": 620,
     "y": 380
    }
   }
  },
  "bv-ez-1-4": {
   "effects": {
    "mountainCloud": {
     "x": 720,
     "y": 90
    }
   },
   "wind": true
  },
  "bv-see": {
   "effects": {
    "presence": {
     "x": 720,
     "y": 100,
     "r": 90,
     "color": "255, 236, 190"
    }
   }
  },
  "bv-ez-1-26": {
   "set": {
    "ezekiel": {
     "pose": "lying"
    }
   }
  },
  "bv-ez-3-15": {
   "wind": false,
   "effects": {
    "mountainCloud": false,
    "presence": false
   },
   "set": {
    "ezekiel": {
     "pose": null,
     "x": 300,
     "y": 300
    }
   }
  },
  "bv-37-1": {
   "props": {
    "id": "vision",
    "kind": "bones",
    "x": 480,
    "y": 160,
    "n": 40,
    "w": 700
   }
  },
  "bv-37-10": {
   "removeProps": "vision",
   "effects": {
    "presence": {
     "x": 480,
     "y": 150,
     "r": 140
    }
   }
  },
  "bv-37-12": {
   "effects": {
    "presence": false
   }
  }
 },
 "lineSounds": {
  "bv-ez-1-4": "soft_wind_over_waters",
  "bv-37-7": "land_rising",
  "bv-37-9": "soft_wind_over_waters"
 },
 "loops": {
  "land": [
   [
    "gentle_river",
    0.15
   ]
  ]
 },
 "intro": [
  "You were carried away from Jerusalem as a child. Now you dig canals and cut reeds by the rivers of Babylon, and listen to the captives' songs."
 ]
};
