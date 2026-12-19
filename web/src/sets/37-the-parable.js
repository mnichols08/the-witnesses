// Chapter set for 37-the-parable. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "37-the-parable",
 "player": "child",
 "spots": {
  "desk": {
   "x": 560,
   "y": 360
  },
  "gate": {
   "x": 480,
   "y": 300
  }
 },
 "scenes": {
  "pb-letter": {
   "mode": "land",
   "biome": "courtyard",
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
     "id": "table",
     "kind": "desk",
     "x": 560,
     "y": 370,
     "scrolls": 1
    },
    {
     "id": "palace",
     "kind": "palace",
     "x": 560,
     "y": 230,
     "w": 380
    }
   ],
   "actors": [
    {
     "id": "king",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 320
    },
    {
     "id": "scribe",
     "kind": "person",
     "figure": "man",
     "x": 330,
     "y": 400
    }
   ]
  },
  "pb-nathan": {
   "mode": "land",
   "biome": "courtyard",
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
     "id": "throne",
     "kind": "throne",
     "x": 560,
     "y": 300
    }
   ],
   "actors": [
    {
     "id": "king",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 320
    },
    {
     "id": "nathan",
     "kind": "person",
     "figure": "man",
     "x": 680,
     "y": 420
    }
   ]
  },
  "pb-child": {
   "mode": "land",
   "biome": "courtyard",
   "light": "night",
   "player": {
    "x": 200,
    "y": 500
   },
   "props": [
    {
     "id": "lamp",
     "kind": "lamp",
     "x": 520,
     "y": 420
    }
   ],
   "actors": [
    {
     "id": "king",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 400,
     "pose": "lying"
    },
    {
     "id": "el0",
     "kind": "person",
     "figure": "man",
     "x": 700,
     "y": 380
    },
    {
     "id": "el1",
     "kind": "person",
     "figure": "man",
     "x": 740,
     "y": 380
    },
    {
     "id": "el2",
     "kind": "person",
     "figure": "man",
     "x": 780,
     "y": 380
    }
   ]
  },
  "pb-absalom": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "gate",
     "kind": "gate",
     "x": 480,
     "y": 260
    },
    {
     "id": "desk",
     "kind": "desk",
     "x": 260,
     "y": 440
    }
   ],
   "actors": [
    {
     "id": "absalom",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 330
    },
    {
     "id": "m0",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 400
    },
    {
     "id": "m1",
     "kind": "person",
     "figure": "man",
     "x": 670,
     "y": 400
    },
    {
     "id": "m2",
     "kind": "person",
     "figure": "man",
     "x": 720,
     "y": 400
    },
    {
     "id": "m3",
     "kind": "person",
     "figure": "man",
     "x": 770,
     "y": 400
    },
    {
     "id": "m4",
     "kind": "person",
     "figure": "man",
     "x": 820,
     "y": 400
    }
   ]
  }
 },
 "cues": {
  "pb-11-1": {
   "add": [
    {
     "id": "sol0",
     "kind": "person",
     "figure": "man",
     "x": 860,
     "y": 500
    },
    {
     "id": "sol1",
     "kind": "person",
     "figure": "man",
     "x": 880,
     "y": 500
    },
    {
     "id": "sol2",
     "kind": "person",
     "figure": "man",
     "x": 900,
     "y": 500
    },
    {
     "id": "sol3",
     "kind": "person",
     "figure": "man",
     "x": 920,
     "y": 500
    }
   ]
  },
  "pb-11-2": {
   "remove": [
    "sol0",
    "sol1",
    "sol2",
    "sol3"
   ],
   "effects": {
    "dim": 0.2
   }
  },
  "pb-write": {
   "effects": {
    "dim": false
   },
   "add": {
    "id": "uriah",
    "kind": "person",
    "figure": "man",
    "x": 620,
    "y": 400
   }
  },
  "pb-11-14": {
   "set": {
    "uriah": {
     "x": 1020,
     "y": 520
    }
   }
  },
  "pb-11-16": {
   "effects": {
    "dim": 0.25
   }
  },
  "pb-11-26": {
   "effects": {
    "dim": false
   }
  },
  "pb-12-7": {
   "set": {
    "nathan": {
     "x": 600,
     "y": 340
    }
   }
  },
  "pb-12-13": {
   "set": {
    "king": {
     "pose": "lying"
    }
   }
  },
  "pb-12-19": {
   "light": "day",
   "set": {
    "king": {
     "pose": null,
     "x": 560,
     "y": 340
    }
   }
  },
  "pb-15-6": {
   "set": {
    "m0": {
     "x": 520,
     "y": 360
    },
    "m1": {
     "x": 550,
     "y": 360
    },
    "m2": {
     "x": 580,
     "y": 360
    },
    "m3": {
     "x": 610,
     "y": 360
    },
    "m4": {
     "x": 640,
     "y": 360
    }
   }
  },
  "pb-15-13": {
   "light": "evening"
  },
  "pb-news": {
   "remove": [
    "absalom",
    "m0",
    "m1",
    "m2",
    "m3",
    "m4"
   ],
   "add": {
    "id": "king",
    "kind": "person",
    "figure": "man",
    "x": 480,
    "y": 200
   }
  }
 },
 "lineSounds": {
  "pb-18-33": "soft_wind_over_waters"
 },
 "loops": {
  "land": [
   [
    "soft_ambient_garden",
    0.08
   ]
  ]
 },
 "intro": [
  "You are an apprentice to the king's scribe in Jerusalem. Grind the ink, copy the records, and run the messages. This story is a hard one, told plainly."
 ]
};
