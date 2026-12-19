// Chapter set for 35-the-cave. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "35-the-cave",
 "player": "child",
 "spots": {
  "gate": {
   "x": 480,
   "y": 300
  },
  "arrow": {
   "x": 700,
   "y": 420
  },
  "arrow2": {
   "x": 860,
   "y": 380
  },
  "city": {
   "x": 80,
   "y": 480
  },
  "mouth": {
   "x": 480,
   "y": 330
  }
 },
 "scenes": {
  "cv-court": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 240,
    "y": 500
   },
   "props": [
    {
     "id": "palace",
     "kind": "palace",
     "x": 480,
     "y": 240,
     "w": 400
    },
    {
     "id": "throne",
     "kind": "throne",
     "x": 640,
     "y": 310
    }
   ],
   "actors": [
    {
     "id": "david",
     "kind": "person",
     "figure": "man",
     "x": 420,
     "y": 340,
     "carry": "harp"
    },
    {
     "id": "jonathan",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 340
    },
    {
     "id": "saul",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 300
    }
   ]
  },
  "cv-javelin": {
   "mode": "land",
   "biome": "courtyard",
   "light": "night",
   "player": {
    "x": 240,
    "y": 500
   },
   "props": [
    {
     "id": "throne",
     "kind": "throne",
     "x": 640,
     "y": 310
    },
    {
     "id": "lamp",
     "kind": "lamp",
     "x": 520,
     "y": 380,
     "stand": true
    }
   ],
   "actors": [
    {
     "id": "david",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 380,
     "carry": null
    },
    {
     "id": "saul",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 300
    }
   ]
  },
  "cv-arrows": {
   "mode": "land",
   "biome": "pasture",
   "player": {
    "x": 300,
    "y": 460
   },
   "props": [
    {
     "id": "rock",
     "kind": "rock",
     "x": 820,
     "y": 520,
     "r": 40
    },
    {
     "id": "wall",
     "kind": "wall",
     "x": 120,
     "y": 200,
     "w": 260,
     "h": 80,
     "gate": true
    }
   ],
   "actors": [
    {
     "id": "jonathan",
     "kind": "person",
     "figure": "man",
     "x": 280,
     "y": 420
    }
   ]
  },
  "cv-engedi": {
   "mode": "land",
   "biome": "mountain",
   "light": "night",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "cave",
     "kind": "cave",
     "x": 480,
     "y": 360,
     "w": 420
    }
   ],
   "actors": [
    {
     "id": "david",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 480,
     "carry": null
    },
    {
     "id": "men0",
     "kind": "person",
     "figure": "man",
     "x": 160,
     "y": 540
    },
    {
     "id": "men1",
     "kind": "person",
     "figure": "man",
     "x": 220,
     "y": 540
    },
    {
     "id": "men2",
     "kind": "person",
     "figure": "man",
     "x": 280,
     "y": 540
    },
    {
     "id": "men3",
     "kind": "person",
     "figure": "man",
     "x": 340,
     "y": 540
    },
    {
     "id": "men4",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 540
    }
   ]
  }
 },
 "cues": {
  "cv-18-4": {
   "set": {
    "david": {
     "carry": "staff"
    }
   }
  },
  "cv-18-6": {
   "add": [
    {
     "id": "w0",
     "kind": "person",
     "figure": "woman",
     "x": 300,
     "y": 420,
     "carry": "harp"
    },
    {
     "id": "w1",
     "kind": "person",
     "figure": "woman",
     "x": 370,
     "y": 420,
     "carry": "harp"
    },
    {
     "id": "w2",
     "kind": "person",
     "figure": "woman",
     "x": 440,
     "y": 420,
     "carry": "harp"
    },
    {
     "id": "w3",
     "kind": "person",
     "figure": "woman",
     "x": 510,
     "y": 420,
     "carry": "harp"
    },
    {
     "id": "w4",
     "kind": "person",
     "figure": "woman",
     "x": 580,
     "y": 420,
     "carry": "harp"
    }
   ]
  },
  "cv-18-8": {
   "set": {
    "saul": {
     "x": 660,
     "y": 290
    }
   },
   "effects": {
    "dim": 0.15
   }
  },
  "cv-19-10": {
   "set": {
    "david": {
     "x": 200,
     "y": 420
    }
   }
  },
  "cv-19-11": {
   "remove": [
    "david"
   ]
  },
  "cv-20-35": {
   "props": {
    "id": "arrowA",
    "kind": "stones",
    "x": 700,
    "y": 430,
    "n": 1
   }
  },
  "cv-20-38": {
   "props": {
    "id": "arrowB",
    "kind": "stones",
    "x": 860,
    "y": 390,
    "n": 1
   }
  },
  "cv-20-40": {
   "add": {
    "id": "david",
    "kind": "person",
    "figure": "man",
    "x": 820,
    "y": 500
   }
  },
  "cv-24-3": {
   "add": {
    "id": "saul",
    "kind": "person",
    "figure": "man",
    "x": 480,
    "y": 340
   },
   "light": "evening"
  },
  "cv-24-7": {
   "set": {
    "saul": {
     "x": 900,
     "y": 420
    }
   }
  },
  "cv-24-16": {
   "set": {
    "david": {
     "x": 480,
     "y": 380
    }
   }
  }
 },
 "lineSounds": {
  "cv-19-10": "flaming_sword_whoosh"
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
  "You serve the young harpist at King Saul's court. Tune his strings, run where you are sent, and follow him when he has to flee."
 ]
};
