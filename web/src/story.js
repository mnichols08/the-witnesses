// Turns engine output (JSON from witness-wasm) into items the panel shows.
// Pure functions, no DOM.

const LAYER_LABELS = { scripture: 'Scripture', retelling: 'Retelling', daily_life: 'Daily life' };

/**
 * Keeps what a player should read. Command hints (`system`) are dropped,
 * because the graphical client offers buttons instead, except plain
 * narration lines that carry no command.
 */
export function readable(outputs) {
  const items = [];
  for (const out of outputs) {
    switch (out.type) {
      case 'heading':
        items.push({ kind: 'heading', text: out.value });
        break;
      case 'text':
        items.push({
          kind: 'text',
          id: out.value.id,
          text: out.value.text,
          layer: out.value.layer,
          layerLabel: out.value.layer ? LAYER_LABELS[out.value.layer] : null,
          reference: out.value.reference,
        });
        break;
      case 'feedback':
        items.push({ kind: 'feedback', text: out.value });
        break;
      case 'word':
        items.push({ kind: 'word', ...out.value });
        break;
      case 'system':
        if (!out.value.includes('`') && !/^\s*\d+\./.test(out.value) && !out.value.startsWith('Details')) {
          items.push({ kind: 'note', text: out.value });
        }
        break;
      default:
        break;
    }
  }
  return items;
}

/** Ids of the story lines in a batch of output, in order. */
export function lineIds(outputs) {
  return outputs.filter((o) => o.type === 'text').map((o) => o.value.id);
}

/** Splits items into pages: each story line is its own page, so the player taps through. */
export function pages(items) {
  const out = [];
  let pending = [];
  for (const item of items) {
    pending.push(item);
    if (item.kind === 'text') {
      out.push(pending);
      pending = [];
    }
  }
  if (pending.length) out.push(pending);
  return out;
}
