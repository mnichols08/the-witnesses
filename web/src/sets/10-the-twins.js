// Chapter set for 10-the-twins. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "10-the-twins",
 "player": "child",
 "spots": {
  "tent": {
   "x": 300,
   "y": 270
  },
  "fire": {
   "x": 460,
   "y": 380
  }
 },
 "scenes": {
  "tw-born": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 480,
    "y": 520
   },
   "props": [
    {
     "id": "tent-r",
     "kind": "tent",
     "x": 300,
     "y": 230
    },
    {
     "id": "tent-i",
     "kind": "tent",
     "x": 640,
     "y": 220
    },
    {
     "id": "tent3",
     "kind": "tent",
     "x": 160,
     "y": 290
    },
    {
     "id": "fire",
     "kind": "hearth",
     "x": 460,
     "y": 360
    }
   ],
   "actors": [
    {
     "id": "isaac",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 270
    },
    {
     "id": "rebekah",
     "kind": "person",
     "figure": "woman",
     "x": 330,
     "y": 280
    }
   ]
  },
  "tw-stew": {
   "mode": "land",
   "biome": "dry",
   "light": "evening",
   "player": {
    "x": 420,
    "y": 420
   },
   "props": [
    {
     "id": "tent-r",
     "kind": "tent",
     "x": 300,
     "y": 230
    },
    {
     "id": "tent-i",
     "kind": "tent",
     "x": 640,
     "y": 220
    },
    {
     "id": "tent3",
     "kind": "tent",
     "x": 160,
     "y": 290
    },
    {
     "id": "fire",
     "kind": "hearth",
     "x": 460,
     "y": 360
    }
   ],
   "actors": [
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 370
    },
    {
     "id": "esau",
     "kind": "person",
     "figure": "man",
     "x": 860,
     "y": 450,
     "carry": "staff"
    }
   ]
  },
  "tw-blessing": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 420,
    "y": 470
   },
   "props": [
    {
     "id": "tent-r",
     "kind": "tent",
     "x": 300,
     "y": 230
    },
    {
     "id": "tent-i",
     "kind": "tent",
     "x": 640,
     "y": 220
    },
    {
     "id": "tent3",
     "kind": "tent",
     "x": 160,
     "y": 290
    },
    {
     "id": "fire",
     "kind": "hearth",
     "x": 460,
     "y": 360
    }
   ],
   "actors": [
    {
     "id": "isaac",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 260
    },
    {
     "id": "rebekah",
     "kind": "person",
     "figure": "woman",
     "x": 330,
     "y": 290
    },
    {
     "id": "esau",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 300,
     "carry": "staff"
    },
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 320
    }
   ]
  },
  "tw-esau": {
   "mode": "land",
   "biome": "dry",
   "light": "evening",
   "player": {
    "x": 300,
    "y": 470
   },
   "props": [
    {
     "id": "tent-r",
     "kind": "tent",
     "x": 300,
     "y": 230
    },
    {
     "id": "tent-i",
     "kind": "tent",
     "x": 640,
     "y": 220
    },
    {
     "id": "tent3",
     "kind": "tent",
     "x": 160,
     "y": 290
    },
    {
     "id": "fire",
     "kind": "hearth",
     "x": 460,
     "y": 360
    }
   ],
   "actors": [
    {
     "id": "isaac",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 260
    },
    {
     "id": "esau",
     "kind": "person",
     "figure": "man",
     "x": 880,
     "y": 400,
     "carry": "staff"
    }
   ]
  }
 },
 "cues": {
  "tw-25-24": {
   "add": [
    {
     "id": "baby1",
     "kind": "person",
     "figure": "child",
     "x": 360,
     "y": 300
    },
    {
     "id": "baby2",
     "kind": "person",
     "figure": "child",
     "x": 380,
     "y": 305
    }
   ]
  },
  "tw-25-27": {
   "remove": [
    "baby1",
    "baby2"
   ],
   "add": [
    {
     "id": "esau",
     "kind": "person",
     "figure": "man",
     "x": 820,
     "y": 400,
     "carry": "staff"
    },
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 300
    }
   ]
  },
  "tw-25-29": {
   "set": {
    "esau": {
     "x": 540,
     "y": 380
    }
   }
  },
  "tw-27-2": {
   "set": {
    "esau": {
     "x": 1020,
     "y": 480
    }
   }
  },
  "tw-27-14": {
   "set": {
    "jacob": {
     "x": 480,
     "y": 330
    }
   }
  },
  "tw-27-18": {
   "set": {
    "jacob": {
     "x": 620,
     "y": 280
    }
   }
  },
  "tw-27-29": {
   "set": {
    "jacob": {
     "x": 200,
     "y": 330
    }
   }
  },
  "tw-27-30": {
   "set": {
    "esau": {
     "x": 620,
     "y": 290
    }
   }
  },
  "tw-27-34": {
   "effects": {
    "dim": 0.2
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
  "You are a servant girl in Rebekah's tent. Grind, stir and cook, and hear everything that is said in the camp."
 ]
};
