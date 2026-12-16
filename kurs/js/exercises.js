// Universeller Übungsmotor: ein Renderer pro Übungsfamilie, gemeinsame Prüf- und Rückmeldelogik.
import { h, icon, speakBtn, player, letterKeys, shuffle, seeded, sheet } from './ui.js';
import { checkAnswer, KINDS, kindHelp, nearlyRight, normalize, rawTokens } from './check.js';
import * as audio from './audio.js';
import { recorder } from './audio.js';
import { isNo, questionIsNo, sayOnCorrect, fillBlanks } from './texts.js';
import { store } from './store.js';

export const TITLES = {
  choose_translation: 'Wähle die richtige Übersetzung', choose_word: 'Wähle das passende Wort',
  translate_to_de: 'Übersetze ins Deutsche', translate_to_no: 'Übersetze ins Norwegische',
  word_input: 'Schreibe das Wort auf Norwegisch', sentence_input: 'Schreibe den Satz auf Norwegisch',
  gap_fill: 'Fülle die Lücke', build_sentence: 'Bilde den Satz', fix_error: 'Korrigiere den Fehler',
  choose_article: 'Wähle den richtigen Artikel', noun_form: 'Bilde die gesuchte Form',
  verb_conjugation: 'Setze das Verb in die richtige Form', adjective_agreement: 'Passe das Adjektiv an',
  choose_preposition: 'Wähle die richtige Präposition', make_question: 'Mache daraus eine Frage',
  make_negation: 'Verneine den Satz', change_tense: 'Setze den Satz in die angegebene Zeit',
  listen_choice: 'Hör zu und wähle', dictation: 'Diktat: Schreibe, was du hörst', listen_input: 'Hör zu und antworte',
  reading: 'Lies den Text und beantworte die Fragen', retell: 'Erzähle den Text mit eigenen Worten nach',
  dialogue_continue: 'Wie geht der Dialog weiter?', dialogue_build: 'Schreibe einen eigenen Dialog',
  describe_situation: 'Beschreibe die Situation', open_question: 'Beantworte die Frage',
  write_message: 'Schreibe eine kurze Nachricht', write_letter: 'Schreibe einen Brief', write_essay: 'Schreibe einen Aufsatz',
  speak_record: 'Sprich nach und vergleiche'
};
const CHOICE = new Set(['choose_translation', 'choose_word', 'choose_article', 'choose_preposition', 'listen_choice', 'dialogue_continue']);
const INPUT = new Set(['translate_to_de', 'translate_to_no', 'word_input', 'sentence_input', 'gap_fill', 'fix_error', 'noun_form', 'verb_conjugation', 'adjective_agreement', 'make_question', 'make_negation', 'change_tense', 'dictation', 'listen_input']);
const OPEN = new Set(['retell', 'dialogue_build', 'describe_situation', 'open_question', 'write_message', 'write_letter', 'write_essay']);
export const isAuto = ex => CHOICE.has(ex.type) || INPUT.has(ex.type) || ex.type === 'build_sentence' || ex.type === 'reading';
export const isOpen = ex => OPEN.has(ex.type) || ex.type === 'speak_record';
const LISTEN = new Set(['listen_choice', 'dictation', 'listen_input']);
export const isListening = ex => LISTEN.has(ex.type);


/**
 * Zeigt eine Übung an.
 * ctx: { lessonId, rules: Map(ruleId -> rule), onResult(ok, info), next(), footer: Element }
 */
