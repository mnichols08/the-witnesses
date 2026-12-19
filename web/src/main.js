// Boots the game and keeps the screen in step with the engine.
//
// The engine (Rust, as wasm) decides what happens. This file loads a
// chapter and its set, draws the world, shows story lines one at a time
// as captions, and turns what the player does (walking near someone,
// resting, tapping a light, guessing) into the engine's commands.

import init, { WitnessGame } from '../pkg/witness_wasm.js';
import { WORLD, BOUNDS, regionAt, clamp, stepToward, keyDirection, rng } from './world.js';
import { readable } from './story.js';
import { sceneState, isCampfire, targetPoint, NEAR_DISTANCE } from './cues.js';
import {
  drawGarden, drawLightOverlay, drawAnimal, drawPerson, drawEffects, drawCampfire,
  scenery, drawScenery, setArt, drawMote, drawMarker,
} from './draw.js';
import { drawLand, propSprites, drawWeather, drawPlayer, playerBounds } from './land.js';
import { drawBeast } from './kit/creatures.js';
import { drawBackdrop } from './kit/backdrop.js';
import { loadArt } from './assets.js';
import { setPeopleStyle } from './draw.js';
import { Sound } from './audio.js';
import { SOUND_FILES, riverGain } from './sounds.js';
import { ACTS, CHAPTERS, loadSet, loadChapterText } from './sets/index.js';
import { el, itemNode, wordNode, button, fill, capitalize } from './ui.js';

const PLAYER_SPEED = { lion: 150, lamb: 110, dove: 190, child: 120 };
const MOTE_RADIUS = 26;
const $ = (id) => document.getElementById(id);

const ui = {
  stage: $('stage'),
  canvas: $('world'),
  title: $('scene-title'),
  progress: $('progress'),
  banner: $('banner'),
  objective: $('objective'),
  toast: $('toast'),
  caption: $('caption'),
  captionBody: $('caption-body'),
  captionNext: $('caption-next'),
  dock: $('dock'),
  ask: $('ask'),
  card: $('card'),
  scroll: $('scroll'),
  codex: $('codex'),
  intro: $('intro'),
  picker: $('picker'),
  layers: $('layers'),
  scrollButton: $('scroll-button'),
  sound: $('sound'),
};
const ctx = ui.canvas.getContext('2d');
const sound = new Sound('assets/sound/', SOUND_FILES);

const s = {
  game: null,
  chapter: null, // entry from CHAPTERS
  set: null, // the chapter's scene set
  view: null,
  phase: 'scene', // scene | retell | done
  seen: new Set(),
  scene: null,
  captions: [],
  captionShown: null,
  journal: [],
  lion: { x: 760, y: 470, facing: -1, pose: 'walk', moving: false, poseUntil: 0, heading: 'side' },
  target: null,
  keys: new Set(),
  region: null,
  animals: [],
  actors: [],
  motes: [],
  lionToApplied: false,
  order: [],
  layersOn: false,
};

// ---------------------------------------------------------------- progress

function readDone() {
  try {
    return new Set(JSON.parse(localStorage.getItem('witness-done') ?? '[]'));
  } catch {
    return new Set();
  }
}

function markDone(id) {
  const done = readDone();
  done.add(id);
  try {
    localStorage.setItem('witness-done', JSON.stringify([...done]));
  } catch {
    // Without storage, progress lasts this visit only.
  }
  return done;
}

// ------------------------------------------------------------------ engine

function send(command) {
  const outputs = JSON.parse(s.game.input(command));
  refreshView();
  return outputs;
}

function refreshView() {
  s.view = JSON.parse(s.game.view());
  s.phase = s.view.phase;
  return s.view;
}

function next() {
  return s.view?.scene?.next ?? null;
}

const playerKind = () => s.set?.player ?? 'lion';
const campfire = (id = s.view?.scene?.id) => isCampfire(s.set, id);

// --------------------------------------------------------------- captions

function show(outputs) {
  for (const item of readable(outputs)) {
    if (item.kind === 'text') s.captions.push(item);
    else if (item.kind === 'feedback') toast(item.text);
    else if (item.kind === 'heading') banner(item.text);
  }
  if (!s.captionShown) advanceCaption();
  updateMotes();
  render();
}

