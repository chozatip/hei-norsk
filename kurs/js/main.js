// App-Gerüst: Navigation und alle Bereiche (Start, Kurs, Wörterbuch, Mehr …)
import { h, icon, speakBtn, player, progressBar, toggle, toast, sheet, shuffle, seeded, rateSelect } from './ui.js';
import { store, dayKey } from './store.js';
import { tile, pick, BGS, shortTitle, fill } from './art.js';
import * as C from './content.js';
import * as srs from './srs.js';
import * as audio from './audio.js';
import { renderLesson, drills, dialogueView, wordCard, rulesMap, resultCard, theoryBlock } from './lesson.js';
import { mount, ruleView, isAuto, isListening, isOpen, recordBlock, TITLES } from './exercises.js';

const view = document.getElementById('view');
const tabbar = document.getElementById('tabbar');

// ---------- Darstellung ----------
function applySettings() {
  const s = store.s.settings;
  const dark = s.theme === 'dark' || (s.theme === 'auto' && matchMedia('(prefers-color-scheme: dark)').matches);
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  document.documentElement.dataset.size = s.textSize;
  document.querySelector('meta[name=theme-color]').content = dark ? '#121417' : '#f1f4f7';
}
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', applySettings);

// ---------- Router ----------
const routes = [];
const route = (re, fn, tab) => routes.push({ re, fn, tab });

