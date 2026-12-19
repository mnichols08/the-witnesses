// Chapter set for 23-the-donkey. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "23-the-donkey",
 "player": "donkey",
 "spots": {
  "field": {
   "x": 760,
   "y": 470
  },
  "wall": {
   "x": 480,
   "y": 330
  },
  "post": {
   "x": 300,
   "y": 460
  }
 },
 "scenes": {
  "dk-sent": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 300,
    "y": 500
   },
   "props": [
    {
     "id": "house",
     "kind": "stonehouse",
     "x": 300,
     "y": 260,
     "w": 150
    },
    {
     "id": "palm",
     "kind": "palm",
     "x": 620,
     "y": 280
    }
   ],
   "actors": [
    {
     "id": "balaam",
     "kind": "person",
     "figure": "man",
     "x": 340,
     "y": 310
    },
    {
     "id": "prince0",
     "kind": "person",
     "figure": "man",
     "x": 520,
     "y": 340
    },
    {
     "id": "prince1",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 340
    },
    {
     "id": "prince2",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 340
    },
    {
     "id": "prince3",
     "kind": "person",
     "figure": "man",
     "x": 640,
     "y": 340
    }
   ]
  },
  "dk-road": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 120,
    "y": 520
   },
   "rider": true,
   "props": [
    {
     "id": "wall1",
     "kind": "wall",
     "x": 480,
     "y": 290,
     "w": 260,
     "h": 50
    },
    {
     "id": "wall2",
     "kind": "wall",
     "x": 480,
     "y": 400,
     "w": 260,
     "h": 50
    },
    {
     "id": "vines",
     "kind": "thicket",
     "x": 480,
     "y": 250
    }
   ],
   "actors": [
    {
     "id": "serv1",
     "kind": "person",
     "figure": "man",
     "x": 80,
     "y": 500
    },
    {
     "id": "serv2",
     "kind": "person",
     "figure": "man",
     "x": 60,
     "y": 530
    }
   ]
  },
  "dk-speaks": {
   "mode": "land",
   "biome": "dry",
   "player": {
    "x": 480,
    "y": 350
   },
   "props": [
    {
     "id": "wall1",
     "kind": "wall",
     "x": 480,
     "y": 290,
     "w": 260,
     "h": 50
    },
    {
     "id": "wall2",
     "kind": "wall",
     "x": 480,
     "y": 400,
     "w": 260,
     "h": 50
    }
   ],
   "actors": [
    {
     "id": "balaam",
     "kind": "person",
     "figure": "man",
     "x": 440,
     "y": 360,
     "carry": "staff"
    }
   ],
   "effects": {
    "presence": {
     "x": 640,
     "y": 340,
     "r": 60
    }
   }
  },
  "dk-heights": {
   "mode": "land",
   "biome": "mountain",
   "player": {
    "x": 300,
    "y": 480
   },
   "props": [
    {
     "id": "post",
     "kind": "stones",
     "x": 300,
     "y": 470,
     "pillar": true
    },
    {
     "id": "alt",
     "kind": "altar",
     "x": 540,
     "y": 300
    },
    {
     "id": "alt2",
     "kind": "altar",
     "x": 620,
     "y": 320
    },
    {
     "id": "tent0",
     "kind": "tent",
     "x": 640,
     "y": 470
    },
    {
     "id": "tent1",
     "kind": "tent",
     "x": 720,
     "y": 470
    },
    {
     "id": "tent2",
     "kind": "tent",
     "x": 800,
     "y": 470
    },
    {
     "id": "tent3",
     "kind": "tent",
     "x": 880,
     "y": 470
    },
    {
     "id": "tent4",
     "kind": "tent",
     "x": 640,
     "y": 530
    },
    {
     "id": "tent5",
     "kind": "tent",
     "x": 720,
     "y": 530
    },
    {
     "id": "tent6",
     "kind": "tent",
     "x": 800,
     "y": 530
    },
    {
     "id": "tent7",
     "kind": "tent",
     "x": 880,
     "y": 530
    }
   ],
   "actors": [
    {
     "id": "balaam",
     "kind": "person",
     "figure": "man",
     "x": 500,
     "y": 340
    },
    {
     "id": "balak",
     "kind": "person",
     "figure": "man",
     "x": 600,
     "y": 360
    }
   ]
  }
 },
 "cues": {
  "dk-22-21": {
   "set": {
    "prince0": {
     "x": 1020,
     "y": 400
    },
    "prince1": {
     "x": 1020,
     "y": 400
    },
    "prince2": {
     "x": 1020,
     "y": 400
    },
    "prince3": {
     "x": 1020,
     "y": 400
    }
   }
  },
  "dk-light": {
   "effects": {
    "presence": {
     "x": 300,
     "y": 470,
     "r": 70
    }
   }
  },
  "dk-22-23": {
   "effects": {
    "presence": {
     "x": 480,
     "y": 350,
     "r": 60
    }
   }
  },
  "dk-22-25": {
   "effects": {
    "presence": {
     "x": 640,
     "y": 350,
     "r": 60
    }
   }
  },
  "dk-22-31": {
   "effects": {
    "presence": {
     "x": 640,
     "y": 340,
     "r": 90
    }
   }
  },
  "dk-22-34": {
   "effects": {
    "presence": false
   }
  },
  "dk-23-9": {
   "light": "evening"
  },
  "dk-24-10": {
   "set": {
    "balak": {
     "x": 700,
     "y": 300
    }
   }
  }
 },
 "lineSounds": {
  "dk-22-28": "celestial_appearance",
  "dk-22-31": "soft_light_burst"
 },
 "loops": {
  "land": [
   [
    "soft_wind_over_waters",
    0.12
   ]
  ]
 },
 "intro": [
  "You are Balaam's donkey. Carry your master down the road. You will see what he does not."
 ]
};
