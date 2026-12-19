// Chapter set for 54-the-wall. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "54-the-wall",
 "player": "child",
 "spots": {
  "rider": {
   "x": 700,
   "y": 400
  },
  "wall": {
   "x": 300,
   "y": 280
  },
  "trumpeter": {
   "x": 540,
   "y": 330
  },
  "pulpit": {
   "x": 480,
   "y": 340
  }
 },
 "scenes": {
  "wl-night": {
   "mode": "land",
   "biome": "city",
   "light": "night",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 240,
     "w": 960,
     "fallen": true
    },
    {
     "id": "gate",
     "kind": "gate",
     "x": 760,
     "y": 260
    }
   ],
   "actors": [
    {
     "id": "traveller",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 460
    }
   ]
  },
  "wl-build": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 250,
     "w": 960,
     "h": 40
    },
    {
     "id": "mortar",
     "kind": "pit",
     "x": 260,
     "y": 430,
     "r": 26
    }
   ],
   "actors": [
    {
     "id": "b0",
     "kind": "person",
     "figure": "man",
     "x": 120,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b1",
     "kind": "person",
     "figure": "woman",
     "x": 205,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b2",
     "kind": "person",
     "figure": "child",
     "x": 290,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b3",
     "kind": "person",
     "figure": "man",
     "x": 375,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b4",
     "kind": "person",
     "figure": "woman",
     "x": 460,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b5",
     "kind": "person",
     "figure": "child",
     "x": 545,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b6",
     "kind": "person",
     "figure": "man",
     "x": 630,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b7",
     "kind": "person",
     "figure": "woman",
     "x": 715,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b8",
     "kind": "person",
     "figure": "child",
     "x": 800,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "nehemiah",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 330
    }
   ]
  },
  "wl-guard": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 250,
     "w": 960,
     "h": 70
    }
   ],
   "actors": [
    {
     "id": "b0",
     "kind": "person",
     "figure": "man",
     "x": 120,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b1",
     "kind": "person",
     "figure": "woman",
     "x": 205,
     "y": 300,
     "carry": "staff"
    },
    {
     "id": "b2",
     "kind": "person",
     "figure": "child",
     "x": 290,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b3",
     "kind": "person",
     "figure": "man",
     "x": 375,
     "y": 300,
     "carry": "staff"
    },
    {
     "id": "b4",
     "kind": "person",
     "figure": "woman",
     "x": 460,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b5",
     "kind": "person",
     "figure": "child",
     "x": 545,
     "y": 300,
     "carry": "staff"
    },
    {
     "id": "b6",
     "kind": "person",
     "figure": "man",
     "x": 630,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "b7",
     "kind": "person",
     "figure": "woman",
     "x": 715,
     "y": 300,
     "carry": "staff"
    },
    {
     "id": "b8",
     "kind": "person",
     "figure": "child",
     "x": 800,
     "y": 300,
     "carry": "stone"
    },
    {
     "id": "nehemiah",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 340
    },
    {
     "id": "trumpeter",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 340,
     "carry": "trumpet"
    }
   ]
  },
  "wl-reading": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "wall",
     "kind": "wall",
     "x": 480,
     "y": 200,
     "w": 960,
     "h": 110,
     "gate": true
    },
    {
     "id": "pulpit",
     "kind": "throne",
     "x": 480,
     "y": 320
    }
   ],
   "actors": [
    {
     "id": "ezra",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 310,
     "carry": "scroll"
    },
    {
     "id": "nehemiah",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 340
    },
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 140,
     "y": 400
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 223,
     "y": 437
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "child",
     "x": 306,
     "y": 474
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "man",
     "x": 389,
     "y": 511
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "woman",
     "x": 472,
     "y": 408
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "child",
     "x": 555,
     "y": 445
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 638,
     "y": 482
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 721,
     "y": 519
    },
    {
     "id": "c8",
     "kind": "person",
     "figure": "child",
     "x": 804,
     "y": 416
    },
    {
     "id": "c9",
     "kind": "person",
     "figure": "man",
     "x": 187,
     "y": 453
    },
    {
     "id": "c10",
     "kind": "person",
     "figure": "woman",
     "x": 270,
     "y": 490
    },
    {
     "id": "c11",
     "kind": "person",
     "figure": "child",
     "x": 353,
     "y": 527
    },
    {
     "id": "c12",
     "kind": "person",
     "figure": "man",
     "x": 436,
     "y": 424
    },
    {
     "id": "c13",
     "kind": "person",
     "figure": "woman",
     "x": 519,
     "y": 461
    },
    {
     "id": "c14",
     "kind": "person",
     "figure": "child",
     "x": 602,
     "y": 498
    },
    {
     "id": "c15",
     "kind": "person",
     "figure": "man",
     "x": 685,
     "y": 535
    }
   ]
  }
 },
 "cues": {
  "wl-1-4": {
   "effects": {
    "dim": 0.1
   }
  },
  "wl-2-12": {
   "effects": {
    "dim": false
   },
   "props": {
    "id": "rider",
    "kind": "beast",
    "beast": "donkey",
    "x": 760,
    "y": 420,
    "rider": true
   }
  },
  "wl-2-14": {
   "props": {
    "id": "rider",
    "kind": "beast",
    "beast": "donkey",
    "x": 160,
    "y": 340,
    "rider": true
   }
  },
  "wl-3-1": {
   "props": {
    "id": "wall",
    "kind": "wall",
    "x": 480,
    "y": 250,
    "w": 960,
    "h": 60
   }
  },
  "wl-4-6": {
   "props": {
    "id": "wall",
    "kind": "wall",
    "x": 480,
    "y": 250,
    "w": 960,
    "h": 75
   }
  },
  "wl-6-15": {
   "props": {
    "id": "wall",
    "kind": "wall",
    "x": 480,
    "y": 250,
    "w": 960,
    "h": 120,
    "gate": true
   }
  },
  "wl-8-5": {
   "set": {
    "c0": {
     "y": 430
    },
    "c1": {
     "y": 467
    },
    "c2": {
     "y": 504
    },
    "c3": {
     "y": 541
    },
    "c4": {
     "y": 458
    },
    "c5": {
     "y": 495
    },
    "c6": {
     "y": 532
    },
    "c7": {
     "y": 449
    },
    "c8": {
     "y": 486
    },
    "c9": {
     "y": 523
    },
    "c10": {
     "y": 440
    },
    "c11": {
     "y": 477
    },
    "c12": {
     "y": 514
    },
    "c13": {
     "y": 431
    },
    "c14": {
     "y": 468
    },
    "c15": {
     "y": 505
    }
   }
  },
  "wl-8-6": {
   "set": {
    "c0": {
     "pose": "lying"
    },
    "c1": {
     "pose": "lying"
    },
    "c2": {
     "pose": "lying"
    },
    "c3": {
     "pose": "lying"
    },
    "c4": {
     "pose": "lying"
    },
    "c5": {
     "pose": "lying"
    },
    "c6": {
     "pose": "lying"
    },
    "c7": {
     "pose": "lying"
    },
    "c8": {
     "pose": "lying"
    },
    "c9": {
     "pose": "lying"
    },
    "c10": {
     "pose": "lying"
    },
    "c11": {
     "pose": "lying"
    },
    "c12": {
     "pose": "lying"
    },
    "c13": {
     "pose": "lying"
    },
    "c14": {
     "pose": "lying"
    },
    "c15": {
     "pose": "lying"
    }
   }
  },
  "wl-8-8": {
   "set": {
    "c0": {
     "pose": null
    },
    "c1": {
     "pose": null
    },
    "c2": {
     "pose": null
    },
    "c3": {
     "pose": null
    },
    "c4": {
     "pose": null
    },
    "c5": {
     "pose": null
    },
    "c6": {
     "pose": null
    },
    "c7": {
     "pose": null
    },
    "c8": {
     "pose": null
    },
    "c9": {
     "pose": null
    },
    "c10": {
     "pose": null
    },
    "c11": {
     "pose": null
    },
    "c12": {
     "pose": null
    },
    "c13": {
     "pose": null
    },
    "c14": {
     "pose": null
    },
    "c15": {
     "pose": null
    }
   }
  }
 },
 "lineSounds": {
  "wl-6-15": "land_rising",
  "wl-8-3": "parchment_turn"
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
  "You live among the broken walls of Jerusalem. Move rubble, carry stones, keep watch, and stand with everyone at the water gate."
 ]
};
