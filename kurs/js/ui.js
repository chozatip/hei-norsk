// Kleine UI-Hilfen: Elemente, Symbole, Audio-Steuerung, Meldungen
import * as audio from './audio.js';
import { store } from './store.js';

// null/false in append/replaceChildren ignorieren (statt "null" als Text einzufügen)
for (const m of ['append', 'replaceChildren', 'prepend']) {
  const orig = Element.prototype[m];
  Element.prototype[m] = function (...k) { return orig.apply(this, k.filter(x => x != null && x !== false)); };
}

export function h(tag, attrs = {}, ...kids) {
  const [t, ...cls] = tag.split('.');
  const el = document.createElement(t || 'div');
  if (cls.length) el.className = cls.join(' ');
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on')) el.addEventListener(k.slice(2), v);
    else if (k === 'html') el.innerHTML = v;
    else if (k === 'class') el.className += (el.className ? ' ' : '') + v;
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const k of kids.flat(Infinity)) if (k != null && k !== false) el.append(k.nodeType ? k : document.createTextNode(k));
  return el;
}
export const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

const P = {
  home: '<path d="M3 11 12 3l9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
  book: '<path d="M2 5c3-1.5 7-1.5 10 1 3-2.5 7-2.5 10-1v14c-3-1.5-7-1.5-10 1-3-2.5-7-2.5-10-1z"/><path d="M12 6v14"/>',
  dict: '<rect x="5" y="3" width="14" height="18" rx="1.5"/><path d="M9 3v7l2-1.5L13 10V3"/>',
  more: '<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>',
  gear: '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
  back: '<path d="M15 5 8 12l7 7"/>',
  next: '<path d="m9 5 7 7-7 7"/>',
  arrow: '<path d="M4 12h16M14 6l6 6-6 6"/>',
  bookmark: '<path d="M6 3h12v18l-6-4-6 4z"/>',
  headphones: '<path d="M3 18v-6a9 9 0 0 1 18 0v6"/><rect x="3" y="14" width="4" height="7" rx="1.5"/><rect x="17" y="14" width="4" height="7" rx="1.5"/>',
  repeat: '<path d="M4 9a7 7 0 0 1 12-3l3 3M20 4v5h-5"/><path d="M20 15a7 7 0 0 1-12 3l-3-3M4 20v-5h5"/>',
  chat: '<path d="M4 5h11a3 3 0 0 1 3 3v5a3 3 0 0 1-3 3H9l-4 3v-3H4a3 3 0 0 1-3-3V8a3 3 0 0 1 3-3z"/><path d="M18 9h2a3 3 0 0 1 3 3v4a3 3 0 0 1-3 3h-1v3l-3-3h-3"/>',
  speaker: '<path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/>',
  play: '<path d="M8 5.5v13l11-6.5z" fill="currentColor" stroke="none"/>',
  pause: '<rect x="7" y="5" width="3.5" height="14" rx="1" fill="currentColor" stroke="none"/><rect x="13.5" y="5" width="3.5" height="14" rx="1" fill="currentColor" stroke="none"/>',
  mic: '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
  stopsq: '<rect x="7" y="7" width="10" height="10" rx="1.5" fill="currentColor" stroke="none"/>',
  star: '<path d="m12 3 2.7 5.6 6.1.8-4.5 4.3 1.1 6.1L12 17l-5.4 2.8 1.1-6.1-4.5-4.3 6.1-.8z"/>',
  search: '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
  check: '<path d="m5 12 5 5 9-10"/>',
  x: '<path d="M6 6l12 12M18 6 6 18"/>',
  grammar: '<path d="M4 19V6a2 2 0 0 1 2-2h12v13H6a2 2 0 0 0-2 2zm0 0a2 2 0 0 0 2 2h12"/><path d="M9 8h5M9 11h4"/>',
  chart: '<path d="M4 20V10M10 20V4M16 20v-7M21 20H3"/>',
  alert: '<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17v.5"/>',
  sliders: '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
  info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
  lock: '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
  dot: '<circle cx="12" cy="12" r="4" fill="currentColor" stroke="none"/>',
  test: '<path d="M9 4h6v3H9z"/><path d="M7 5H5v16h14V5h-2"/><path d="m8.5 13 2 2 4.5-4.5"/>'
};
export function icon(name, cls = '') {
  const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('class', 'ic ' + cls);
  s.setAttribute('aria-hidden', 'true');
  s.innerHTML = P[name] || '';
  return s;
}

export function toast(msg) {
  const t = h('div.toast', {}, msg);
  document.body.append(t);
  setTimeout(() => t.classList.add('show'), 10);
  setTimeout(() => { t.classList.remove('show'); setTimeout(() => t.remove(), 300); }, 2600);
}
window.addEventListener('toast', e => toast(e.detail));

// Kleiner Lautsprecher-Knopf
export function speakBtn(text, { cls = '', label } = {}) {
  const b = h('button.spk' + (cls ? '.' + cls : ''), { type: 'button', 'aria-label': label || ('Anhören: ' + text) }, icon('speaker'));
  b.addEventListener('click', e => { e.stopPropagation(); audio.play(text); });
  const off = audio.onChange(c => { if (!b.isConnected && document.body.contains(b) === false) return; b.classList.toggle('on', !!c && c.text === audio.norm(text)); });
  b._off = off;
  return b;
}

