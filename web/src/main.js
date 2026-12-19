// Boots the game and keeps the screen in step with the engine.
//
// The engine (Rust, as wasm) decides what happens. This file draws the
// world, shows story lines one at a time as captions, and turns what the
// player does in the world (walking near someone, resting, tapping a
// light, guessing) into the engine's commands.

import init, { WitnessGame } from '../pkg/witness_wasm.js';
import { WORLD, REGIONS, regionAt, clamp, stepToward, keyDirection, rng } from './world.js';
import { readable } from './story.js';
import { sceneState, isCampfire, targetPoint, NEAR_DISTANCE } from './cues.js';
import {
  drawGarden, drawLightOverlay, drawLion, drawAnimal, drawPerson, drawEffects, drawCampfire,
  scenery, drawScenery, setArt, drawMote, drawMarker,
} from './draw.js';
import { loadArt } from './assets.js';
import { Sound } from './audio.js';
import { SOUND_FILES, LINE_SOUNDS, riverGain } from './sounds.js';
import { el, itemNode, wordNode, button, fill, capitalize } from './ui.js';

const LION_SPEED = 150;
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
  layers: $('layers'),
  scrollButton: $('scroll-button'),
  sound: $('sound'),
};
const ctx = ui.canvas.getContext('2d');
const sound = new Sound('assets/sound/', SOUND_FILES);

const s = {
  game: null,
  view: null,
  phase: 'scene', // scene | retell | done
  seen: new Set(),
  scene: null,
  captions: [], // story items waiting to be shown
  captionShown: null,
  journal: [], // every story item shown, for the Scroll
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

// --------------------------------------------------------------- captions

/** Queues engine output: story lines become captions; feedback becomes a toast. */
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
    if (LINE_SOUNDS[item.id]) sound.play(LINE_SOUNDS[item.id]);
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
  s.scene = sceneState(id, s.seen);
  syncActors();
  if (s.scene.lionTo && !s.lionToApplied) {
    s.target = { ...s.scene.lionTo };
    s.lionToApplied = true;
  }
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
  updateSceneState();
  if (s.scene?.lion) Object.assign(s.lion, s.scene.lion, { pose: 'walk', moving: false });
  spawnAnimals(s.scene?.animals);
  if (s.scene?.mode === 'garden') {
    sound.loop('soft_ambient_garden', 0.45);
    sound.loop('gentle_river', riverGain(s.lion.y));
  } else {
    sound.stopLoops();
  }
  show(outputs);
}

function spawnAnimals(amount) {
  const counts = { many: [4, 3, 2, 2, 6], few: [2, 2, 1, 1, 3] }[amount] ?? [0, 0, 0, 0, 0];
  const rand = rng(42);
  s.animals = [];
  ['cow', 'lamb', 'goat', 'deer', 'bird'].forEach((kind, k) => {
    for (let i = 0; i < counts[k]; i++) {
      const x = 640 + rand() * 280;
      const y = kind === 'bird' ? 180 + rand() * 200 : 400 + rand() * 160;
      s.animals.push({ kind, x, y, facing: 1, seed: i * 3 + k, rand: rng(i * 17 + k * 101), goal: null, wait: rand() * 3 });
    }
  });
}

/** Lights for details the player can now remember, gathered near the lion or the fire. */
function updateMotes() {
  const marks = (s.view?.scene?.marks ?? []).filter((m) => !m.marked);
  s.motes = s.motes.filter((m) => marks.some((k) => k.number === m.number));
  const campfire = isCampfire(s.view?.scene?.id);
  for (const mark of marks) {
    if (s.motes.some((m) => m.number === mark.number)) continue;
    const i = s.motes.length;
    const base = campfire ? { x: 480, y: 330 } : s.lion;
    const angle = -Math.PI / 2 + (i - 1) * 0.9;
    const spot = clamp({ x: base.x + Math.cos(angle) * 70, y: base.y + Math.sin(angle) * 55 });
    s.motes.push({ number: mark.number, label: mark.label, ...spot });
  }
}

function remember(number) {
  sound.play('soft_light_burst', 0.35);
  show(send(`mark ${number}`));
}

