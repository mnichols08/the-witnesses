// Chapter set for 38-the-temple. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "38-the-temple",
 "player": "child",
 "spots": {
  "quarry": {
   "x": 700,
   "y": 450
  },
  "altar": {
   "x": 480,
   "y": 380
  },
  "camels": {
   "x": 820,
   "y": 480
  }
 },
 "scenes": {
  "tp-judgment": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "palace",
     "kind": "palace",
     "x": 560,
     "y": 220,
     "w": 420
    },
    {
     "id": "throne",
     "kind": "throne",
     "x": 560,
     "y": 320
    },
    {
     "id": "blocks",
     "kind": "stones",
     "x": 220,
     "y": 460,
     "n": 5
    }
   ],
   "actors": [
    {
     "id": "solomon",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 330
    },
    {
     "id": "g0",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 380
    },
    {
     "id": "g1",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 380
    }
   ]
  },
  "tp-quarry": {
   "mode": "land",
   "biome": "mountain",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "temple",
     "kind": "temple",
     "w": 340,
     "x": 400,
     "y": 240,
     "stage": 1
    },
    {
     "id": "blocks",
     "kind": "stones",
     "x": 700,
     "y": 460,
     "n": 10
    },
    {
     "id": "cedar",
     "kind": "timber",
     "x": 800,
     "y": 380
    }
   ],
   "actors": [
    {
     "id": "mason0",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 420,
     "carry": "stone"
    },
    {
     "id": "mason1",
     "kind": "person",
     "figure": "man",
     "x": 670,
     "y": 420,
     "carry": "stone"
    },
    {
     "id": "mason2",
     "kind": "person",
     "figure": "man",
     "x": 740,
     "y": 420,
     "carry": "stone"
    },
    {
     "id": "mason3",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 470,
     "carry": "stone"
    },
    {
     "id": "mason4",
     "kind": "person",
     "figure": "man",
     "x": 670,
     "y": 470,
     "carry": "stone"
    },
    {
     "id": "mason5",
     "kind": "person",
     "figure": "man",
     "x": 740,
     "y": 470,
     "carry": "stone"
    }
   ]
  },
  "tp-dedication": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 300,
    "y": 540
   },
   "props": [
    {
     "id": "temple",
     "kind": "temple",
     "w": 340,
     "x": 480,
     "y": 250,
     "stage": 3,
     "gold": true
    },
    {
     "id": "altar",
     "kind": "altar",
     "x": 480,
     "y": 360
    }
   ],
   "actors": [
    {
     "id": "solomon",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 370
    },
    {
     "id": "pr0",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 290
    },
    {
     "id": "pr1",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 290
    },
    {
     "id": "pr2",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 290
    },
    {
     "id": "pr3",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 290
    },
    {
     "id": "pr4",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 290
    },
    {
     "id": "c0",
     "kind": "person",
     "figure": "man",
     "x": 160,
     "y": 440
    },
    {
     "id": "c1",
     "kind": "person",
     "figure": "woman",
     "x": 243,
     "y": 471
    },
    {
     "id": "c2",
     "kind": "person",
     "figure": "man",
     "x": 326,
     "y": 502
    },
    {
     "id": "c3",
     "kind": "person",
     "figure": "woman",
     "x": 409,
     "y": 533
    },
    {
     "id": "c4",
     "kind": "person",
     "figure": "man",
     "x": 492,
     "y": 464
    },
    {
     "id": "c5",
     "kind": "person",
     "figure": "woman",
     "x": 575,
     "y": 495
    },
    {
     "id": "c6",
     "kind": "person",
     "figure": "man",
     "x": 658,
     "y": 526
    },
    {
     "id": "c7",
     "kind": "person",
     "figure": "woman",
     "x": 741,
     "y": 457
    },
    {
     "id": "c8",
     "kind": "person",
     "figure": "man",
     "x": 824,
     "y": 488
    },
    {
     "id": "c9",
     "kind": "person",
     "figure": "woman",
     "x": 227,
     "y": 519
    },
    {
     "id": "c10",
     "kind": "person",
     "figure": "man",
     "x": 310,
     "y": 450
    },
    {
     "id": "c11",
     "kind": "person",
     "figure": "woman",
     "x": 393,
     "y": 481
    }
   ]
  },
  "tp-sheba": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "temple",
     "kind": "temple",
     "w": 340,
     "x": 380,
     "y": 250,
     "stage": 3,
     "gold": true
    }
   ],
   "actors": [
    {
     "id": "solomon",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 330
    }
   ]
  }
 },
 "cues": {
  "tp-court": {
   "remove": [
    "g0",
    "g1"
   ],
   "add": [
    {
     "id": "w1",
     "kind": "person",
     "figure": "woman",
     "x": 500,
     "y": 400,
     "carry": "lamb"
    },
    {
     "id": "w2",
     "kind": "person",
     "figure": "woman",
     "x": 620,
     "y": 400
    }
   ]
  },
  "tp-3-27": {
   "set": {
    "w1": {
     "carry": null
    },
    "w2": {
     "carry": "lamb"
    }
   }
  },
  "tp-6-7": {
   "props": {
    "id": "temple",
    "kind": "temple",
    "w": 340,
    "x": 400,
    "y": 240,
    "stage": 2
   }
  },
  "tp-8-10": {
   "props": {
    "id": "temple",
    "kind": "temple",
    "w": 340,
    "x": 480,
    "y": 250,
    "stage": 3,
    "gold": true,
    "glory": true
   },
   "effects": {
    "mountainCloud": {
     "x": 480,
     "y": 100
    }
   }
  },
  "tp-8-11": {
   "set": {
    "pr0": {
     "y": 340
    },
    "pr1": {
     "y": 340
    },
    "pr2": {
     "y": 340
    },
    "pr3": {
     "y": 340
    },
    "pr4": {
     "y": 340
    }
   }
  },
  "tp-10-1": {
   "props": [
    {
     "id": "cam0",
     "kind": "beast",
     "beast": "camel",
     "x": 640,
     "y": 470,
     "load": "#c9a24c"
    },
    {
     "id": "cam1",
     "kind": "beast",
     "beast": "camel",
     "x": 700,
     "y": 490,
     "load": "#c9a24c"
    },
    {
     "id": "cam2",
     "kind": "beast",
     "beast": "camel",
     "x": 760,
     "y": 470,
     "load": "#c9a24c"
    },
    {
     "id": "cam3",
     "kind": "beast",
     "beast": "camel",
     "x": 820,
     "y": 490,
     "load": "#c9a24c"
    },
    {
     "id": "cam4",
     "kind": "beast",
     "beast": "camel",
     "x": 880,
     "y": 470,
     "load": "#c9a24c"
    }
   ],
   "add": {
    "id": "queen",
    "kind": "person",
    "figure": "woman",
    "x": 600,
    "y": 430
   }
  },
  "tp-10-4": {
   "set": {
    "queen": {
     "x": 440,
     "y": 340
    }
   }
  }
 },
 "lineSounds": {
  "tp-8-10": "celestial_appearance"
 },
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.12
   ]
  ]
 },
 "intro": [
  "You help a stonemason in King Solomon's Jerusalem. Chip and shape stone, carry cedar, and watch the house of the LORD rise without a sound."
 ]
};
