// Boots the game: loads the wasm engine, runs the canvas loop, and keeps
// the panel in step with the engine's view. The engine decides what
// happens; this file only shows it and sends the player's commands.

import init, { WitnessGame } from '../pkg/witness_wasm.js';
import { WORLD, REGIONS, regionAt, clamp, stepToward, keyDirection, toWorld, rng } from './world.js';
import { readable, pages } from './story.js';
import { sceneState, isCampfire } from './cues.js';
import { drawGarden, drawLightOverlay, drawLion, drawAnimal, drawPerson, drawEffects, drawCampfire, scenery, drawScenery, setArt } from './draw.js';
import { loadArt } from './assets.js';
import { el, itemNode, wordNode, button, fill, capitalize } from './ui.js';

const LION_SPEED = 150;
const $ = (id) => document.getElementById(id);

const ui = {
  canvas: $('world'),
  title: $('scene-title'),
  progress: $('progress'),
  log: $('log'),
  actions: $('actions'),
  card: $('card'),
  codex: $('codex'),
  intro: $('intro'),
  layers: $('layers'),
};
const ctx = ui.canvas.getContext('2d');

const s = {
  game: null,
  view: null,
  mode: 'explore', // explore | story | marks | retell | done
  seen: new Set(),
  scene: null, // sceneState
  storyPages: [],
  lion: { x: 760, y: 470, facing: -1, pose: 'walk', moving: false, poseUntil: 0 },
  target: null,
  keys: new Set(),
  region: null,
  animals: [],
  actors: [],
  lionToApplied: false,
  order: [],
  layersOn: false,
};

// ------------------------------------------------------------------ engine

function send(command) {
  return JSON.parse(s.game.input(command));
}

function refreshView() {
  s.view = JSON.parse(s.game.view());
  return s.view;
}

function markSeen(outputs) {
  for (const o of outputs) if (o.type === 'text') s.seen.add(o.value.id);
  updateSceneState();
}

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

/** Actors glide toward where the scene state wants them. */
function syncActors() {
  const wanted = s.scene.actors ?? [];
  s.actors = wanted.map((w) => {
    const have = s.actors.find((a) => a.id === w.id);
    return have ? { ...w, x: have.x, y: have.y, goal: { x: w.x, y: w.y } } : { ...w, goal: { x: w.x, y: w.y } };
  });
}

// ------------------------------------------------------------------ scenes

function enterScene(outputs) {
  refreshView();
  s.seen = new Set();
  s.lionToApplied = false;
  s.actors = [];
  s.target = null;
  s.region = null;
  markSeen(outputs);
  if (s.scene?.lion) Object.assign(s.lion, s.scene.lion, { pose: 'walk', moving: false });
  spawnAnimals(s.scene?.animals);
  fill(ui.log, readable(outputs).map(itemNode));
  setMode('explore');
}

function spawnAnimals(amount) {
  const counts = { many: [4, 3, 2, 2, 6], few: [2, 2, 1, 1, 3] }[amount] ?? [0, 0, 0, 0, 0];
  const rand = rng(42);
  s.animals = [];
  const kinds = ['cow', 'lamb', 'goat', 'deer', 'bird'];
  kinds.forEach((kind, k) => {
    for (let i = 0; i < counts[k]; i++) {
      const x = 640 + rand() * 280;
      const y = kind === 'bird' ? 180 + rand() * 200 : 400 + rand() * 160;
      s.animals.push({ kind, x, y, facing: 1, seed: i * 3 + k, rand: rng(i * 17 + k * 101), goal: null, wait: rand() * 3 });
    }
  });
}

// -------------------------------------------------------------------- modes

function setMode(mode) {
  s.mode = mode;
  const v = s.view;
  ui.card.hidden = mode !== 'retell';
  ui.codex.hidden = mode !== 'done';
  if (v.scene) {
    ui.title.textContent = v.scene.title;
    ui.progress.textContent = `${v.scene.number} of ${v.scene.count}`;
  } else if (v.phase === 'retell') {
    ui.title.textContent = 'The campfire';
    ui.progress.textContent = v.card ? `${v.card.number} of ${v.card.count}` : '';
  }
  renderActions();
  if (mode === 'retell') renderCard();
}

function renderActions() {
  const v = s.view;
  const scene = v.scene;
  const nodes = [];
  if (s.mode === 'story') {
    nodes.push(button('Continue', continueStory, 'primary'));
  } else if (s.mode === 'explore' && scene) {
    if (!isCampfire(scene.id)) {
      for (const verb of scene.tasks) nodes.push(button(capitalize(verb), () => doTask(verb)));
    }
    if (!scene.watched) {
      nodes.push(button(isCampfire(scene.id) ? 'Listen' : 'Watch', watch, 'primary'));
    } else {
      nodes.push(button('Go on', next, 'primary'));
    }
  } else if (s.mode === 'marks' && scene) {
    nodes.push(el('p', { class: 'hint', text: 'Tap a detail to remember it at the campfire.' }));
    for (const m of scene.marks) {
      nodes.push(button(m.label, () => mark(m.number), m.marked ? 'chip marked' : 'chip'));
    }
    nodes.push(button('Go on', next, 'primary'));
  }
  fill(ui.actions, nodes);
}