function advanceCaption() {
  const item = s.captions.shift() ?? null;
  s.captionShown = item;
  if (item) {
    s.journal.push(item);
    s.seen.add(item.id);
    const sfx = s.set?.lineSounds?.[item.id];
    if (sfx) sound.play(sfx);
    updateSceneState();
    fill(ui.captionBody, [itemNode(item)]);
    ui.captionNext.textContent = s.captions.length ? 'Continue' : 'Close';
  }
  ui.caption.hidden = !item;
  render();
}

let toastTimer = 0;
function toast(text) {
  ui.toast.textContent = text;
  ui.toast.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { ui.toast.hidden = true; }, 2600);
}

let bannerTimer = 0;
function banner(text) {
  ui.banner.textContent = text;
  ui.banner.classList.add('on');
  clearTimeout(bannerTimer);
  bannerTimer = setTimeout(() => ui.banner.classList.remove('on'), 2200);
}

// --------------------------------------------------------------- the scene

function updateSceneState() {
  const id = s.view?.scene?.id;
  if (!id) return;
  s.scene = sceneState(s.set, id, s.seen);
  syncActors();
  // A cue can change the herd (quails at evening): spawn it again then.
  const herd = JSON.stringify(s.scene.herd ?? s.scene.animals ?? null);
  if (s.herdKey !== undefined && herd !== s.herdKey) spawnAnimals(s.scene.herd ?? s.scene.animals);
  s.herdKey = herd;
  if (s.scene.lionTo && !s.lionToApplied) {
    s.target = { ...s.scene.lionTo };
    s.lionToApplied = true;
  }
  s.lion.leaf = Boolean(s.scene.leaf);
}

function syncActors() {
  const wanted = s.scene.actors ?? [];
  s.actors = wanted.map((w) => {
    const have = s.actors.find((a) => a.id === w.id);
    return have ? { ...w, x: have.x, y: have.y, goal: { x: w.x, y: w.y } } : { ...w, goal: { x: w.x, y: w.y } };
  });
}

function enterScene(outputs) {
  s.seen = new Set();
  s.lionToApplied = false;
  s.actors = [];
  s.motes = [];
  s.target = null;
  s.region = null;
  s.herdKey = undefined;
  updateSceneState();
  const start = s.scene?.player ?? s.scene?.lion;
  if (start) Object.assign(s.lion, start, { pose: 'walk', moving: false });
  s.lion.rider = Boolean(s.scene?.rider);
  spawnAnimals(s.scene?.herd ?? s.scene?.animals);
  startLoops();
  show(outputs);
}

function startLoops() {
  sound.stopLoops();
  const mode = s.scene?.mode === 'land' && s.scene?.biome === 'flood' ? 'flood' : s.scene?.mode;
  for (const [name, gain] of s.set?.loops?.[mode] ?? []) {
    sound.loop(name, gain === 'river' ? riverGain(s.lion.y) : gain);
  }
}

const HERDS = {
  many: [['cow', 4], ['lamb', 3], ['goat', 2], ['deer', 2], ['bird', 6]],
  few: [['cow', 2], ['lamb', 2], ['goat', 1], ['deer', 1], ['bird', 3]],
  flock: [['lamb', 7], ['goat', 2], ['bird', 3]],
  pairs: [['cow', 2], ['lamb', 2], ['goat', 2], ['deer', 2], ['bird', 4]],
};

function spawnAnimals(amount) {
  const rand = rng(42);
  s.animals = [];
  const flock = amount === 'flock';
  const pairs = amount === 'pairs';
  // A scene can list its own herd, as [kind, count] pairs.
  const herd = Array.isArray(amount) ? amount : HERDS[amount] ?? [];
  for (const [kind, count] of herd) {
    for (let i = 0; i < count; i++) {
      const area = s.scene?.herdArea;
      let x = area ? area.x + rand() * area.w : 640 + rand() * 280;
      let y = kind === 'bird' ? 180 + rand() * 200 : area ? area.y + rand() * area.h : 400 + rand() * 160;
      if (flock && kind !== 'bird') { x = 150 + rand() * 300; y = 360 + rand() * 180; }
      if (pairs && kind !== 'bird') { x = 40 + (i % 2) * 26; y = 420 + s.animals.length * 12; }
      s.animals.push({ kind, x, y, facing: 1, seed: s.animals.length * 3, rand: rng(s.animals.length * 17 + 5), goal: null, wait: rand() * 3, flock, pairs });
    }
  }
}

