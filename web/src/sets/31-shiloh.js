// Chapter set for 31-shiloh. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "31-shiloh",
 "player": "child",
 "spots": {
  "lamp": {
   "x": 480,
   "y": 380
  },
  "doors": {
   "x": 480,
   "y": 270
  }
 },
 "scenes": {
  "sh-prayer": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "house",
     "kind": "temple",
     "x": 480,
     "y": 260,
     "w": 300
    },
    {
     "id": "seat",
     "kind": "throne",
     "x": 640,
     "y": 300
    }
   ],
   "actors": [
    {
     "id": "eli",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 300
    },
    {
     "id": "hannah",
     "kind": "person",
     "figure": "woman",
     "x": 420,
     "y": 330
    }
   ]
  },
  "sh-lent": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 300,
    "y": 520
   },
   "props": [
    {
     "id": "house",
     "kind": "temple",
     "x": 480,
     "y": 260,
     "w": 300
    }
   ],
   "actors": [
    {
     "id": "eli",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 300
    },
    {
     "id": "hannah",
     "kind": "person",
     "figure": "woman",
     "x": 820,
     "y": 460
    },
    {
     "id": "samuel",
     "kind": "person",
     "figure": "child",
     "x": 850,
     "y": 470
    }
   ]
  },
  "sh-night": {
   "mode": "land",
   "biome": "courtyard",
   "light": "night",
   "player": {
    "x": 420,
    "y": 420
   },
   "props": [
    {
     "id": "lamp",
     "kind": "lamp",
     "x": 480,
     "y": 380,
     "stand": true
    },
    {
     "id": "ark",
     "kind": "arkchest",
     "x": 480,
     "y": 170
    }
   ],
   "actors": [
    {
     "id": "samuel",
     "kind": "person",
     "figure": "child",
     "x": 540,
     "y": 420
    },
    {
     "id": "eli",
     "kind": "person",
     "figure": "man",
     "x": 820,
     "y": 380
    }
   ]
  },
  "sh-morning": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "house",
     "kind": "temple",
     "x": 480,
     "y": 260,
     "w": 300
    }
   ],
   "actors": [
    {
     "id": "samuel",
     "kind": "person",
     "figure": "child",
     "x": 480,
     "y": 330
    },
    {
     "id": "eli",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 300
    }
   ]
  }
 },
 "cues": {
  "sh-1-10": {
   "set": {
    "hannah": {
     "x": 460,
     "y": 300
    }
   }
  },
  "sh-1-18": {
   "set": {
    "hannah": {
     "x": 1020,
     "y": 500
    }
   }
  },
  "sh-1-24": {
   "set": {
    "hannah": {
     "x": 580,
     "y": 330
    },
    "samuel": {
     "x": 600,
     "y": 340
    }
   }
  },
  "sh-2-18": {
   "remove": [
    "hannah"
   ]
  },
  "sh-3-4": {
   "wind": true
  },
  "sh-3-5": {
   "set": {
    "samuel": {
     "x": 800,
     "y": 390
    }
   },
   "wind": false
  },
  "sh-3-6": {
   "set": {
    "samuel": {
     "x": 800,
     "y": 390
    }
   },
   "wind": true
  },
  "sh-3-7": {
   "set": {
    "samuel": {
     "x": 540,
     "y": 420
    }
   }
  },
  "sh-3-9": {
   "set": {
    "samuel": {
     "x": 540,
     "y": 420
    }
   }
  },
  "sh-3-10": {
   "wind": true
  },
  "sh-3-11": {
   "wind": false
  },
  "sh-3-16": {
   "set": {
    "samuel": {
     "x": 600,
     "y": 310
    }
   }
  }
 },
 "lineSounds": {
  "sh-3-4": "soft_wind_over_waters",
  "sh-3-10": "soft_wind_over_waters",
  "sh-3-2": "oil_lamp_light"
 },
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.1
   ]
  ]
 },
 "intro": [
  "You are a child who serves in the house of the LORD at Shiloh. Sweep, carry water, and keep the lamp of God from going out."
 ]
};