function log(outputs, { replace = false } = {}) {
  const nodes = readable(outputs).map(itemNode);
  if (replace) fill(ui.log, nodes);
  else ui.log.append(...nodes.filter(Boolean));
  ui.log.scrollTop = ui.log.scrollHeight;
}

// ------------------------------------------------------------------ actions

function doTask(verb) {
  const outputs = send(`do ${verb}`);
  log(outputs);
  const poses = { rest: 'rest', drink: 'drink', roar: 'roar', graze: 'drink' };
  s.lion.pose = poses[verb] ?? 'walk';
  s.lion.poseUntil = performance.now() + 2600;
  s.target = null;
}

function watch() {
  const outputs = send('watch');
  refreshView();
  s.storyPages = pages(readable(outputs));
  ui.log.replaceChildren();
  continueStory();
}

function continueStory() {
  const page = s.storyPages.shift();
  if (!page) {
    setMode(s.view.scene?.marks?.length ? 'marks' : 'explore');
    return;
  }
  ui.log.append(...page.map(itemNode).filter(Boolean));
  ui.log.scrollTop = ui.log.scrollHeight;
  for (const item of page) if (item.kind === 'text') s.seen.add(item.id);
  updateSceneState();
  setMode('story');
}

function mark(number) {
  log(send(`mark ${number}`));
  refreshView();
  renderActions();
}

function next() {
  const outputs = send('next');
  refreshView();
  if (s.view.phase === 'retell') {
    s.scene = { mode: 'campfire', sky: [] };
    log(outputs, { replace: true });
    s.order = [];
    setMode('retell');
  } else {
    enterScene(outputs);
  }
}

function toggleLayers() {
  s.layersOn = !s.layersOn;
  log(send('layers'));
  ui.layers.setAttribute('aria-pressed', String(s.layersOn));
}

// ------------------------------------------------------------------ retell

function renderCard(feedback = []) {
  const card = s.view.card;
  if (!card) return;
  const choices = card.choices.map((text, i) => {
    const n = i + 1;
    const pos = s.order.indexOf(n);
    const badge = pos >= 0 ? el('span', { class: 'badge', text: String(pos + 1) }) : null;
    return el('button', { class: `choice${pos >= 0 ? ' chosen' : ''}`, type: 'button', onclick: () => choose(n) }, [badge, text]);
  });
  fill(ui.card, [
    el('p', { class: 'card-count', text: `${card.number} of ${card.count}` }),
    el('h2', { text: card.prompt }),
    card.order ? el('p', { class: 'hint', text: 'Tap them in order, first to last.' }) : null,
    el('div', { class: 'choices' }, choices),
    card.order && s.order.length ? button('Start over', () => { s.order = []; renderCard(); }) : null,
    feedback.length ? el('div', { class: 'card-feedback' }, feedback.map(itemNode).filter(Boolean)) : null,
  ]);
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
  const outputs = send(text);
  s.order = [];
  const before = s.view.card?.id;
  refreshView();
  const items = readable(outputs).filter((i) => i.kind === 'feedback' || i.kind === 'text');
  if (s.view.phase === 'done') return showCodex(outputs);
  const moved = s.view.card?.id !== before;
  renderCard(moved ? items.filter((i) => i.kind === 'feedback') : items);
}

function showCodex(outputs) {
  const items = readable(outputs);
  const words = items.filter((i) => i.kind === 'word');
  const notes = items.filter((i) => i.kind === 'note');
  fill(ui.codex, [
    el('h2', { text: 'Codex unlocked' }),
    el('p', { text: 'You told the whole story back to the child.' }),
    ...notes.map(itemNode),
    el('figure', { class: 'lamp' }, [
      el('img', { src: 'assets/heirloom_lamp.png', alt: 'A small clay oil lamp with one scratched mark' }),
      el('figcaption', { text: "The old woman scratches one mark on her lamp. It will pass down with the story, and every teller after her will add one." }),
    ]),
    el('h3', { text: 'Hebrew words' }),
    el('div', { class: 'words' }, words.map(wordNode)),
    el('p', { class: 'note', text: 'These words still await review by a Hebrew scholar.' }),
    button('Play again', () => location.reload(), 'primary'),
  ]);
  s.mode = 'done';
  ui.card.hidden = true;
  ui.codex.hidden = false;
  ui.title.textContent = 'The campfire';
  ui.progress.textContent = '';
  fill(ui.actions, []);
}

// -------------------------------------------------------------------- loop