function updateMotes() {
  const marks = (s.view?.scene?.marks ?? []).filter((m) => !m.marked);
  s.motes = s.motes.filter((m) => marks.some((k) => k.number === m.number));
  for (const mark of marks) {
    if (s.motes.some((m) => m.number === mark.number)) continue;
    const i = s.motes.length;
    const base = campfire() ? { x: 480, y: 330 } : s.lion;
    const angle = -Math.PI / 2 + (i - 1) * 0.9;
    const spot = clamp({ x: base.x + Math.cos(angle) * 70, y: base.y + Math.sin(angle) * 55 }, { minX: 30, maxX: 930, minY: 40, maxY: 570 });
    s.motes.push({ number: mark.number, label: mark.label, ...spot });
  }
}

function remember(number) {
  sound.play('soft_light_burst', 0.35);
  show(send(`mark ${number}`));
}

// ---------------------------------------------------------------- the dock

function render() {
  const v = s.view;
  if (!v) return;
  ui.card.hidden = s.phase !== 'retell';
  ui.codex.hidden = s.phase !== 'done';
  const reading = Boolean(s.captionShown);
  const scene = v.scene;
  if (scene) {
    ui.title.textContent = scene.title;
    ui.progress.textContent = `${scene.number} of ${scene.count}`;
  }

  const step = next();
  let objective = null;
  if (scene && !reading && s.phase === 'scene') {
    if (step) objective = step.kind === 'ask' ? null : step.hint;
    else objective = s.motes.length ? 'Tap the lights to remember what you saw, then go on.' : 'Go on when you are ready.';
  }
  ui.objective.hidden = !objective;
  ui.objective.textContent = objective ?? '';

  const asking = step?.kind === 'ask' && !reading && s.phase === 'scene';
  ui.ask.hidden = !asking;
  if (asking) renderAsk(step.ask);

  const nodes = [];
  if (scene && s.phase === 'scene' && !reading && !asking) {
    const atFire = campfire(scene.id);
    if (!atFire) {
      for (const verb of scene.tasks) {
        const wanted = step?.kind === 'rest' && verb === 'rest';
        nodes.push(button(capitalize(verb), () => doTask(verb), wanted ? 'round wanted' : 'round'));
      }
      if (step?.kind === 'rest' && !scene.tasks.includes('rest')) {
        nodes.push(button('Rest', () => doTask('rest'), 'round wanted'));
      }
    }
    if (step?.kind === 'watch') nodes.push(button(atFire ? 'Listen' : 'Watch', () => show(send('watch')), 'primary'));
    if (scene.watched) nodes.push(button('Go on', goOn, 'primary'));
  }
  fill(ui.dock, nodes);
  ui.dock.hidden = !nodes.length;
}

function doTask(verb) {
  if (verb === 'roar') sound.play('soft_lion');
  const poses = { rest: 'rest', drink: 'drink', roar: 'roar', graze: 'drink' };
  s.lion.pose = poses[verb] ?? 'walk';
  s.lion.poseUntil = performance.now() + (verb === 'rest' ? 60000 : 2600);
  s.target = null;
  show(send(verb === 'rest' ? 'rest' : `do ${verb}`));
}

function goOn() {
  const outputs = send('next');
  if (s.phase === 'done') {
    sound.stopLoops();
    showCodex(outputs);
  } else if (s.phase === 'retell') {
    sound.stopLoops();
    s.scene = { mode: 'campfire', sky: [] };
    s.motes = [];
    s.order = [];
    s.retellIntro = readable(outputs).filter((i) => i.kind === 'text');
    s.journal.push(...s.retellIntro);
    render();
    renderCard();
  } else {
    enterScene(outputs);
  }
}

// --------------------------------------------------------------- guessing

