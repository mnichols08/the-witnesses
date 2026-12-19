// Chapter set for 17-the-plagues. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "17-the-plagues",
 "player": "child",
 "spots": {
  "river": {
   "x": 480,
   "y": 450
  },
  "field": {
   "x": 880,
   "y": 330
  },
  "pen": {
   "x": 640,
   "y": 470
  },
  "house": {
   "x": 340,
   "y": 260
  },
  "door": {
   "x": 340,
   "y": 260
  },
  "road": {
   "x": 900,
   "y": 520
  }
 },
 "scenes": {
  "pl-straw": {
   "mode": "land",
   "biome": "plain",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "h0",
     "kind": "stonehouse",
     "x": 180,
     "y": 230
    },
    {
     "id": "h1",
     "kind": "stonehouse",
     "x": 340,
     "y": 200
    },
    {
     "id": "h2",
     "kind": "stonehouse",
     "x": 620,
     "y": 210
    },
    {
     "id": "h3",
     "kind": "stonehouse",
     "x": 790,
     "y": 240
    },
    {
     "id": "pit",
     "kind": "claypit",
     "x": 760,
     "y": 470
    }
   ],
   "actors": [
    {
     "id": "mother",
     "kind": "person",
     "figure": "woman",
     "x": 330,
     "y": 280
    },
    {
     "id": "father",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 290
    },
    {
     "id": "master",
     "kind": "person",
     "figure": "man",
     "x": 820,
     "y": 400,
     "carry": "staff"
    }
   ]
  },
  "pl-signs": {
   "mode": "land",
   "biome": "riverbank",
   "riverY": 470,
   "player": {
    "x": 300,
    "y": 360
   },
   "props": [
    {
     "id": "h0",
     "kind": "stonehouse",
     "x": 180,
     "y": 230
    },
    {
     "id": "h1",
     "kind": "stonehouse",
     "x": 340,
     "y": 200
    },
    {
     "id": "palm",
     "kind": "palm",
     "x": 860,
     "y": 330
    }
   ],
   "herd": [
    [
     "cow",
     3
    ],
    [
     "goat",
     3
    ]
   ],
   "herdArea": {
    "x": 560,
    "y": 300,
    "w": 300,
    "h": 120
   }
  },
  "pl-spared": {
   "mode": "land",
   "biome": "pasture",
   "player": {
    "x": 300,
    "y": 480
   },
   "props": [
    {
     "id": "h0",
     "kind": "stonehouse",
     "x": 180,
     "y": 230
    },
    {
     "id": "h1",
     "kind": "stonehouse",
     "x": 340,
     "y": 200
    },
    {
     "id": "h2",
     "kind": "stonehouse",
     "x": 620,
     "y": 210
    },
    {
     "id": "h3",
     "kind": "stonehouse",
     "x": 790,
     "y": 240
    },
    {
     "id": "pen",
     "kind": "stones",
     "x": 640,
     "y": 470,
     "n": 8
    }
   ],
   "actors": [
    {
     "id": "mother",
     "kind": "person",
     "figure": "woman",
     "x": 330,
     "y": 280
    },
    {
     "id": "father",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 290
    }
   ],
   "herd": [
    [
     "goat",
     4
    ],
    [
     "lamb",
     3
    ]
   ],
   "herdArea": {
    "x": 120,
    "y": 400,
    "w": 300,
    "h": 140
   }
  },
  "pl-night": {
   "mode": "land",
   "biome": "city",
   "light": "night",
   "player": {
    "x": 300,
    "y": 470
   },
   "props": [
    {
     "id": "h0",
     "kind": "stonehouse",
     "x": 180,
     "y": 230,
     "lit": true
    },
    {
     "id": "h1",
     "kind": "stonehouse",
     "x": 340,
     "y": 200,
     "lit": true
    },
    {
     "id": "h2",
     "kind": "stonehouse",
     "x": 620,
     "y": 210,
     "lit": true
    },
    {
     "id": "h3",
     "kind": "stonehouse",
     "x": 790,
     "y": 240,
     "lit": true
    },
    {
     "id": "table",
     "kind": "table",
     "x": 340,
     "y": 360,
     "set": true
    }
   ],
   "actors": [
    {
     "id": "mother",
     "kind": "person",
     "figure": "woman",
     "x": 330,
     "y": 280
    },
    {
     "id": "father",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 290
    }
   ]
  }
 },
 "cues": {
  "pl-5-2": {
   "effects": {
    "dim": 0.15
   }
  },
  "pl-7-20": {
   "waterTint": "#7a1f1f"
  },
  "pl-8-6": {
   "effects": {
    "swarm": {
     "n": 140,
     "color": "rgba(70, 110, 50, 0.85)",
     "size": 4,
     "still": true
    }
   }
  },
  "pl-8-17": {
   "effects": {
    "swarm": {
     "n": 260,
     "color": "rgba(40, 30, 20, 0.6)",
     "size": 1.5
    }
   }
  },
  "pl-8-22": {
   "effects": {
    "swarm": false,
    "smoke": [
     {
      "x": 900,
      "y": 160
     },
     {
      "x": 980,
      "y": 200
     }
    ]
   }
  },
  "pl-9-6": {
   "waterTint": null,
   "effects": {
    "smoke": false
   }
  },
  "pl-9-23": {
   "effects": {
    "smoke": [
     {
      "x": 900,
      "y": 120
     },
     {
      "x": 960,
      "y": 150
     },
     {
      "x": 1000,
      "y": 180
     }
    ]
   }
  },
  "pl-10-13": {
   "effects": {
    "smoke": false,
    "swarm": {
     "n": 300,
     "color": "rgba(110, 80, 30, 0.7)",
     "size": 3
    }
   }
  },
  "pl-10-21": {
   "effects": {
    "swarm": false
   }
  },
  "pl-10-22": {
   "effects": {
    "darkness": {
     "lightAt": {
      "x": 340,
      "y": 250,
      "r": 260
     }
    }
   }
  },
  "pl-12-13": {
   "props": {
    "id": "h1",
    "kind": "stonehouse",
    "x": 340,
    "y": 200,
    "lit": true,
    "color": "#a8543c"
   }
  },
  "pl-12-29": {
   "effects": {
    "dim": 0.4
   }
  },
  "pl-12-31": {
   "effects": {
    "dim": false
   },
   "light": "evening"
  },
  "pl-12-37": {
   "add": [
    {
     "id": "walker0",
     "kind": "person",
     "figure": "woman",
     "x": 600,
     "y": 480,
     "carry": "sack"
    },
    {
     "id": "walker1",
     "kind": "person",
     "figure": "man",
     "x": 650,
     "y": 500,
     "carry": "sack"
    },
    {
     "id": "walker2",
     "kind": "person",
     "figure": "woman",
     "x": 700,
     "y": 520,
     "carry": "sack"
    },
    {
     "id": "walker3",
     "kind": "person",
     "figure": "man",
     "x": 750,
     "y": 480,
     "carry": "sack"
    },
    {
     "id": "walker4",
     "kind": "person",
     "figure": "woman",
     "x": 800,
     "y": 500,
     "carry": "sack"
    },
    {
     "id": "walker5",
     "kind": "person",
     "figure": "man",
     "x": 850,
     "y": 520,
     "carry": "sack"
    }
   ]
  }
 },
 "lineSounds": {
  "pl-9-23": "land_rising",
  "pl-10-13": "soft_wind_over_waters",
  "pl-12-30": "soft_wind_over_waters"
 },
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.15
   ]
  ]
 },
 "intro": [
  "You are a Hebrew child in Goshen. Fetch water, bring in the herds, gather herbs and bake bread, and watch what happens to Egypt."
 ]
};