function update(dt, now) {
  if (!s.scene || s.scene.mode !== 'garden') return;
  const lion = s.lion;
  const before = { x: lion.x, y: lion.y };
  const dir = keyDirection(s.keys);
  let moving = false;
  if (dir.x || dir.y) {
    s.target = null;
    const p = clamp({ x: lion.x + dir.x * LION_SPEED * dt, y: lion.y + dir.y * LION_SPEED * dt });
    if (dir.x) lion.facing = Math.sign(dir.x);
    Object.assign(lion, p);
    moving = true;
  } else if (s.target) {
    const p = stepToward(lion, s.target, LION_SPEED, dt);
    if (p.x !== lion.x) lion.facing = Math.sign(p.x - lion.x);
    moving = p.x !== lion.x || p.y !== lion.y;
    Object.assign(lion, p);
    if (!moving) s.target = null;
  }
  lion.moving = moving;
  lion.heading = headingOf(lion.x - before.x, lion.y - before.y, lion.heading);
  if (moving) lion.poseUntil = 0;
  if (now > lion.poseUntil) lion.pose = 'walk';

  checkRegion();
  for (const a of s.actors) {
    const p = stepToward(a, a.goal, 60, dt);
    a.moving = p.x !== a.x || p.y !== a.y;
    if (p.x !== a.x) a.facing = Math.sign(p.x - a.x);
    Object.assign(a, p);
  }
  updateAnimals(dt);
}

/** Which way the lion is walking: up or down the screen, or sideways. */
function headingOf(dx, dy, previous = 'side') {
  if (!dx && !dy) return previous;
  if (Math.abs(dy) > Math.abs(dx) * 1.2) return dy < 0 ? 'up' : 'down';
  return 'side';
}

function checkRegion() {
  const places = s.view?.scene?.places ?? [];
  if (!places.length || s.mode === 'story') return;
  const region = regionAt(s.lion);
  if (region === s.region) return;
  s.region = region;
  if (region && places.some((p) => p.id === region)) {
    log(send(`go ${region}`));
    refreshView();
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
      a.goal = a.kind === 'bird'
        ? { x: 100 + r() * 760, y: 150 + r() * 300 }
        : { x: 660 + r() * 270, y: 400 + r() * 170 };
      a.wait = 3 + r() * 5;
      a.rest = ['stand', 'graze', 'down'][Math.floor(r() * 3)];
    }
    const speed = a.kind === 'bird' ? 90 : 22;
    const p = stepToward(a, a.goal, speed, dt);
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
    return;
  }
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
}

function resize() {
  const dpr = window.devicePixelRatio || 1;
  const rect = ui.canvas.getBoundingClientRect();
  ui.canvas.width = Math.round(rect.width * dpr);
  ui.canvas.height = Math.round(rect.height * dpr);
  ctx.setTransform(ui.canvas.width / WORLD.width, 0, 0, ui.canvas.height / WORLD.height, 0, 0);
}

function frame(last) {
  return (now) => {
    const dt = Math.min(0.05, (now - last) / 1000);
    update(dt, now);
    draw(now / 1000);
    requestAnimationFrame(frame(now));
  };
}

// ------------------------------------------------------------------ input

function bindInput() {
  window.addEventListener('keydown', (e) => {
    const key = e.key.length === 1 ? e.key.toLowerCase() : e.key;
    if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(key)) e.preventDefault();
    if ((key === ' ' || key === 'Enter') && s.mode === 'story' && !(e.target instanceof HTMLButtonElement)) {
      e.preventDefault();
      continueStory();
      return;
    }
    s.keys.add(key);
  });
  window.addEventListener('keyup', (e) => s.keys.delete(e.key.length === 1 ? e.key.toLowerCase() : e.key));
  window.addEventListener('blur', () => s.keys.clear());
  ui.canvas.addEventListener('pointerdown', (e) => {
    if (s.scene?.mode !== 'garden') {
      if (s.mode === 'story') continueStory();
      return;
    }
    s.target = clamp(toWorld({ x: e.clientX, y: e.clientY }, ui.canvas.getBoundingClientRect()));
  });
  ui.layers.addEventListener('click', toggleLayers);
  window.addEventListener('resize', resize);
}

// -------------------------------------------------------------------- boot

async function boot() {
  loadArt('assets/').then(setArt);
  await init();
  s.game = WitnessGame.eden();
  const opening = JSON.parse(s.game.start());
  enterScene(opening);
  bindInput();
  resize();
  requestAnimationFrame(frame(performance.now()));
  $('begin').disabled = false;
  $('begin').addEventListener('click', () => {
    ui.intro.hidden = true;
  });
}

boot().catch((err) => {
  console.error(err);
  ui.intro.querySelector('.intro-body').append(el('p', { class: 'error', text: `The game could not load: ${err.message}` }));
});

// For tests: exposes state without affecting play.
window.__witness = { state: s, REGIONS };
