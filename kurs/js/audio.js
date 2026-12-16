// Audiodienst: vorab erzeugte Aufnahmen (audio/<hash>.mp3, männliche Stimme, offline)
// oder auf Wunsch die norwegische Systemstimme des Geräts (speechSynthesis, nb-NO).
import { store } from './store.js';

export function norm(t) { return String(t).normalize('NFC').replace(/\s+/g, ' ').trim(); }

// FNV-1a 32 Bit über UTF-8 – identisch mit tools/gen_audio.py
export function hash(text) {
  const bytes = new TextEncoder().encode(norm(text));
  let h = 0x811c9dc5;
  for (const b of bytes) { h ^= b; h = Math.imul(h, 0x01000193) >>> 0; }
  return h.toString(16).padStart(8, '0');
}
export const url = t => `audio/${hash(t)}.mp3`;

let current = null;      // { audio, text, onend }
let listeners = new Set();
export function onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); }
function emit() { for (const f of listeners) f(current ? { text: current.text, audio: current.audio } : null); }

export function stop() {
  if (current) {
    const c = current; current = null;
    if (c.audio) { c.audio.pause(); c.audio.src = ''; }
    if (c.cancel) c.cancel();
    if (c.reject) c.reject('stopped');
  }
  if ('speechSynthesis' in window) speechSynthesis.cancel();
  emit();
}
export const isPlaying = text => !!current && (text == null || current.text === norm(text));

function systemVoice() {
  if (!('speechSynthesis' in window)) return null;
  const vs = speechSynthesis.getVoices().filter(v => /^(nb|no|nn)(-|_|$)/i.test(v.lang));
  return vs.find(v => /nora|female|kvinne/i.test(v.name)) || vs[0] || null;
}
export function hasSystemVoice() { return !!systemVoice(); }
if ('speechSynthesis' in window) speechSynthesis.onvoiceschanged = () => {};

function speakSystem(text, rate) {
  return new Promise((resolve, reject) => {
    const v = systemVoice();
    if (!v) return reject(new Error('Keine norwegische Systemstimme'));
    const u = new SpeechSynthesisUtterance(norm(text));
    u.voice = v; u.lang = v.lang; u.rate = Math.max(0.5, rate * 0.95);
    u.onend = () => resolve(); u.onerror = e => reject(e);
    current = { text: norm(text), cancel: () => speechSynthesis.cancel(), reject: () => resolve() };
    emit();
    speechSynthesis.speak(u);
  });
}

// Spielt einen Text ab. rate: 1, 0.75 oder 0.5
export function play(text, { rate } = {}) {
  stop();
  rate = rate || store.s.settings.rate || 1;
  if (store.s.settings.voice === 'system' && hasSystemVoice()) {
    return speakSystem(text, rate).finally(() => { current = null; emit(); });
  }
  return new Promise((resolve) => {
    const a = new Audio(url(text));
    a.preservesPitch = true; a.webkitPreservesPitch = true;
    a.playbackRate = rate;
    const me = { audio: a, text: norm(text), reject: () => resolve() };
    current = me;
    const done = () => { if (current === me) { current = null; emit(); } resolve(); };
    a.onended = done;
    a.onerror = () => {
      if (current !== me) return resolve();
      // Fallback: Systemstimme, falls die Aufnahme fehlt
      current = null;
      speakSystem(text, rate).catch(() => toastMissing()).finally(() => { current = null; emit(); resolve(); });
    };
    a.play().catch(() => {});
    emit();
  });
}

let lastToast = 0;
function toastMissing() {
  if (Date.now() - lastToast < 3000) return;
  lastToast = Date.now();
  window.dispatchEvent(new CustomEvent('toast', { detail: 'Für diesen Text gibt es noch keine Aufnahme.' }));
}

// Mehrere Texte nacheinander (Dialog, ganzer Text). onLine(i) markiert die aktuelle Zeile.
export async function playAll(texts, { rate, onLine, gap = 450 } = {}) {
  const token = {};
  playAll.token = token;
  for (let i = 0; i < texts.length; i++) {
    if (playAll.token !== token) return;
    onLine && onLine(i);
    await play(texts[i], { rate });
    if (playAll.token !== token) return;
    await new Promise(r => setTimeout(r, gap));
  }
  onLine && onLine(-1);
}
export function stopAll() { playAll.token = null; stop(); }

// Wellenform aus der echten Aufnahme (WebAudio), sonst aus dem Text abgeleitet
const peakCache = new Map();
let actx = null;
export async function peaks(text, n = 36) {
  const k = hash(text) + ':' + n;
  if (peakCache.has(k)) return peakCache.get(k);
  let out;
  try {
    const r = await fetch(url(text));
    if (!r.ok) throw new Error('no audio');
    const buf = await r.arrayBuffer();
    actx = actx || new (window.AudioContext || window.webkitAudioContext)();
    const ab = await new Promise((res, rej) => { const p = actx.decodeAudioData(buf, res, rej); if (p && p.catch) p.catch(rej); });
    const d = ab.getChannelData(0), step = Math.floor(d.length / n);
    out = [];
    for (let i = 0; i < n; i++) { let m = 0; for (let j = i * step; j < (i + 1) * step; j += 16) m = Math.max(m, Math.abs(d[j])); out.push(m); }
    const mx = Math.max(...out, 0.01);
    out = out.map(v => Math.max(0.12, v / mx));
  } catch {
    let h = parseInt(hash(text), 16);
    out = Array.from({ length: n }, (_, i) => { h = Math.imul(h ^ (h >>> 13), 0x5bd1e995) >>> 0; return 0.2 + 0.8 * ((h % 1000) / 1000) * Math.sin(Math.PI * (i + 0.5) / n); });
  }
  peakCache.set(k, out);
  return out;
}

// Eigene Aussprache aufnehmen (MediaRecorder). Keine Bewertung – nur Anhören im Vergleich.
export const recorder = {
  supported() { return !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder); },
  async start() {
    stop();
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const chunks = [];
    const mr = new MediaRecorder(stream);
    mr.ondataavailable = e => e.data.size && chunks.push(e.data);
    const finished = new Promise(res => mr.onstop = () => {
      stream.getTracks().forEach(t => t.stop());
      res(URL.createObjectURL(new Blob(chunks, { type: mr.mimeType || 'audio/mp4' })));
    });
    mr.start();
    return { stop: () => { if (mr.state !== 'inactive') mr.stop(); return finished; } };
  },
  playUrl(u) { stop(); const a = new Audio(u); current = { audio: a, text: '__rec__' + u }; a.onended = () => { current = null; emit(); }; a.play(); emit(); }
};
