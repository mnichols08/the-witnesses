// Chapter set for 15-the-grain. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "15-the-grain",
 "player": "child",
 "spots": {
  "brothers": {
   "x": 640,
   "y": 420
  },
  "sacks": {
   "x": 300,
   "y": 380
  },
  "road": {
   "x": 880,
   "y": 480
  },
  "door": {
   "x": 480,
   "y": 330
  },
  "goshen": {
   "x": 120,
   "y": 480
  }
 },
 "scenes": {
  "gn-first": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "store",
     "kind": "storehouse",
     "x": 300,
     "y": 260,
     "w": 240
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
     "id": "throne",
     "kind": "throne",
     "x": 760,
     "y": 280
    }
   ],
   "actors": [
    {
     "id": "joseph",
     "kind": "person",
     "figure": "man",
     "x": 760,
     "y": 300
    }
   ],
   "herd": [
    [
     "donkey",
     4
    ]
   ],
   "herdArea": {
    "x": 120,
    "y": 440,
    "w": 300,
    "h": 100
   }
  },
  "gn-cup": {
   "mode": "land",
   "biome": "courtyard",
   "light": "night",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "store",
     "kind": "storehouse",
     "x": 300,
     "y": 260,
     "w": 240
    },
    {
     "id": "sacks",
     "kind": "grainheap",
     "x": 300,
     "y": 360,
     "sacks": true,
     "n": 9
    }
   ],
   "actors": [
    {
     "id": "steward",
     "kind": "person",
     "figure": "man",
     "x": 360,
     "y": 380
    },
    {
     "id": "br0",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 400
    },
    {
     "id": "br1",
     "kind": "person",
     "figure": "man",
     "x": 650,
     "y": 400
    },
    {
     "id": "br2",
     "kind": "person",
     "figure": "man",
     "x": 700,
     "y": 400
    },
    {
     "id": "br3",
     "kind": "person",
     "figure": "man",
     "x": 750,
     "y": 400
    },
    {
     "id": "br4",
     "kind": "person",
     "figure": "man",
     "x": 800,
     "y": 400
    },
    {
     "id": "br5",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 440
    },
    {
     "id": "br6",
     "kind": "person",
     "figure": "man",
     "x": 650,
     "y": 440
    },
    {
     "id": "br7",
     "kind": "person",
     "figure": "man",
     "x": 700,
     "y": 440
    },
    {
     "id": "br8",
     "kind": "person",
     "figure": "man",
     "x": 750,
     "y": 440
    },
    {
     "id": "br9",
     "kind": "person",
     "figure": "man",
     "x": 800,
     "y": 440
    },
    {
     "id": "benjamin",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 470
    }
   ]
  },
  "gn-reveal": {
   "mode": "land",
   "biome": "courtyard",
   "player": {
    "x": 480,
    "y": 420
   },
   "props": [
    {
     "id": "house",
     "kind": "palace",
     "x": 480,
     "y": 280,
     "w": 380
    }
   ],
   "actors": [
    {
     "id": "joseph",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 380
    },
    {
     "id": "br0",
     "kind": "person",
     "figure": "man",
     "x": 340,
     "y": 430
    },
    {
     "id": "br1",
     "kind": "person",
     "figure": "man",
     "x": 390,
     "y": 430
    },
    {
     "id": "br2",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 430
    },
    {
     "id": "br3",
     "kind": "person",
     "figure": "man",
     "x": 490,
     "y": 430
    },
    {
     "id": "br4",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 430
    },
    {
     "id": "br5",
     "kind": "person",
     "figure": "man",
     "x": 340,
     "y": 470
    },
    {
     "id": "br6",
     "kind": "person",
     "figure": "man",
     "x": 390,
     "y": 470
    },
    {
     "id": "br7",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 470
    },
    {
     "id": "br8",
     "kind": "person",
     "figure": "man",
     "x": 490,
     "y": 470
    },
    {
     "id": "br9",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 470
    },
    {
     "id": "eg0",
     "kind": "person",
     "figure": "man",
     "x": 200,
     "y": 360
    },
    {
     "id": "eg1",
     "kind": "person",
     "figure": "man",
     "x": 340,
     "y": 360
    },
    {
     "id": "eg2",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 360
    },
    {
     "id": "eg3",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 360
    }
   ]
  },
  "gn-goshen": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 860,
    "y": 500
   },
   "props": [
    {
     "id": "tent",
     "kind": "tent",
     "x": 300,
     "y": 230
    },
    {
     "id": "wagon",
     "kind": "cart",
     "x": 820,
     "y": 470,
     "load": true
    },
    {
     "id": "wagon2",
     "kind": "cart",
     "x": 720,
     "y": 500
    }
   ],
   "actors": [
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 320,
     "y": 290
    },
    {
     "id": "br0",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 400
    },
    {
     "id": "br1",
     "kind": "person",
     "figure": "man",
     "x": 650,
     "y": 400
    },
    {
     "id": "br2",
     "kind": "person",
     "figure": "man",
     "x": 700,
     "y": 400
    },
    {
     "id": "br3",
     "kind": "person",
     "figure": "man",
     "x": 750,
     "y": 400
    }
   ]
  },
  "gn-last": {
   "mode": "land",
   "biome": "riverbank",
   "riverY": 500,
   "light": "evening",
   "player": {
    "x": 160,
    "y": 420
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 480,
     "y": 240,
     "w": 180,
     "lit": true
    },
    {
     "id": "palm",
     "kind": "palm",
     "x": 760,
     "y": 300
    }
   ],
   "actors": [
    {
     "id": "jacob",
     "kind": "person",
     "figure": "man",
     "x": 480,
     "y": 300
    },
    {
     "id": "br0",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 360
    },
    {
     "id": "br1",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 360
    },
    {
     "id": "br2",
     "kind": "person",
     "figure": "man",
     "x": 460,
     "y": 360
    },
    {
     "id": "br3",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 360
    },
    {
     "id": "br4",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 360
    },
    {
     "id": "br5",
     "kind": "person",
     "figure": "man",
     "x": 300,
     "y": 400
    },
    {
     "id": "br6",
     "kind": "person",
     "figure": "man",
     "x": 380,
     "y": 400
    },
    {
     "id": "br7",
     "kind": "person",
     "figure": "man",
     "x": 460,
     "y": 400
    },
    {
     "id": "br8",
     "kind": "person",
     "figure": "man",
     "x": 540,
     "y": 400
    },
    {
     "id": "br9",
     "kind": "person",
     "figure": "man",
     "x": 620,
     "y": 400
    },
    {
     "id": "joseph",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 310
    }
   ]
  }
 },
 "cues": {
  "gn-42-1": {
   "add": [
    {
     "id": "br0",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 400
    },
    {
     "id": "br1",
     "kind": "person",
     "figure": "man",
     "x": 650,
     "y": 400
    },
    {
     "id": "br2",
     "kind": "person",
     "figure": "man",
     "x": 700,
     "y": 400
    },
    {
     "id": "br3",
     "kind": "person",
     "figure": "man",
     "x": 750,
     "y": 400
    },
    {
     "id": "br4",
     "kind": "person",
     "figure": "man",
     "x": 800,
     "y": 400
    },
    {
     "id": "br5",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 440
    },
    {
     "id": "br6",
     "kind": "person",
     "figure": "man",
     "x": 650,
     "y": 440
    },
    {
     "id": "br7",
     "kind": "person",
     "figure": "man",
     "x": 700,
     "y": 440
    },
    {
     "id": "br8",
     "kind": "person",
     "figure": "man",
     "x": 750,
     "y": 440
    },
    {
     "id": "br9",
     "kind": "person",
     "figure": "man",
     "x": 800,
     "y": 440
    }
   ]
  },
  "gn-42-6": {
   "set": {
    "br0": {
     "y": 360
    },
    "br1": {
     "y": 360
    },
    "br2": {
     "y": 360
    },
    "br3": {
     "y": 360
    },
    "br4": {
     "y": 360
    },
    "br5": {
     "y": 390
    },
    "br6": {
     "y": 390
    },
    "br7": {
     "y": 390
    },
    "br8": {
     "y": 390
    },
    "br9": {
     "y": 390
    }
   }
  },
  "gn-42-24": {
   "remove": [
    "br1"
   ]
  },
  "gn-42-25": {
   "set": {
    "br0": {
     "x": 1020
    },
    "br1": {
     "x": 1020
    },
    "br2": {
     "x": 1020
    },
    "br3": {
     "x": 1020
    },
    "br4": {
     "x": 1020
    },
    "br5": {
     "x": 1020
    },
    "br6": {
     "x": 1020
    },
    "br7": {
     "x": 1020
    },
    "br8": {
     "x": 1020
    },
    "br9": {
     "x": 1020
    }
   }
  },
  "gn-44-3": {
   "light": "evening",
   "set": {
    "br0": {
     "x": 900,
     "y": 470
    },
    "br1": {
     "x": 904,
     "y": 470
    },
    "br2": {
     "x": 908,
     "y": 470
    },
    "br3": {
     "x": 912,
     "y": 470
    },
    "br4": {
     "x": 916,
     "y": 470
    },
    "br5": {
     "x": 920,
     "y": 470
    },
    "br6": {
     "x": 924,
     "y": 470
    },
    "br7": {
     "x": 928,
     "y": 470
    },
    "br8": {
     "x": 932,
     "y": 470
    },
    "br9": {
     "x": 936,
     "y": 470
    },
    "benjamin": {
     "x": 920,
     "y": 500
    }
   }
  },
  "gn-44-6": {
   "set": {
    "steward": {
     "x": 860,
     "y": 460
    }
   }
  },
  "gn-out": {
   "remove": [
    "eg0",
    "eg1",
    "eg2",
    "eg3"
   ]
  },
  "gn-45-2": {
   "set": {
    "joseph": {
     "x": 480,
     "y": 300
    }
   },
   "effects": {
    "dim": 0.2
   }
  },
  "gn-45-25": {
   "set": {
    "br0": {
     "x": 360,
     "y": 300
    }
   }
  },
  "gn-45-28": {
   "set": {
    "jacob": {
     "x": 800,
     "y": 460
    }
   }
  },
  "gn-road": {
   "biome": "desert",
   "set": {
    "jacob": {
     "x": 140,
     "y": 470
    }
   }
  },
  "gn-46-28": {
   "add": {
    "id": "joseph",
    "kind": "person",
    "figure": "man",
    "x": 100,
    "y": 440
   },
   "props": {
    "id": "chariot",
    "kind": "chariot",
    "x": 60,
    "y": 470
   }
  },
  "gn-49-33": {
   "remove": [
    "jacob"
   ],
   "effects": {
    "dim": 0.2
   }
  },
  "gn-50-26": {
   "light": "night"
  }
 },
 "lineSounds": {
  "gn-45-2": "soft_wind_over_waters"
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
  "You work in Joseph's grain house in Egypt. Measure the corn, fill the sacks, and watch the buyers who come from Canaan."
 ]
};
