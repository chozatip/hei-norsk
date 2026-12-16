// Lektionsablauf: Theorie → Neue Wörter → Beispiele → Dialog → Übungen → Hören → Anwenden → Lernkontrolle
import { h, icon, speakBtn, player, progressBar, toggle, shuffle, seeded, toast } from './ui.js';
import { mount, ruleView, isAuto, isListening, isOpen, recordBlock, table } from './exercises.js';
import { store } from './store.js';
import * as C from './content.js';
import * as srs from './srs.js';
import * as audio from './audio.js';

export const SECTION = { intro: 'Überblick', theory: 'Theorie', vocab: 'Neue Wörter', examples: 'Beispiele', dialogue: 'Dialog', ex: 'Übung', listen: 'Hören', apply: 'Anwenden', check: 'Lernkontrolle', summary: 'Abschluss' };

// ---------- automatisch erzeugte Wortschatzübungen ----------
export function drills(lesson, { seed = 'd', max = 10, types } = {}) {
  const V = (lesson.vocabulary || []).filter(v => v.drill !== false && v.translation);
  if (V.length < 3) return [];
  const rnd = seeded(lesson.id + seed);
  const pool = shuffle(V, rnd);
  const out = [];
  let n = 0;
  const id = () => `${lesson.id}-${seed.toUpperCase()}${String(++n).padStart(2, '0')}`;
  const others = (v, f) => shuffle(V.filter(x => x !== v && f(x) !== f(v)), rnd).slice(0, 3).map(f);
  const want = types || ['choose_translation', 'translate_to_no', 'listen_choice', 'choose_article', 'noun_form', 'verb_conjugation', 'choose_translation', 'translate_to_no', 'listen_choice', 'translate_to_no'];
  let i = 0;
  for (const t of want) {
    if (out.length >= max) break;
    const cand = pool.filter(v => !out.some(o => o.vocab === srs.vocabKey(v)));
    let v;
    if (t === 'choose_article') v = cand.find(x => x.partOfSpeech === 'noun' && x.gender);
    else if (t === 'noun_form') v = cand.find(x => x.partOfSpeech === 'noun' && x.forms && x.forms.defSg);
    else if (t === 'verb_conjugation') v = cand.find(x => x.partOfSpeech === 'verb' && x.forms && x.forms.presens);
    else v = cand[i++ % Math.max(cand.length, 1)];
    if (!v) continue;
    const d = C.display(v), key = srs.vocabKey(v);
    const base = { id: id(), auto: true, vocab: key };
    if (t === 'choose_translation') out.push({ ...base, type: t, question: d, questionLang: 'no', options: [v.translation, ...others(v, x => x.translation)], answer: v.translation });
    else if (t === 'translate_to_no') out.push({ ...base, type: 'word_input', question: v.translation + (v.partOfSpeech === 'noun' && v.gender ? ' (mit Artikel)' : ''), accepted: v.partOfSpeech === 'noun' && v.gender ? [d] : [d, v.word, ...(v.alternatives || [])], explanation: v.example ? `${v.example} – ${v.exampleTranslation}` : null });
    else if (t === 'listen_choice') out.push({ ...base, type: t, audio: d, options: [d, ...others(v, C.display)], answer: d });
    else if (t === 'choose_article') out.push({ ...base, type: t, question: `___ ${v.word} – ${v.translation}`, questionLang: 'de', options: ['en', 'ei', 'et'], keepOrder: true, answer: v.gender, alsoCorrect: v.gender === 'ei' ? ['en'] : [], showExplanationAlways: v.gender === 'ei', explanation: v.gender === 'ei' ? `Feminin: «ei ${v.word}». Im Bokmål ist auch «en ${v.word}» korrekt.` : `Es heißt «${v.gender} ${v.word}».`, rule: 'A1-gender' });
    else if (t === 'noun_form') out.push({ ...base, type: t, question: d, questionNote: `Bestimmte Form Singular von «${d}» (${v.translation})`, accepted: [v.forms.defSg, ...(v.forms.defSgAlt ? [v.forms.defSgAlt] : [])], rule: 'A1-definite' });
    else if (t === 'verb_conjugation') out.push({ ...base, type: t, question: `å ${v.word} (${v.translation})`, questionLang: 'de', questionNote: 'Presens: jeg ___', accepted: [v.forms.presens, 'jeg ' + v.forms.presens], rule: 'A1-presens' });
  }
  // Artikel-Übung nur mit en/ei/et sinnvoll
  return out;
}

