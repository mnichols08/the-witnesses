// Sound through the Web Audio API. Nothing plays until the player taps
// (browsers require it), and everything can be muted. A missing or broken
// file is skipped, so the game never depends on sound.

export class Sound {
  constructor(base, names) {
    this.base = base;
    this.names = names;
    this.ctx = null;
    this.master = null;
    this.buffers = new Map();
    this.loops = new Map();
    this.muted = readMuted();
  }

  /** Call from a tap or click: creates the audio context at once, then loads the sounds. */
  async unlock() {
    if (this.ctx) return;
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) return;
    this.ctx = new Ctx();
    this.master = this.ctx.createGain();
    this.master.gain.value = this.muted ? 0 : 1;
    this.master.connect(this.ctx.destination);
    await Promise.all(this.names.map((name) => this.load(name)));
  }

  async load(name) {
    try {
      const data = await (await fetch(`${this.base}${name}.mp3`)).arrayBuffer();
      this.buffers.set(name, await this.ctx.decodeAudioData(data));
    } catch {
      // Skipped: the game runs without this sound.
    }
  }

  play(name, gain = 1) {
    const buffer = this.buffers.get(name);
    if (!buffer || !this.ctx) return;
    const source = this.ctx.createBufferSource();
    const g = this.ctx.createGain();
    g.gain.value = gain;
    source.buffer = buffer;
    source.connect(g).connect(this.master);
    source.start();
  }

  /** Starts a loop if it is not already playing, fading in. */
  loop(name, gain = 0.5) {
    if (!this.ctx || this.loops.has(name)) return;
    const buffer = this.buffers.get(name);
    if (!buffer) return;
    const source = this.ctx.createBufferSource();
    const g = this.ctx.createGain();
    g.gain.setValueAtTime(0, this.ctx.currentTime);
    g.gain.linearRampToValueAtTime(gain, this.ctx.currentTime + 1.5);
    source.buffer = buffer;
    source.loop = true;
    source.connect(g).connect(this.master);
    source.start();
    this.loops.set(name, { source, gain: g });
  }

  setLoopGain(name, gain) {
    const loop = this.loops.get(name);
    if (loop) loop.gain.gain.setTargetAtTime(gain, this.ctx.currentTime, 0.3);
  }

  stopLoops() {
    if (!this.ctx) return;
    for (const { source, gain } of this.loops.values()) {
      gain.gain.setTargetAtTime(0, this.ctx.currentTime, 0.4);
      source.stop(this.ctx.currentTime + 2);
    }
    this.loops.clear();
  }

  setMuted(muted) {
    this.muted = muted;
    try {
      localStorage.setItem('witness-muted', muted ? '1' : '0');
    } catch {
      // Storage can be unavailable; the choice then lasts this visit only.
    }
    if (this.master) this.master.gain.setTargetAtTime(muted ? 0 : 1, this.ctx.currentTime, 0.05);
  }
}

function readMuted() {
  try {
    return localStorage.getItem('witness-muted') === '1';
  } catch {
    return false;
  }
}
