// Chapter set for 11-labans-wells. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "11-labans-wells",
 "player": "child",
 "spots": {
  "feast": {
   "x": 480,
   "y": 380
  },
  "troughs": {
   "x": 470,
   "y": 420
  },
  "camels": {
   "x": 720,
   "y": 420
  },
  "well": {
   "x": 480,
   "y": 330
  }
 },
 "scenes": {
  "lb-well": {
   "mode": "land",
   "biome": "pasture",
   "player": {
    "x": 300,
    "y": 470
   },
   "props": [
    {
     "id": "well",
     "kind": "well",
     "x": 480,
     "y": 330,
     "rope": false
    },
    {
     "id": "stone",
     "kind": "rock",
     "x": 480,
     "y": 322,
     "r": 30
    }
   ],
   "actors": [
    {
     "id": "sh0",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 340
    },
    {
     "id": "sh1",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 330
    },
    {
     "id": "sh2",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 380
    },
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 860,
     "y": 420,
     "carry": "staff"
    }
   ],
   "herd": [
    [
     "lamb",
     10
    ],
    [
     "goat",
     3
    ]
   ],
   "herdArea": {
    "x": 160,
    "y": 380,
    "w": 640,
    "h": 160
   }
  },
  "lb-years": {
   "mode": "land",
   "biome": "pasture",
   "player": {
    "x": 300,
    "y": 470
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 300,
     "y": 230,
     "w": 160
    },
    {
     "id": "tent",
     "kind": "tent",
     "x": 620,
     "y": 220
    },
    {
     "id": "well",
     "kind": "well",
     "x": 760,
     "y": 420
    }
   ],
   "actors": [
    {
     "id": "laban",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 270
    },
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 380,
     "carry": "staff"
    },
    {
     "id": "leah",
     "kind": "person",
     "figure": "woman",
     "x": 300,
     "y": 280
    },
    {
     "id": "rachel",
     "kind": "person",
     "figure": "woman",
     "x": 640,
     "y": 260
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
    ]
   ],
   "herdArea": {
    "x": 500,
    "y": 380,
    "w": 380,
    "h": 160
   }
  },
  "lb-flocks": {
   "mode": "land",
   "biome": "pasture",
   "player": {
    "x": 220,
    "y": 470
   },
   "props": [
    {
     "id": "troughs",
     "kind": "jars",
     "x": 470,
     "y": 440,
     "n": 6
    }
   ],
   "actors": [
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 400,
     "carry": "staff"
    },
    {
     "id": "laban",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 300
    }
   ],
   "herd": [
    [
     "goat",
     8
    ],
    [
     "lamb",
     8
    ]
   ],
   "herdArea": {
    "x": 160,
    "y": 300,
    "w": 700,
    "h": 230
   }
  },
  "lb-flight": {
   "mode": "land",
   "biome": "pasture",
   "light": "night",
   "player": {
    "x": 300,
    "y": 470
   },
   "props": [
    {
     "id": "tent",
     "kind": "tent",
     "x": 620,
     "y": 220
    },
    {
     "id": "well",
     "kind": "well",
     "x": 480,
     "y": 330,
     "rope": false
    },
    {
     "id": "stone",
     "kind": "rock",
     "x": 480,
     "y": 322,
     "r": 30
    },
    {
     "id": "camel0",
     "kind": "beast",
     "beast": "camel",
     "x": 660,
     "y": 420,
     "load": true
    },
    {
     "id": "camel1",
     "kind": "beast",
     "beast": "camel",
     "x": 720,
     "y": 420,
     "load": true
    },
    {
     "id": "camel2",
     "kind": "beast",
     "beast": "camel",
     "x": 780,
     "y": 420,
     "load": true
    },
    {
     "id": "camel3",
     "kind": "beast",
     "beast": "camel",
     "x": 840,
     "y": 420,
     "load": true
    }
   ],
   "actors": [
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 380
    },
    {
     "id": "rachel",
     "kind": "person",
     "figure": "woman",
     "x": 600,
     "y": 300
    }
   ]
  }
 },
 "cues": {
  "lb-29-3": {
   "removeProps": "stone"
  },
  "lb-29-4": {
   "props": {
    "id": "stone",
    "kind": "rock",
    "x": 480,
    "y": 322,
    "r": 30
   },
   "set": {
    "jacob": {
     "x": 420,
     "y": 370
    }
   }
  },
  "lb-29-9": {
   "add": {
    "id": "rachel",
    "kind": "person",
    "figure": "woman",
    "x": 200,
    "y": 300,
    "carry": "staff"
   }
  },
  "lb-29-10": {
   "props": {
    "id": "stone",
    "kind": "rock",
    "x": 560,
    "y": 360,
    "r": 30
   },
   "set": {
    "rachel": {
     "x": 430,
     "y": 320
    }
   }
  },
  "lb-dream": {
   "light": "night",
   "props": {
    "id": "fire",
    "kind": "hearth",
    "x": 300,
    "y": 420
   }
  },
  "lb-28-12": {
   "effects": {
    "ladder": {
     "x": 700,
     "y": 400
    }
   }
  },
  "lb-28-16": {
   "effects": {
    "ladder": false
   }
  },
  "lb-29-21": {
   "light": "evening",
   "props": {
    "id": "feast",
    "kind": "table",
    "x": 480,
    "y": 400,
    "w": 200,
    "set": true
   }
  },
  "lb-29-25": {
   "light": "day"
  },
  "lb-31-17": {
   "set": {
    "jacob": {
     "x": 1020,
     "y": 400
    },
    "rachel": {
     "x": 1020,
     "y": 430
    }
   }
  },
  "lb-left": {
   "light": "evening",
   "removeProps": [
    "tent",
    "camel0",
    "camel1",
    "camel2",
    "camel3"
   ]
  }
 },
 "lineSounds": {
  "lb-28-12": "celestial_appearance",
  "lb-29-10": "land_rising"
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
  "You are a young shepherd at the wells near Haran. Water the flocks, count them, and watch a stranger arrive from the west."
 ]
};
