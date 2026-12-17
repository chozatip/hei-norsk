// Lokale Speicherung des Lernfortschritts (localStorage). Keine Registrierung, kein Server.
const KEY = 'norsk-kurs-v1';

const DEFAULTS = {
  v: 1,
  settings: { theme: 'auto', textSize: 'm', voice: 'male', rate: 1, autoplay: true, showTranslation: true, showTranscript: true },
  lessons: {},      // id -> { status: 'started'|'done', step, results: {exId: {ok, kind}}, check: {score,total}, doneAt }
  last: null,       // { lessonId, at }
  vocab: {},        // key -> SRS-Daten
  mistakes: {},     // `${lessonId}|${exId}` -> { lessonId, exId, user, kind, at, count }
  rules: {},        // ruleId -> { ok, bad }
  tests: {},        // testId -> [{ at, score, total, sections }]
  favorites: {},    // vocab key -> true
  days: {},        // 'JJJJ-MM-TT' -> Anzahl beantworteter Übungen an diesem Tag (für die Wochenleiste)
  self: {}          // Selbsteinschätzung offener Aufgaben: `${lessonId}|${exId}` -> 'good'|'part'|'again'
};

function merge(def, val) {
  if (!val || typeof val !== 'object' || Array.isArray(def)) return val ?? def;
  const out = { ...def };
  for (const k of Object.keys(val)) out[k] = (def[k] && typeof def[k] === 'object' && !Array.isArray(def[k])) ? merge(def[k], val[k]) : val[k];
  return out;
}

export const dayKey = (t = new Date()) => `${t.getFullYear()}-${String(t.getMonth() + 1).padStart(2, '0')}-${String(t.getDate()).padStart(2, '0')}`;

let state;
try { state = merge(DEFAULTS, JSON.parse(localStorage.getItem(KEY) || 'null')); }
catch { state = structuredClone(DEFAULTS); }

let timer = null;
export const store = {
  get s() { return state; },
  save() {
    clearTimeout(timer);
    timer = setTimeout(() => { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { console.warn(e); } }, 150);
  },
  saveNow() { clearTimeout(timer); try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { console.warn(e); } },
  export() { return JSON.stringify({ app: 'norsk-kurs', exportedAt: new Date().toISOString(), data: state }, null, 1); },
  import(text) {
    const obj = JSON.parse(text);
    const data = obj && obj.app === 'norsk-kurs' ? obj.data : obj;
    if (!data || typeof data !== 'object' || !data.lessons) throw new Error('Keine gültige Sicherungsdatei');
    state = merge(DEFAULTS, data);
    this.saveNow();
  },
  reset() { state = structuredClone(DEFAULTS); this.saveNow(); },

  lesson(id) { return state.lessons[id] || (state.lessons[id] = { status: 'started', step: 0, results: {} }); },
  lessonDone(id) { return state.lessons[id]?.status === 'done'; },

  recordResult(lessonId, ex, ok, info = {}) {
    const L = this.lesson(lessonId);
    L.results[ex.id] = { ok, kind: info.kind || null };
    const d = dayKey(); state.days[d] = (state.days[d] || 0) + 1;
    if (ex.rule) {
      const r = state.rules[ex.rule] || (state.rules[ex.rule] = { ok: 0, bad: 0 });
      ok ? r.ok++ : r.bad++;
    }
    const mk = `${lessonId}|${ex.id}`;
    if (!ok) {
      const m = state.mistakes[mk] || (state.mistakes[mk] = { lessonId, exId: ex.id, count: 0 });
      Object.assign(m, { user: info.user ?? null, kind: info.kind || null, at: Date.now() });
      m.count++;
    } else if (state.mistakes[mk] && info.fromReview) {
      delete state.mistakes[mk];
    }
    this.save();
  }
};