export function mount(ex, ctx) {
  const root = h('div.ex');
  root.append(h('h2.ex-title', {}, ex.prompt || TITLES[ex.type] || 'Übung'));
  let api;
  if (CHOICE.has(ex.type)) api = choice(ex, ctx);
  else if (INPUT.has(ex.type)) api = input(ex, ctx);
  else if (ex.type === 'build_sentence') api = build(ex, ctx);
  else if (ex.type === 'reading') api = reading(ex, ctx);
  else if (ex.type === 'speak_record') api = speak(ex, ctx);
  else if (OPEN.has(ex.type)) api = open(ex, ctx);
  else api = { el: h('p', {}, 'Unbekannter Übungstyp: ' + ex.type), ready: () => true, check: () => ({ ok: true }) };
  root.append(api.el);
  const fb = h('div.feedback');
  root.append(fb);

  const btn = h('button.btn.primary.wide', { type: 'button' }, api.label || 'Prüfen');
  ctx.footer.replaceChildren(btn);
  const upd = () => { btn.disabled = !api.ready(); };
  api.onChange = upd; upd();
  let checked = false;
  btn.addEventListener('click', () => {
    if (checked) { ctx.next(); return; }
    if (!api.ready()) return;
    const r = api.check();
    if (r.pending) return; // offene Aufgabe wartet auf Selbsteinschätzung
    checked = true;
    showResult(r);
  });
  function showResult(r) {
    fb.replaceChildren(feedback(ex, r, ctx));
    fb.className = 'feedback show ' + (r.self ? 'self' : r.ok ? 'ok' : nearlyRight(r) ? 'near' : 'bad');
    btn.textContent = 'Weiter'; btn.disabled = false;
    if (!r.self) ctx.onResult(r.ok, { kind: r.kind, user: r.user });
    if (r.ok && !r.self && !ctx.noAutoSpeak && ctx.speakOnCorrect && store.s.settings.autoplay) {
      const say = sayOnCorrect(ex);
      if (say) audio.play(say);
    }
    setTimeout(() => fb.scrollIntoView({ behavior: 'smooth', block: 'nearest' }), 50);
  }
  api.finish = r => { checked = true; showResult(r); };
  setTimeout(() => api.focus && api.focus(), 60);
  if (ex.audio && LISTEN.has(ex.type) && store.s.settings.autoplay) setTimeout(() => audio.play(ex.audio), 350);
  return root;
}

function questionBlock(ex) {
  const parts = [];
  if (ex.audio && (LISTEN.has(ex.type))) parts.push(h('div.qcard.listen', {}, player(ex.audio, { big: true })));
  if (ex.lines) {
    parts.push(h('div.mini-dialog', {}, ex.lines.map((l, i) => h('div.bubble' + (i % 2 ? '.right' : ''), {}, speakBtn(l.text), h('div', {}, h('b', {}, l.text), l.translation ? h('small', {}, l.translation) : null)))));
  }
  if (ex.question) {
    const q = ex.question;
    const no = questionIsNo(ex);
    parts.push(h('div.qcard' + (no ? '.no' : ''), {}, h('div.q', {}, q), no ? speakBtn(q) : null, ex.questionNote ? h('div.qnote', {}, ex.questionNote) : null));
  }
  if (ex.sentence) {
    const segs = ex.sentence.split('___');
    const q = segs.flatMap((s, i) => i ? [h('span.gap', {}, '   '), s] : [s]);
    parts.push(h('div.qcard.no', {}, h('div.q', {}, ...q), ex.sentenceTranslation ? h('div.qnote', {}, ex.sentenceTranslation) : null));
  }
  return parts;
}

// ---------- Auswahl ----------
function choice(ex, ctx) {
  const el = h('div');
  el.append(...questionBlock(ex));
  let sel = null;
  const rnd = seeded(ex.id);
  const opts = ex.keepOrder ? ex.options : shuffle(ex.options, rnd);
  const list = h('div.options' + (opts.every(o => o.length <= 12) ? '.grid' : ''));
  const api = { el, ready: () => sel != null };
  for (const o of opts) {
    const b = h('button.opt', { type: 'button' }, o);
    b.addEventListener('click', () => {
      if (el.classList.contains('done')) return;
      list.querySelectorAll('.opt').forEach(x => x.classList.remove('sel')); b.classList.add('sel'); sel = o;
      api.onChange && api.onChange();
    });
    list.append(b);
  }
  el.append(list);
  api.check = () => {
    el.classList.add('done');
    const okSet = [ex.answer, ...(ex.alsoCorrect || [])].map(x => normalize(x, 'xx'));
    const ok = okSet.includes(normalize(sel, 'xx'));
    list.querySelectorAll('.opt').forEach(b => {
      if (normalize(b.textContent, 'xx') === normalize(ex.answer, 'xx')) b.classList.add('right');
      else if (b.textContent === sel) b.classList.add('wrong');
    });
    return { ok, user: sel, best: ex.answer, kind: ok ? null : (ex.errorKind || defaultKind(ex)) };
  };
  return api;
}
function defaultKind(ex) {
  return { choose_article: 'form', choose_preposition: 'word', choose_translation: 'meaning', listen_choice: 'meaning', dialogue_continue: 'meaning' }[ex.type] || 'word';
}

