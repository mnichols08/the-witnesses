import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

import { regionAt, clamp, stepToward, keyDirection, toWorld, rng, BOUNDS } from '../src/world.js';
import { readable, lineIds, pages } from '../src/story.js';
import { sceneState, isCampfire, visionLayer, VISION_LAYER_NAMES, SCENE_IDS, CUE_IDS, targetPoint, SPOTS } from '../src/cues.js';
import { REGIONS } from '../src/world.js';

const chapter = readFileSync(new URL('../../chapters/01-eden.toml', import.meta.url), 'utf8');

test('regions match the chapter place ids', () => {
  assert.equal(regionAt({ x: 520, y: 330 }), 'middle');
  assert.equal(regionAt({ x: 500, y: 140 }), 'river');
  assert.equal(regionAt({ x: 100, y: 400 }), 'orchard');
  assert.equal(regionAt({ x: 800, y: 500 }), 'meadow');
  assert.equal(regionAt({ x: 520, y: 200 }), null);
  for (const id of ['middle', 'river', 'orchard', 'meadow']) {
    assert.ok(chapter.includes(`id = "${id}"`), `chapter has place ${id}`);
  }
});

test('movement stays in bounds and stops at the target', () => {
  assert.deepEqual(clamp({ x: -10, y: 0 }), { x: BOUNDS.minX, y: BOUNDS.minY });
  assert.deepEqual(stepToward({ x: 0, y: 0 }, { x: 10, y: 0 }, 100, 1), { x: 10, y: 0 });
  assert.deepEqual(stepToward({ x: 0, y: 0 }, { x: 100, y: 0 }, 10, 1), { x: 10, y: 0 });
  const d = keyDirection(new Set(['ArrowRight', 'ArrowDown']));
  assert.ok(Math.abs(Math.hypot(d.x, d.y) - 1) < 1e-9);
  assert.deepEqual(toWorld({ x: 50, y: 25 }, { left: 0, top: 0, width: 100, height: 50 }), { x: 480, y: 300 });
  const a = rng(7);
  const b = rng(7);
  assert.equal(a(), b());
});

test('story output keeps text and feedback, drops command hints', () => {
  const items = readable([
    { type: 'heading', value: 'The naming' },
    { type: 'system', value: 'Type `watch` when you are ready.' },
    { type: 'system', value: '  1. The beasts formed out of the ground' },
    { type: 'text', value: { id: 'a', text: 'A.', layer: 'scripture', reference: 'Genesis 2:19' } },
    { type: 'feedback', value: 'You will remember it.' },
    { type: 'text', value: { id: 'b', text: 'B.', layer: null, reference: null } },
  ]);
  assert.deepEqual(items.map((i) => i.kind), ['heading', 'text', 'feedback', 'text']);
  assert.equal(items[1].layerLabel, 'Scripture');
  assert.deepEqual(pages(items).map((p) => p.length), [2, 2]);
  assert.deepEqual(lineIds([{ type: 'text', value: { id: 'x' } }, { type: 'heading', value: 'h' }]), ['x']);
});

test('every cue and scene points at something in the chapter', () => {
  for (const id of SCENE_IDS) assert.ok(chapter.includes(`id = "${id}"`), `scene ${id}`);
  for (const id of CUE_IDS) assert.ok(chapter.includes(`id = "${id}"`), `line ${id}`);
});

test('scene state follows the story', () => {
  assert.ok(isCampfire('first-telling'));
  assert.ok(!isCampfire('naming'));
  const sleep = sceneState('deep-sleep', new Set(['ds-2-21', 'ds-2-22']));
  assert.ok(sleep.actors.some((a) => a.id === 'woman'));
  assert.equal(sleep.effects.glow, null);
  const cool = sceneState('cool-of-day', new Set(['cd-3-8']));
  assert.equal(cool.actors.find((a) => a.id === 'man').x, 150);
  assert.ok(cool.effects.wind);
  const sky = sceneState('first-telling', new Set(['ft-1-1', 'ft-1-3']));
  assert.deepEqual(sky.sky, ['earth', 'light']);
  assert.equal(sceneState('nope').mode, 'blank');
});

test('every art file in the manifest exists', () => {
  const dir = new URL('../assets/', import.meta.url);
  const manifest = JSON.parse(readFileSync(new URL('manifest.json', dir), 'utf8'));
  assert.ok(Object.keys(manifest).length > 0);
  for (const file of Object.values(manifest)) {
    assert.ok(readFileSync(new URL(file, dir)).length > 0, file);
  }
});

test('the firelight picture follows the newest part of the telling', () => {
  assert.equal(visionLayer([]), null);
  assert.equal(visionLayer(['earth', 'deep', 'light']), 'vision_light');
  assert.equal(visionLayer(['sun', 'moon', 'stars']), 'vision_lights');
  assert.equal(visionLayer(['two-trees', 'four-rivers', 'one-tree']), 'vision_two_trees');
  assert.equal(visionLayer(['people', 'rest']), 'vision_people');
  const manifest = JSON.parse(readFileSync(new URL('../assets/manifest.json', import.meta.url), 'utf8'));
  for (const name of VISION_LAYER_NAMES) assert.ok(manifest[name], `${name} in manifest`);
});

test('beats point the player at actors, spots and places', () => {
  const actors = [{ id: 'man', x: 430, y: 250 }];
  assert.deepEqual(targetPoint({ kind: 'near', target: 'man' }, actors), { x: 430, y: 250 });
  assert.deepEqual(targetPoint({ kind: 'near', target: 'east' }, actors), SPOTS.east);
  assert.deepEqual(targetPoint({ kind: 'go', target: 'middle' }, actors, REGIONS), { x: 520, y: 330 });
  assert.equal(targetPoint({ kind: 'watch' }), null);
  // Every `near` target in the chapter is an actor in some scene or a named spot.
  for (const m of chapter.matchAll(/when = "near ([a-z-]+)"/g)) {
    const t = m[1];
    assert.ok(SPOTS[t] || chapter.includes(`id: '${t}'`) || ['man', 'woman'].includes(t), `near ${t}`);
  }
});

test('every sound cue points at a chapter line and a real file', async () => {
  const { existsSync } = await import('node:fs');
  const { SOUND_FILES, LINE_SOUNDS, riverGain } = await import('../src/sounds.js');
  for (const name of SOUND_FILES) {
    assert.ok(existsSync(new URL(`../assets/sound/${name}.mp3`, import.meta.url)), `${name}.mp3`);
  }
  for (const [id, name] of Object.entries(LINE_SOUNDS)) {
    assert.ok(chapter.includes(`id = "${id}"`), `line ${id}`);
    assert.ok(SOUND_FILES.includes(name), `sound ${name}`);
  }
  assert.ok(riverGain(120) > riverGain(500));
});