export const RATES = [1, 0.75, 0.5];
export function rateSelect(onChange) {
  const sel = h('select.rate', { 'aria-label': 'Geschwindigkeit' }, RATES.map(r => h('option', { value: r }, (r === 1 ? '1' : String(r)) + '×')));
  sel.value = String(store.s.settings.rate || 1);
  sel.addEventListener('change', () => { store.s.settings.rate = +sel.value; store.save(); onChange && onChange(+sel.value); });
  return sel;
}

// Abspielleiste wie im Entwurf: runder Knopf, Wellenform, Geschwindigkeit
export function player(text, { big = false, texts = null, onLine } = {}) {
  const wrap = h('div.player' + (big ? '.big' : ''));
  const btn = h('button.pbtn', { type: 'button', 'aria-label': 'Abspielen' }, icon(big ? 'play' : 'speaker'));
  const wave = h('div.wave');
  const sel = rateSelect();
  wrap.append(btn, wave, sel);
  const key = texts ? texts[0] : text;
  audio.peaks(key, big ? 44 : 34).then(p => { for (const v of p) wave.append(h('i', { style: `height:${Math.round(8 + v * 92)}%` })); });
  let playing = false, raf = 0;
  const setPlaying = on => {
    playing = on; wrap.classList.toggle('on', on);
    btn.replaceChildren(icon(on ? 'pause' : (big ? 'play' : 'speaker')));
    cancelAnimationFrame(raf);
    if (on && !texts) tick2();
    if (!on) [...wave.children].forEach(i => i.classList.remove('p'));
  };
  const tick2 = () => {
    raf = requestAnimationFrame(() => {
      if (!playing) return;
      const a = curAudio;
      const frac = a && a.duration ? a.currentTime / a.duration : 0;
      const n = wave.children.length;
      [...wave.children].forEach((el, i) => el.classList.toggle('p', i / n <= frac));
      tick2();
    });
  };
  let curAudio = null;
  const off = audio.onChange(c => {
    if (!wrap.isConnected && playing) { setPlaying(false); }
    const mine = c && (texts ? texts.map(audio.norm).includes(c.text) : c.text === audio.norm(text));
    curAudio = mine ? c.audio : null;
    if (texts) { if (!c && !wrap._seq) setPlaying(false); }
    else setPlaying(!!mine);
  });
  btn.addEventListener('click', () => {
    if (playing) { audio.stopAll(); wrap._seq = false; setPlaying(false); return; }
    const rate = +sel.value;
    if (texts) {
      wrap._seq = true; setPlaying(true);
      audio.playAll(texts, { rate, onLine: i => { onLine && onLine(i); if (i < 0) { wrap._seq = false; setPlaying(false); } } });
    } else audio.play(text, { rate });
  });
  wrap._off = off;
  return wrap;
}

// Untere Schublade (Details)
export function sheet(content, { title } = {}) {
  const close = () => { bg.classList.remove('show'); setTimeout(() => bg.remove(), 250); window.__sheetClose = null; };
  const bg = h('div.sheet-bg', { onclick: e => { if (e.target === bg) close(); } },
    h('div.sheet', {}, h('div.sheet-head', {}, h('b', {}, title || ''), h('button.icon-btn', { onclick: close, 'aria-label': 'Schließen' }, icon('x'))), content));
  document.body.append(bg);
  setTimeout(() => bg.classList.add('show'), 10);
  window.__sheetClose = close;
  return close;
}

// Tasten æ ø å für ein Eingabefeld
export function letterKeys(input) {
  return h('div.letters', {}, ['æ', 'ø', 'å'].map(ch => h('button', {
    type: 'button', onmousedown: e => e.preventDefault(), onclick: () => {
      const s = input.selectionStart ?? input.value.length, e2 = input.selectionEnd ?? s;
      const up = input.dataset.shift === '1';
      const c = up ? ch.toUpperCase() : ch;
      input.value = input.value.slice(0, s) + c + input.value.slice(e2);
      input.focus(); input.setSelectionRange(s + 1, s + 1);
      input.dispatchEvent(new Event('input'));
    }
  }, ch.toUpperCase())));
}

export function progressBar(frac) { return h('div.pbar', {}, h('i', { style: `width:${Math.round(frac * 100)}%` })); }

export function toggle(label, value, onChange) {
  const inp = h('input', { type: 'checkbox', role: 'switch' }); inp.checked = !!value;
  inp.addEventListener('change', () => onChange(inp.checked));
  return h('label.toggle-row', {}, h('span', {}, label), h('span.switch', {}, inp, h('i')));
}

export function seeded(seed) {
  let x = 0; for (const c of String(seed)) x = (Math.imul(x, 31) + c.charCodeAt(0)) | 0;
  return () => { x = (Math.imul(x ^ (x >>> 15), 0x2c1b3c6d) + 0x6d2b79f5) | 0; return ((x >>> 0) % 100000) / 100000; };
}
export function shuffle(arr, rnd = Math.random) { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