// ---------- Freie Eingabe ----------
function input(ex, ctx) {
  const el = h('div');
  el.append(...questionBlock(ex));
  const lang = ex.lang || (ex.type === 'translate_to_de' ? 'de' : 'no');
  const multi = ['translate_to_de', 'translate_to_no', 'sentence_input', 'fix_error', 'make_question', 'make_negation', 'change_tense', 'dictation', 'listen_input'].includes(ex.type);
  const inp = h(multi ? 'textarea.answer' : 'input.answer', { rows: multi ? 2 : null, autocapitalize: 'off', autocomplete: 'off', autocorrect: 'off', spellcheck: 'false', lang: lang === 'de' ? 'de' : 'nb', placeholder: lang === 'de' ? 'Antwort auf Deutsch' : 'Antwort auf Norwegisch' });
  if (ex.type === 'fix_error' || ex.prefill) inp.value = ex.prefill || ex.question;
  el.append(inp);
  if (lang !== 'de') el.append(letterKeys(inp));
  const api = { el, ready: () => inp.value.trim().length > 0, focus: () => { if (!('ontouchstart' in window)) inp.focus(); } };
  inp.addEventListener('input', () => api.onChange && api.onChange());
  inp.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); ctx.footer.querySelector('button')?.click(); } });
  api.check = () => {
    inp.readOnly = true;
    const accepted = ex.accepted || (ex.audio ? [ex.audio] : []);
    const r = checkAnswer(inp.value, accepted, { lang, hints: ex.hints || [] });
    if (ex.type === 'fix_error' && !r.ok && normalize(inp.value, lang) === normalize(ex.question, lang)) { r.kind = ex.errorKind || 'grammar'; r.kinds = [r.kind]; r.unchanged = true; }
    if (!r.ok && ex.errorKind && !r.hint && !(r.kinds || []).every(k => k === 'spelling' || k === 'letters')) { r.kind = ex.errorKind; }
    r.user = inp.value; r.lang = lang;
    return r;
  };
  return api;
}

// ---------- Satz bauen ----------
function build(ex, ctx) {
  const el = h('div');
  if (ex.question) el.append(h('p.sub', {}, ex.question));
  const line = h('div.build-line');
  const pool = h('div.build-pool');
  const chosen = [];
  const rnd = seeded(ex.id);
  const all = shuffle([...ex.tokens, ...(ex.distractors || [])].map((t, i) => ({ t, i })), rnd);
  const api = { el, ready: () => chosen.length > 0 };
  const render = () => {
    line.replaceChildren(...chosen.map((c, k) => h('button.chip.on', { type: 'button', onclick: () => { if (el.classList.contains('done')) return; chosen.splice(k, 1); render(); } }, c.t)), h('span.build-blank'));
    pool.replaceChildren(...all.map(c => h('button.chip' + (chosen.includes(c) ? '.used' : ''), {
      type: 'button', disabled: chosen.includes(c), onclick: () => { if (el.classList.contains('done')) return; chosen.push(c); render(); }
    }, c.t)));
    api.onChange && api.onChange();
  };
  render();
  el.append(line, h('hr.sep'), pool);
  api.check = () => {
    el.classList.add('done');
    const user = chosen.map(c => c.t).join(' ');
    const accepted = [ex.tokens.join(' '), ...(ex.accepted || [])];
    const r = checkAnswer(user, accepted, { lang: 'no', hints: ex.hints || [] });
    if (!r.ok && !r.hint) {
      const same = [...normalize(user).split(' ')].sort().join(' ') === [...normalize(accepted[0]).split(' ')].sort().join(' ');
      r.kind = same ? 'order' : (ex.errorKind || r.kind);
      r.kinds = [r.kind];
    }
    r.user = user;
    return r;
  };
  return api;
}

