// Reine Hilfsfunktionen ohne Browser-Abhängigkeit (auch von tools/*.mjs genutzt):
// welche norwegischen Texte eine Aufnahme brauchen.
import { display, formsAudio } from './content.js';

export const isNo = s => /[æøå]|\b(jeg|du|er|og|ikke|det|hva|heter|har|en|et|ei|på|i)\b/i.test(s);

const NO_Q = new Set(['translate_to_de', 'fix_error', 'make_question', 'make_negation', 'change_tense', 'noun_form']);
export function questionIsNo(ex) {
  if (!ex.question) return false;
  if (ex.questionLang) return ex.questionLang === 'no';
  return NO_Q.has(ex.type) || (ex.type === 'choose_translation' && isNo(ex.question));
}
const NO_INPUT = new Set(['translate_to_no', 'sentence_input', 'fix_error', 'make_question', 'make_negation', 'change_tense']);

// Text, der nach richtiger Antwort vorgelesen wird
// Setzt die Antwort in die Lücke(n) ein. Mehrere Lücken: Antwort «har … fått». «–» = kein Wort an dieser Stelle.
export function fillBlanks(sentence, answer) {
  const parts = sentence.split('___');
  if (parts.length < 2) return sentence;
  const fills = parts.length > 2 ? String(answer).split(' … ') : [String(answer)];
  let out = parts[0];
  for (let i = 1; i < parts.length; i++) {
    const f = fills[i - 1] ?? '';
    out = f === '–' || f === '' ? out.replace(/\s+$/, '') + parts[i] : out + f + parts[i];
  }
  return out.replace(/\s+([,.!?])/g, '$1');
}

export function sayOnCorrect(ex) {
  if (ex.say) return ex.say;
  if (ex.sentence && (ex.answer || ex.accepted)) {
    // Hinweise in Klammern werden nicht vorgelesen.
    return fillBlanks(ex.sentence, ex.answer || ex.accepted[0]).replace(/\s*\([^)]*\)/g, '').replace(/\s+/g, ' ').trim();
  }
  if (ex.type === 'build_sentence') return ex.tokens.join(' ');
  if (NO_INPUT.has(ex.type) && ex.accepted) return ex.accepted[0];
  return null;
}

export function audioTexts(lesson) {
  const out = new Set();
  const add = t => { if (t && typeof t === 'string' && t.trim()) out.add(t.trim()); };
  for (const v of lesson.vocabulary || []) { add(display(v)); add(formsAudio(v)); add(v.example); if (v.forms) { add(v.forms.defSg); add(v.forms.presens); } }
  for (const e of lesson.examples || []) add(e.no);
  for (const t of lesson.theory || []) {
    for (const e of t.examples || []) add(e.no);
    for (const m of t.mistakes || []) add(m.right);
    for (const s of t.items || []) { add(s.say || s.no); (s.examples || []).forEach(add); }
  }
  for (const d of lesson.dialogues || []) for (const l of d.lines) add(l.text);
  for (const s of lesson.scenarios || []) for (const n of Object.values(s.nodes)) { add(n.npc); for (const o of n.options || []) add(o.text); }
  for (const ex of lesson.exercises || []) {
    if (questionIsNo(ex)) add(ex.question);
    add(ex.audio); add(sayOnCorrect(ex));
    if (ex.accepted && ex.lang !== 'de' && !['translate_to_de', 'gap_fill', 'listen_input'].includes(ex.type)) add(ex.accepted[0]);
    if (ex.example) add(ex.example.no);
    for (const l of ex.lines || []) add(l.text);
    if (Array.isArray(ex.text)) for (const s of ex.text) add(typeof s === 'string' ? s : s.no);
    if (ex.type === 'speak_record') add(ex.text);
    if (ex.sample) [].concat(ex.sample).forEach(add);
    if (ex.type === 'dialogue_continue') add(ex.answer);
  }
  return [...out];
}
