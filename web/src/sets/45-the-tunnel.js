// Chapter set for 45-the-tunnel. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "45-the-tunnel",
 "player": "child",
 "spots": {
  "tunnel": {
   "x": 600,
   "y": 360
  },
  "wall": {
   "x": 480,
   "y": 330
  },
  "temple": {
   "x": 300,
   "y": 300
  },
  "pool": {
   "x": 560,
   "y": 420
  }
 },
 "scenes": {
  "tu-dig": {
   "mode": "land",
   "biome": "mountain",
   "player": {
    "x": 240,
    "y": 500
   },
   "props": [
    {
     "id": "tunnel",
     "kind": "tunnel",
     "x": 600,
     "y": 360
    },
    {
     "id": "heap",
     "kind": "stones",
     "x": 340,
     "y": 470,
     "n": 12
    },
    {
     "id": "spring",
     "kind": "pool",
     "x": 760,
     "y": 470,
     "r": 50
    }
   ],
   "actors": [
    {
     "id": "dig0",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 400,
     "carry": "stone"
    },
    {
     "id": "dig1",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 400,
     "carry": "stone"
    },
    {
     "id": "dig2",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 400,
     "carry": "stone"
    }
   ]
  },
  "tu-wall": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 240,
    "y": 520
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 300,
     "w": 960,
     "h": 110
    }
   ],
   "actors": [
    {
     "id": "w0",
     "kind": "person",
     "figure": "man",
     "x": 200,
     "y": 200
    },
    {
     "id": "w1",
     "kind": "person",
     "figure": "man",
     "x": 320,
     "y": 200
    },
    {
     "id": "w2",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 200
    },
    {
     "id": "w3",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 200
    },
    {
     "id": "w4",
     "kind": "person",
     "figure": "man",
     "x": 680,
     "y": 200
    },
    {
     "id": "w5",
     "kind": "person",
     "figure": "man",
     "x": 800,
     "y": 200
    },
    {
     "id": "rab",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 450
    }
   ],
   "effects": {
    "smoke": [
     {
      "x": 880,
      "y": 500
     },
     {
      "x": 120,
      "y": 520
     }
    ]
   }
  },
  "tu-night": {
   "mode": "land",
   "biome": "city",
   "light": "night",
   "player": {
    "x": 600,
    "y": 520
   },
   "props": [
    {
     "id": "temple",
     "kind": "temple",
     "x": 300,
     "y": 250,
     "w": 220
    },
    {
     "id": "wall",
     "kind": "wall",
     "x": 720,
     "y": 300,
     "w": 480,
     "h": 90
    }
   ],
   "actors": [
    {
     "id": "hezekiah",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 320
    }
   ],
   "effects": {
    "smoke": [
     {
      "x": 880,
      "y": 200
     },
     {
      "x": 760,
      "y": 180
     }
    ]
   }
  },
  "tu-pool": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 240,
    "y": 520
   },
   "props": [
    {
     "id": "pool",
     "kind": "pool",
     "x": 560,
     "y": 420,
     "r": 90
    },
    {
     "id": "tunnel",
     "kind": "tunnel",
     "x": 700,
     "y": 360,
     "water": true
    }
   ],
   "actors": [
    {
     "id": "kid",
     "kind": "person",
     "figure": "child",
     "x": 300,
     "y": 500
    }
   ]
  }
 },
 "cues": {
  "tu-c32-4": {
   "props": {
    "id": "spring",
    "kind": "stones",
    "x": 760,
    "y": 470,
    "n": 8
   }
  },
  "tu-c32-30": {
   "props": {
    "id": "tunnel",
    "kind": "tunnel",
    "x": 600,
    "y": 360,
    "water": true
   }
  },
  "tu-18-28": {
   "set": {
    "rab": {
     "x": 620,
     "y": 420
    }
   }
  },
  "tu-19-15": {
   "effects": {
    "presence": {
     "x": 300,
     "y": 180,
     "r": 50
    }
   }
  },
  "tu-dark": {
   "effects": {
    "presence": false
   }
  },
  "tu-19-35": {
   "effects": {
    "smoke": false,
    "dim": 0.2
   }
  },
  "tu-19-36": {
   "effects": {
    "dim": false
   },
   "light": "evening"
  }
 },
 "lineSounds": {
  "tu-c32-30": "gentle_river",
  "tu-20-20": "gentle_river"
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
  "You are a child of Jerusalem in the days of King Hezekiah. Carry rubble out of the tunnel, hold the lamp for the diggers, and bring water to the wall."
 ]
};