// ---------- Lesetext ----------
function reading(ex, ctx) {
  const el = h('div');
  const sents = ex.text.map(s => typeof s === 'string' ? { no: s } : s);
  let showTr = false;
  const textBox = h('div.reading');
  if (ex.title) textBox.append(h('h3', {}, ex.title));
  textBox.append(player(null, { texts: sents.map(s => s.no), onLine: i => textBox.querySelectorAll('.rs').forEach((e, k) => e.classList.toggle('cur', k === i)) }));
  const body = h('p.rtext', {}, sents.map(s => h('span.rs', { onclick: () => audio.play(s.no) }, s.no + ' ', h('small.tr', {}, s.de ? s.de + ' ' : ''))));
  textBox.append(body);
  if (sents.some(s => s.de)) textBox.append(h('button.link', { type: 'button', onclick: e => { showTr = !showTr; body.classList.toggle('show-tr', showTr); e.target.textContent = showTr ? 'Übersetzung ausblenden' : 'Übersetzung anzeigen'; } }, 'Übersetzung anzeigen'));
  el.append(textBox);
  const answers = new Map();
  const qs = ex.questions.map((q, qi) => {
    const box = h('div.rq', {}, h('p', {}, h('b', {}, `${qi + 1}. `), q.q));
    const opts = h('div.options');
    for (const o of shuffle(q.options, seeded(ex.id + qi))) {
      const b = h('button.opt', { type: 'button' }, o);
      b.addEventListener('click', () => { if (el.classList.contains('done')) return; opts.querySelectorAll('.opt').forEach(x => x.classList.remove('sel')); b.classList.add('sel'); answers.set(qi, o); api.onChange && api.onChange(); });
      opts.append(b);
    }
    box.append(opts); el.append(box);
    return { q, opts };
  });
  const api = { el, ready: () => answers.size === ex.questions.length };
  api.check = () => {
    el.classList.add('done');
    let right = 0;
    qs.forEach(({ q, opts }, qi) => {
      const ok = answers.get(qi) === q.answer; if (ok) right++;
      opts.querySelectorAll('.opt').forEach(b => { if (b.textContent === q.answer) b.classList.add('right'); else if (b.textContent === answers.get(qi)) b.classList.add('wrong'); });
    });
    return { ok: right === qs.length, score: right, total: qs.length, kind: right === qs.length ? null : 'meaning', user: `${right}/${qs.length}` };
  };
  return api;
}

// ---------- Offene Aufgaben (Selbsteinschätzung, keine vorgetäuschte KI-Bewertung) ----------
function open(ex, ctx) {
  const el = h('div');
  el.append(h('div.qcard', {}, h('div.q.small', {}, ex.task)));
  if (ex.text) el.append(h('div.reading', {}, player(null, { texts: ex.text }), h('p.rtext', {}, ex.text.join(' '))));
  if (ex.useWords) el.append(h('p.sub', {}, 'Hilfreiche Wörter: ', h('i', {}, ex.useWords.join(', '))));
  const ta = h('textarea.answer.long', { rows: ex.type === 'write_essay' ? 10 : ex.type === 'write_letter' ? 8 : 5, lang: 'nb', spellcheck: 'false', autocapitalize: 'sentences', placeholder: 'Schreibe auf Norwegisch …' });
  el.append(ta, letterKeys(ta));
  if (ex.minWords) el.append(h('p.sub.wc', {}, `Mindestens ${ex.minWords} Wörter`));
  const wc = el.querySelector('.wc');
  const api = { el, label: 'Fertig – Muster ansehen', ready: () => ta.value.trim().length > 0 };
  ta.addEventListener('input', () => { if (wc) wc.textContent = `${ta.value.trim().split(/\s+/).filter(Boolean).length} / ${ex.minWords} Wörter`; api.onChange && api.onChange(); });
  api.check = () => {
    ta.readOnly = true;
    const box = h('div.selfcheck');
    box.append(h('h4', {}, 'Musterlösung'), h('div.sample', {}, ...(Array.isArray(ex.sample) ? ex.sample : [ex.sample]).map(s => h('p', {}, s, ' ', speakBtn(s)))));
    if (ex.criteria) box.append(h('h4', {}, 'Prüfe selbst'), h('ul.criteria', {}, ex.criteria.map(c => h('li', {}, h('label', {}, h('input', { type: 'checkbox' }), ' ', c)))));
    box.append(h('p.sub', {}, 'Ohne KI-Anbindung wird dein Text nicht automatisch bewertet. Vergleiche ihn mit dem Muster und schätze dich ein:'));
    const grades = h('div.grades', {}, [['good', 'Gelungen'], ['part', 'Teilweise'], ['again', 'Nochmal üben']].map(([k, l]) => h('button.btn', { type: 'button', onclick: () => { ctx.onSelf && ctx.onSelf(k, ta.value); api.finish({ self: k, ok: k !== 'again' }); grades.remove(); } }, l)));
    box.append(grades);
    el.append(box);
    ctx.footer.querySelector('button').disabled = true;
    setTimeout(() => box.scrollIntoView({ behavior: 'smooth', block: 'start' }), 50);
    return { pending: true };
  };
  return api;
}