function renderAsk(ask) {
  const choices = ask.choices.map((c, i) =>
    el('button', { class: `pic-choice${c.picture ? '' : ' text-only'}`, type: 'button', onclick: () => guess(i + 1) }, [
      c.picture ? el('img', { src: `assets/${c.picture}.png`, alt: '' }) : null,
      el('span', { text: c.text }),
    ]),
  );
  fill(ui.ask, [
    el('p', { class: 'kicker', text: 'Guess with the child' }),
    el('h2', { text: ask.prompt }),
    el('div', { class: 'pic-choices' }, choices),
  ]);
}

function guess(n) {
  show(send(String(n)));
}

// ------------------------------------------------------------------ retell

function renderCard(feedback = []) {
  const card = s.view.card;
  if (!card) return;
  const choices = card.choices.map((text, i) => {
    const n = i + 1;
    const pos = s.order.indexOf(n);
    const pic = card.pictures?.[i];
    return el('button', { class: `choice${pos >= 0 ? ' chosen' : ''}${pic ? ' with-pic' : ''}`, type: 'button', onclick: () => choose(n) }, [
      pos >= 0 ? el('span', { class: 'badge', text: String(pos + 1) }) : null,
      pic ? el('img', { src: `assets/${pic}.png`, alt: '' }) : null,
      el('span', { text }),
    ]);
  });
  fill(ui.card, [
    ...(card.number === 1 ? (s.retellIntro ?? []).map(itemNode) : []),
    el('p', { class: 'kicker', text: 'Tell it back' }),
    el('h2', { text: card.prompt }),
    card.order ? el('p', { class: 'hint', text: 'Tap them in order, first to last.' }) : null,
    el('div', { class: `choices${card.pictures?.some(Boolean) ? ' grid' : ''}` }, choices),
    card.order && s.order.length ? button('Start over', () => { s.order = []; renderCard(); }) : null,
    feedback.length ? el('div', { class: 'card-feedback' }, feedback.map(itemNode).filter(Boolean)) : null,
  ]);
  ui.title.textContent = 'The campfire';
  ui.progress.textContent = `${card.number} of ${card.count}`;
}

function choose(n) {
  const card = s.view.card;
  if (card.order) {
    if (!s.order.includes(n)) s.order.push(n);
    if (s.order.length < card.choices.length) return renderCard();
    answer(s.order.join(' '));
  } else {
    answer(String(n));
  }
}

function answer(text) {
  const before = s.view.card?.id;
  const outputs = send(text);
  s.order = [];
  const items = readable(outputs).filter((i) => i.kind === 'feedback' || i.kind === 'text');
  if (s.phase === 'done') return showCodex(outputs);
  const moved = s.view.card?.id !== before;
  if (moved) sound.play('parchment_turn', 0.6);
  renderCard(moved ? items.filter((i) => i.kind === 'feedback') : items);
}

function showCodex(outputs) {
  sound.play('oil_lamp_light');
  const done = markDone(s.chapter.id);
  const items = readable(outputs);
  const after = CHAPTERS[CHAPTERS.findIndex((c) => c.id === s.chapter.id) + 1];
  const marks = done.size;
  const last = !after;
  const told = s.chapter.title.toLowerCase().startsWith('the') ? s.chapter.title.toLowerCase() : `the story of ${s.chapter.title.toLowerCase()}`;
  fill(ui.codex, [
    el('h2', { text: last ? 'What happens next?' : 'Codex unlocked' }),
    el('p', { text: last ? 'The child holds the lamp, and the question stays open.' : `You told ${told} back to the child.` }),
    ...items.filter((i) => i.kind === 'note').map(itemNode),
    el('figure', { class: 'lamp' }, [
      el('img', { src: 'assets/heirloom_lamp.png', alt: `A small clay oil lamp with ${marks} scratched ${marks === 1 ? 'mark' : 'marks'}` }),
      el('figcaption', {
        text: last
          ? `The lamp has ${marks} ${marks === 1 ? 'mark' : 'marks'} now. It has passed from teller to teller since the garden, and now it is yours.`
          : `A new mark is scratched on the lamp. It has ${marks} ${marks === 1 ? 'mark' : 'marks'} now, one for each story told. It will pass down with the stories, and every teller will add one.`,
      }),
    ]),
    el('h3', { text: 'Hebrew words' }),
    el('div', { class: 'words' }, items.filter((i) => i.kind === 'word').map(wordNode)),
    el('p', { class: 'note', text: 'These words still await review by a Hebrew scholar.' }),
    el('div', { class: 'row' }, [
      after ? button(`Next: ${after.title}`, () => openChapter(after.id), 'primary') : null,
      button('All chapters', showPicker, last ? 'primary' : ''),
    ]),
  ]);
  render();
}

