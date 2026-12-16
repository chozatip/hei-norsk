// Intervallwiederholung nach SM-2 (vereinfachte Bewertung: richtig = 4, falsch = 1).
import { store } from './store.js';

const DAY = 864e5;
const today = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return d.getTime(); };

export function vocabKey(v) { return `${v.display || v.word}|${v.partOfSpeech || ''}`; }

// Wort beim ersten Kennenlernen (Lektion) aufnehmen, ohne Bewertung.
export function introduce(v, lessonId) {
  const k = vocabKey(v);
  const s = store.s.vocab;
  if (!s[k]) s[k] = { first: Date.now(), last: null, ok: 0, bad: 0, ef: 2.5, reps: 0, int: 0, due: today() + DAY, lesson: lessonId };
  store.save();
}

export function grade(v, ok) {
  const k = typeof v === 'string' ? v : vocabKey(v);
  const s = store.s.vocab;
  const it = s[k] || (s[k] = { first: Date.now(), ok: 0, bad: 0, ef: 2.5, reps: 0, int: 0 });
  const q = ok ? 4 : 1;
  it.last = Date.now();
  if (ok) {
    it.ok++;
    it.reps++;
    it.int = it.reps === 1 ? 1 : it.reps === 2 ? 3 : Math.round(it.int * it.ef);
  } else {
    it.bad++;
    it.reps = 0;
    it.int = 0;
  }
  it.ef = Math.max(1.3, it.ef + 0.1 - (5 - q) * (0.08 + (5 - q) * 0.02));
  it.due = today() + it.int * DAY;
  store.save();
}

// 0 = neu, 1 = in Arbeit, 2 = bekannt, 3 = gefestigt
export function mastery(k) {
  const it = store.s.vocab[k];
  if (!it) return 0;
  if (!it.last) return 0;
  if (it.int >= 21) return 3;
  if (it.int >= 7) return 2;
  return 1;
}
export const MASTERY = ['neu', 'in Arbeit', 'bekannt', 'gefestigt'];

export function dueKeys() {
  const t = today() + DAY - 1;
  return Object.entries(store.s.vocab).filter(([, it]) => (it.due ?? 0) <= t)
    .sort((a, b) => (a[1].ef - b[1].ef) || (a[1].due - b[1].due)).map(([k]) => k);
}
