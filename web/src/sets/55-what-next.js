// Chapter set for 55-what-next. Written by its script in tools/authoring/. Do not edit.

export default {
 "id": "55-what-next",
 "player": "child",
 "spots": {
  "priest": {
   "x": 560,
   "y": 360
  }
 },
 "scenes": {
  "wn-court": {
   "mode": "land",
   "biome": "courtyard",
   "light": "evening",
   "player": {
    "x": 200,
    "y": 520
   },
   "props": [
    {
     "id": "temple",
     "kind": "temple",
     "x": 480,
     "y": 230,
     "stage": 3,
     "gold": true
    },
    {
     "id": "lamp1",
     "kind": "lamp",
     "x": 300,
     "y": 360,
     "stand": true
    },
    {
     "id": "lamp2",
     "kind": "lamp",
     "x": 660,
     "y": 360,
     "stand": true
    }
   ],
   "actors": [
    {
     "id": "priest",
     "kind": "person",
     "figure": "man",
     "x": 560,
     "y": 370,
     "carry": "scroll"
    }
   ]
  }
 },
 "cues": {
  "wn-4-2": {
   "light": "night",
   "effects": {
    "stars": true
   }
  },
  "wn-ask": {
   "set": {
    "priest": {
     "x": 700,
     "y": 370,
     "carry": null
    }
   }
  }
 },
 "lineSounds": {
  "wn-ask": "oil_lamp_light"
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
  "You are a child in Jerusalem, long after the wall was rebuilt. Walk the quiet court of the temple, and ask your question."
 ]
};
