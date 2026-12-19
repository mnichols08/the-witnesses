// Chapter set for 14-the-dreams. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "14-the-dreams",
 "player": "child",
 "spots": {
  "keeper": {
   "x": 300,
   "y": 360
  },
  "butler": {
   "x": 600,
   "y": 360
  },
  "baker": {
   "x": 760,
   "y": 360
  },
  "storehouse": {
   "x": 480,
   "y": 330
  }
 },
 "scenes": {
  "dr-prison": {
   "mode": "land",
   "biome": "courtyard",
   "light": "evening",
   "player": {
    "x": 480,
    "y": 520
   },
   "props": [
    {
     "id": "cell1",
     "kind": "prison",
     "x": 600,
     "y": 300,
     "w": 140
    },
    {
     "id": "cell2",
     "kind": "prison",
     "x": 780,
     "y": 300,
     "w": 140
    },
    {
     "id": "lamp",
     "kind": "lamp",
     "x": 420,
     "y": 330,
     "stand": true
    }
   ],
   "actors": [
    {
     "id": "keeper",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 340
    },
    {
     "id": "guard",
     "kind": "person",
     "figure": "man",
     "x": 180,
     "y": 420
    }
   ]
  },
  "dr-court": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "palace",
     "kind": "palace",
     "x": 560,
     "y": 240,
     "w": 420
    },
    {
     "id": "throne",
     "kind": "throne",
     "x": 560,
     "y": 330
    }
   ],
   "actors": [
    {
     "id": "pharaoh",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 340
    },
    {
     "id": "butler",
     "kind": "person",
     "figure": "man",
     "x": 700,
     "y": 380
    },
    {
     "id": "wise0",
     "kind": "person",
     "figure": "man",
     "x": 400,
     "y": 420
    },
    {
     "id": "wise1",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 420
    },
    {
     "id": "wise2",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 420
    },
    {
     "id": "wise3",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 420
    }
   ]
  },
  "dr-stores": {
   "mode": "land",
   "biome": "grain",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "store",
     "kind": "storehouse",
     "x": 480,
     "y": 300,
     "w": 260
    },
    {
     "id": "store2",
     "kind": "storehouse",
     "x": 820,
     "y": 260,
     "w": 180
    },
    {
     "id": "sacks",
     "kind": "grainheap",
     "x": 300,
     "y": 360,
     "sacks": true,
     "n": 6
    },
    {
     "id": "cart",
     "kind": "cart",
     "x": 640,
     "y": 440,
     "load": true
    }
   ],
   "actors": [
    {
     "id": "joseph",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 360
    },
    {
     "id": "w0",
     "kind": "person",
     "figure": "man",
     "x": 180,
     "y": 430,
     "carry": "sack"
    },
    {
     "id": "w1",
     "kind": "person",
     "figure": "man",
     "x": 270,
     "y": 430,
     "carry": "sack"
    },
    {
     "id": "w2",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 430,
     "carry": "sack"
    }
   ]
  }
 },
 "cues": {
  "dr-40-1": {
   "add": [
    {
     "id": "butler",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 350
    },
    {
     "id": "baker",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 350
    },
    {
     "id": "joseph",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 360
    }
   ]
  },
  "dr-40-20": {
   "remove": [
    "butler",
    "baker"
   ]
  },
  "dr-41-8": {
   "add": {
    "id": "joseph",
    "kind": "person",
    "figure": "man",
    "x": 240,
    "y": 470
   }
  },
  "dr-41-17": {
   "set": {
    "joseph": {
     "x": 560,
     "y": 400
    }
   }
  },
  "dr-41-43": {
   "props": {
    "id": "chariot",
    "kind": "chariot",
    "x": 300,
    "y": 450
   }
  },
  "dr-41-53": {
   "biome": "desert",
   "removeProps": [
    "cart"
   ]
  },
  "dr-41-57": {
   "add": [
    {
     "id": "buyer0",
     "kind": "person",
     "figure": "woman",
     "x": 900,
     "y": 500
    },
    {
     "id": "buyer1",
     "kind": "person",
     "figure": "man",
     "x": 840,
     "y": 500
    },
    {
     "id": "buyer2",
     "kind": "person",
     "figure": "woman",
     "x": 780,
     "y": 500
    },
    {
     "id": "buyer3",
     "kind": "person",
     "figure": "man",
     "x": 720,
     "y": 500
    },
    {
     "id": "buyer4",
     "kind": "person",
     "figure": "woman",
     "x": 660,
     "y": 500
    }
   ]
  }
 },
 "lineSounds": {
  "dr-41-16": "soft_light_burst"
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
  "You are the child of the keeper of Pharaoh's prison. Carry bread and water, keep the lamps, and listen to the prisoners."
 ]
};