async function router() {
  audio.stopAll();
  if (window.__sheetClose) window.__sheetClose();
  const hash = location.hash.replace(/^#/, '') || '/home';
  for (const r of routes) {
    const m = hash.match(r.re);
    if (m) {
      tabbar.querySelectorAll('a').forEach(a => a.classList.toggle('on', a.dataset.tab === r.tab));
      document.body.classList.toggle('in-lesson', r.tab === null);
      view.replaceChildren();
      try { await r.fn(...m.slice(1).map(x => x == null ? x : decodeURIComponent(x))); }
      catch (e) { console.error(e); view.replaceChildren(h('div.page', {}, h('h1', {}, 'Fehler'), h('p', {}, String(e.message || e)))); }
      window.scrollTo(0, 0);
      return;
    }
  }
  location.hash = '#/home';
}
window.addEventListener('hashchange', router);
// Android-Zurück-Taste
window.__back = () => {
  if (window.__sheetClose) { window.__sheetClose(); return true; }
  const hs = location.hash || '#/home';
  if (hs === '#/home' || hs === '#/' || hs === '') return false;
  if (history.length > 1) history.back(); else location.hash = '#/home';
  return true;
};

const page = (...kids) => { const p = h('div.page', {}, ...kids); view.append(p); return p; };
const topbar = (title, { back = true, right = null } = {}) => h('div.bar', {}, back ? h('button.icon-btn', { 'aria-label': 'Zurück', onclick: () => history.back() }, icon('back')) : h('span'), h('div.bar-title', {}, title), right || h('span.icon-btn'));
const listRow = (ic, label, href, extra) => h('a.row', { href }, icon(ic), h('span', {}, label), extra ? h('span.badge', {}, extra) : null, icon('next', 'chev'));

function lessonProgress(m) {
  const done = m.lessons.filter(l => store.lessonDone(l.id)).length;
  return { done, total: m.lessons.length };
}
function currentLesson() {
  const all = C.allLessonMeta();
  const last = store.s.last && all.find(l => l.id === store.s.last.lessonId);
  if (last && !store.lessonDone(last.id)) return last;
  return all.find(l => !store.lessonDone(l.id)) || last || all[0];
}

// ---------- Start ----------
const WD = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So'];
const DAY_FULL = 20; // so viele beantwortete Übungen füllen einen Tageskreis ganz
function weekStrip() {
  const now = new Date(); const wd = (now.getDay() + 6) % 7;
  const mon = new Date(now); mon.setDate(now.getDate() - wd);
  return h('div.week', {}, WD.map((d, i) => {
    const t = new Date(mon); t.setDate(mon.getDate() + i);
    const n = store.s.days[dayKey(t)] || 0;
    const fill = Math.min(1, n / DAY_FULL);
    return h('div.wday' + (i === wd ? '.today' : '') + (i > wd ? '.future' : ''), { title: n ? `${n} Übungen` : 'Keine Übungen' },
      h('small', {}, i === wd ? 'Heute' : d),
      h('span.wc', { style: `--f:${Math.round(fill * 100)}%` }, h('b', {}, String(t.getDate()))));
  }));
}
function lessonTiles(level, m, { curId } = {}) {
  const tiles = m.lessons.map((l, k) => {
    const st = store.s.lessons[l.id];
    return tile({ href: '#/lesson/' + l.id, title: shortTitle(l.title), artName: pick(l.title, m.title, k, m.number), bg: BGS[(m.number + k) % BGS.length],
      done: st?.status === 'done', started: !!st, cur: l.id === curId, tag: l.id === curId ? 'Jetzt' : null,
      sub: l.kind && l.kind !== 'regular' ? { phonetics: 'Aussprache', review: 'Wiederholung', test: 'Test' }[l.kind] : null });
  });
  const last = store.s.tests[m.id]?.at(-1);
  tiles.push(tile({ href: '#/test/module/' + m.id, title: 'Modultest', artName: 'exam', bg: '#ffffff', mark: 'lines',
    done: !!last && last.score / last.total >= .8, tag: last ? `${Math.round(100 * last.score / last.total)} %` : null }));
  return h('div.tiles', {}, fill(tiles));
}
const sqBtn = (href, label, ic) => h('a.sq', { href, 'aria-label': label, title: label }, ic);

route(/^\/home$/, async () => {
  const cl = currentLesson();
  const mod = cl && C.moduleOf(cl.id);
  const due = srs.dueKeys().length;
  const mistakes = Object.keys(store.s.mistakes).length;
  const p = page();
  const today = new Date().toLocaleDateString('de-DE', { weekday: 'long', day: 'numeric', month: 'long' });
  p.append(h('p.date', {}, today), h('h1.display', {}, 'Mein Norsk', h('a.display-ic', { href: '#/kurs', 'aria-label': 'Kurs' }, icon('book'))));
  p.append(weekStrip());
  if (cl && mod) {
    const pr = lessonProgress(mod.module);
    p.append(h('div.counter', {}, h('span.cnt', {}, icon('check', 'box'), `${pr.done} / ${pr.total}`),
      h('span.sqs', {}, sqBtn('#/about', 'Hilfe', h('b', {}, '?')), sqBtn('#/settings', 'Einstellungen', icon('gear')))));
    p.append(h('a.modhead', { href: '#/kurs/' + mod.level.id }, h('span', {}, `${mod.level.id} · Modul ${mod.module.number}`), h('b', {}, mod.module.title), icon('next', 'chev')));
    p.append(lessonTiles(mod.level, mod.module, { curId: cl.id }));
    p.append(h('a.btn.primary.wide.big', { href: '#/lesson/' + cl.id }, h('span', {}, (store.s.lessons[cl.id] ? 'Weiter: ' : 'Beginnen: ') + cl.title), icon('arrow')));
  }
  p.append(h('h3.h-sec', {}, 'Üben'), h('div.tiles', {},
    tile({ href: '#/review', title: 'Wieder\u00ADholung', artName: 'repeat', bg: BGS[4], tag: due ? `${due} fällig` : null }),
    tile({ href: '#/listen', title: 'Hören', artName: 'ear', bg: BGS[2] }),
    tile({ href: '#/speak', title: 'Dialoge', artName: 'chat', bg: BGS[0] }),
    tile({ href: '#/grammar', title: 'Grammatik', artName: 'book', bg: BGS[1] }),
    tile({ href: '#/dict', title: 'Wörterbuch', artName: 'letters', bg: BGS[5] }),
    mistakes ? tile({ href: '#/review/mistakes', title: 'Fehler wiederholen', artName: 'pencil', bg: BGS[3], tag: String(mistakes) })
      : tile({ href: '#/stats', title: 'Statistik', artName: 'numbers', bg: BGS[3] })));
}, 'home');

// ---------- Kurs ----------
route(/^\/kurs(?:\/(A1|A2|B1|B2))?$/, async (lv) => {
  const cur = C.cur();
  lv = lv || (currentLesson()?.level) || 'A1';
  const level = cur.levels.find(l => l.id === lv);
  const p = page();
  const all = level.modules.flatMap(m => m.lessons);
  const done = all.filter(l => store.lessonDone(l.id)).length;
  p.append(h('p.date', {}, `${level.name}`), h('h1.display', {}, 'Kurs ' + lv));
  p.append(h('div.lvtabs', {}, cur.levels.map(l => h('a' + (l.id === lv ? '.on' : ''), { href: '#/kurs/' + l.id, onclick: e => { e.preventDefault(); history.replaceState(null, '', '#/kurs/' + l.id); router(); } }, l.id))));
  p.append(h('div.counter', {}, h('span.cnt', {}, icon('check', 'box'), `${done} / ${all.length} Lektionen`), h('span.sqs', {}, sqBtn('#/test/level/' + lv, 'Niveauprüfung ' + lv, icon('test')))));
  const curId = currentLesson()?.id;
  for (const m of level.modules) {
    const pr = lessonProgress(m);
    const open = m.lessons.some(l => l.id === curId);
    const det = h('details.mod', { open: open || null },
      h('summary', {}, h('span.mno', {}, String(m.number).padStart(2, '0')), h('span.mt', {}, m.title), h('span.mpr' + (pr.done === pr.total ? '.all' : ''), {}, pr.done === pr.total ? icon('check') : `${pr.done}/${pr.total}`), icon('next', 'chev')),
      lessonTiles(level, m, { curId }));
    p.append(det);
  }
  p.append(h('a.btn.primary.wide.big.exam', { href: '#/test/level/' + lv }, h('span', {}, `Niveauprüfung ${lv}`), icon('arrow')));
}, 'kurs');

route(/^\/lesson\/([\w-]+)$/, async id => {
  const v = h('div.page.lesson'); view.append(v);
  await renderLesson(v, id);
}, null);
route(/^\/lesson\/([\w-]+)\/(\d+)$/, async (id, st) => {
  const v = h('div.page.lesson'); view.append(v);
  await renderLesson(v, id, { step: +st });
}, null);

// ---------- Wörterbuch ----------
route(/^\/dict$/, async () => {
  const p = page(topbar('Wörterbuch', { back: false }));
  const all = await C.allVocab();
  const seen = new Set(Object.keys(store.s.vocab));
  const st = dictState;
  const q = h('input.search', { type: 'search', placeholder: 'Suchen (Norwegisch oder Deutsch)', value: st.q, lang: 'nb' });
  const lvSel = h('select', {}, h('option', { value: '' }, 'Alle Niveaus'), ['A1', 'A2', 'B1', 'B2'].map(l => h('option', { value: l }, l)));
  const posSel = h('select', {}, h('option', { value: '' }, 'Alle Wortarten'), Object.entries(C.POS).map(([k, v]) => h('option', { value: k }, v)));
  const scope = h('select', {}, h('option', { value: 'seen' }, 'Gelernte Wörter'), h('option', { value: 'all' }, 'Alle Kurswörter'), h('option', { value: 'fav' }, 'Favoriten'));
  lvSel.value = st.lv; posSel.value = st.pos; scope.value = st.scope;
  const list = h('div.dict');
  p.append(h('div.searchbox', {}, icon('search'), q), h('div.filters', {}, scope, lvSel, posSel), list);
  const uniq = new Map(); for (const v of all) { const k = srs.vocabKey(v); if (!uniq.has(k)) uniq.set(k, v); }
  const draw = () => {
    Object.assign(st, { q: q.value, lv: lvSel.value, pos: posSel.value, scope: scope.value });
    const needle = q.value.trim().toLowerCase();
    const items = [...uniq.entries()].filter(([k, v]) =>
      (st.scope === 'all' || (st.scope === 'seen' ? seen.has(k) : store.s.favorites[k])) &&
      (!st.lv || v.level === st.lv) && (!st.pos || v.partOfSpeech === st.pos) &&
      (!needle || C.display(v).toLowerCase().includes(needle) || v.translation.toLowerCase().includes(needle) || Object.values(v.forms || {}).some(f => String(f).toLowerCase().includes(needle))))
      .sort((a, b) => a[1].word.localeCompare(b[1].word, 'nb'));
    list.replaceChildren(h('p.sub', {}, `${items.length} Einträge`), ...items.slice(0, 400).map(([k, v]) => h('div.drow', { onclick: () => sheet(wordCard(v), { title: C.POS[v.partOfSpeech] || '' }) },
      speakBtn(C.display(v)), h('div', {}, h('b', {}, C.display(v)), h('small', {}, v.translation)), h('span.m' + srs.mastery(k), { title: srs.MASTERY[srs.mastery(k)] }), store.s.favorites[k] ? icon('star', 'fav') : null)));
    if (!items.length && st.scope === 'seen') list.append(h('p', {}, 'Noch keine gelernten Wörter. Wörter erscheinen hier, sobald du sie in einer Lektion kennengelernt hast.'));
  };
  [q, lvSel, posSel, scope].forEach(e => e.addEventListener(e === q ? 'input' : 'change', draw));
  draw();
}, 'dict');
const dictState = { q: '', lv: '', pos: '', scope: 'seen' };

// ---------- Mehr ----------
route(/^\/more$/, async () => {
  const p = page(topbar('Mehr', { back: false }));
  p.append(h('div.list', {},
    listRow('grammar', 'Grammatik', '#/grammar'),
    listRow('headphones', 'Hörverstehen', '#/listen'),
    listRow('chat', 'Sprechen und Dialoge', '#/speak'),
    listRow('repeat', 'Wiederholung', '#/review'),
    listRow('chart', 'Statistik', '#/stats'),
    listRow('sliders', 'Einstellungen', '#/settings'),
    listRow('info', 'Über diese App', '#/about')));
}, 'more');

// ---------- Grammatik ----------
route(/^\/grammar$/, async () => {
  const p = page(topbar('Grammatik'));
  const rules = await C.allRules();
  const q = h('input.search', { type: 'search', placeholder: 'Regel suchen' });
  const list = h('div');
  p.append(h('div.searchbox', {}, icon('search'), q), list);
  const draw = () => {
    const n = q.value.trim().toLowerCase();
    const r = rules.filter(x => !n || (x.title + ' ' + [].concat(x.explanation || []).join(' ') + ' ' + (x.examples || []).map(e => e.no + e.de).join(' ')).toLowerCase().includes(n));
    const by = {}; for (const x of r) (by[x.level] = by[x.level] || []).push(x);
    list.replaceChildren(...Object.entries(by).map(([lv, xs]) => h('div', {}, h('h3.h-sec', {}, lv), h('div.list', {}, xs.map(x => {
      const st = store.s.rules[x.id];
      return h('a.row', { href: '#/grammar/' + encodeURIComponent(x.id) }, icon('grammar'), h('span', {}, x.title, h('small', {}, `Modul ${x.module} · ${x.lessonTitle}`)), st ? h('span.badge', {}, `${Math.round(100 * st.ok / (st.ok + st.bad))} %`) : null, icon('next', 'chev'));
    })))));
    if (!r.length) list.append(h('p.sub', {}, 'Keine Regel gefunden.'));
  };
  q.addEventListener('input', draw); draw();
}, 'more');

route(/^\/grammar\/(.+)$/, async id => {
  const rules = await rulesMap();
  const r = rules.get(id);
  const p = page(topbar('Grammatik'));
  if (!r) { p.append(h('p', {}, 'Regel nicht gefunden.')); return; }
  p.append(h('div.card', {}, ruleView(r)));
  const lesson = await C.lesson(r.lessonId);
  const exs = (lesson.exercises || []).filter(e => e.rule === id && isAuto(e));
  p.append(h('div.actions', {},
    exs.length ? h('button.btn.primary.wide', { type: 'button', onclick: () => runSession({ title: r.title, items: exs.map(ex => ({ ex, lessonId: lesson.id })) }) }, `Übungen zu dieser Regel (${exs.length})`) : null,
    h('a.btn.wide', { href: '#/lesson/' + lesson.id }, 'Zur Lektion: ' + lesson.title)));
}, 'more');

// ---------- Allgemeiner Übungsdurchlauf (Wiederholung, Tests, Diktate) ----------
async function runSession({ title, items, threshold = 0.8, onFinish, intro, sections, testId, retry }) {
  const rules = await rulesMap();
  view.replaceChildren();
  const v = h('div.page.lesson'); view.append(v);
  document.body.classList.add('in-lesson');
  const top = h('div.lesson-top'), body = h('div.lesson-body'), footer = h('div.footer');
  v.append(top, body, footer);
  let k = 0, right = 0, auto = 0; const wrong = []; const perSection = {};
  const head = () => top.replaceChildren(h('div.bar', {}, h('button.icon-btn', { 'aria-label': 'Zurück', onclick: () => history.back() }, icon('back')), h('div.crumb', {}, title), h('span.icon-btn')), progressBar(k / items.length));
  const one = () => {
    head();
    const it = items[k];
    body.replaceChildren();
    if (it.section) body.append(h('p.section', {}, it.section + ` · ${k + 1}/${items.length}`)); else body.append(h('p.section', {}, `Aufgabe ${k + 1} von ${items.length}`));
    body.append(mount(it.ex, {
      lessonId: it.lessonId, rules, footer, speakOnCorrect: true,
      onResult: (ok, info) => {
        const sec = perSection[it.section || '_'] = perSection[it.section || '_'] || { ok: 0, total: 0 };
        if (isAuto(it.ex)) { auto++; sec.total++; if (ok) { right++; sec.ok++; } else wrong.push(it); }
        store.recordResult(it.lessonId, it.ex, ok, { ...info, fromReview: !!it.fromMistakes });
        if (it.ex.vocab) srs.grade(it.ex.vocab, ok);
        it.onResult && it.onResult(ok);
      },
      onSelf: (g) => { const sec = perSection[it.section || '_'] = perSection[it.section || '_'] || { ok: 0, total: 0, self: [] }; (sec.self = sec.self || []).push(g); store.s.self[`${it.lessonId}|${it.ex.id}`] = g; store.save(); },
      next: () => { k++; window.scrollTo(0, 0); k < items.length ? one() : finish(); }
    }));
  };
  const finish = async () => {
    head();
    const weak = [...new Set(wrong.map(w => w.ex.rule).filter(Boolean))].map(r => rules.get(r)).filter(Boolean);
    body.replaceChildren(resultCard(right, auto, weak, threshold));
    if (testId) { (store.s.tests[testId] = store.s.tests[testId] || []).push({ at: Date.now(), score: right, total: auto, sections: perSection, weak: weak.map(r => r.id) }); store.save(); }
    if (sections) {
      body.append(h('div.card', {}, h('h3', {}, 'Ergebnis nach Bereichen'), h('div.list.plain', {}, Object.entries(perSection).filter(([s]) => s !== '_').map(([s, r]) =>
        h('div.row', {}, h('span', {}, s), h('span.badge', {}, r.total ? `${Math.round(100 * r.ok / r.total)} %` : (r.self ? 'Selbsteinschätzung: ' + r.self.map(g => ({ good: 'gelungen', part: 'teilweise', again: 'nochmal' }[g] || g)).join(', ') : '–')))))));
    }
    const lessonsToRepeat = [...new Set(wrong.map(w => w.lessonId))];
    if (lessonsToRepeat.length && auto && right / auto < threshold) {
      body.append(h('div.card', {}, h('h3', {}, 'Empfohlene Lektionen'), h('div.list.plain', {}, lessonsToRepeat.map(id => { const m = C.meta(id); return h('a.row', { href: '#/lesson/' + id }, icon('book'), h('span', {}, m ? `${m.level} M${m.moduleNo} · ${m.title}` : id), icon('next', 'chev')); }))));
    }
    if (wrong.length) body.append(h('p.sub', {}, 'Falsch beantwortete Aufgaben findest du unter Wiederholung → Frühere Fehler.'));
    footer.replaceChildren(
      retry ? h('button.btn', { type: 'button', onclick: () => retry() }, 'Erneut prüfen') : (wrong.length ? h('button.btn', { type: 'button', onclick: () => runSession({ title: 'Fehler üben', items: wrong.map(w => ({ ...w, section: null, fromMistakes: true })) }) }, 'Fehler üben') : null),
      h('button.btn.primary.wide', { type: 'button', onclick: () => history.back() }, 'Fertig'));
    onFinish && onFinish(right, auto);
  };
  if (!items.length) { body.append(h('p', {}, 'Hier gibt es gerade nichts zu üben.')); footer.replaceChildren(h('button.btn.primary.wide', { onclick: () => history.back() }, 'Zurück')); head(); return; }
  if (intro) {
    head(); body.append(h('h1.lesson-title', {}, title), ...[].concat(intro).map(t => h('p', {}, t)));
    footer.replaceChildren(h('button.btn.primary.wide', { type: 'button', onclick: one }, 'Starten ', icon('arrow')));
  } else one();
}

function findEx(lesson, exId) {
  return (lesson.exercises || []).find(e => e.id === exId) || drills(lesson).find(e => e.id === exId)
    || drills(lesson, { seed: 'k', max: 3, types: ['translate_to_no', 'listen_choice', 'choose_translation'] }).find(e => e.id === exId);
}

// ---------- Wiederholung ----------
route(/^\/review$/, async () => {
  const p = page(topbar('Wiederholung'));
  const due = srs.dueKeys();
  const mistakes = Object.values(store.s.mistakes);
  const rules = await rulesMap();
  const probs = Object.entries(store.s.rules).filter(([, r]) => r.bad > 0).map(([id, r]) => ({ id, ...r, rate: r.bad / (r.ok + r.bad) })).sort((a, b) => b.rate - a.rate).filter(x => rules.has(x.id));
  p.append(h('p.sub', {}, 'Wiederholung ist jederzeit möglich. Pausen kosten keinen Fortschritt.'));
  p.append(h('div.list', {},
    listRow('repeat', 'Fällige Wörter', '#/review/words', due.length ? String(due.length) : '0'),
    listRow('repeat', 'Schwierige Wörter üben', '#/review/hard'),
    listRow('alert', 'Frühere Fehler', '#/review/mistakes', String(mistakes.length))));
  p.append(h('h3.h-sec', {}, 'Problemthemen'));
  if (!probs.length) p.append(h('p.sub', {}, 'Noch keine – hier erscheinen Grammatikthemen, bei denen du Fehler gemacht hast.'));
  else p.append(h('div.list', {}, probs.slice(0, 12).map(x => h('a.row', { href: '#/grammar/' + encodeURIComponent(x.id) }, icon('grammar'), h('span', {}, rules.get(x.id).title, h('small', {}, `${x.bad} Fehler, ${x.ok} richtig`)), icon('next', 'chev')))));
}, 'more');

async function vocabSession(keys, title) {
  const all = await C.allVocab();
  const byKey = new Map(all.map(v => [srs.vocabKey(v), v]));
  const vs = keys.map(k => byKey.get(k)).filter(Boolean).slice(0, 20);
  const rnd = Math.random;
  const items = vs.map((v, i) => {
    const d = C.display(v), key = srs.vocabKey(v);
    const others = f => shuffle(all.filter(x => f(x) !== f(v)), rnd).slice(0, 3).map(f);
    const t = srs.mastery(key) <= 1 ? ['choose_translation', 'listen_choice', 'word_input'][i % 3] : ['word_input', 'listen_choice', 'word_input'][i % 3];
    let ex;
    if (t === 'choose_translation') ex = { type: t, question: d, questionLang: 'no', options: [v.translation, ...new Set(others(x => x.translation))].slice(0, 4), answer: v.translation };
    else if (t === 'listen_choice') ex = { type: t, audio: d, options: [d, ...new Set(others(C.display))].slice(0, 4), answer: d };
    else ex = { type: 'word_input', question: v.translation + (v.partOfSpeech === 'noun' && v.gender ? ' (mit Artikel)' : ''), accepted: v.partOfSpeech === 'noun' && v.gender ? [d] : [d, v.word] };
    return { ex: { ...ex, id: 'R-' + key, vocab: key, explanation: v.example ? `${v.example} – ${v.exampleTranslation}` : null }, lessonId: v.lessonId };
  });
  runSession({ title, items });
}
route(/^\/review\/words$/, async () => {
  const due = srs.dueKeys();
  if (!due.length) { const p = page(topbar('Wiederholung')); p.append(h('p', {}, 'Heute ist nichts fällig. Du kannst trotzdem schwierige Wörter üben.'), h('a.btn.primary.wide', { href: '#/review/hard' }, 'Schwierige Wörter üben')); return; }
  vocabSession(due, 'Fällige Wörter');
}, null);
route(/^\/review\/hard$/, async () => {
  const keys = Object.entries(store.s.vocab).sort((a, b) => (a[1].ef - b[1].ef) || (b[1].bad - a[1].bad) || (a[1].int - b[1].int)).map(([k]) => k);
  if (!keys.length) { const p = page(topbar('Wiederholung')); p.append(h('p', {}, 'Noch keine Wörter gelernt.')); return; }
  vocabSession(keys, 'Schwierige Wörter');
}, null);
route(/^\/review\/mistakes$/, async () => {
  const ms = Object.values(store.s.mistakes).sort((a, b) => b.at - a.at).slice(0, 20);
  const items = [];
  for (const m of ms) {
    try { const l = await C.lesson(m.lessonId); const ex = findEx(l, m.exId); if (ex) items.push({ ex, lessonId: m.lessonId, fromMistakes: true }); } catch { }
  }
  if (!items.length) { const p = page(topbar('Frühere Fehler')); p.append(h('p', {}, 'Keine offenen Fehler. Sehr gut!')); return; }
  runSession({ title: 'Frühere Fehler', items, intro: 'Richtig gelöste Aufgaben verschwinden aus dieser Liste.' });
}, null);

// ---------- Tests ----------
route(/^\/test\/module\/([\w-]+)$/, async mid => {
  const cur = C.cur();
  let mod, lv; for (const l of cur.levels) for (const m of l.modules) if (m.id === mid) { mod = m; lv = l; }
  if (!mod || !mod.lessons.length) { page(topbar('Modultest'), h('p', {}, 'Für dieses Modul gibt es noch keine Lektionen.')); return; }
  const start = async () => {
    const pool = [];
    for (const lm of mod.lessons) {
      const l = await C.lesson(lm.id);
      for (const ex of (l.exercises || []).filter(e => isAuto(e))) pool.push({ ex, lessonId: l.id });
      for (const ex of drills(l, { seed: 't', max: 4, types: ['translate_to_no', 'choose_translation', 'listen_choice', 'noun_form', 'verb_conjugation', 'choose_article'] })) pool.push({ ex, lessonId: l.id });
    }
    const items = shuffle(pool).slice(0, 20);
    runSession({ title: `Modultest ${lv.id} · Modul ${mod.number}`, items, testId: mid, retry: start,
      intro: [`${mod.title}: ${items.length} Aufgaben aus allen Lektionen des Moduls.`, 'Bestanden ab 80 %. Kein Zeitlimit. Bei weniger als 80 % zeigt dir die App die schwachen Themen und passende Lektionen. Der Zugang zu weiteren Modulen bleibt immer offen.'] });
  };
  start();
}, null);

route(/^\/test\/level\/(A1|A2|B1|B2)$/, async lvId => {
  const level = C.cur().levels.find(l => l.id === lvId);
  const start = async () => {
    const ls = [];
    for (const m of level.modules) for (const lm of m.lessons) ls.push(await C.lesson(lm.id));
    const pick = (arr, n) => shuffle(arr).slice(0, n);
    const all = ls.flatMap(l => (l.exercises || []).map(ex => ({ ex, lessonId: l.id })));
    const voc = pick(ls.flatMap(l => drills(l, { seed: 'x', max: 2, types: ['translate_to_no', 'choose_translation'] }).map(ex => ({ ex, lessonId: l.id }))), 8);
    const gram = pick(all.filter(x => x.ex.rule && isAuto(x.ex) && !isListening(x.ex) && x.ex.type !== 'reading'), 8);
    const lis = pick(all.filter(x => isListening(x.ex)), 5);
    const read = pick(all.filter(x => x.ex.type === 'reading'), 2);
    const write = pick(all.filter(x => isOpen(x.ex) && x.ex.type !== 'speak_record'), 1);
    const sp = pick(all.filter(x => x.ex.type === 'speak_record'), 1);
    const items = [...read.map(x => ({ ...x, section: 'Lesen' })), ...lis.map(x => ({ ...x, section: 'Hören' })), ...gram.map(x => ({ ...x, section: 'Grammatik' })), ...voc.map(x => ({ ...x, section: 'Wortschatz' })), ...write.map(x => ({ ...x, section: 'Schreiben' })), ...sp.map(x => ({ ...x, section: 'Sprechen' }))];
    runSession({ title: `Niveauprüfung ${lvId}`, items, testId: 'level-' + lvId, sections: true, retry: start,
      intro: [`Prüfung aus allen vorhandenen Lektionen von ${lvId}: Lesen, Hören, Grammatik, Wortschatz, Schreiben und Sprechen.`, 'Lesen, Hören, Grammatik und Wortschatz werden automatisch ausgewertet (Ziel: 80 %). Schreiben und Sprechen bewertest du anhand von Kriterien und Musterlösungen selbst.', 'Hinweis: Das ist eine interne Lernkontrolle und kein offizielles CEFR-Zertifikat.'] });
  };
  start();
}, null);

// ---------- Hörverstehen ----------
route(/^\/listen(?:\/(\w+))?$/, async (tab = 'words') => {
  const p = page(topbar('Hörverstehen', { right: h('span.icon-btn', {}, icon('headphones')) }));
  const tabs = [['words', 'Wörter'], ['sentences', 'Sätze'], ['dialogs', 'Dialoge'], ['texts', 'Texte'], ['dictation', 'Diktate']];
  p.append(h('div.seg.scroll', {}, tabs.map(([k, l]) => h('a' + (k === tab ? '.on' : ''), { href: '#/listen/' + k, onclick: e => { e.preventDefault(); history.replaceState(null, '', '#/listen/' + k); router(); } }, l))));
  const ls = await learnedLessons();
  const note = ls.learned ? null : h('p.sub', {}, 'Du hast noch keine Lektion begonnen. Hier siehst du die Inhalte der ersten Lektionen.');
  if (note) p.append(note);
  const lessons = ls.list;
  if (tab === 'words') {
    const vs = lessons.flatMap(l => (l.vocabulary || []).map(v => ({ ...v, lessonId: l.id })));
    p.append(h('button.btn.primary.wide', { type: 'button', onclick: () => {
      const items = shuffle(vs).slice(0, 12).map((v, i) => { const d = C.display(v); return { ex: { id: 'L-' + srs.vocabKey(v), type: i % 2 ? 'listen_choice' : 'listen_input', audio: d, accepted: [d, v.word], options: [d, ...shuffle(vs.filter(x => C.display(x) !== d)).slice(0, 3).map(C.display)], answer: d, prompt: i % 2 ? 'Welches Wort hörst du?' : 'Schreibe das Wort, das du hörst', vocab: srs.vocabKey(v) }, lessonId: v.lessonId }; });
      runSession({ title: 'Hörquiz: Wörter', items });
    } }, 'Hörquiz starten'));
    p.append(h('div.dict', {}, vs.map(v => h('div.drow', {}, speakBtn(C.display(v)), h('div', {}, h('b.hideable', {}, C.display(v)), h('small', {}, v.translation))))));
  } else if (tab === 'sentences') {
    const ss = lessons.flatMap(l => l.examples || []);
    const box = h('div.examples.card' + (store.s.settings.showTranscript ? '' : '.no-text'), {}, ss.map(e => h('div.exrow', {}, speakBtn(e.no), h('div', {}, h('b.text', {}, e.no), h('small.tr', {}, e.de)))));
    p.append(toggle('Text anzeigen', store.s.settings.showTranscript, v => { store.s.settings.showTranscript = v; store.save(); box.classList.toggle('no-text', !v); }), box);
  } else if (tab === 'dialogs') {
    const ds = lessons.flatMap(l => (l.dialogues || []).map((d, i) => ({ d, l, i })));
    p.append(h('div.list', {}, ds.map(({ d, l, i }) => listRow('chat', d.title || l.title, `#/dialog/${l.id}/${i}`, `${d.lines.length} Repliken`))));
    if (!ds.length) p.append(h('p.sub', {}, 'Noch keine Dialoge.'));
  } else if (tab === 'texts') {
    const ts = lessons.flatMap(l => (l.exercises || []).filter(e => e.type === 'reading').map(e => ({ e, l })));
    p.append(h('div.list', {}, ts.map(({ e, l }) => h('a.row', { href: '#', onclick: ev => { ev.preventDefault(); sheet(h('div', {}, h('h3', {}, e.title || l.title), player(null, { texts: e.text.map(s => s.no || s) }), h('div.examples', {}, e.text.map(s => h('div.exrow', {}, speakBtn(s.no || s), h('div', {}, h('b', {}, s.no || s), h('small', {}, s.de || '')))))), { title: 'Text' }); } }, icon('book'), h('span', {}, e.title || l.title), icon('next', 'chev')))));
    if (!ts.length) p.append(h('p.sub', {}, 'Noch keine Lesetexte in den begonnenen Lektionen.'));
  } else if (tab === 'dictation') {
    const ss = lessons.flatMap(l => (l.examples || []).map(e => ({ e, l })));
    p.append(h('p.sub', {}, 'Du hörst einen Satz und schreibst ihn auf. Beliebig oft anhören, auch langsamer (0.75× / 0.5×).'));
    p.append(h('button.btn.primary.wide', { type: 'button', onclick: () => runSession({ title: 'Diktat', items: shuffle(ss).slice(0, 8).map(({ e, l }) => ({ ex: { id: 'DK-' + audio.hash(e.no), type: 'dictation', audio: e.no, accepted: [e.no], explanation: e.de }, lessonId: l.id })) }) }, 'Diktat starten'));
  }
}, 'more');

async function learnedLessons() {
  const metas = C.allLessonMeta();
  const started = metas.filter(m => store.s.lessons[m.id]);
  const list = await Promise.all((started.length ? started : metas.slice(0, 3)).map(m => C.lesson(m.id)));
  return { learned: started.length > 0, list };
}

route(/^\/dialog\/([\w-]+)\/(\d+)$/, async (lid, i) => {
  const l = await C.lesson(lid);
  const d = l.dialogues[+i];
  const p = page(topbar('Hörverstehen', { right: h('span.icon-btn', {}, icon('headphones')) }));
  p.append(dialogueView({ ...d, title: d.title || l.title }));
}, 'more');

// ---------- Sprechen ----------
route(/^\/speak$/, async () => {
  const p = page(topbar('Sprechen und Dialoge'));
  const all = await C.allLessons();
  const sc = all.flatMap(l => (l.scenarios || []).map(s => ({ s, l })));
  p.append(h('h3.h-sec', {}, 'Gesprächssituationen'));
  p.append(h('p.sub', {}, 'Vorbereitete, verzweigte Dialoge: Du wählst deine Antwort, das Gespräch reagiert darauf.'));
  p.append(h('div.list', {}, sc.map(({ s, l }) => listRow('chat', s.title, `#/scenario/${l.id}/${s.id}`, l.level))));
  p.append(h('h3.h-sec', {}, 'Dialoge anhören und nachsprechen'));
  const ls = await learnedLessons();
  p.append(h('div.list', {}, ls.list.flatMap(l => (l.dialogues || []).map((d, i) => listRow('headphones', d.title || l.title, `#/dialog/${l.id}/${i}`)))));
  p.append(h('h3.h-sec', {}, 'Aussprache'));
  p.append(h('p.sub', {}, 'Satz antippen, anhören, selbst aufnehmen und vergleichen. Eine automatische Bewertung der Aussprache gibt es nicht.'));
  const ss = ls.list.flatMap(l => l.examples || []).slice(0, 40);
  p.append(h('div.examples.card', {}, ss.map(e => h('div.exrow.tap', { onclick: () => sheet(h('div', {}, h('div.qcard.no', {}, h('div.q', {}, e.no), h('div.qnote', {}, e.de), h('div', { style: 'margin-top:12px' }, player(e.no))), recordBlock(e.no)), { title: 'Aussprache' }) }, icon('mic'), h('div', {}, h('b', {}, e.no), h('small', {}, e.de))))));
  p.append(h('h3.h-sec', {}, 'Freies Gespräch mit KI'));
  p.append(h('p.sub', {}, 'Nicht verfügbar: Diese Version ist an keine KI-Schnittstelle angebunden. Der Kurs funktioniert vollständig ohne KI.'));
}, 'more');

route(/^\/scenario\/([\w-]+)\/([\w-]+)$/, async (lid, sid) => {
  const l = await C.lesson(lid);
  const sc = l.scenarios.find(s => s.id === sid);
  const p = page(topbar(sc.title));
  if (sc.situation) p.append(h('p.sub', {}, sc.situation));
  const chat = h('div.lines'); const opts = h('div.options');
  p.append(chat, opts);
  const step = async nodeId => {
    const n = sc.nodes[nodeId];
    if (n.npc) {
      const b = h('div.bubble', { onclick: () => audio.play(n.npc) }, icon('speaker'), h('div', {}, h('b.text', {}, n.npc), h('small.tr', {}, n.tr || '')));
      chat.append(b); b.scrollIntoView({ behavior: 'smooth', block: 'center' });
      if (store.s.settings.autoplay) audio.play(n.npc);
    }
    opts.replaceChildren();
    if (!n.options || !n.options.length) { opts.append(h('p.end', {}, n.end || 'Gespräch beendet.'), h('button.btn.primary.wide', { type: 'button', onclick: () => { chat.replaceChildren(); step(sc.start); } }, 'Noch einmal')); return; }
    for (const o of n.options) {
      opts.append(h('button.opt', { type: 'button', onclick: () => {
        if (o.feedback && !o.next) { toast(o.feedback); return; }
        chat.append(h('div.bubble.right', { onclick: () => audio.play(o.text) }, icon('speaker'), h('div', {}, h('b.text', {}, o.text), h('small.tr', {}, o.tr || ''))));
        audio.play(o.text).then(() => step(o.next));
        opts.replaceChildren();
      } }, h('span', {}, o.text), o.tr ? h('small', {}, o.tr) : null));
    }
  };
  step(sc.start);
}, 'more');

// ---------- Statistik ----------
route(/^\/stats$/, async () => {
  const p = page(topbar('Statistik'));
  const s = store.s;
  const keys = Object.keys(s.vocab);
  const m = [0, 0, 0, 0]; keys.forEach(k => m[srs.mastery(k)]++);
  const done = Object.values(s.lessons).filter(l => l.status === 'done').length;
  const total = C.allLessonMeta().length;
  p.append(h('div.facts.big', {},
    h('div', {}, h('b', {}, keys.length), h('small', {}, 'Wörter kennengelernt')),
    h('div', {}, h('b', {}, m[3]), h('small', {}, 'Wörter gefestigt (≥ 21 Tage)')),
    h('div', {}, h('b', {}, `${done}/${total}`), h('small', {}, 'Lektionen abgeschlossen')),
    h('div', {}, h('b', {}, Object.keys(s.mistakes).length), h('small', {}, 'offene Fehler'))));
  p.append(h('div.card', {}, h('h3', {}, 'Wortschatz nach Stand'), h('div.list.plain', {}, srs.MASTERY.map((l, i) => h('div.row', {}, h('span.m' + i), h('span', {}, l), h('span.badge', {}, String(m[i])))))));
  const rules = await rulesMap();
  const rs = Object.entries(s.rules).filter(([id]) => rules.has(id)).map(([id, r]) => ({ id, ...r, pct: r.ok / (r.ok + r.bad) })).sort((a, b) => a.pct - b.pct);
  p.append(h('div.card', {}, h('h3', {}, 'Grammatikthemen'), rs.length ? h('div.list.plain', {}, rs.map(r => h('a.row', { href: '#/grammar/' + encodeURIComponent(r.id) }, h('span', {}, rules.get(r.id).title), h('span.minibar', {}, h('i', { style: `width:${Math.round(r.pct * 100)}%` })), h('span.badge', {}, `${Math.round(r.pct * 100)} %`)))) : h('p.sub', {}, 'Noch keine Daten.')));
  const ts = Object.entries(s.tests);
  p.append(h('div.card', {}, h('h3', {}, 'Tests und Prüfungen'), ts.length ? h('div.list.plain', {}, ts.map(([id, arr]) => { const t = arr.at(-1); return h('div.row', {}, h('span', {}, id.replace('level-', 'Niveauprüfung ').replace(/^(A1|A2|B1|B2)-M0?(\d+)$/, '$1 Modul $2'), h('small', {}, new Date(t.at).toLocaleDateString('de-DE') + ` · ${arr.length}× gemacht`)), h('span.badge' + (t.score / t.total >= 0.8 ? '.ok' : ''), {}, `${Math.round(100 * t.score / Math.max(t.total, 1))} %`)); })) : h('p.sub', {}, 'Noch keine Tests gemacht.')));
  const weak = rs.filter(r => r.pct < 0.8).slice(0, 5);
  p.append(h('div.card', {}, h('h3', {}, 'Schwächen'), weak.length ? h('ul', {}, weak.map(r => h('li', {}, rules.get(r.id).title))) : h('p.sub', {}, 'Keine auffälligen Schwächen.')));
}, 'more');

// ---------- Einstellungen ----------
route(/^\/settings$/, async () => {
  const s = store.s.settings;
  const p = page(topbar('Einstellungen'));
  const seg = (label, key, opts) => h('div.setrow', {}, h('span', {}, label), h('div.seg.small', {}, opts.map(([v, l]) => h('a' + (s[key] === v ? '.on' : ''), { href: '#', onclick: e => { e.preventDefault(); s[key] = v; store.save(); applySettings(); router(); } }, l))));
  p.append(h('div.card', {},
    seg('Farbschema', 'theme', [['auto', 'Auto'], ['light', 'Hell'], ['dark', 'Dunkel']]),
    seg('Textgröße', 'textSize', [['s', 'S'], ['m', 'M'], ['l', 'L'], ['xl', 'XL']]),
    seg('Stimme', 'voice', [['male', 'Männlich'], ['system', 'Systemstimme']]),
    h('p.sub', {}, s.voice === 'system' ? (audio.hasSystemVoice() ? 'Norwegische Stimme des Geräts (auf dem iPhone meist «Nora», weiblich). Braucht keine Dateien, klingt je nach Gerät unterschiedlich.' : 'Auf diesem Gerät wurde keine norwegische Systemstimme gefunden – es werden die Aufnahmen (männlich) verwendet. Auf dem iPhone: Einstellungen → Bedienungshilfen → Gesprochene Inhalte → Stimmen → Norwegisch.') : 'Vorab erzeugte Aufnahmen (ostnorwegisch, männlich, funktionieren offline).'),
    h('div.setrow', {}, h('span', {}, 'Geschwindigkeit'), rateSelect()),
    toggle('Automatisch abspielen', s.autoplay, v => { s.autoplay = v; store.save(); }),
    toggle('Übersetzung in Dialogen', s.showTranslation, v => { s.showTranslation = v; store.save(); }),
    h('div.row2', { style: 'margin-top:8px' }, h('button.btn', { type: 'button', onclick: () => audio.play('Hei! Hva heter du? Jeg heter Anna.') }, icon('speaker'), ' Stimme testen'))));
  const file = h('input', { type: 'file', accept: 'application/json,.json', style: 'display:none' });
  file.addEventListener('change', async () => {
    try { store.import(await file.files[0].text()); toast('Fortschritt wiederhergestellt.'); applySettings(); router(); } catch (e) { toast('Import fehlgeschlagen: ' + e.message); }
  });
  p.append(h('div.card', {}, h('h3', {}, 'Fortschritt sichern'),
    h('p.sub', {}, 'Alles wird nur auf diesem Gerät gespeichert. Mit der Sicherungsdatei kannst du den Stand auf ein anderes Gerät übertragen.'),
    h('div.row2', {}, h('button.btn', { type: 'button', onclick: exportProgress }, 'Exportieren'), h('button.btn', { type: 'button', onclick: () => file.click() }, 'Importieren')), file,
    h('button.btn.danger.wide', { type: 'button', style: 'margin-top:10px', onclick: () => { if (confirm('Wirklich den gesamten Fortschritt löschen?')) { store.reset(); applySettings(); location.hash = '#/home'; } } }, 'Fortschritt zurücksetzen')));
}, 'more');

function exportProgress() {
  const data = store.export();
  const name = `norsk-fortschritt-${new Date().toISOString().slice(0, 10)}.json`;
  if (window.AndroidBridge && window.AndroidBridge.saveFile) { window.AndroidBridge.saveFile(name, data); return; }
  const f = new File([data], name, { type: 'application/json' });
  if (navigator.canShare && navigator.canShare({ files: [f] })) { navigator.share({ files: [f], title: name }).catch(() => {}); return; }
  const a = h('a', { href: URL.createObjectURL(f), download: name }); document.body.append(a); a.click(); a.remove();
}

route(/^\/about$/, async () => {
  const p = page(topbar('Über diese App'));
  const cur = C.cur(); const metas = C.allLessonMeta();
  p.append(h('div.card', {}, h('h3', {}, 'Norsk – Norwegisch (Bokmål) A1–B2'),
    h('p', {}, 'Persönlicher Kurs mit deutscher Oberfläche. Ohne Anmeldung, ohne Werbung, ohne Punkte und Serien. Der Fortschritt bleibt auf diesem Gerät.'),
    h('p', {}, `Stand: ${metas.length} fertige Lektionen in ${cur.levels.flatMap(l => l.modules).filter(m => m.lessons.length).length} Modulen. Module ohne Lektionen sind als «In Vorbereitung» markiert.`),
    h('p.sub', {}, 'Tests und Prüfungen sind interne Lernkontrollen und keine offiziellen CEFR-Zertifikate. Aufnahmen: synthetische Stimme (Piper, «talesyntese», ostnorwegisch).')));
}, 'more');

// ---------- Start ----------
(async function init() {
  applySettings();
  await C.loadCurriculum();
  router();
  if ('serviceWorker' in navigator && location.protocol === 'https:' && !location.hostname.endsWith('androidplatform.net')) navigator.serviceWorker.register('sw.js').catch(() => {});
})();
