// Chapter set for 18-the-sea. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "18-the-sea",
 "player": "child",
 "spots": {
  "coffin": {
   "x": 620,
   "y": 460
  },
  "rise": {
   "x": 860,
   "y": 500
  },
  "far-shore": {
   "x": 480,
   "y": 60
  }
 },
 "scenes": {
  "se-way": {
   "mode": "land",
   "biome": "desert",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "coffin",
     "kind": "arkchest",
     "x": 620,
     "y": 470
    }
   ],
   "actors": [
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 120,
     "y": 400,
     "carry": "sack"
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 203,
     "y": 437,
     "carry": null
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "child",
     "x": 286,
     "y": 474,
     "carry": "jar"
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 369,
     "y": 511,
     "carry": "wood"
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "woman",
     "x": 452,
     "y": 548,
     "carry": "sack"
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "child",
     "x": 535,
     "y": 425,
     "carry": null
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 618,
     "y": 462,
     "carry": "jar"
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 701,
     "y": 499,
     "carry": "wood"
    },
    {
     "id": "c8",
     "kind": "person",
     "figure": "child",
     "x": 784,
     "y": 536,
     "carry": "sack"
    },
    {
     "id": "c9",
     "kind": "person",
     "figure": "man",
     "x": 147,
     "y": 413,
     "carry": null
    },
    {
     "id": "c10",
     "kind": "person",
     "figure": "woman",
     "x": 230,
     "y": 450,
     "carry": "jar"
    },
    {
     "id": "c11",
     "kind": "person",
     "figure": "child",
     "x": 313,
     "y": 487,
     "carry": "wood"
    },
    {
     "id": "c12",
     "kind": "person",
     "figure": "man",
     "x": 396,
     "y": 524,
     "carry": "sack"
    },
    {
     "id": "c13",
     "kind": "person",
     "figure": "woman",
     "x": 479,
     "y": 401,
     "carry": null
    },
    {
     "id": "moses",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 360,
     "carry": "staff"
    }
   ],
   "herd": [
    [
     "goat",
     4
    ],
    [
     "lamb",
     4
    ],
    [
     "cow",
     2
    ]
   ],
   "herdArea": {
    "x": 120,
    "y": 420,
    "w": 300,
    "h": 140
   },
   "effects": {
    "pillar": {
     "x": 700
    }
   }
  },
  "se-chase": {
   "mode": "land",
   "biome": "shore",
   "shoreY": 260,
   "player": {
    "x": 400,
    "y": 520
   },
   "props": [
    {
     "id": "tent",
     "kind": "tent",
     "x": 200,
     "y": 330
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 620,
     "y": 340
    }
   ],
   "actors": [
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 120,
     "y": 400,
     "carry": "sack"
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 203,
     "y": 437,
     "carry": null
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "child",
     "x": 286,
     "y": 474,
     "carry": "jar"
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 369,
     "y": 511,
     "carry": "wood"
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "woman",
     "x": 452,
     "y": 548,
     "carry": "sack"
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "child",
     "x": 535,
     "y": 425,
     "carry": null
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 618,
     "y": 462,
     "carry": "jar"
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 701,
     "y": 499,
     "carry": "wood"
    },
    {
     "id": "c8",
     "kind": "person",
     "figure": "child",
     "x": 784,
     "y": 536,
     "carry": "sack"
    },
    {
     "id": "c9",
     "kind": "person",
     "figure": "man",
     "x": 147,
     "y": 413,
     "carry": null
    },
    {
     "id": "c10",
     "kind": "person",
     "figure": "woman",
     "x": 230,
     "y": 450,
     "carry": "jar"
    },
    {
     "id": "c11",
     "kind": "person",
     "figure": "child",
     "x": 313,
     "y": 487,
     "carry": "wood"
    },
    {
     "id": "c12",
     "kind": "person",
     "figure": "man",
     "x": 396,
     "y": 524,
     "carry": "sack"
    },
    {
     "id": "c13",
     "kind": "person",
     "figure": "woman",
     "x": 479,
     "y": 401,
     "carry": null
    },
    {
     "id": "moses",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 300,
     "carry": "staff"
    }
   ],
   "effects": {
    "pillar": {
     "x": 480
    }
   }
  },
  "se-cross": {
   "mode": "land",
   "biome": "shore",
   "shoreY": 260,
   "light": "night",
   "player": {
    "x": 480,
    "y": 520
   },
   "actors": [
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 120,
     "y": 400,
     "carry": "sack"
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 203,
     "y": 437,
     "carry": null
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "child",
     "x": 286,
     "y": 474,
     "carry": "jar"
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 369,
     "y": 511,
     "carry": "wood"
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "woman",
     "x": 452,
     "y": 548,
     "carry": "sack"
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "child",
     "x": 535,
     "y": 425,
     "carry": null
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 618,
     "y": 462,
     "carry": "jar"
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 701,
     "y": 499,
     "carry": "wood"
    },
    {
     "id": "c8",
     "kind": "person",
     "figure": "child",
     "x": 784,
     "y": 536,
     "carry": "sack"
    },
    {
     "id": "c9",
     "kind": "person",
     "figure": "man",
     "x": 147,
     "y": 413,
     "carry": null
    },
    {
     "id": "c10",
     "kind": "person",
     "figure": "woman",
     "x": 230,
     "y": 450,
     "carry": "jar"
    },
    {
     "id": "c11",
     "kind": "person",
     "figure": "child",
     "x": 313,
     "y": 487,
     "carry": "wood"
    },
    {
     "id": "c12",
     "kind": "person",
     "figure": "man",
     "x": 396,
     "y": 524,
     "carry": "sack"
    },
    {
     "id": "c13",
     "kind": "person",
     "figure": "woman",
     "x": 479,
     "y": 401,
     "carry": null
    },
    {
     "id": "moses",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 290,
     "carry": "staff"
    }
   ],
   "effects": {
    "pillar": {
     "x": 840,
     "kind": "fire"
    }
   }
  },
  "se-song": {
   "mode": "land",
   "biome": "shore",
   "shoreY": 220,
   "player": {
    "x": 300,
    "y": 470
   },
   "actors": [
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 120,
     "y": 400,
     "carry": "sack"
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 203,
     "y": 437,
     "carry": null
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "child",
     "x": 286,
     "y": 474,
     "carry": "jar"
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 369,
     "y": 511,
     "carry": "wood"
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "woman",
     "x": 452,
     "y": 548,
     "carry": "sack"
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "child",
     "x": 535,
     "y": 425,
     "carry": null
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 618,
     "y": 462,
     "carry": "jar"
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 701,
     "y": 499,
     "carry": "wood"
    },
    {
     "id": "c8",
     "kind": "person",
     "figure": "child",
     "x": 784,
     "y": 536,
     "carry": "sack"
    },
    {
     "id": "c9",
     "kind": "person",
     "figure": "man",
     "x": 147,
     "y": 413,
     "carry": null
    },
    {
     "id": "c10",
     "kind": "person",
     "figure": "woman",
     "x": 230,
     "y": 450,
     "carry": "jar"
    },
    {
     "id": "c11",
     "kind": "person",
     "figure": "child",
     "x": 313,
     "y": 487,
     "carry": "wood"
    },
    {
     "id": "c12",
     "kind": "person",
     "figure": "man",
     "x": 396,
     "y": 524,
     "carry": "sack"
    },
    {
     "id": "c13",
     "kind": "person",
     "figure": "woman",
     "x": 479,
     "y": 401,
     "carry": null
    },
    {
     "id": "miriam",
     "kind": "person",
     "figure": "woman",
     "x": 640,
     "y": 380,
     "carry": "harp"
    },
    {
     "id": "moses",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 300,
     "carry": "staff"
    },
    {
     "id": "dancer0",
     "kind": "person",
     "figure": "woman",
     "x": 600,
     "y": 420
    },
    {
     "id": "dancer1",
     "kind": "person",
     "figure": "woman",
     "x": 640,
     "y": 440
    },
    {
     "id": "dancer2",
     "kind": "person",
     "figure": "woman",
     "x": 680,
     "y": 420
    },
    {
     "id": "dancer3",
     "kind": "person",
     "figure": "woman",
     "x": 720,
     "y": 440
    }
   ]
  }
 },
 "cues": {
  "se-14-10": {
   "props": [
    {
     "id": "ch0",
     "kind": "beast",
     "beast": "horse",
     "x": 900,
     "y": 560
    },
    {
     "id": "ch1",
     "kind": "beast",
     "beast": "horse",
     "x": 915,
     "y": 552
    },
    {
     "id": "ch2",
     "kind": "beast",
     "beast": "horse",
     "x": 930,
     "y": 544
    }
   ]
  },
  "se-14-19": {
   "effects": {
    "pillar": {
     "x": 840,
     "kind": "fire"
    }
   }
  },
  "se-14-21": {
   "effects": {
    "parted": {
     "x": 480,
     "w": 150,
     "top": 0,
     "bottom": 262
    }
   },
   "wind": true
  },
  "se-14-22": {
   "set": {
    "c0": {
     "x": 440,
     "y": 60
    },
    "c2": {
     "x": 490,
     "y": 140
    },
    "c4": {
     "x": 440,
     "y": 220
    },
    "c6": {
     "x": 490,
     "y": 100
    },
    "c8": {
     "x": 440,
     "y": 180
    },
    "c10": {
     "x": 490,
     "y": 60
    },
    "c12": {
     "x": 440,
     "y": 140
    }
   }
  },
  "se-walk": {
   "wind": false
  },
  "se-14-26": {
   "effects": {
    "parted": false,
    "dim": 0.15
   }
  },
  "se-14-29": {
   "effects": {
    "dim": false
   },
   "light": "evening"
  }
 },
 "lineSounds": {
  "se-14-21": "soft_wind_over_waters",
  "se-14-26": "soft_water_creatures"
 },
 "loops": {
  "land": [
   [
    "soft_water_creatures",
    0.15
   ]
  ]
 },
 "intro": [
  "You are a child in the great crowd that has just left Egypt. Herd the goats, keep hold of your family, and follow the pillar."
 ]
};