// ---------------------------------------------------------------- the dock

/** Shows the objective, any guess, and the buttons that fit the moment. */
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
    const campfire = isCampfire(scene.id);
    if (!campfire) {
      for (const verb of scene.tasks) {
        const wanted = step?.kind === 'rest' && verb === 'rest';
        nodes.push(button(capitalize(verb), () => doTask(verb), wanted ? 'round wanted' : 'round'));
      }
      if (step?.kind === 'rest' && !scene.tasks.includes('rest')) {
        nodes.push(button('Rest', () => doTask('rest'), 'round wanted'));
      }
    }
    if (step?.kind === 'watch') nodes.push(button(campfire ? 'Listen' : 'Watch', () => show(send('watch')), 'primary'));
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
  if (s.phase === 'retell') {
    sound.stopLoops();
    s.scene = { mode: 'campfire', sky: [] };
    s.motes = [];
    s.order = [];
    // The campfire's opening lines sit at the top of the first card.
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
  const items = readable(outputs);
  fill(ui.codex, [
    el('h2', { text: 'Codex unlocked' }),
    el('p', { text: 'You told the whole story back to the child.' }),
    ...items.filter((i) => i.kind === 'note').map(itemNode),
    el('figure', { class: 'lamp' }, [
      el('img', { src: 'assets/heirloom_lamp.png', alt: 'A small clay oil lamp with one scratched mark' }),
      el('figcaption', { text: 'The old woman scratches one mark on her lamp. It will pass down with the story, and every teller after her will add one.' }),
    ]),
    el('h3', { text: 'Hebrew words' }),
    el('div', { class: 'words' }, items.filter((i) => i.kind === 'word').map(wordNode)),
    el('p', { class: 'note', text: 'These words still await review by a Hebrew scholar.' }),
    button('Play again', () => location.reload(), 'primary'),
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
  send('layers');
  toast(s.layersOn ? 'Layers on: each line shows if it is scripture, retelling, or daily life.' : 'Layers off.');
}

// -------------------------------------------------------------------- loop

function update(dt, now) {
  if (!s.scene || s.scene.mode !== 'garden') return;
  const lion = s.lion;
  const before = { x: lion.x, y: lion.y };
  const dir = keyDirection(s.keys);
  if (dir.x || dir.y) {
    s.target = null;
    Object.assign(lion, clamp({ x: lion.x + dir.x * LION_SPEED * dt, y: lion.y + dir.y * LION_SPEED * dt }));
  } else if (s.target) {
    Object.assign(lion, stepToward(lion, s.target, LION_SPEED, dt));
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

function checkRegion() {
  const places = s.view?.scene?.places ?? [];
  if (!places.length || s.captionShown) return;
  const region = regionAt(s.lion);
  if (region === s.region) return;
  s.region = region;
  if (region && places.some((p) => p.id === region)) show(send(`go ${region}`));
}

/** Plays a `near` beat when the lion reaches the person or spot. */
function checkNear() {
  const step = next();
  if (step?.kind !== 'near' || s.captionShown) return;
  const point = targetPoint(step, s.actors, REGIONS);
  if (point && Math.hypot(point.x - s.lion.x, point.y - s.lion.y) < NEAR_DISTANCE) {
    s.target = null;
    show(send(`near ${step.target}`));
  }
}

function updateAnimals(dt) {
  const gather = s.scene.effects?.gather;
  const man = s.actors.find((a) => a.id === 'man');
  s.animals.forEach((a, i) => {
    if (gather && man && a.kind !== 'bird') {
      a.goal = { x: man.x + 40 + (i % 5) * 26, y: man.y + 30 + Math.floor(i / 5) * 24 };
    } else if (!a.goal || (a.wait -= dt) < 0) {
      const r = a.rand;
      a.goal = a.kind === 'bird' ? { x: 100 + r() * 760, y: 150 + r() * 300 } : { x: 660 + r() * 270, y: 400 + r() * 170 };
      a.wait = 3 + r() * 5;
      a.rest = ['stand', 'graze', 'down'][Math.floor(r() * 3)];
    }
    const p = stepToward(a, a.goal, a.kind === 'bird' ? 90 : 22, dt);
    a.moving = p.x !== a.x || p.y !== a.y;
    if (p.x !== a.x) a.facing = Math.sign(p.x - a.x);
    Object.assign(a, p);
  });
}

function draw(t) {
  const scene = s.scene;
  if (!scene) return;
  if (scene.mode === 'campfire') {
    drawCampfire(ctx, t, scene);
  } else {
    drawGarden(ctx, t, scene);
    const ground = s.animals.filter((a) => a.kind !== 'bird');
    const sprites = [
      ...scenery(scene).map((item) => ({ y: item.y, draw: () => drawScenery(ctx, item, t) })),
      ...ground.map((a) => ({ y: a.y, draw: () => drawAnimal(ctx, a, t) })),
      ...s.actors.map((p) => ({ y: p.y + 20, draw: () => drawPerson(ctx, p, t) })),
      { y: s.lion.y + 10, draw: () => drawLion(ctx, s.lion, t) },
    ].sort((a, b) => a.y - b.y);
    for (const sprite of sprites) sprite.draw();
    drawEffects(ctx, t, scene.effects ?? {}, s.actors);
    for (const a of s.animals) if (a.kind === 'bird') drawAnimal(ctx, a, t);
    drawLightOverlay(ctx, scene.light);
    const point = !s.captionShown && s.phase === 'scene' ? targetPoint(next(), s.actors, REGIONS) : null;
    if (point) drawMarker(ctx, point, t);
  }
  if (s.phase === 'scene') for (const m of s.motes) drawMote(ctx, m, t);
}

// The camera. On wide screens the whole world fits. On a phone held
// upright the world fills the screen's height and follows the lion.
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

/** Moves the camera toward the lion (or the fire) and sets the drawing transform. */
function placeCamera(dt) {
  const focus = s.scene?.mode === 'garden' ? s.lion.x : WORLD.width / 2;
  const goal = Math.min(WORLD.width - cam.viewW, Math.max(0, focus - cam.viewW / 2));
  cam.x0 += (goal - cam.x0) * Math.min(1, dt * 4);
  const k = cam.scale * cam.dpr;
  ctx.setTransform(k, 0, 0, k, -cam.x0 * k, 0);
}

/** Screen position of a world point, in CSS pixels (used by tests). */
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
    if (s.scene?.mode === 'garden') s.target = clamp(p);
  });
  ui.captionNext.addEventListener('click', advanceCaption);
  ui.layers.addEventListener('click', toggleLayers);
  ui.sound.setAttribute('aria-pressed', String(!sound.muted));
  ui.sound.addEventListener('click', () => {
    sound.setMuted(!sound.muted);
    ui.sound.setAttribute('aria-pressed', String(!sound.muted));
    toast(sound.muted ? 'Sound off.' : 'Sound on.');
  });
  ui.scrollButton.addEventListener('click', () => (ui.scroll.hidden ? openScroll() : closeScroll()));
  new ResizeObserver(resize).observe(ui.stage);
}

// -------------------------------------------------------------------- boot

async function boot() {
  loadArt('assets/').then(setArt);
  await init();
  s.game = WitnessGame.eden();
  const opening = JSON.parse(s.game.start());
  refreshView();
  bindInput();
  resize();
  requestAnimationFrame(frame(performance.now()));
  $('begin').disabled = false;
  $('begin').addEventListener('click', () => {
    ui.intro.hidden = true;
    // Started inside the tap, as browsers require; sounds join as they load.
    sound.unlock().then(() => {
      if (s.scene?.mode === 'garden') sound.loop('soft_ambient_garden', 0.45);
    });
    enterScene(opening);
  });
}

boot().catch((err) => {
  console.error(err);
  ui.intro.querySelector('.intro-body').append(el('p', { class: 'error', text: `The game could not load: ${err.message}` }));
});

// For tests: exposes state and the moves a player makes.
window.__witness = { state: s, remember, advanceCaption, goOn, doTask, guess, target: () => targetPoint(next(), s.actors, REGIONS), screenPoint, soundsLoaded: () => sound.buffers.size, loops: () => [...sound.loops.keys()] };