export function buildSteps(lesson) {
  const st = [{ kind: 'intro' }];
  for (const t of lesson.theory || []) st.push({ kind: 'theory', t });
  if ((lesson.vocabulary || []).length) st.push({ kind: 'vocab' });
  if ((lesson.examples || []).length) st.push({ kind: 'examples' });
  (lesson.dialogues || []).forEach((d, i) => st.push({ kind: 'dialogue', d, i }));
  const hand = lesson.exercises || [];
  const D = lesson.autoDrills === false ? [] : drills(lesson);
  const prod = hand.filter(isOpen), listen = [...D.filter(isListening), ...hand.filter(isListening)];
  const main = [...D.filter(e => !isListening(e)), ...hand.filter(e => !isOpen(e) && !isListening(e))];
  for (const ex of main) st.push({ kind: 'ex', ex });
  for (const ex of listen) st.push({ kind: 'ex', ex, section: 'listen' });
  for (const ex of prod) st.push({ kind: 'ex', ex, section: 'apply' });
  st.push({ kind: 'check' });
  st.push({ kind: 'summary' });
  return st;
}

export function checkItems(lesson) {
  const L = store.s.lessons[lesson.id] || { results: {} };
  const hand = (lesson.exercises || []).filter(e => isAuto(e) && e.type !== 'reading');
  const wrong = hand.filter(e => L.results[e.id] && !L.results[e.id].ok);
  const rest = shuffle(hand.filter(e => !wrong.includes(e)), seeded(lesson.id + 'k'));
  const D = lesson.autoDrills === false ? [] : drills(lesson, { seed: 'k', max: 3, types: ['translate_to_no', 'listen_choice', 'choose_translation'] });
  return [...wrong.slice(0, 4), ...rest].slice(0, Math.max(3, 7 - D.length)).concat(D);
}

// Regeln aller Lektionen (für Links in der Rückmeldung)
let RULES = null;
export async function rulesMap() {
  if (!RULES) { RULES = new Map(); for (const r of await C.allRules()) RULES.set(r.id, r); }
  return RULES;
}

