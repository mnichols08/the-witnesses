// Chapter set for 42-the-jordan. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "42-the-jordan",
 "player": "child",
 "spots": {
  "maid": {
   "x": 320,
   "y": 300
  },
  "door": {
   "x": 480,
   "y": 330
  },
  "river": {
   "x": 480,
   "y": 440
  }
 },
 "scenes": {
  "jd-damascus": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 700,
    "y": 480
   },
   "props": [
    {
     "id": "palace",
     "kind": "palace",
     "x": 480,
     "y": 220,
     "w": 400
    },
    {
     "id": "chariot",
     "kind": "chariot",
     "x": 600,
     "y": 420
    },
    {
     "id": "horse0",
     "kind": "beast",
     "beast": "horse",
     "x": 520,
     "y": 430
    },
    {
     "id": "horse1",
     "kind": "beast",
     "beast": "horse",
     "x": 460,
     "y": 430
    }
   ],
   "actors": [
    {
     "id": "naaman",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 330
    },
    {
     "id": "maid",
     "kind": "person",
     "figure": "child",
     "x": 320,
     "y": 300
    },
    {
     "id": "wife",
     "kind": "person",
     "figure": "woman",
     "x": 280,
     "y": 290
    }
   ]
  },
  "jd-door": {
   "mode": "land",
   "biome": "city",
   "player": {
    "x": 860,
    "y": 500
   },
   "tow": "chariot",
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 480,
     "y": 280
    },
    {
     "id": "chariot",
     "kind": "chariot",
     "x": 900,
     "y": 500
    }
   ],
   "actors": [
    {
     "id": "messenger",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 320
    }
   ]
  },
  "jd-river": {
   "mode": "land",
   "biome": "riverbank",
   "riverY": 440,
   "player": {
    "x": 300,
    "y": 360
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 480,
     "y": 200
    },
    {
     "id": "chariot",
     "kind": "chariot",
     "x": 260,
     "y": 380
    }
   ],
   "actors": [
    {
     "id": "naaman",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 420
    },
    {
     "id": "elisha",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 240
    }
   ]
  }
 },
 "cues": {
  "jd-5-3": {
   "set": {
    "wife": {
     "x": 420,
     "y": 320
    }
   }
  },
  "jd-5-10": {
   "set": {
    "messenger": {
     "x": 520,
     "y": 400
    }
   }
  },
  "jd-5-12": {
   "set": {
    "messenger": {
     "x": 440,
     "y": 320
    }
   }
  },
  "jd-5-14": {
   "effects": {
    "presence": {
     "x": 480,
     "y": 460,
     "r": 50
    }
   }
  },
  "jd-5-15": {
   "effects": {
    "presence": false
   },
   "set": {
    "naaman": {
     "x": 500,
     "y": 260
    }
   }
  }
 },
 "lineSounds": {
  "jd-5-14": "soft_water_creatures"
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
  "You drive for Naaman, captain of the host of Syria. Groom the horses, polish the chariot, and drive where you are told."
 ]
};