// ------------------------------------------------------------------ scroll

function openScroll() {
  sound.play('parchment_turn', 0.7);
  const marks = s.view?.scene?.marks ?? [];
  fill(ui.scroll, [
    el('div', { class: 'scroll-head' }, [el('h2', { text: 'The scroll' }), button('Close', closeScroll, 'small')]),
    el('p', { class: 'hint', text: 'Everything you have heard so far, in order.' }),
    ...s.journal.map(itemNode),
    marks.length ? el('h3', { text: 'Details from this scene' }) : null,
    ...marks.map((m) =>
      m.marked
        ? el('p', { class: 'feedback', text: `Remembered: ${m.label}` })
        : button(`Remember: ${m.label}`, () => { remember(m.number); openScroll(); }, 'chip'),
    ),
  ]);
  ui.scroll.hidden = false;
}

function closeScroll() {
  ui.scroll.hidden = true;
}

function toggleLayers() {
  s.layersOn = !s.layersOn;
  ui.layers.setAttribute('aria-pressed', String(s.layersOn));
  if (s.game) send('layers');
  toast(s.layersOn ? 'Layers on: each line shows if it is scripture, retelling, or daily life.' : 'Layers off.');
}

// ---------------------------------------------------------------- chapters

function showPicker() {
  const done = readDone();
  ui.codex.hidden = true;
  ui.card.hidden = true;
  ui.intro.hidden = true;
  fill(ui.picker, [
    el('p', { class: 'kicker', text: 'The Witnesses' }),
    el('h1', { text: 'Choose a story' }),
    el('p', { class: 'small', text: 'Each story is seen by someone at its edge. Every scripture line is quoted from the King James Version and checked word for word.' }),
    ...ACTS.map((act) =>
      el('section', { class: 'act' }, [
        el('h2', { text: `Act ${act.number}: ${act.title}` }),
        el('div', { class: 'chapter-grid' }, CHAPTERS.filter((c) => c.act === act.number).map((c) =>
          el('button', { class: `chapter-card${done.has(c.id) ? ' done' : ''}`, type: 'button', onclick: () => openChapter(c.id) }, [
            el('span', { class: 'chapter-number', text: `Chapter ${c.number}` }),
            el('span', { class: 'chapter-title', text: c.title }),
            el('span', { class: 'chapter-meta', text: `${c.witness} \u00b7 ${c.passages}` }),
            done.has(c.id) ? el('span', { class: 'chapter-done', text: 'Told' }) : null,
          ]),
        )),
      ]),
    ),
  ]);
  ui.picker.hidden = false;
  ui.title.textContent = '';
  ui.progress.textContent = '';
}

/** Hills and peaks are part of a painted backdrop already, so the drawn ones are left out. */
function withoutPaintedTerrain(scene) {
  return { ...scene, props: (scene.props ?? []).filter((p) => p.kind !== 'hilltop' && p.kind !== 'peak') };
}

async function openChapter(id) {
  const chapter = CHAPTERS.find((c) => c.id === id) ?? CHAPTERS[0];
  ui.picker.hidden = true;
  ui.codex.hidden = true;
  ui.card.hidden = true;
  const [set, text] = await Promise.all([loadSet(chapter.id), loadChapterText(chapter.id)]);
  s.chapter = chapter;
  setPeopleStyle(chapter.id.startsWith('01-') ? 'eden' : 'robes');
  s.set = set;
  s.game = new WitnessGame(text);
  s.journal = [];
  s.captions = [];
  s.captionShown = null;
  ui.caption.hidden = true;
  const opening = JSON.parse(s.game.start());
  if (s.layersOn) s.game.input('layers');
  refreshView();
  s.scene = null;
  try {
    history.replaceState(null, '', `?chapter=${chapter.id}`);
  } catch {
    // Some hosts refuse history changes; the game still plays.
  }
  fill(ui.intro.querySelector('.intro-body'), [
    el('p', { class: 'kicker', text: `Chapter ${chapter.number} \u00b7 ${chapter.passages}` }),
    el('h1', { text: chapter.title }),
    ...(set.intro ?? []).map((t) => el('p', { text: t })),
    el('p', { text: 'Move with the arrow keys or WASD, or tap where you want to go. A glowing marker shows where the story is waiting for you. Tap the small lights to remember what you saw.' }),
    el('div', { class: 'row' }, [
      button('Begin', () => {
        ui.intro.hidden = true;
        sound.unlock().then(startLoops);
        enterScene(opening);
      }, 'primary'),
      button('All chapters', showPicker),
    ]),
  ]);
  ui.intro.classList.toggle('plain', !set.titleArt);
  ui.canvas.setAttribute('aria-label', `The scene. Tap or use the arrow keys to move the ${chapter.witness.replace(/^an? /i, '').toLowerCase()}.`);
  ui.intro.hidden = false;
}