export async function renderLesson(view, id, opts = {}) {
  const lesson = await C.lesson(id);
  const rules = await rulesMap();
  const steps = buildSteps(lesson);
  const L = store.lesson(id);
  store.s.last = { lessonId: id, at: Date.now() }; store.save();
  const resume = L.status !== 'done' ? Math.min(L.step || 0, steps.length - 1) : 0;
  let i = Math.min(opts.step ?? 0, steps.length - 1);

  const top = h('div.lesson-top');
  const body = h('div.lesson-body');
  const footer = h('div.footer');
  view.replaceChildren(top, body, footer);
  const fav = () => !!store.s.favorites['lesson:' + id];

  function header() {
    const bm = h('button.icon-btn' + (fav() ? '.on' : ''), { 'aria-label': 'Lesezeichen', onclick: () => { const k = 'lesson:' + id; store.s.favorites[k] ? delete store.s.favorites[k] : store.s.favorites[k] = true; store.save(); header(); } }, icon('bookmark'));
    top.replaceChildren(
      h('div.bar', {}, h('button.icon-btn', { 'aria-label': 'Zurück', onclick: () => history.back() }, icon('back')),
        h('div.crumb', {}, `${lesson.level}  /  Lektion ${lesson.lesson}`), bm),
      progressBar(i / (steps.length - 1)));
  }

  function go(n) {
    audio.stopAll();
    i = Math.max(0, Math.min(n, steps.length - 1));
    L.step = i; store.save();
    header(); show();
    window.scrollTo(0, 0);
  }
  const next = () => go(i + 1);
  const navFooter = (label = 'Weiter', fn = next) => footer.replaceChildren(
    i > 0 ? h('button.btn.ghost', { type: 'button', onclick: () => go(i - 1), 'aria-label': 'Zurück' }, icon('back')) : null,
    h('button.btn.primary.wide', { type: 'button', onclick: fn }, label, ' ', icon('arrow')));

  function sectionLabel(s) {
    const k = s.section || (s.kind === 'ex' ? 'ex' : s.kind);
    const exs = steps.filter(x => x.kind === 'ex' && (x.section || 'ex') === k);
    const n = exs.indexOf(s);
    return SECTION[k] + (s.kind === 'ex' ? ` ${n + 1}/${exs.length}` : '');
  }

  function show() {
    const s = steps[i];
    body.replaceChildren();
    body.append(h('h1.lesson-title', {}, lesson.title), h('p.section', {}, sectionLabel(s)));
    if (s.kind === 'intro') {
      body.append(h('div.card', {}, h('h3', {}, 'Lernziele'), h('ul.goals', {}, (lesson.objectives || []).map(o => h('li', {}, o)))));
      const parts = [['Theorie', (lesson.theory || []).length], ['Neue Wörter', (lesson.vocabulary || []).length], ['Beispiele', (lesson.examples || []).length], ['Dialoge', (lesson.dialogues || []).length], ['Übungen', steps.filter(x => x.kind === 'ex').length]];
      body.append(h('div.facts', {}, parts.filter(p => p[1]).map(p => h('div', {}, h('b', {}, p[1]), h('small', {}, p[0])))));
      if (L.status === 'done') body.append(h('p.sub', {}, 'Diese Lektion hast du schon abgeschlossen. Du kannst sie jederzeit wiederholen.'));
      navFooter(L.status === 'done' ? 'Wiederholen' : 'Beginnen');
      if (resume > 1) footer.replaceChildren(h('button.btn', { type: 'button', onclick: () => go(1) }, 'Von vorn'), h('button.btn.primary.wide', { type: 'button', onclick: () => go(resume) }, 'Fortsetzen ', icon('arrow')));
    } else if (s.kind === 'theory') {
      body.append(theoryBlock(s.t));
      navFooter();
    } else if (s.kind === 'vocab') {
      for (const v of lesson.vocabulary) srs.introduce(v, id);
      body.append(h('div.vocab', {}, lesson.vocabulary.map(v => wordCard(v))));
      navFooter();
    } else if (s.kind === 'examples') {
      body.append(h('div.examples.card', {}, lesson.examples.map(e => h('div.exrow', {}, speakBtn(e.no), h('div', {}, h('b', {}, e.no), h('small', {}, e.de))))));
      body.append(h('div.sticky-play', {}, player(null, { texts: lesson.examples.map(e => e.no), onLine: k => body.querySelectorAll('.exrow').forEach((r, j) => r.classList.toggle('cur', j === k)) })));
      navFooter();
    } else if (s.kind === 'dialogue') {
      body.append(dialogueView(s.d));
      navFooter();
    } else if (s.kind === 'ex') {
      const ex = s.ex;
      body.append(mount(ex, {
        lessonId: id, rules, footer, speakOnCorrect: true,
        onResult: (ok, info) => { store.recordResult(id, ex, ok, info); if (ex.vocab) srs.grade(ex.vocab, ok); },
        onSelf: (k, text) => { store.s.self[`${id}|${ex.id}`] = k; store.save(); },
        next
      }));
    } else if (s.kind === 'check') {
      runCheck();
    } else if (s.kind === 'summary') {
      summary();
    }
  }

  function runCheck() {
    const items = checkItems(lesson);
    body.append(h('p.sub', {}, 'Kurze Lernkontrolle zu dieser Lektion. Bestanden ab 80 %. Es gibt kein Zeitlimit.'));
    const area = h('div'); body.append(area);
    let k = 0, right = 0; const wrongRules = new Set();
    const one = () => {
      area.replaceChildren(h('p.section', {}, `Aufgabe ${k + 1} von ${items.length}`));
      const ex = items[k];
      area.append(mount(ex, {
        lessonId: id, rules, footer, noAutoSpeak: true,
        onResult: (ok, info) => { if (ok) right++; else if (ex.rule) wrongRules.add(ex.rule); store.recordResult(id, ex, ok, info); if (ex.vocab) srs.grade(ex.vocab, ok); },
        next: () => { k++; if (k < items.length) { one(); window.scrollTo(0, 0); } else done(); }
      }));
    };
    const done = () => {
      L.check = { score: right, total: items.length, at: Date.now(), weak: [...wrongRules] };
      store.save();
      area.replaceChildren(resultCard(right, items.length, [...wrongRules].map(r => rules.get(r)).filter(Boolean)));
      footer.replaceChildren(h('button.btn', { type: 'button', onclick: () => { area.remove(); body.replaceChildren(); go(i); } }, 'Wiederholen'), h('button.btn.primary.wide', { type: 'button', onclick: next }, 'Weiter ', icon('arrow')));
    };
    if (!items.length) { body.append(h('p', {}, 'Für diese Lektion gibt es keine automatische Kontrolle.')); navFooter(); return; }
    one();
  }

  function summary() {
    L.status = 'done'; L.doneAt = L.doneAt || Date.now(); store.save();
    const res = Object.values(L.results);
    const ok = res.filter(r => r.ok).length;
    body.append(h('div.card.center', {}, icon('check', 'big'), h('h3', {}, 'Lektion abgeschlossen'),
      h('p', {}, `${ok} von ${res.length} Aufgaben richtig beantwortet.`),
      L.check ? h('p', {}, `Lernkontrolle: ${Math.round(100 * L.check.score / L.check.total)} %`) : null,
      h('p.sub', {}, `${(lesson.vocabulary || []).length} Wörter wurden in deine Wiederholung aufgenommen.`)));
    const nx = C.nextLesson(id);
    const mod = C.moduleOf(id);
    const lastInModule = mod && mod.module.lessons[mod.module.lessons.length - 1].id === id;
    footer.replaceChildren(
      h('button.btn', { type: 'button', onclick: () => { location.hash = '#/kurs/' + lesson.level; } }, 'Kursübersicht'),
      lastInModule ? h('button.btn.primary.wide', { type: 'button', onclick: () => { location.hash = '#/test/module/' + mod.module.id; } }, 'Modultest ', icon('arrow'))
        : nx ? h('button.btn.primary.wide', { type: 'button', onclick: () => { location.hash = '#/lesson/' + nx.id; } }, 'Nächste Lektion ', icon('arrow')) : null);
  }

  header(); show();
}

