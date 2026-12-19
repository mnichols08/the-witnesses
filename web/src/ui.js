// Small DOM helpers for the story panel, buttons, retell cards and codex.

export function el(tag, attrs = {}, children = []) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(attrs)) {
    if (key === 'class') node.className = value;
    else if (key === 'text') node.textContent = value;
    else if (key.startsWith('on')) node.addEventListener(key.slice(2), value);
    else if (value !== undefined && value !== null && value !== false) node.setAttribute(key, value);
  }
  for (const child of [].concat(children)) if (child) node.append(child);
  return node;
}

/** One readable item (from story.readable) as a DOM node. */
export function itemNode(item) {
  switch (item.kind) {
    case 'heading':
      return el('h2', { class: 'scene-heading', text: item.text });
    case 'text': {
      const layerClass = item.layer ? ` layer-${item.layer}` : item.reference ? ' quoted' : '';
      return el('p', { class: `line${layerClass}` }, [
        item.layerLabel ? el('span', { class: 'tag', text: item.layerLabel }) : null,
        el('span', { text: item.text }),
        item.reference ? el('cite', { text: item.reference }) : null,
      ]);
    }
    case 'feedback':
      return el('p', { class: 'feedback', text: item.text });
    case 'note':
      return el('p', { class: 'note', text: item.text });
    case 'word':
      return wordNode(item);
    default:
      return null;
  }
}

export function wordNode(word) {
  return el('div', { class: 'word' }, [
    el('span', { class: 'hebrew', lang: 'he', dir: 'rtl', text: word.hebrew }),
    el('span', { class: 'translit', text: word.translit }),
    el('span', { class: 'meaning', text: word.meaning }),
    el('cite', { text: word.reference }),
  ]);
}

export function button(label, onclick, cls = '') {
  return el('button', { class: `btn ${cls}`.trim(), type: 'button', onclick }, label);
}

/** Replaces a container's children. */
export function fill(container, nodes) {
  container.replaceChildren(...nodes.filter(Boolean));
}

export function capitalize(s) {
  return s.charAt(0).toUpperCase() + s.slice(1);
}
