// Prüft alle Lektionen, trägt sie in content/curriculum.json ein und schreibt content/stats.json.
// Aufruf: node tools/build.mjs            (prüfen + eintragen)
//         node tools/build.mjs --texts    (alle Texte ausgeben, die eine Aufnahme brauchen)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { audioTexts } from '../js/texts.js';
import { display } from '../js/content.js';

const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const LDIR = path.join(ROOT, 'content', 'lessons');
const TYPES = new Set(['choose_translation', 'choose_word', 'translate_to_de', 'translate_to_no', 'word_input', 'sentence_input', 'gap_fill', 'build_sentence', 'fix_error', 'choose_article', 'noun_form', 'verb_conjugation', 'adjective_agreement', 'choose_preposition', 'make_question', 'make_negation', 'change_tense', 'listen_choice', 'dictation', 'listen_input', 'reading', 'retell', 'dialogue_continue', 'dialogue_build', 'describe_situation', 'open_question', 'write_message', 'write_letter', 'write_essay', 'speak_record']);
const CHOICE = ['choose_translation', 'choose_word', 'choose_article', 'choose_preposition', 'listen_choice', 'dialogue_continue'];
const EXTRA_TEXTS = ['Hei! Hva heter du? Jeg heter Anna.'];

const errors = [], warns = [];
const lessons = fs.readdirSync(LDIR).filter(f => f.endsWith('.json')).sort().map(f => {
  try { return JSON.parse(fs.readFileSync(path.join(LDIR, f), 'utf8')); }
  catch (e) { errors.push(`${f}: JSON-Fehler ${e.message}`); return null; }
}).filter(Boolean);

const ruleIds = new Set();
for (const L of lessons) for (const t of L.theory || []) if (t.type === 'rule') { if (ruleIds.has(t.id)) errors.push(`Regel doppelt: ${t.id}`); ruleIds.add(t.id); }
// Regeln, die automatische Übungen nutzen (A1-gender, A1-definite, A1-presens), müssen in Lektionen definiert sein.
for (const r of ['A1-gender', 'A1-definite', 'A1-presens']) if (!ruleIds.has(r)) errors.push(`Regel ${r} fehlt (von automatischen Übungen genutzt)`);

for (const L of lessons) {
  const where = L.id;
  if (!/^(A1|A2|B1|B2)-M\d\d-L\d\d$/.test(L.id)) errors.push(`${where}: ungültige id`);
  for (const k of ['level', 'module', 'lesson', 'title', 'objectives']) if (L[k] == null) errors.push(`${where}: ${k} fehlt`);
  for (const v of L.vocabulary || []) {
    if (!v.word || !v.translation || !v.partOfSpeech) errors.push(`${where}: Vokabel unvollständig ${JSON.stringify(v).slice(0, 80)}`);
    if (v.partOfSpeech === 'noun' && !v.noForms) {
      if (!v.gender) errors.push(`${where}: ${v.word} ohne Artikel`);
      if (!v.forms || !v.forms.defSg || !v.forms.indefPl || !v.forms.defPl) errors.push(`${where}: ${v.word} ohne alle Formen`);
    }
    if (v.partOfSpeech === 'verb' && !v.noForms && (!v.forms || !v.forms.presens || !v.forms.preteritum || !v.forms.perfektum)) errors.push(`${where}: Verb ${v.word} ohne alle Formen`);
    if (!v.example && v.partOfSpeech !== 'letter') warns.push(`${where}: ${v.word} ohne Beispiel`);
  }
  const ids = new Set();
  for (const ex of L.exercises || []) {
    if (!ex.id || ids.has(ex.id)) errors.push(`${where}: Übungs-id fehlt/doppelt ${ex.id}`); ids.add(ex.id);
    if (!TYPES.has(ex.type)) errors.push(`${where}: ${ex.id} unbekannter Typ ${ex.type}`);
    if (CHOICE.includes(ex.type)) {
      if (!ex.options || !ex.answer) errors.push(`${where}: ${ex.id} options/answer fehlt`);
      else if (!ex.options.includes(ex.answer)) errors.push(`${where}: ${ex.id} answer nicht in options`);
      if (ex.sentence && !ex.sentence.includes('___')) errors.push(`${where}: ${ex.id} Lücke ___ fehlt`);
    }
    if (['translate_to_de', 'translate_to_no', 'word_input', 'sentence_input', 'gap_fill', 'fix_error', 'noun_form', 'verb_conjugation', 'adjective_agreement', 'make_question', 'make_negation', 'change_tense', 'listen_input'].includes(ex.type) && !(ex.accepted && ex.accepted.length)) errors.push(`${where}: ${ex.id} accepted fehlt`);
    if (ex.type === 'gap_fill' && !(ex.sentence || '').includes('___')) errors.push(`${where}: ${ex.id} sentence mit ___ fehlt`);
    if (['listen_choice', 'dictation', 'listen_input'].includes(ex.type) && !ex.audio) errors.push(`${where}: ${ex.id} audio fehlt`);
    if (ex.type === 'build_sentence' && !(ex.tokens && ex.tokens.length > 1)) errors.push(`${where}: ${ex.id} tokens fehlt`);
    if (ex.type === 'reading' && !(ex.text && ex.questions)) errors.push(`${where}: ${ex.id} text/questions fehlt`);
    if (ex.rule && !ruleIds.has(ex.rule)) errors.push(`${where}: ${ex.id} Regel ${ex.rule} unbekannt`);
    if (['retell', 'dialogue_build', 'describe_situation', 'open_question', 'write_message', 'write_letter', 'write_essay'].includes(ex.type) && !(ex.task && ex.sample && ex.criteria)) errors.push(`${where}: ${ex.id} task/sample/criteria fehlt`);
  }
  for (const s of L.scenarios || []) {
    if (!s.nodes[s.start]) errors.push(`${where}: Szenario ${s.id} start fehlt`);
    for (const [k, n] of Object.entries(s.nodes)) for (const o of n.options || []) if (o.next && !s.nodes[o.next]) errors.push(`${where}: Szenario ${s.id}/${k} → ${o.next} fehlt`);
  }
}