export function resultCard(right, total, weakRules = [], threshold = 0.8) {
  const pct = total ? right / total : 0;
  const passed = pct >= threshold;
  const el = h('div.card.center', {}, h('div.score' + (passed ? '.ok' : '.bad'), {}, `${Math.round(pct * 100)} %`),
    h('h3', {}, passed ? 'Bestanden' : 'Noch nicht sicher'), h('p', {}, `${right} von ${total} richtig.`));
  if (weakRules.length) {
    el.append(h('p.sub', {}, 'Diese Themen solltest du wiederholen:'));
    el.append(h('div.chips', {}, weakRules.map(r => h('a.chip.link', { href: '#/grammar/' + encodeURIComponent(r.id) }, r.title))));
  }
  return el;
}

export function theoryBlock(t) {
  if (t.type === 'rule') return h('div.card', {}, ruleView(t));
  if (t.type === 'sounds') {
    return h('div.card', {}, t.title ? h('h3', {}, t.title) : null, t.text ? h('p', {}, t.text) : null,
      h('div.sounds', {}, t.items.map(s => h('div.sound', {}, h('button.sound-key', { type: 'button', onclick: () => audio.play(s.say || s.no) }, s.no),
        h('div', {}, s.de ? h('p', {}, s.de) : null, s.examples ? h('p.ex-words', {}, s.examples.map(w => h('button.word-chip', { type: 'button', onclick: () => audio.play(w) }, w))) : null)))));
  }
  if (t.type === 'table') return h('div.card', {}, t.title ? h('h3', {}, t.title) : null, table(t));
  return h('div.card', {}, t.title ? h('h3', {}, t.title) : null, ...[].concat(t.text).map(p => h('p', {}, p)),
    t.examples ? h('div.examples', {}, t.examples.map(e => h('div.exrow', {}, speakBtn(e.no), h('div', {}, h('b', {}, e.no), h('small', {}, e.de))))) : null);
}

