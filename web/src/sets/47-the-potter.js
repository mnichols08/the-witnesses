// Chapter set for 47-the-potter. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "47-the-potter",
 "player": "child",
 "spots": {
  "wheel": {
   "x": 560,
   "y": 380
  },
  "pit": {
   "x": 480,
   "y": 380
  }
 },
 "scenes": {
  "po-wheel": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "wheel",
     "kind": "wheel",
     "x": 560,
     "y": 380
    },
    {
     "id": "kiln",
     "kind": "kiln",
     "x": 720,
     "y": 360
    },
    {
     "id": "jars",
     "kind": "jars",
     "x": 700,
     "y": 440,
     "n": 5
    }
   ],
   "actors": [
    {
     "id": "jeremiah",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 330
    },
    {
     "id": "baruch",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 340,
     "carry": "scroll"
    },
    {
     "id": "potter",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 370
    }
   ]
  },
  "po-roll": {
   "mode": "land",
   "biome": "courtyard",
   "light": "evening",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "desk",
     "kind": "desk",
     "x": 300,
     "y": 420
    },
    {
     "id": "hearth",
     "kind": "hearth",
     "x": 640,
     "y": 380
    },
    {
     "id": "throne",
     "kind": "throne",
     "x": 720,
     "y": 320
    }
   ],
   "actors": [
    {
     "id": "baruch",
     "kind": "person",
     "figure": "man",
     "x": 320,
     "y": 400,
     "carry": "scroll"
    },
    {
     "id": "king",
     "kind": "person",
     "figure": "man",
     "x": 720,
     "y": 330
    },
    {
     "id": "pr0",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 300
    },
    {
     "id": "pr1",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 300
    },
    {
     "id": "pr2",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 300
    }
   ]
  },
  "po-again": {
   "mode": "land",
   "biome": "courtyard",
   "light": "night",
   "player": {
    "x": 300,
    "y": 480
   },
   "props": [
    {
     "id": "desk",
     "kind": "desk",
     "x": 480,
     "y": 420,
     "scrolls": 3
    },
    {
     "id": "lamp",
     "kind": "lamp",
     "x": 400,
     "y": 420
    }
   ],
   "actors": [
    {
     "id": "baruch",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 400,
     "carry": "scroll"
    },
    {
     "id": "jeremiah",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 400
    }
   ]
  },
  "po-dungeon": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "pit",
     "kind": "pit",
     "x": 480,
     "y": 400,
     "r": 50
    },
    {
     "id": "prison",
     "kind": "prison",
     "x": 760,
     "y": 300
    }
   ],
   "actors": [
    {
     "id": "pri0",
     "kind": "person",
     "figure": "man",
     "x": 580,
     "y": 420
    },
    {
     "id": "pri1",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 420
    },
    {
     "id": "pri2",
     "kind": "person",
     "figure": "man",
     "x": 660,
     "y": 420
    }
   ]
  }
 },
 "cues": {
  "po-18-4": {
   "props": {
    "id": "wheel",
    "kind": "wheel",
    "x": 560,
    "y": 380,
    "marred": true
   }
  },
  "po-18-6": {
   "props": {
    "id": "wheel",
    "kind": "wheel",
    "x": 560,
    "y": 380,
    "marred": false
   }
  },
  "po-36-21": {
   "add": {
    "id": "jehudi",
    "kind": "person",
    "figure": "man",
    "x": 600,
    "y": 380,
    "carry": "scroll"
   }
  },
  "po-36-23": {
   "set": {
    "jehudi": {
     "carry": null
    }
   },
   "effects": {
    "smoke": {
     "x": 640,
     "y": 340
    }
   }
  },
  "po-38-6": {
   "effects": {
    "dim": 0.15
   }
  },
  "po-38-10": {
   "add": {
    "id": "ebedmelech",
    "kind": "person",
    "figure": "man",
    "x": 760,
    "y": 470
   }
  },
  "po-38-12": {
   "set": {
    "ebedmelech": {
     "x": 520,
     "y": 400
    }
   }
  },
  "po-38-13": {
   "effects": {
    "dim": false
   },
   "add": {
    "id": "jeremiah",
    "kind": "person",
    "figure": "man",
    "x": 440,
    "y": 380
   }
  }
 },
 "lineSounds": {
  "po-36-23": "flaming_sword_whoosh",
  "po-36-4": "parchment_turn"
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
  "You grind ink and trim pens for Baruch, the scribe of the prophet Jeremiah. Carry clay, copy lines, and run when you are sent."
 ]
};