// -------------------------------------------------------------------- loop

function bounds() {
  if (s.scene?.mode === 'garden') return BOUNDS;
  return playerBounds(playerKind(), s.set?.bounds);
}

function update(dt, now) {
  if (!s.scene || s.scene.mode === 'campfire' || s.scene.mode === 'blank') return;
  const lion = s.lion;
  const before = { x: lion.x, y: lion.y };
  const speed = PLAYER_SPEED[playerKind()] ?? 140;
  const dir = keyDirection(s.keys);
  if (dir.x || dir.y) {
    s.target = null;
    Object.assign(lion, clamp({ x: lion.x + dir.x * speed * dt, y: lion.y + dir.y * speed * dt }, bounds()));
  } else if (s.target) {
    Object.assign(lion, stepToward(lion, s.target, speed, dt));
    if (lion.x === s.target.x && lion.y === s.target.y) s.target = null;
  }
  const dx = lion.x - before.x;
  const dy = lion.y - before.y;
  lion.moving = dx !== 0 || dy !== 0;
  if (dx) lion.facing = Math.sign(dx);
  if (lion.moving) {
    lion.poseUntil = 0;
    lion.heading = Math.abs(dy) > Math.abs(dx) * 1.2 ? (dy < 0 ? 'up' : 'down') : 'side';
  }
  if (now > lion.poseUntil) lion.pose = 'walk';

  towProp();
  sound.setLoopGain('gentle_river', riverGain(lion.y));
  checkRegion();
  checkNear();
  for (const a of s.actors) {
    const p = stepToward(a, a.goal, 60, dt);
    a.moving = p.x !== a.x || p.y !== a.y;
    if (p.x !== a.x) a.facing = Math.sign(p.x - a.x);
    Object.assign(a, p);
  }
  updateAnimals(dt);
}

/** A scene can name a prop the player pulls along, such as a cart. */
function towProp() {
  const prop = s.scene?.tow && (s.scene.props ?? []).find((p) => p.id === s.scene.tow);
  if (!prop) return;
  prop.x = s.lion.x - (s.lion.facing ?? 1) * 56;
  prop.y = s.lion.y + 4;
}

function checkRegion() {
  const places = s.view?.scene?.places ?? [];
  if (!places.length || s.captionShown) return;
  const region = regionAt(s.lion, s.set?.regions ?? []);
  if (region === s.region) return;
  s.region = region;
  if (region && places.some((p) => p.id === region)) show(send(`go ${region}`));
}

function checkNear() {
  const step = next();
  if (step?.kind !== 'near' || s.captionShown) return;
  const point = targetPoint(s.set, step, s.actors);
  if (point && Math.hypot(point.x - s.lion.x, point.y - s.lion.y) < NEAR_DISTANCE) {
    s.target = null;
    show(send(`near ${step.target}`));
  }
}

