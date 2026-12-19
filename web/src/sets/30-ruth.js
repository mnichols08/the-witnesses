// Chapter set for 30-ruth. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "30-ruth",
 "player": "child",
 "spots": {
  "gate": {
   "x": 480,
   "y": 300
  },
  "sheaves": {
   "x": 700,
   "y": 470
  }
 },
 "scenes": {
  "ru-return": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "gate",
     "kind": "gate",
     "x": 480,
     "y": 260
    },
    {
     "id": "well",
     "kind": "well",
     "x": 220,
     "y": 420
    }
   ],
   "actors": [
    {
     "id": "old0",
     "kind": "person",
     "figure": "woman",
     "x": 180,
     "y": 450
    },
    {
     "id": "old1",
     "kind": "person",
     "figure": "woman",
     "x": 220,
     "y": 450
    },
    {
     "id": "old2",
     "kind": "person",
     "figure": "woman",
     "x": 260,
     "y": 450
    }
   ]
  },
  "ru-field": {
   "mode": "land",
   "biome": "grain",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "sheaves",
     "kind": "sheaves",
     "x": 700,
     "y": 480,
     "n": 5
    },
    {
     "id": "sheaves2",
     "kind": "sheaves",
     "x": 820,
     "y": 200,
     "n": 4
    }
   ],
   "actors": [
    {
     "id": "rp0",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 300,
     "carry": "sheaf"
    },
    {
     "id": "rp1",
     "kind": "person",
     "figure": "man",
     "x": 680,
     "y": 300,
     "carry": "sheaf"
    },
    {
     "id": "rp2",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 300,
     "carry": "sheaf"
    },
    {
     "id": "rp3",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 380,
     "carry": "sheaf"
    },
    {
     "id": "rp4",
     "kind": "person",
     "figure": "man",
     "x": 680,
     "y": 380,
     "carry": "sheaf"
    },
    {
     "id": "rp5",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 380,
     "carry": "sheaf"
    },
    {
     "id": "ruth",
     "kind": "person",
     "figure": "woman",
     "x": 260,
     "y": 500
    },
    {
     "id": "boaz",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 260
    }
   ]
  },
  "ru-floor": {
   "mode": "land",
   "biome": "grain",
   "light": "night",
   "player": {
    "x": 200,
    "y": 470
   },
   "props": [
    {
     "id": "floor",
     "kind": "threshing",
     "x": 480,
     "y": 360
    }
   ],
   "actors": [
    {
     "id": "boaz",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 340
    }
   ]
  },
  "ru-gate": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 300,
    "y": 520
   },
   "props": [
    {
     "id": "gate",
     "kind": "gate",
     "x": 480,
     "y": 260
    }
   ],
   "actors": [
    {
     "id": "boaz",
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
     "y": 360
    },
    {
     "id": "el1",
     "kind": "person",
     "figure": "man",
     "x": 340,
     "y": 374
    },
    {
     "id": "el2",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 360
    },
    {
     "id": "el3",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 374
    },
    {
     "id": "el4",
     "kind": "person",
     "figure": "man",
     "x": 460,
     "y": 360
    },
    {
     "id": "el5",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 374
    },
    {
     "id": "el6",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 360
    },
    {
     "id": "el7",
     "kind": "person",
     "figure": "man",
     "x": 580,
     "y": 374
    },
    {
     "id": "el8",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 360
    },
    {
     "id": "el9",
     "kind": "person",
     "figure": "man",
     "x": 660,
     "y": 374
    }
   ]
  }
 },
 "cues": {
  "ru-1-18": {
   "add": [
    {
     "id": "naomi",
     "kind": "person",
     "figure": "woman",
     "x": 860,
     "y": 520
    },
    {
     "id": "ruth",
     "kind": "person",
     "figure": "woman",
     "x": 900,
     "y": 530
    }
   ]
  },
  "ru-1-20": {
   "set": {
    "naomi": {
     "x": 480,
     "y": 330
    },
    "ruth": {
     "x": 520,
     "y": 340
    }
   }
  },
  "ru-2-8": {
   "set": {
    "ruth": {
     "x": 500,
     "y": 300
    }
   }
  },
  "ru-2-15": {
   "props": {
    "id": "sheaves",
    "kind": "sheaves",
    "x": 700,
    "y": 480,
    "n": 8
   },
   "set": {
    "ruth": {
     "x": 680,
     "y": 500
    }
   }
  },
  "ru-3-6": {
   "add": {
    "id": "ruth",
    "kind": "person",
    "figure": "woman",
    "x": 560,
    "y": 360
   }
  },
  "ru-4-13": {
   "add": [
    {
     "id": "ruth",
     "kind": "person",
     "figure": "woman",
     "x": 520,
     "y": 330
    },
    {
     "id": "naomi",
     "kind": "person",
     "figure": "woman",
     "x": 440,
     "y": 330
    }
   ]
  },
  "ru-4-16": {
   "set": {
    "naomi": {
     "carry": "lamb"
    }
   }
  }
 },
 "lineSounds": {},
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.2
   ]
  ]
 },
 "intro": [
  "You are a poor child of Bethlehem. Glean barley behind the reapers, fetch water at the gate, and watch the woman from Moab who gleans beside you."
 ]
};
