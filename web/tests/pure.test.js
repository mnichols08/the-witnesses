import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';

import { regionAt, clamp, stepToward, keyDirection, toWorld, rng, BOUNDS, EDEN_REGIONS } from '../src/world.js';
import { readable, lineIds, pages } from '../src/story.js';
import { sceneState, isCampfire, visionLayer, VISION_LAYER_NAMES, targetPoint } from '../src/cues.js';
import { SOUND_FILES, riverGain } from '../src/sounds.js';
import { CHAPTERS, ACTS } from '../src/sets/index.js';

const chapterText = (id) => readFileSync(new URL(`../../chapters/${id}.toml`, import.meta.url), 'utf8');
const loadSet = async (id) => (await import(`../src/sets/${id}.js`)).default;
const manifest = JSON.parse(readFileSync(new URL('../assets/manifest.json', import.meta.url), 'utf8'));

test('world geometry and movement', () => {
  assert.equal(regionAt({ x: 520, y: 330 }, EDEN_REGIONS), 'middle');
  assert.equal(regionAt({ x: 100, y: 400 }, EDEN_REGIONS), 'orchard');
  assert.equal(regionAt({ x: 520, y: 200 }, EDEN_REGIONS), null);
  assert.deepEqual(clamp({ x: -10, y: 0 }), { x: BOUNDS.minX, y: BOUNDS.minY });
  assert.deepEqual(stepToward({ x: 0, y: 0 }, { x: 100, y: 0 }, 10, 1), { x: 10, y: 0 });
  const d = keyDirection(new Set(['ArrowRight', 'ArrowDown']));
  assert.ok(Math.abs(Math.hypot(d.x, d.y) - 1) < 1e-9);
  assert.deepEqual(toWorld({ x: 50, y: 25 }, { left: 0, top: 0, width: 100, height: 50 }), { x: 480, y: 300 });
  assert.equal(rng(7)(), rng(7)());
});

test('story output keeps text and feedback, drops command hints', () => {
  const items = readable([
    { type: 'heading', value: 'The naming' },
    { type: 'system', value: 'Type `watch` when you are ready.' },
    { type: 'text', value: { id: 'a', text: 'A.', layer: 'scripture', reference: 'Genesis 2:19' } },
    { type: 'feedback', value: 'You will remember it.' },
    { type: 'text', value: { id: 'b', text: 'B.', layer: null, reference: null } },
  ]);
  assert.deepEqual(items.map((i) => i.kind), ['heading', 'text', 'feedback', 'text']);
  assert.deepEqual(pages(items).map((p) => p.length), [2, 2]);
  assert.deepEqual(lineIds([{ type: 'text', value: { id: 'x' } }]), ['x']);
});

test('the chapter list matches the chapter files and acts', () => {
  assert.ok(CHAPTERS.length >= 1);
  for (const c of CHAPTERS) {
    const text = chapterText(c.id);
    assert.ok(text.includes(`id = "${c.id}"`), `${c.id} file id`);
    assert.ok(text.includes(`number = ${c.number}`), `${c.id} number`);
    assert.ok(text.includes(`title = "${c.title}"`), `${c.id} title`);
    assert.ok(ACTS.some((a) => a.number === c.act), `${c.id} act`);
  }
});

test('every set points only at things its chapter has', async () => {
  for (const c of CHAPTERS) {
    const set = await loadSet(c.id);
    const text = chapterText(c.id);
    assert.equal(set.id, c.id);
    for (const id of Object.keys(set.scenes)) assert.ok(text.includes(`id = "${id}"`), `${c.id}: scene ${id}`);
    for (const id of text.matchAll(/\[\[scenes\]\]\nid = "([^"]+)"/g)) assert.ok(set.scenes[id[1]], `${c.id}: no look for scene ${id[1]}`);
    for (const id of Object.keys(set.cues)) assert.ok(text.includes(`id = "${id}"`), `${c.id}: cue ${id}`);
    for (const [id, name] of Object.entries(set.lineSounds ?? {})) {
      assert.ok(text.includes(`id = "${id}"`), `${c.id}: sound line ${id}`);
      assert.ok(SOUND_FILES.includes(name), `${c.id}: sound ${name}`);
    }
    // Every `near` target is an actor somewhere in the set, or a named spot.
    const actorIds = new Set(Object.values(set.scenes).flatMap((sc) => (sc.actors ?? []).map((a) => a.id)));
    for (const cue of Object.values(set.cues)) for (const a of [].concat(cue.add ?? [])) actorIds.add(a.id);
    for (const m of text.matchAll(/when = "near ([a-z0-9-]+)"/g)) {
      assert.ok(actorIds.has(m[1]) || set.spots?.[m[1]], `${c.id}: near ${m[1]}`);
    }
  }
});

test('scene state follows the story', async () => {
  const eden = await loadSet('01-eden');
  assert.ok(isCampfire(eden, 'first-telling'));
  assert.ok(!isCampfire(eden, 'naming'));
  const sleep = sceneState(eden, 'deep-sleep', new Set(['ds-2-21', 'ds-2-22']));
  assert.ok(sleep.actors.some((a) => a.id === 'woman'));
  assert.equal(sceneState(eden, 'nope').mode, 'blank');
  const flood = await loadSet('03-the-flood');
  const boarded = sceneState(flood, 'fl-boarding', new Set(['fl-7-16']));
  assert.equal(boarded.props.find((p) => p.id === 'ark').door, 'shut');
  assert.equal(boarded.actors.length, 0);
});

