// Chapter set for 22-the-spies. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "22-the-spies",
 "player": "child",
 "spots": {
  "road": {
   "x": 880,
   "y": 470
  },
  "grapes": {
   "x": 760,
   "y": 440
  },
  "herd": {
   "x": 200,
   "y": 470
  }
 },
 "scenes": {
  "sp-sent": {
   "mode": "land",
   "biome": "desert",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "tab",
     "kind": "tabernacle",
     "x": 480,
     "y": 200,
     "stage": 3,
     "cloud": true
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
     "id": "spy0",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 300
    },
    {
     "id": "spy1",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 300
    },
    {
     "id": "spy2",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 300
    },
    {
     "id": "spy3",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 300
    },
    {
     "id": "spy4",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 300
    },
    {
     "id": "spy5",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 300
    },
    {
     "id": "spy6",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 330
    },
    {
     "id": "spy7",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 330
    },
    {
     "id": "spy8",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 330
    },
    {
     "id": "spy9",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 330
    },
    {
     "id": "spy10",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 330
    },
    {
     "id": "spy11",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 330
    },
    {
     "id": "moses",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 260,
     "carry": "staff"
    }
   ],
   "herd": [
    [
     "goat",
     4
    ]
   ],
   "herdArea": {
    "x": 80,
    "y": 440,
    "w": 200,
    "h": 100
   }
  },
  "sp-back": {
   "mode": "land",
   "biome": "desert",
   "player": {
    "x": 300,
    "y": 520
   },
   "props": [
    {
     "id": "tab",
     "kind": "tabernacle",
     "x": 480,
     "y": 200,
     "stage": 3,
     "cloud": true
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
     "y": 260,
     "carry": "staff"
    }
   ]
  },
  "sp-night": {
   "mode": "land",
   "biome": "desert",
   "light": "night",
   "player": {
    "x": 200,
    "y": 470
   },
   "props": [
    {
     "id": "tab",
     "kind": "tabernacle",
     "x": 480,
     "y": 200,
     "stage": 3,
     "cloud": true
    },
    {
     "id": "tent",
     "kind": "tent",
     "x": 200,
     "y": 420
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
     "y": 260,
     "carry": "staff"
    },
    {
     "id": "joshua",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 330
    },
    {
     "id": "caleb",
     "kind": "person",
     "figure": "man",
     "x": 680,
     "y": 340
    }
   ]
  },
  "sp-forty": {
   "mode": "land",
   "biome": "desert",
   "player": {
    "x": 480,
    "y": 380
   },
   "props": [
    {
     "id": "tab",
     "kind": "tabernacle",
     "x": 480,
     "y": 200,
     "stage": 3,
     "cloud": true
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
     "y": 260,
     "carry": "staff"
    }
   ],
   "herd": [
    [
     "goat",
     5
    ]
   ],
   "herdArea": {
    "x": 100,
    "y": 420,
    "w": 220,
    "h": 120
   }
  }
 },
 "cues": {
  "sp-13-17": {
   "set": {
    "spy0": {
     "x": 900,
     "y": 440
    },
    "spy1": {
     "x": 910,
     "y": 446
    },
    "spy2": {
     "x": 920,
     "y": 452
    },
    "spy3": {
     "x": 900,
     "y": 458
    },
    "spy4": {
     "x": 910,
     "y": 464
    },
    "spy5": {
     "x": 920,
     "y": 470
    },
    "spy6": {
     "x": 900,
     "y": 476
    },
    "spy7": {
     "x": 910,
     "y": 482
    },
    "spy8": {
     "x": 920,
     "y": 488
    },
    "spy9": {
     "x": 900,
     "y": 494
    },
    "spy10": {
     "x": 910,
     "y": 500
    },
    "spy11": {
     "x": 920,
     "y": 506
    }
   }
  },
  "sp-13-21": {
   "remove": [
    "spy0",
    "spy1",
    "spy2",
    "spy3",
    "spy4",
    "spy5",
    "spy6",
    "spy7",
    "spy8",
    "spy9",
    "spy10",
    "spy11"
   ]
  },
  "sp-13-25": {
   "add": [
    {
     "id": "carrier1",
     "kind": "person",
     "figure": "man",
     "x": 740,
     "y": 430
    },
    {
     "id": "carrier2",
     "kind": "person",
     "figure": "man",
     "x": 790,
     "y": 440
    }
   ],
   "props": {
    "id": "grapes",
    "kind": "jars",
    "x": 765,
    "y": 410,
    "n": 1
   }
  },
  "sp-14-10": {
   "effects": {
    "presence": {
     "x": 480,
     "y": 150,
     "r": 110
    }
   }
  },
  "sp-grow": {
   "light": "evening"
  }
 },
 "lineSounds": {
  "sp-14-1": "soft_wind_over_waters",
  "sp-14-10": "celestial_appearance"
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
  "You are a small child in the camp in the wilderness of Paran. Herd the goats, count the days, and listen to what the twelve men bring back."
 ]
};
