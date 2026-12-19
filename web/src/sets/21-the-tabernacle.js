// Chapter set for 21-the-tabernacle. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "21-the-tabernacle",
 "player": "child",
 "spots": {
  "furnace": {
   "x": 300,
   "y": 400
  },
  "path": {
   "x": 700,
   "y": 260
  },
  "bezaleel": {
   "x": 620,
   "y": 380
  },
  "court": {
   "x": 480,
   "y": 400
  }
 },
 "scenes": {
  "tn-calf": {
   "mode": "land",
   "biome": "mountain",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "sinai",
     "kind": "hilltop",
     "x": 760,
     "y": 230
    },
    {
     "id": "furnace",
     "kind": "kiln",
     "x": 300,
     "y": 380
    },
    {
     "id": "tent",
     "kind": "tent",
     "x": 460,
     "y": 220
    }
   ],
   "actors": [
    {
     "id": "p0",
     "kind": "person",
     "figure": "man",
     "x": 140,
     "y": 400
    },
    {
     "id": "p1",
     "kind": "person",
     "figure": "woman",
     "x": 229,
     "y": 447
    },
    {
     "id": "p2",
     "kind": "person",
     "figure": "child",
     "x": 318,
     "y": 494
    },
    {
     "id": "p3",
     "kind": "person",
     "figure": "man",
     "x": 407,
     "y": 541
    },
    {
     "id": "p4",
     "kind": "person",
     "figure": "woman",
     "x": 496,
     "y": 438
    },
    {
     "id": "p5",
     "kind": "person",
     "figure": "child",
     "x": 585,
     "y": 485
    },
    {
     "id": "p6",
     "kind": "person",
     "figure": "man",
     "x": 674,
     "y": 532
    },
    {
     "id": "p7",
     "kind": "person",
     "figure": "woman",
     "x": 763,
     "y": 429
    },
    {
     "id": "p8",
     "kind": "person",
     "figure": "child",
     "x": 152,
     "y": 476
    },
    {
     "id": "p9",
     "kind": "person",
     "figure": "man",
     "x": 241,
     "y": 523
    },
    {
     "id": "aaron",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 300
    }
   ]
  },
  "tn-again": {
   "mode": "land",
   "biome": "mountain",
   "light": "evening",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "sinai",
     "kind": "hilltop",
     "x": 760,
     "y": 230
    },
    {
     "id": "slab",
     "kind": "rock",
     "x": 560,
     "y": 420,
     "r": 28
    }
   ],
   "actors": [
    {
     "id": "moses",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 410,
     "carry": "staff"
    }
   ]
  },
  "tn-work": {
   "mode": "land",
   "biome": "desert",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "gifts",
     "kind": "offerings",
     "x": 400,
     "y": 380
    },
    {
     "id": "loom",
     "kind": "loom",
     "x": 220,
     "y": 340
    },
    {
     "id": "loom2",
     "kind": "loom",
     "x": 160,
     "y": 380,
     "color": "#a83a3a"
    },
    {
     "id": "wood",
     "kind": "timber",
     "x": 700,
     "y": 420
    },
    {
     "id": "bench",
     "kind": "table",
     "x": 620,
     "y": 400
    }
   ],
   "actors": [
    {
     "id": "p0",
     "kind": "person",
     "figure": "man",
     "x": 140,
     "y": 400
    },
    {
     "id": "p1",
     "kind": "person",
     "figure": "woman",
     "x": 229,
     "y": 447
    },
    {
     "id": "p2",
     "kind": "person",
     "figure": "child",
     "x": 318,
     "y": 494
    },
    {
     "id": "p3",
     "kind": "person",
     "figure": "man",
     "x": 407,
     "y": 541
    },
    {
     "id": "p4",
     "kind": "person",
     "figure": "woman",
     "x": 496,
     "y": 438
    },
    {
     "id": "p5",
     "kind": "person",
     "figure": "child",
     "x": 585,
     "y": 485
    },
    {
     "id": "p6",
     "kind": "person",
     "figure": "man",
     "x": 674,
     "y": 532
    },
    {
     "id": "p7",
     "kind": "person",
     "figure": "woman",
     "x": 763,
     "y": 429
    },
    {
     "id": "p8",
     "kind": "person",
     "figure": "child",
     "x": 152,
     "y": 476
    },
    {
     "id": "p9",
     "kind": "person",
     "figure": "man",
     "x": 241,
     "y": 523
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
     "id": "bezaleel",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 380
    }
   ]
  },
  "tn-glory": {
   "mode": "land",
   "biome": "desert",
   "player": {
    "x": 300,
    "y": 540
   },
   "props": [
    {
     "id": "tab",
     "kind": "tabernacle",
     "x": 480,
     "y": 330,
     "stage": 3
    }
   ],
   "actors": [
    {
     "id": "p0",
     "kind": "person",
     "figure": "man",
     "x": 140,
     "y": 400
    },
    {
     "id": "p1",
     "kind": "person",
     "figure": "woman",
     "x": 229,
     "y": 447
    },
    {
     "id": "p2",
     "kind": "person",
     "figure": "child",
     "x": 318,
     "y": 494
    },
    {
     "id": "p3",
     "kind": "person",
     "figure": "man",
     "x": 407,
     "y": 541
    },
    {
     "id": "p4",
     "kind": "person",
     "figure": "woman",
     "x": 496,
     "y": 438
    },
    {
     "id": "p5",
     "kind": "person",
     "figure": "child",
     "x": 585,
     "y": 485
    },
    {
     "id": "moses",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 390,
     "carry": "staff"
    }
   ]
  }
 },
 "cues": {
  "tn-32-2": {
   "props": {
    "id": "calf",
    "kind": "statue",
    "x": 520,
    "y": 380,
    "h": 40
   }
  },
  "tn-32-5": {
   "props": {
    "id": "altar",
    "kind": "altar",
    "x": 600,
    "y": 400
   },
   "set": {
    "p0": {
     "x": 480,
     "y": 430
    },
    "p1": {
     "x": 520,
     "y": 430
    },
    "p2": {
     "x": 560,
     "y": 430
    },
    "p3": {
     "x": 600,
     "y": 430
    },
    "p4": {
     "x": 640,
     "y": 430
    },
    "p5": {
     "x": 480,
     "y": 460
    },
    "p6": {
     "x": 520,
     "y": 460
    },
    "p7": {
     "x": 560,
     "y": 460
    },
    "p8": {
     "x": 600,
     "y": 460
    },
    "p9": {
     "x": 640,
     "y": 460
    }
   }
  },
  "tn-32-15": {
   "add": {
    "id": "moses",
    "kind": "person",
    "figure": "man",
    "x": 760,
    "y": 120,
    "carry": "scroll"
   }
  },
  "tn-32-19": {
   "set": {
    "moses": {
     "x": 640,
     "y": 300,
     "carry": null
    }
   },
   "props": {
    "id": "shards",
    "kind": "stones",
    "x": 650,
    "y": 320,
    "n": 5
   }
  },
  "tn-32-20": {
   "removeProps": "calf",
   "effects": {
    "smoke": {
     "x": 300,
     "y": 360
    }
   }
  },
  "tn-34-4": {
   "set": {
    "moses": {
     "x": 760,
     "y": 110,
     "carry": "scroll"
    }
   }
  },
  "tn-35-20": {
   "props": {
    "id": "gifts",
    "kind": "offerings",
    "x": 400,
    "y": 380
   }
  },
  "tn-36-5": {
   "props": [
    {
     "id": "gifts2",
     "kind": "offerings",
     "x": 340,
     "y": 410
    },
    {
     "id": "gifts3",
     "kind": "offerings",
     "x": 460,
     "y": 420
    }
   ]
  },
  "tn-40-34": {
   "props": {
    "id": "tab",
    "kind": "tabernacle",
    "x": 480,
    "y": 330,
    "stage": 3,
    "cloud": true
   }
  },
  "tn-40-36": {
   "light": "evening",
   "effects": {
    "pillar": {
     "x": 480,
     "kind": "fire"
    }
   }
  }
 },
 "lineSounds": {
  "tn-32-19": "land_rising",
  "tn-40-34": "celestial_appearance"
 },
 "loops": {
  "land": [
   [
    "soft_wind_over_waters",
    0.12
   ]
  ]
 },
 "intro": [
  "You help the craftsmen in the camp at Sinai. Sort the metals, work the bellows, weave, and carry timber."
 ]
};