if (process.argv.includes('--texts')) {
  const all = new Set(EXTRA_TEXTS);
  for (const L of lessons) for (const t of audioTexts(L)) all.add(t);
  process.stdout.write(JSON.stringify([...all]));
  process.exit(0);
}

// in Lehrplan eintragen
const curPath = path.join(ROOT, 'content', 'curriculum.json');
const cur = JSON.parse(fs.readFileSync(curPath, 'utf8'));
for (const lv of cur.levels) for (const m of lv.modules) {
  m.lessons = lessons.filter(L => L.level === lv.id && L.module === m.number).sort((a, b) => a.lesson - b.lesson)
    .map(L => ({ id: L.id, title: L.title, ...(L.kind && L.kind !== 'regular' ? { kind: L.kind } : {}) }));
}
fs.writeFileSync(curPath, JSON.stringify(cur, null, 1));

// Statistik
const words = new Set(); const byLevel = {};
let hand = 0; const byType = {};
for (const L of lessons) {
  const b = byLevel[L.level] = byLevel[L.level] || { lessons: 0, words: new Set(), exercises: 0, modules: new Set() };
  b.lessons++; b.modules.add(L.module);
  for (const v of L.vocabulary || []) { const k = display(v) + '|' + v.partOfSpeech; words.add(k); b.words.add(k); }
  for (const ex of L.exercises || []) { hand++; b.exercises++; byType[ex.type] = (byType[ex.type] || 0) + 1; }
}
const stats = {
  generatedAt: new Date().toISOString(), lessons: lessons.length, uniqueWords: words.size, handExercises: hand,
  exerciseTypesUsed: Object.keys(byType).length, byType,
  byLevel: Object.fromEntries(Object.entries(byLevel).map(([k, v]) => [k, { lessons: v.lessons, modules: [...v.modules].sort((a, b) => a - b), words: v.words.size, exercises: v.exercises }])),
  lessonList: lessons.map(L => ({ id: L.id, title: L.title, words: (L.vocabulary || []).length, exercises: (L.exercises || []).length, dialogues: (L.dialogues || []).length }))
};
fs.writeFileSync(path.join(ROOT, 'content', 'stats.json'), JSON.stringify(stats, null, 1));

for (const w of warns) console.log('Hinweis:', w);
for (const e of errors) console.log('FEHLER:', e);
console.log(`${lessons.length} Lektionen, ${words.size} Wörter, ${hand} eigene Übungen (${Object.keys(byType).length} Typen).`);
if (errors.length) process.exit(1);
