// Chapter set for 51-the-den. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "51-the-den",
 "player": "lion",
 "spots": {
  "opening": {
   "x": 480,
   "y": 160
  }
 },
 "bounds": {
  "minX": 120,
  "maxX": 840,
  "minY": 140,
  "maxY": 540
 },
 "scenes": {
  "dn-keepers": {
   "mode": "land",
   "biome": "mountain",
   "light": "evening",
   "player": {
    "x": 300,
    "y": 420
   },
   "props": [
    {
     "id": "wallTop",
     "kind": "wall",
     "x": 480,
     "y": 130,
     "w": 960,
     "h": 90
    },
    {
     "id": "rocks",
     "kind": "stones",
     "x": 760,
     "y": 480,
     "n": 8
    }
   ],
   "actors": [
    {
     "id": "keeper1",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 60
    },
    {
     "id": "keeper2",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 60
    }
   ],
   "effects": {
    "dim": 0.15
   }
  },
  "dn-window": {
   "mode": "land",
   "biome": "mountain",
   "light": "evening",
   "player": {
    "x": 300,
    "y": 420
   },
   "props": [
    {
     "id": "wallTop",
     "kind": "wall",
     "x": 480,
     "y": 130,
     "w": 960,
     "h": 90
    }
   ],
   "actors": [
    {
     "id": "keeper1",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 60
    },
    {
     "id": "keeper2",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 60
    }
   ],
   "effects": {
    "dim": 0.2
   }
  },
  "dn-night": {
   "mode": "land",
   "biome": "mountain",
   "light": "night",
   "player": {
    "x": 360,
    "y": 420
   },
   "props": [
    {
     "id": "wallTop",
     "kind": "wall",
     "x": 480,
     "y": 130,
     "w": 960,
     "h": 90
    }
   ],
   "actors": [
    {
     "id": "daniel",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 400
    }
   ]
  },
  "dn-morning": {
   "mode": "land",
   "biome": "mountain",
   "light": "evening",
   "player": {
    "x": 360,
    "y": 420
   },
   "props": [
    {
     "id": "wallTop",
     "kind": "wall",
     "x": 480,
     "y": 130,
     "w": 960,
     "h": 90
    }
   ],
   "actors": [
    {
     "id": "daniel",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 400
    }
   ]
  }
 },
 "cues": {
  "dn-stone": {
   "light": "night",
   "effects": {
    "dim": false
   }
  },
  "dn-6-16": {
   "add": {
    "id": "daniel",
    "kind": "person",
    "figure": "man",
    "x": 480,
    "y": 200
   }
  },
  "dn-6-17": {
   "set": {
    "daniel": {
     "x": 640,
     "y": 400
    }
   }
  },
  "dn-light": {
   "effects": {
    "presence": {
     "x": 540,
     "y": 380,
     "r": 80
    }
   }
  },
  "dn-6-19": {
   "add": {
    "id": "king",
    "kind": "person",
    "figure": "man",
    "x": 480,
    "y": 60
   }
  },
  "dn-6-23": {
   "remove": [
    "daniel"
   ],
   "light": "day"
  }
 },
 "lineSounds": {
  "dn-6-22": "celestial_appearance",
  "dn-light": "soft_light_burst"
 },
 "loops": {
  "land": [
   [
    "soft_wind_over_waters",
    0.08
   ]
  ]
 },
 "intro": [
  "You are a lion in a den in Babylon. You have no words. Pace, roar, lie still, and watch who is let down into the den."
 ]
};
