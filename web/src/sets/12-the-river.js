// Chapter set for 12-the-river. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "12-the-river",
 "player": "child",
 "spots": {
  "road": {
   "x": 880,
   "y": 330
  },
  "ford": {
   "x": 480,
   "y": 330
  }
 },
 "scenes": {
  "rv-news": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 200,
    "y": 480
   },
   "props": [
    {
     "id": "tent",
     "kind": "tent",
     "x": 280,
     "y": 220
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 560,
     "y": 210
    }
   ],
   "actors": [
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 320
    },
    {
     "id": "rachel",
     "kind": "person",
     "figure": "woman",
     "x": 360,
     "y": 330
    },
    {
     "id": "leah",
     "kind": "person",
     "figure": "woman",
     "x": 470,
     "y": 340
    },
    {
     "id": "messengers",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 360
    }
   ],
   "herd": [
    [
     "goat",
     5
    ],
    [
     "lamb",
     5
    ],
    [
     "cow",
     2
    ]
   ],
   "herdArea": {
    "x": 120,
    "y": 380,
    "w": 420,
    "h": 160
   }
  },
  "rv-gifts": {
   "mode": "land",
   "biome": "dry",
   "light": "night",
   "player": {
    "x": 220,
    "y": 460
   },
   "props": [
    {
     "id": "tent",
     "kind": "tent",
     "x": 280,
     "y": 220
    },
    {
     "id": "camels",
     "kind": "beast",
     "beast": "camel",
     "x": 640,
     "y": 330
    },
    {
     "id": "camels2",
     "kind": "beast",
     "beast": "camel",
     "x": 700,
     "y": 345
    },
    {
     "id": "ass",
     "kind": "beast",
     "beast": "donkey",
     "x": 560,
     "y": 450
    }
   ],
   "actors": [
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 320
    }
   ],
   "herd": [
    [
     "goat",
     6
    ],
    [
     "lamb",
     6
    ],
    [
     "cow",
     3
    ]
   ],
   "herdArea": {
    "x": 200,
    "y": 380,
    "w": 500,
    "h": 160
   }
  },
  "rv-jabbok": {
   "mode": "land",
   "biome": "dry",
   "river": {
    "y": 330,
    "width": 70
   },
   "light": "night",
   "player": {
    "x": 300,
    "y": 220
   },
   "props": [
    {
     "id": "rocks",
     "kind": "rock",
     "x": 700,
     "y": 300,
     "r": 22
    }
   ],
   "actors": [
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 220
    },
    {
     "id": "rachel",
     "kind": "person",
     "figure": "woman",
     "x": 360,
     "y": 230
    },
    {
     "id": "leah",
     "kind": "person",
     "figure": "woman",
     "x": 470,
     "y": 240
    }
   ]
  },
  "rv-meeting": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 240,
    "y": 470
   },
   "actors": [
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 320
    },
    {
     "id": "rachel",
     "kind": "person",
     "figure": "woman",
     "x": 360,
     "y": 330
    },
    {
     "id": "leah",
     "kind": "person",
     "figure": "woman",
     "x": 470,
     "y": 340
    },
    {
     "id": "joseph",
     "kind": "person",
     "figure": "child",
     "x": 340,
     "y": 350
    },
    {
     "id": "esau",
     "kind": "person",
     "figure": "man",
     "x": 920,
     "y": 330
    },
    {
     "id": "men0",
     "kind": "person",
     "figure": "man",
     "x": 960,
     "y": 260
    },
    {
     "id": "men1",
     "kind": "person",
     "figure": "man",
     "x": 990,
     "y": 290
    },
    {
     "id": "men2",
     "kind": "person",
     "figure": "man",
     "x": 1020,
     "y": 320
    },
    {
     "id": "men3",
     "kind": "person",
     "figure": "man",
     "x": 960,
     "y": 350
    },
    {
     "id": "men4",
     "kind": "person",
     "figure": "man",
     "x": 990,
     "y": 380
    },
    {
     "id": "men5",
     "kind": "person",
     "figure": "man",
     "x": 1020,
     "y": 410
    }
   ]
  }
 },
 "cues": {
  "rv-32-3": {
   "set": {
    "messengers": {
     "x": 880,
     "y": 330
    }
   }
  },
  "rv-32-6": {
   "set": {
    "messengers": {
     "x": 520,
     "y": 380
    }
   }
  },
  "rv-32-19": {
   "set": {
    "jacob": {
     "x": 300,
     "y": 300
    }
   }
  },
  "rv-32-22": {
   "set": {
    "rachel": {
     "x": 380,
     "y": 480
    },
    "leah": {
     "x": 440,
     "y": 490
    }
   }
  },
  "rv-32-24": {
   "set": {
    "jacob": {
     "x": 640,
     "y": 200
    }
   },
   "effects": {
    "dim": 0.25
   }
  },
  "rv-sunrise": {
   "light": "evening",
   "effects": {
    "dim": false
   },
   "set": {
    "jacob": {
     "x": 420,
     "y": 470
    }
   }
  },
  "rv-33-3": {
   "set": {
    "jacob": {
     "x": 600,
     "y": 340
    }
   }
  },
  "rv-33-4": {
   "set": {
    "esau": {
     "x": 640,
     "y": 340
    }
   }
  }
 },
 "lineSounds": {
  "rv-32-24": "soft_wind_over_waters"
 },
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.2
   ],
   [
    "gentle_river",
    0.15
   ]
  ]
 },
 "intro": [
  "You are a servant in Jacob's camp on the way home. Drive the herds, carry bundles over the ford, and wait to see who comes down the road."
 ]
};