// ---------- Sprechen mit Aufnahme ----------
function speak(ex, ctx) {
  const el = h('div');
  el.append(h('div.qcard.no', {}, h('div.q', {}, ex.text), ex.translation ? h('div.qnote', {}, ex.translation) : null, h('div', { style: 'margin-top:12px' }, player(ex.text))));
  el.append(recordBlock(ex.text));
  el.append(h('p.sub', {}, 'Die App bewertet die Aussprache nicht automatisch – dafür gibt es hier keine Spracherkennung. Höre beide Aufnahmen an und vergleiche selbst.'));
  const api = { el, label: 'Weiter', ready: () => true, check: () => ({ self: 'done', ok: true }) };
  return api;
}

export function recordBlock(original) {
  const box = h('div.recbox');
  if (!recorder.supported()) { box.append(h('p.sub', {}, 'Aufnahme wird auf diesem Gerät nicht unterstützt.')); return box; }
  let rec = null, url = null;
  const mine = h('button.btn', { type: 'button', disabled: true }, icon('play'), ' Meine Aufnahme');
  const orig = h('button.btn', { type: 'button' }, icon('speaker'), ' Original');
  const recBtn = h('button.btn.outline.wide.rec', { type: 'button' }, icon('mic'), ' Aufnehmen');
  recBtn.addEventListener('click', async () => {
    if (rec) { url = await rec.stop(); rec = null; recBtn.replaceChildren(icon('mic'), ' Neu aufnehmen'); recBtn.classList.remove('recording'); mine.disabled = false; return; }
    try { rec = await recorder.start(); recBtn.replaceChildren(icon('stopsq'), ' Stopp'); recBtn.classList.add('recording'); }
    catch { box.append(h('p.sub', {}, 'Kein Zugriff auf das Mikrofon. Bitte in den Einstellungen des Geräts erlauben.')); }
  });
  mine.addEventListener('click', () => url && recorder.playUrl(url));
  orig.addEventListener('click', () => audio.play(original));
  box.append(recBtn, h('div.row2', {}, orig, mine));
  return box;
}