test('beats point the player at actors, spots and places', async () => {
  const eden = await loadSet('01-eden');
  const actors = [{ id: 'man', x: 430, y: 250 }];
  assert.deepEqual(targetPoint(eden, { kind: 'near', target: 'man' }, actors), { x: 430, y: 250 });
  assert.deepEqual(targetPoint(eden, { kind: 'near', target: 'east' }, actors), eden.spots.east);
  assert.deepEqual(targetPoint(eden, { kind: 'go', target: 'middle' }, actors), { x: 520, y: 330 });
  assert.equal(targetPoint(eden, { kind: 'watch' }), null);
});

test('the firelight picture follows the newest part of the telling', () => {
  assert.equal(visionLayer([]), null);
  assert.equal(visionLayer(['earth', 'deep', 'light']), 'vision_light');
  assert.equal(visionLayer(['two-trees', 'four-rivers', 'one-tree']), 'vision_two_trees');
  for (const name of VISION_LAYER_NAMES) assert.ok(manifest[name], `${name} in manifest`);
});

test('art and sound files exist', () => {
  const dir = new URL('../assets/', import.meta.url);
  for (const file of Object.values(manifest)) assert.ok(readFileSync(new URL(file, dir)).length > 0, file);
  for (const name of SOUND_FILES) assert.ok(existsSync(new URL(`../assets/sound/${name}.mp3`, import.meta.url)), `${name}.mp3`);
  assert.ok(riverGain(120) > riverGain(500));
});

/** Scenes of a chapter file with their intro line ids and beats, read from the TOML text. */
function chapterBeats(text) {
  const scenes = [];
  for (const block of text.split('\n[[scenes]]\n').slice(1)) {
    const body = block.split('\n[retell]')[0];
    const id = body.match(/^id = "([^"]+)"/)[1];
    const introBlock = body.match(/^intro = \[\n([\s\S]*?)\n\]/m);
    const intro = introBlock ? [...introBlock[1].matchAll(/id = "([^"]+)"/g)].map((m) => m[1]) : [];
    const beats = body.split('\n[[scenes.beats]]\n').slice(1).map((b) => ({
      id: b.match(/^id = "([^"]+)"/)[1],
      when: b.match(/^when = "([^"]+)"/m)[1],
      lines: [...b.match(/^lines = \[(.*)\]/m)[1].matchAll(/"([^"]+)"/g)].map((m) => m[1]),
    }));
    scenes.push({ id, intro, beats });
  }
  return scenes;
}

test('every near target is on screen and reachable when its beat comes', async () => {
  for (const c of CHAPTERS) {
    const set = await loadSet(c.id);
    for (const scene of chapterBeats(chapterText(c.id))) {
      const seen = new Set(scene.intro);
      for (const beat of scene.beats) {
        if (beat.when.startsWith('near ')) {
          const target = beat.when.slice(5);
          const state = sceneState(set, scene.id, seen);
          const point = (state.actors ?? []).find((a) => a.id === target) ?? set.spots?.[target];
          assert.ok(point, `${c.id} ${beat.id}: nothing called ${target} on screen`);
          assert.ok(point.x >= 20 && point.x <= 940 && point.y >= 40 && point.y <= 584, `${c.id} ${beat.id}: ${target} is off screen at ${point.x},${point.y}`);
        }
        for (const id of beat.lines) seen.add(id);
      }
    }
  }
});

test('painted sprites replace only plain props, and every sprite in the manifest exists', async () => {
  const { isPlain, poseFrame, spriteFor } = await import('../src/kit/sprites.js');
  assert.equal(spriteFor({ kind: 'ark', x: 0, y: 0, stage: 1 }), 'sprite_ark-frame');
  assert.equal(spriteFor({ kind: 'ark', x: 0, y: 0, stage: 3, door: 'open' }), 'sprite_ark-open');
  assert.equal(spriteFor({ kind: 'temple', x: 0, y: 0, stage: 0 }), 'sprite_temple-found');
  assert.equal(spriteFor({ kind: 'wall', x: 0, y: 0, window: 0.6, cord: true }), null);
  assert.equal(spriteFor({ kind: 'wall', x: 0, y: 0, fallen: true }), 'sprite_wall-fallen');
  assert.equal(spriteFor({ kind: 'stones', x: 0, y: 0, pillar: true }), 'sprite_stone-pillar');
  assert.equal(spriteFor({ kind: 'stones', x: 0, y: 0, n: 2 }), 'sprite_stone-pair');
  assert.equal(spriteFor({ kind: 'stones', x: 0, y: 0, n: 12 }), 'sprite_stones');
  assert.equal(spriteFor({ kind: 'jars', x: 0, y: 0, n: 6, broken: true }), 'sprite_jars-broken');
  assert.equal(spriteFor({ kind: 'lamp', x: 0, y: 0, stand: true }), 'sprite_lamp-stand');
  assert.equal(spriteFor({ kind: 'rock', x: 0, y: 0, r: 60, water: true }), 'sprite_rock-water');
  assert.equal(isPlain({ kind: 'altar', x: 1, y: 2, id: 'a' }), true);
  assert.equal(isPlain({ kind: 'altar', x: 1, y: 2, smoke: true }), false);
  assert.equal(isPlain({ kind: 'tower', x: 1, y: 2, stage: 2 }), false);
  assert.equal(poseFrame('sprite_camel', false, 3), 'sprite_camel_stand');
  assert.match(poseFrame('sprite_camel', true, 3), /^sprite_camel_walk_[01]$/);
  const sprites = Object.entries(manifest).filter(([name]) => name.startsWith('sprite_'));
  assert.ok(sprites.length > 0);
  for (const [, file] of sprites) assert.ok(existsSync(new URL(`../assets/${file}`, import.meta.url)), file);
  for (const base of ['robe-man', 'robe-woman', 'robe-child', 'camel', 'donkey']) {
    for (const pose of ['stand', 'walk_0', 'walk_1']) assert.ok(manifest[`sprite_${base}_${pose}`], `${base} ${pose}`);
  }
});