function updateAnimals(dt) {
  const effects = s.scene.effects ?? {};
  const man = s.actors.find((a) => a.id === 'man');
  const door = s.set?.spots?.ark;
  s.animals.forEach((a, i) => {
    if (a.gone) return;
    if (effects.board && door && a.pairs) {
      // Two and two into the ark (Genesis 7:9).
      a.goal = { x: door.x - 90, y: door.y + 40 };
      if (Math.hypot(a.x - a.goal.x, a.y - a.goal.y) < 6) a.gone = true;
    } else if (effects.gather && man && a.kind !== 'bird') {
      a.goal = { x: man.x + 40 + (i % 5) * 26, y: man.y + 30 + Math.floor(i / 5) * 24 };
    } else if (!a.goal || (a.wait -= dt) < 0) {
      const r = a.rand;
      const shepherd = s.actors.find((p) => p.id === 'abel');
      if (a.kind === 'bird') a.goal = { x: 100 + r() * 760, y: 150 + r() * 300 };
      else if (a.flock && shepherd) a.goal = { x: shepherd.x - 120 + r() * 160, y: shepherd.y + 30 + r() * 120 };
      else if (a.pairs) a.goal = { x: 40 + r() * 120, y: 380 + r() * 180 };
      else if (s.scene.herdArea) {
        const area = s.scene.herdArea;
        a.goal = { x: area.x + r() * area.w, y: area.y + r() * area.h };
      } else a.goal = { x: 660 + r() * 270, y: 400 + r() * 170 };
      a.wait = 3 + r() * 5;
      a.rest = ['stand', 'graze', 'down'][Math.floor(r() * 3)];
    }
    const p = stepToward(a, a.goal, a.kind === 'bird' ? 90 : effects.board ? 40 : 22, dt);
    a.moving = p.x !== a.x || p.y !== a.y;
    if (p.x !== a.x) a.facing = Math.sign(p.x - a.x);
    Object.assign(a, p);
  });
}

function draw(t) {
  const scene = s.scene;
  if (!scene) {
    ctx.fillStyle = '#0c0a08';
    ctx.fillRect(0, 0, WORLD.width, WORLD.height);
    return;
  }
  if (scene.mode === 'campfire') {
    drawCampfire(ctx, t, scene);
  } else {
    const garden = scene.mode === 'garden';
    let painted = false;
    if (garden) drawGarden(ctx, t, scene);
    else if (scene.backdrop !== false && drawBackdrop(ctx, s.view?.scene?.id, WORLD.width, WORLD.height)) painted = true;
    else drawLand(ctx, t, scene);
    const animals = s.animals.filter((a) => !a.gone);
    const ground = animals.filter((a) => a.kind !== 'bird');
    const kind = playerKind();
    const sprites = [
      ...(garden ? scenery(scene).map((item) => ({ y: item.y, draw: () => drawScenery(ctx, item, t) })) : propSprites(ctx, painted ? withoutPaintedTerrain(scene) : scene, t)),
      ...ground.map((a) => ({ y: a.y, draw: () => drawBeast(ctx, a, t) })),
      ...s.actors.map((p) => ({ y: p.y + 20, draw: () => drawPerson(ctx, p, t) })),
      { y: kind === 'dove' ? 9999 : s.lion.y + 10, draw: () => drawPlayer(ctx, kind, s.lion, t) },
    ].sort((a, b) => a.y - b.y);
    for (const sprite of sprites) sprite.draw();
    drawEffects(ctx, t, scene.effects ?? {}, s.actors);
    if (!garden) drawWeather(ctx, t, scene.effects ?? {}, s.actors);
    for (const a of animals) if (a.kind === 'bird') drawAnimal(ctx, a, t);
    drawLightOverlay(ctx, scene.light);
    const point = !s.captionShown && s.phase === 'scene' ? targetPoint(s.set, next(), s.actors) : null;
    if (point) drawMarker(ctx, point, t);
  }
  if (s.phase === 'scene') for (const m of s.motes) drawMote(ctx, m, t);
}

// The camera. On wide screens the whole world fits. On a phone held
// upright the world fills the screen's height and follows the player.
const cam = { scale: 1, viewW: WORLD.width, x0: 0, dpr: 1 };

function resize() {
  const box = ui.stage.getBoundingClientRect();
  let w;
  let h;
  if (box.width / box.height < 1.1) {
    w = Math.floor(box.width);
    h = Math.floor(Math.min(box.height * 0.62, box.width * 1.4));
  } else {
    const fit = Math.min(box.width / WORLD.width, box.height / WORLD.height);
    w = Math.floor(WORLD.width * fit);
    h = Math.floor(WORLD.height * fit);
  }
  cam.scale = h / WORLD.height;
  cam.viewW = Math.min(WORLD.width, w / cam.scale);
  w = Math.floor(cam.viewW * cam.scale);
  Object.assign(ui.canvas.style, { width: `${w}px`, height: `${h}px` });
  cam.dpr = window.devicePixelRatio || 1;
  ui.canvas.width = Math.round(w * cam.dpr);
  ui.canvas.height = Math.round(h * cam.dpr);
}