// ---------- Rückmeldung ----------
function feedback(ex, r, ctx) {
  if (r.self) return h('div', {}, h('b', {}, r.self === 'good' ? 'Gut gemacht.' : r.self === 'part' ? 'Teilweise – lies die Musterlösung noch einmal.' : r.self === 'done' ? 'Weiter geht’s.' : 'Diese Aufgabe kommt in die Wiederholung.'));
  const out = h('div');
  if (r.ok) {
    out.append(h('div.fb-head', {}, icon('check'), h('b', {}, 'Richtig')));
    if (r.best && r.lang && !r.exact && ex.type !== 'gap_fill' && ex.type !== 'word_input' && ex.type !== 'noun_form' && ex.type !== 'verb_conjugation' && ex.type !== 'adjective_agreement') out.append(h('p.fb-correct', {}, r.best));
    if (ex.explanation && ex.showExplanationAlways) out.append(h('p', {}, ex.explanation));
    return out;
  }
  const near = nearlyRight(r);
  out.append(h('div.fb-head', {}, icon(near ? 'alert' : 'x'), h('b', {}, near ? 'Fast richtig' : 'Nicht richtig'), r.kind ? h('span.kind', {}, KINDS[r.kind] || r.kind) : null));
  if (r.user != null && !r.score && r.ops) {
    const ru = rawTokens(r.user), rc = rawTokens(r.best);
    out.append(h('div.fb-row', {}, h('small', {}, 'Deine Antwort'), h('p.diff', {}, r.ops.filter(o => o.op !== 'miss').map(o => h('span' + (o.op === 'eq' ? '' : '.bad'), {}, (ru[o.i] ?? o.u) + ' ')))));
    out.append(h('div.fb-row', {}, h('small', {}, 'Richtig'), h('p.diff', {}, r.ops.filter(o => o.op !== 'extra').map(o => h('span' + (o.op === 'eq' ? '' : '.fix'), {}, (rc[o.j] ?? o.c) + ' ')), r.lang !== 'de' && ex.type !== 'gap_fill' ? speakBtn(ex.accepted ? ex.accepted[0] : r.best) : null)));
    if (ex.accepted && ex.accepted.length > 1 && ex.type !== 'gap_fill') out.append(h('p.sub', {}, 'Auch richtig: ' + ex.accepted.filter(a => a !== r.best).slice(0, 3).join(' · ')));
  } else if (r.user != null && r.best && !r.score) {
    const say = sayOnCorrect(ex) || (ex.type === 'dialogue_continue' ? ex.answer : null);
    out.append(h('div.fb-row', {}, h('small', {}, 'Richtig'), h('p.fb-correct', {}, ex.sentence ? fillBlanks(ex.sentence, r.best) : r.best, ' ', say ? speakBtn(say) : null)));
  }
  const help = r.hint || ex.explanation || (r.unchanged ? 'Im Satz steckt ein Fehler – ändere ihn.' : null);
  if (help) out.append(h('p.fb-expl', {}, help));
  if (r.kind && !r.hint) out.append(h('p.sub', {}, kindHelp(r.kind)));
  const rule = ex.rule && ctx.rules && ctx.rules.get(ex.rule);
  if (rule) out.append(h('button.link', { type: 'button', onclick: () => ruleSheet(rule) }, icon('grammar'), ' Regel: ' + rule.title));
  const exm = ex.example || (rule && rule.examples && rule.examples[1]) || null;
  if (exm) out.append(h('div.fb-ex', {}, h('small', {}, 'Weiteres Beispiel'), h('p', {}, h('b', {}, exm.no), ' ', speakBtn(exm.no)), h('p.sub', {}, exm.de)));
  return out;
}

export function ruleView(rule) {
  const el = h('div.rule');
  el.append(h('h3', {}, rule.title));
  if (rule.explanation) for (const p of [].concat(rule.explanation)) el.append(h('p', {}, p));
  if (rule.formula) el.append(h('div.formula', {}, rule.formula));
  if (rule.table) el.append(table(rule.table));
  if (rule.examples) el.append(h('div.examples', {}, rule.examples.map(e => h('div.exrow', {}, speakBtn(e.no), h('div', {}, h('b', {}, e.no), h('small', {}, e.de))))));
  if (rule.mistakes && rule.mistakes.length) {
    el.append(h('h4', {}, 'Typische Fehler'));
    for (const m of rule.mistakes) el.append(h('div.mistake', {}, h('p', {}, h('s', {}, m.wrong), ' → ', h('b', {}, m.right)), h('p.sub', {}, m.why)));
  }
  return el;
}
export function table(t) {
  return h('div.tablewrap', {}, h('table', {}, t.head ? h('thead', {}, h('tr', {}, t.head.map(c => h('th', {}, c)))) : null,
    h('tbody', {}, t.rows.map(r => h('tr', {}, r.map(c => h('td', {}, c)))))));
}
export function ruleSheet(rule) { sheet(ruleView(rule), { title: 'Grammatik' }); }
