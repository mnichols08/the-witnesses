// Which sound goes with which story line. Pure data, so tests can check
// every id against the chapter. God's voice is never given a voice: in
// the cool of the day it is only wind (Genesis 3:8).

export const SOUND_FILES = [
  'celestial_appearance', 'flaming_sword_whoosh', 'gentle_river', 'land_rising', 'mist_rising',
  'oil_lamp_light', 'parchment_turn', 'plants_rustle', 'soft_ambient_garden', 'soft_beasts',
  'soft_light_burst', 'soft_lion', 'soft_water_creatures', 'soft_wind_over_waters',
];

export const LINE_SOUNDS = {
  'ft-1-2': 'soft_wind_over_waters',
  'ft-1-3': 'soft_light_burst',
  'ft-1-9': 'land_rising',
  'ft-1-14': 'celestial_appearance',
  'ft-1-20': 'soft_water_creatures',
  'ft-1-24': 'soft_beasts',
  'gp-2-4': 'mist_rising',
  'gp-2-8': 'plants_rustle',
  'gp-2-10': 'gentle_river',
  'gp-turn': 'soft_lion',
  'nm-2-19': 'soft_beasts',
  'sp-3-1': 'plants_rustle',
  'cd-3-8': 'soft_wind_over_waters',
  'gt-3-24': 'flaming_sword_whoosh',
};

/** River loudness for the lion's height on screen: loud on the bank, faint far away. */
export function riverGain(y) {
  return Math.max(0.08, Math.min(0.7, 0.7 - ((y - 120) / 380) * 0.62));
}