function placeCamera(dt) {
  const free = s.scene && s.scene.mode !== 'campfire';
  const focus = free ? s.lion.x : WORLD.width / 2;
  const goal = Math.min(WORLD.width - cam.viewW, Math.max(0, focus - cam.viewW / 2));
  cam.x0 += (goal - cam.x0) * Math.min(1, dt * 4);
  const k = cam.scale * cam.dpr;
  ctx.setTransform(k, 0, 0, k, -cam.x0 * k, 0);
}

function screenPoint(p) {
  const rect = ui.canvas.getBoundingClientRect();
  return { x: rect.left + (p.x - cam.x0) * cam.scale, y: rect.top + p.y * cam.scale };
}

function pointerToWorld(e) {
  const rect = ui.canvas.getBoundingClientRect();
  return { x: cam.x0 + (e.clientX - rect.left) / cam.scale, y: (e.clientY - rect.top) / cam.scale };
}

function frame(last) {
  return (now) => {
    const dt = Math.min(0.05, (now - last) / 1000);
    update(dt, now);
    placeCamera(dt);
    draw(now / 1000);
    requestAnimationFrame(frame(now));
  };
}

// ------------------------------------------------------------------- input

function bindInput() {
  window.addEventListener('keydown', (e) => {
    const key = e.key.length === 1 ? e.key.toLowerCase() : e.key;
    if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(key)) e.preventDefault();
    if ((key === ' ' || key === 'Enter') && s.captionShown && !(e.target instanceof HTMLButtonElement)) {
      e.preventDefault();
      advanceCaption();
      return;
    }
    if (key === 'Escape') closeScroll();
    s.keys.add(key);
  });
  window.addEventListener('keyup', (e) => s.keys.delete(e.key.length === 1 ? e.key.toLowerCase() : e.key));
  window.addEventListener('blur', () => s.keys.clear());
  ui.canvas.addEventListener('pointerdown', (e) => {
    const p = pointerToWorld(e);
    const mote = s.motes.find((m) => Math.hypot(m.x - p.x, m.y - p.y) < MOTE_RADIUS);
    if (mote && s.phase === 'scene') return remember(mote.number);
    if (s.captionShown) return advanceCaption();
    if (s.scene && s.scene.mode !== 'campfire') s.target = clamp(p, bounds());
  });
  ui.captionNext.addEventListener('click', advanceCaption);
  ui.layers.addEventListener('click', toggleLayers);
  ui.scrollButton.addEventListener('click', () => (ui.scroll.hidden ? openScroll() : closeScroll()));
  ui.sound.setAttribute('aria-pressed', String(!sound.muted));
  ui.sound.addEventListener('click', () => {
    sound.setMuted(!sound.muted);
    ui.sound.setAttribute('aria-pressed', String(!sound.muted));
    toast(sound.muted ? 'Sound off.' : 'Sound on.');
  });
  new ResizeObserver(resize).observe(ui.stage);
}

// -------------------------------------------------------------------- boot

async function boot() {
  loadArt('assets/').then(setArt);
  await init();
  bindInput();
  resize();
  requestAnimationFrame(frame(performance.now()));
  const wanted = new URLSearchParams(location.search).get('chapter');
  if (wanted && CHAPTERS.some((c) => c.id === wanted)) await openChapter(wanted);
  else showPicker();
}

boot().catch((err) => {
  console.error(err);
  ui.picker.hidden = false;
  ui.picker.append(el('p', { class: 'error', text: `The game could not load: ${err.message}` }));
});

// For tests: exposes state and the moves a player makes.
window.__witness = {
  state: s,
  remember,
  advanceCaption,
  goOn,
  doTask,
  guess,
  openChapter,
  target: () => targetPoint(s.set, next(), s.actors),
  screenPoint,
  soundsLoaded: () => sound.buffers.size,
};
