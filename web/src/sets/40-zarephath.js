// Chapter set for 40-zarephath. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "40-zarephath",
 "player": "child",
 "spots": {
  "barrel": {
   "x": 440,
   "y": 400
  }
 },
 "scenes": {
  "zr-gate": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 300,
    "y": 480
   },
   "props": [
    {
     "id": "gate",
     "kind": "gate",
     "x": 760,
     "y": 280
    },
    {
     "id": "palm",
     "kind": "palm",
     "x": 200,
     "y": 300
    }
   ],
   "actors": [
    {
     "id": "mother",
     "kind": "person",
     "figure": "woman",
     "x": 360,
     "y": 380
    }
   ]
  },
  "zr-table": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 300,
    "y": 480
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 480,
     "y": 230,
     "w": 200
    },
    {
     "id": "barrel",
     "kind": "jars",
     "x": 440,
     "y": 400,
     "n": 1
    },
    {
     "id": "hearth",
     "kind": "hearth",
     "x": 300,
     "y": 400
    },
    {
     "id": "table",
     "kind": "table",
     "x": 600,
     "y": 400,
     "set": true
    }
   ],
   "actors": [
    {
     "id": "mother",
     "kind": "person",
     "figure": "woman",
     "x": 360,
     "y": 380
    },
    {
     "id": "elijah",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 380
    }
   ]
  },
  "zr-sick": {
   "mode": "land",
   "biome": "courtyard",
   "light": "evening",
   "player": {
    "x": 480,
    "y": 400
   },
   "props": [
    {
     "id": "lamp",
     "kind": "lamp",
     "x": 400,
     "y": 400
    }
   ],
   "actors": [
    {
     "id": "mother",
     "kind": "person",
     "figure": "woman",
     "x": 540,
     "y": 380
    },
    {
     "id": "elijah",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 360
    }
   ]
  }
 },
 "cues": {
  "zr-17-1": {
   "effects": {
    "dim": 0.1
   }
  },
  "zr-17-8": {
   "effects": {
    "dim": false
   },
   "add": {
    "id": "elijah",
    "kind": "person",
    "figure": "man",
    "x": 720,
    "y": 330
   }
  },
  "zr-17-10": {
   "set": {
    "elijah": {
     "x": 520,
     "y": 380
    }
   }
  },
  "zr-17-2": {
   "light": "evening"
  },
  "zr-17-17": {
   "effects": {
    "dim": 0.35
   }
  },
  "zr-17-19": {
   "set": {
    "elijah": {
     "x": 500,
     "y": 390
    }
   }
  },
  "zr-17-22": {
   "effects": {
    "dim": false,
    "presence": {
     "x": 480,
     "y": 380,
     "r": 70
    }
   },
   "light": "day"
  },
  "zr-17-23": {
   "effects": {
    "presence": false
   },
   "set": {
    "mother": {
     "x": 520,
     "y": 410
    }
   }
  }
 },
 "lineSounds": {
  "zr-17-22": "soft_light_burst"
 },
 "loops": {
  "land": [
   [
    "soft_wind_over_waters",
    0.1
   ]
  ]
 },
 "intro": [
  "You live with your mother in Zarephath, in a long drought. Gather sticks, help bake, and look in the barrel every morning."
 ]
};
