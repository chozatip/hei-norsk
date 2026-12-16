// Lädt Lerninhalte aus content/*.json. Inhalt und Programmcode sind getrennt:
// neue Lektion = neue Datei in content/lessons/ + `node tools/build.mjs`.
let curriculum = null;
const lessonCache = new Map();

export async function loadCurriculum() {
  if (!curriculum) curriculum = await (await fetch('content/curriculum.json')).json();
  return curriculum;
}
export const cur = () => curriculum;

export async function lesson(id) {
  if (!lessonCache.has(id)) lessonCache.set(id, fetch(`content/lessons/${id}.json`).then(r => { if (!r.ok) throw new Error('Lektion fehlt: ' + id); return r.json(); }));
  return lessonCache.get(id);
}

export function allLessonMeta() {
  const out = [];
  for (const lv of curriculum.levels) for (const m of lv.modules) for (const l of m.lessons) out.push({ ...l, level: lv.id, moduleId: m.id, moduleNo: m.number, moduleTitle: m.title });
  return out;
}
export function meta(id) { return allLessonMeta().find(l => l.id === id); }
export function moduleOf(id) {
  for (const lv of curriculum.levels) for (const m of lv.modules) if (m.lessons.some(l => l.id === id)) return { level: lv, module: m };
  return null;
}
export function nextLesson(id) {
  const all = allLessonMeta(); const i = all.findIndex(l => l.id === id);
  return i >= 0 ? all[i + 1] || null : null;
}

let allPromise = null;
export function allLessons() {
  if (!allPromise) allPromise = Promise.all(allLessonMeta().map(m => lesson(m.id)));
  return allPromise;
}

// Wortschatz eines Eintrags: Anzeigeform mit Artikel/å
export function display(v) {
  if (v.display) return v.display;
  if (v.partOfSpeech === 'noun' && v.gender) return `${v.gender} ${v.word}`;
  if (v.partOfSpeech === 'verb') return `å ${v.word}`;
  return v.word;
}
export const POS = { noun: 'Substantiv', verb: 'Verb', adjective: 'Adjektiv', adverb: 'Adverb', pronoun: 'Pronomen', preposition: 'Präposition', conjunction: 'Konjunktion', interjection: 'Interjektion', phrase: 'Wendung', numeral: 'Zahlwort', letter: 'Buchstabe', determiner: 'Begleiter', question: 'Fragewort' };

// Formenzeile eines Wortes
export function formsList(v) {
  const f = v.forms || {};
  if (v.partOfSpeech === 'noun') return [['unbestimmt Sg.', display(v)], ['bestimmt Sg.', f.defSg], ['unbestimmt Pl.', f.indefPl], ['bestimmt Pl.', f.defPl]].filter(x => x[1]);
  if (v.partOfSpeech === 'verb') return [['Infinitiv', 'å ' + v.word], ['Presens', f.presens], ['Preteritum', f.preteritum], ['Presens perfektum', f.perfektum]].filter(x => x[1]);
  if (v.partOfSpeech === 'adjective') return [[f.fem ? 'm.' : 'm./f.', v.word], ['f.', f.fem], ['Neutrum', f.neuter], [f.definite ? 'Plural' : 'Plural/bestimmt', f.plural], ['bestimmt', f.definite], ['Komparativ', f.comparative], ['Superlativ', f.superlative]].filter(x => x[1]);
  return [];
}
// Text, der als eine Aufnahme für die Formen abgespielt wird
export function formsAudio(v) {
  const l = formsList(v).map(x => x[1]);
  return l.length > 1 ? l.join(', ') : null;
}

// Alle Regeln (Grammatik-Nachschlagewerk) aus den Lektionen
export async function allRules() {
  const ls = await allLessons();
  const out = [];
  for (const l of ls) for (const t of l.theory || []) if (t.type === 'rule') out.push({ ...t, lessonId: l.id, level: l.level, module: l.module, lessonTitle: l.title });
  return out;
}

export async function allVocab() {
  const ls = await allLessons();
  const out = [];
  for (const l of ls) for (const v of l.vocabulary || []) out.push({ ...v, lessonId: l.id, level: l.level });
  return out;
}