export function wordCard(v, { compact = false } = {}) {
  const d = C.display(v);
  const forms = C.formsList(v);
  const key = srs.vocabKey(v);
  const star = h('button.icon-btn.star' + (store.s.favorites[key] ? '.on' : ''), { type: 'button', 'aria-label': 'Favorit', onclick: e => { e.stopPropagation(); store.s.favorites[key] ? delete store.s.favorites[key] : store.s.favorites[key] = true; store.save(); star.classList.toggle('on'); } }, icon('star'));
  const card = h('div.phrase', {},
    h('div.phrase-head', {}, h('div', {}, h('div.phrase-no', {}, d), h('div.phrase-de', {}, v.translation)), star),
    player(d),
    forms.length > 1 ? h('div.forms', {}, forms.slice(1).map(([l, f]) => h('div', {}, h('small', {}, l), h('b', {}, f))), C.formsAudio(v) ? speakBtn(C.formsAudio(v), { label: 'Formen anhören' }) : null) : null,
    v.note ? h('p.note', {}, v.note) : null,
    v.example ? h('div.exrow', {}, speakBtn(v.example), h('div', {}, h('b', {}, v.example), h('small', {}, v.exampleTranslation || ''))) : null);
  return card;
}

export function dialogueView(d, { record = true } = {}) {
  const s = store.s.settings;
  const wrap = h('div.dialog');
  if (d.title) wrap.append(h('h2.dlg-title', {}, d.title));
  if (d.situation) wrap.append(h('p.sub', {}, d.situation));
  const lines = h('div.lines' + (s.showTranslation ? '' : '.no-tr') + (s.showTranscript ? '' : '.no-text'));
  const bubbles = d.lines.map((l, k) => {
    const right = d.speakers ? d.speakers.indexOf(l.speaker) % 2 === 1 : k % 2 === 1;
    return h('div.bubble' + (right ? '.right' : ''), { onclick: () => audio.play(l.text) }, icon('speaker'), h('div', {}, l.name || d.names?.[l.speaker] ? h('span.who', {}, l.name || d.names[l.speaker]) : null, h('b.text', {}, l.text), h('small.tr', {}, l.translation || '')));
  });
  lines.append(...bubbles);
  wrap.append(h('div.dlg-player', {}, player(null, { big: true, texts: d.lines.map(l => l.text), onLine: k => bubbles.forEach((b, j) => b.classList.toggle('cur', j === k)) })));
  wrap.append(lines);
  wrap.append(h('div.toggles', {},
    toggle('Übersetzung anzeigen', s.showTranslation, v => { s.showTranslation = v; store.save(); lines.classList.toggle('no-tr', !v); }),
    toggle('Text anzeigen', s.showTranscript, v => { s.showTranscript = v; store.save(); lines.classList.toggle('no-text', !v); })));
  if (record) {
    const pick = h('select.rate', { 'aria-label': 'Zeile wählen' }, d.lines.map((l, k) => h('option', { value: k }, `${k + 1}. ${l.text}`)));
    const box = h('div.rec-area', {}, h('p.sub', {}, 'Eine Zeile nachsprechen und mit dem Original vergleichen:'), pick);
    let rb = recordBlock(d.lines[0].text); box.append(rb);
    pick.addEventListener('change', () => { const nb = recordBlock(d.lines[+pick.value].text); rb.replaceWith(nb); rb = nb; });
    wrap.append(box);
  }
  return wrap;
}
