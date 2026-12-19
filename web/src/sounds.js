// The sound files the game uses. Which story line plays which sound lives
// in each chapter's set. God's voice is never given a voice: where the
// text has God speak, the most a scene plays is wind.

export const SOUND_FILES = [
  'celestial_appearance', 'flaming_sword_whoosh', 'gentle_river', 'land_rising', 'mist_rising',
  'oil_lamp_light', 'parchment_turn', 'plants_rustle', 'soft_ambient_garden', 'soft_beasts',
  'soft_light_burst', 'soft_lion', 'soft_water_creatures', 'soft_wind_over_waters',
];

/** River loudness for the lion's height on screen: loud on the bank, faint far away. */
export function riverGain(y) {
  return Math.max(0.08, Math.min(0.7, 0.7 - ((y - 120) / 380) * 0.62));
}
