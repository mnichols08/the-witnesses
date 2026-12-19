// Chapter set for 16-the-brickyards. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "16-the-brickyards",
 "player": "child",
 "spots": {
  "stack": {
   "x": 760,
   "y": 300
  },
  "reeds": {
   "x": 600,
   "y": 430
  },
  "elders": {
   "x": 480,
   "y": 330
  }
 },
 "scenes": {
  "bk-yards": {
   "mode": "land",
   "biome": "plain",
   "player": {
    "x": 300,
    "y": 520
   },
   "river": {
    "y": 570,
    "width": 36
   },
   "props": [
    {
     "id": "pit",
     "kind": "claypit",
     "x": 220,
     "y": 470
    },
    {
     "id": "stack",
     "kind": "bricks",
     "x": 760,
     "y": 300,
     "rows": 3,
     "cols": 8
    },
    {
     "id": "city",
     "kind": "palace",
     "x": 480,
     "y": 150,
     "w": 420
    }
   ],
   "actors": [
    {
     "id": "w0",
     "kind": "person",
     "figure": "woman",
     "x": 200,
     "y": 330,
     "carry": null
    },
    {
     "id": "w1",
     "kind": "person",
     "figure": "man",
     "x": 350,
     "y": 330,
     "carry": "brick"
    },
    {
     "id": "w2",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 330,
     "carry": null
    },
    {
     "id": "w3",
     "kind": "person",
     "figure": "woman",
     "x": 650,
     "y": 330,
     "carry": "brick"
    },
    {
     "id": "w4",
     "kind": "person",
     "figure": "man",
     "x": 200,
     "y": 450,
     "carry": null
    },
    {
     "id": "w5",
     "kind": "person",
     "figure": "man",
     "x": 350,
     "y": 450,
     "carry": "brick"
    },
    {
     "id": "w6",
     "kind": "person",
     "figure": "woman",
     "x": 500,
     "y": 450,
     "carry": null
    },
    {
     "id": "w7",
     "kind": "person",
     "figure": "man",
     "x": 650,
     "y": 450,
     "carry": "brick"
    },
    {
     "id": "master",
     "kind": "person",
     "figure": "man",
     "x": 860,
     "y": 420,
     "carry": "staff"
    }
   ]
  },
  "bk-river": {
   "mode": "land",
   "biome": "riverbank",
   "riverY": 470,
   "player": {
    "x": 200,
    "y": 380
   },
   "props": [
    {
     "id": "reeds1",
     "kind": "bush",
     "x": 520,
     "y": 470
    },
    {
     "id": "reeds2",
     "kind": "bush",
     "x": 680,
     "y": 470
    },
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 200,
     "y": 210
    },
    {
     "id": "palm",
     "kind": "palm",
     "x": 860,
     "y": 320
    }
   ],
   "actors": [
    {
     "id": "mother",
     "kind": "person",
     "figure": "woman",
     "x": 240,
     "y": 260
    },
    {
     "id": "sister",
     "kind": "person",
     "figure": "child",
     "x": 300,
     "y": 280
    }
   ]
  },
  "bk-cry": {
   "mode": "land",
   "biome": "plain",
   "light": "evening",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "pit",
     "kind": "claypit",
     "x": 220,
     "y": 470
    },
    {
     "id": "stack",
     "kind": "bricks",
     "x": 760,
     "y": 300,
     "rows": 4,
     "cols": 8
    }
   ],
   "actors": [
    {
     "id": "w0",
     "kind": "person",
     "figure": "woman",
     "x": 200,
     "y": 330,
     "carry": null
    },
    {
     "id": "w1",
     "kind": "person",
     "figure": "man",
     "x": 350,
     "y": 330,
     "carry": "brick"
    },
    {
     "id": "w2",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 330,
     "carry": null
    },
    {
     "id": "w3",
     "kind": "person",
     "figure": "woman",
     "x": 650,
     "y": 330,
     "carry": "brick"
    },
    {
     "id": "w4",
     "kind": "person",
     "figure": "man",
     "x": 200,
     "y": 450,
     "carry": null
    },
    {
     "id": "w5",
     "kind": "person",
     "figure": "man",
     "x": 350,
     "y": 450,
     "carry": "brick"
    },
    {
     "id": "w6",
     "kind": "person",
     "figure": "woman",
     "x": 500,
     "y": 450,
     "carry": null
    },
    {
     "id": "w7",
     "kind": "person",
     "figure": "man",
     "x": 650,
     "y": 450,
     "carry": "brick"
    }
   ]
  },
  "bk-elders": {
   "mode": "land",
   "biome": "city",
   "light": "evening",
   "player": {
    "x": 480,
    "y": 540
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 200,
     "y": 210
    },
    {
     "id": "house2",
     "kind": "stonehouse",
     "x": 760,
     "y": 200
    },
    {
     "id": "fire",
     "kind": "hearth",
     "x": 480,
     "y": 380
    }
   ],
   "actors": [
    {
     "id": "aaron",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 330
    },
    {
     "id": "moses",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 330,
     "carry": "staff"
    },
    {
     "id": "el0",
     "kind": "person",
     "figure": "man",
     "x": 320,
     "y": 420
    },
    {
     "id": "el1",
     "kind": "person",
     "figure": "man",
     "x": 384,
     "y": 440
    },
    {
     "id": "el2",
     "kind": "person",
     "figure": "man",
     "x": 448,
     "y": 420
    },
    {
     "id": "el3",
     "kind": "person",
     "figure": "man",
     "x": 512,
     "y": 440
    },
    {
     "id": "el4",
     "kind": "person",
     "figure": "man",
     "x": 576,
     "y": 420
    },
    {
     "id": "el5",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 440
    }
   ]
  }
 },
 "cues": {
  "bk-2-3": {
   "props": {
    "id": "basket",
    "kind": "basket",
    "x": 600,
    "y": 490
   },
   "set": {
    "mother": {
     "x": 560,
     "y": 450
    }
   }
  },
  "bk-2-4": {
   "set": {
    "mother": {
     "x": 200,
     "y": 250
    },
    "sister": {
     "x": 760,
     "y": 430
    }
   }
  },
  "bk-2-5": {
   "add": [
    {
     "id": "daughter",
     "kind": "person",
     "figure": "woman",
     "x": 820,
     "y": 440
    },
    {
     "id": "maid1",
     "kind": "person",
     "figure": "woman",
     "x": 880,
     "y": 450
    }
   ]
  },
  "bk-2-6": {
   "set": {
    "daughter": {
     "x": 630,
     "y": 455
    }
   },
   "removeProps": "basket"
  },
  "bk-2-7": {
   "set": {
    "sister": {
     "x": 680,
     "y": 440
    }
   }
  },
  "bk-2-10": {
   "set": {
    "mother": {
     "x": 640,
     "y": 440
    }
   }
  },
  "bk-3-2": {
   "effects": {
    "presence": {
     "x": 480,
     "y": 360,
     "r": 70,
     "color": "255, 190, 110"
    }
   }
  }
 },
 "lineSounds": {
  "bk-3-2": "celestial_appearance",
  "bk-2-6": "soft_water_creatures"
 },
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.15
   ],
   [
    "gentle_river",
    0.2
   ]
  ]
 },
 "intro": [
  "You are a Hebrew child in the brickyards of Goshen. Mix the clay, carry the bricks, and keep your eyes on the river."
 ]
};
