{
// ============ Hei Norsk v0.2 – schlicht, schriftlich, mit Ton ============
const LESSONS = window.LESSONS, SOUNDS = window.SOUNDS;
const $ = s => document.querySelector(s);
const view = $('#view');
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const fmt = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const today = () => fmt(new Date());
const addDays = (ds, n) => { const [y, m, d] = ds.split('-').map(Number); return fmt(new Date(y, m - 1, d + n)); };
const pad = n => String(n).padStart(2, '0');
const strip = s => s.replace(/[.,!?…:;"„“«»]/g, '').replace(/\s+/g, ' ').trim();

// ---------- Telegram Mini App (nur wenn in Telegram geöffnet) ----------
let tg = null;
if (/tgWebApp/.test(location.hash + location.search)) {
  const s = document.createElement('script');
  s.src = 'https://telegram.org/js/telegram-web-app.js';
  s.onload = () => {
    tg = window.Telegram && window.Telegram.WebApp; if (!tg) return;
    tg.ready(); tg.expand();
    const th = () => { if (S.theme === 'auto') document.documentElement.dataset.theme = tg.colorScheme === 'dark' ? 'dark' : 'light'; };
    th(); tg.onEvent('themeChanged', th);
    tg.BackButton.onClick(() => window.__back());
  };
  document.head.appendChild(s);
}
const setBack = on => { if (tg) on ? tg.BackButton.show() : tg.BackButton.hide(); };

// ---------- Speicher ----------
const KEY = 'heinorsk.v2';
const load = () => { try { return JSON.parse(localStorage.getItem(KEY)); } catch (e) { return null; } };
const fresh = () => ({ done: {}, deck: {}, slow: false, de: true, theme: 'auto' });
let S = load();
if (!S) { // Übernahme aus v0.1 (Lektionen und Karteikarten)
  S = fresh();
  try { const o = JSON.parse(localStorage.getItem('heinorsk.v1')); if (o) { for (const k in o.done || {}) S.done[k] = today(); S.deck = o.deck || {}; } } catch (e) {}
}
S = Object.assign(fresh(), S);
const ORIG = document.documentElement.dataset.theme;
const THEMES = { auto: 'auto', light: 'hell', dark: 'dunkel' };
function applyTheme() {
  const r = document.documentElement;
  if (S.theme === 'auto') { if (ORIG) r.dataset.theme = ORIG; else delete r.dataset.theme; } else r.dataset.theme = S.theme;
  const b = $('#theme'); if (b) b.textContent = '[' + THEMES[S.theme] + ']';
}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };

// ---------- Karteikarten (Leitner) ----------
const GAPS = [0, 1, 2, 4, 7, 14, 30, 60];
const due = () => Object.entries(S.deck).filter(([, c]) => c.due <= today()).map(([n, c]) => ({ n, ...c }));
const grade = (n, ok) => { const c = S.deck[n]; if (!c) return; c.box = ok ? Math.min(7, c.box + 1) : 0; c.due = addDays(today(), ok ? GAPS[c.box] : 0); save(); };

// ---------- Audio: norwegische Aufnahmen, je Lektion ein Paket (audio/pN.json) ----------
// Die Clips werden aus dem Speicher (Blob) abgespielt: vollständig, offline, auch in Android/Telegram.
const slug = t => t.toLowerCase().replace(/æ/g, 'ae').replace(/ø/g, 'oe').replace(/å/g, 'aa').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
const WHERE = {}; // slug -> paket
SOUNDS.forEach(x => x.ex.forEach(([n]) => WHERE[slug(n)] = 'p0'));
WHERE[slug('Hei! Velkommen til Norge.')] = 'p0';
LESSONS.forEach(l => [...l.words, ...l.sentences, ...(l.dialogue || [])].forEach(x => { const k = slug(x.n); if (!WHERE[k]) WHERE[k] = 'p' + l.id; }));
const DATA = {}, loaded = {}, urls = {};
const loadPack = name => loaded[name] || (loaded[name] = fetch('audio/' + name + '.json').then(r => r.ok ? r.json() : {}).then(d => { Object.assign(DATA, d); }).catch(() => { delete loaded[name]; }));
function urlFor(k) {
  if (urls[k]) return urls[k];
  const b = DATA[k]; if (!b) return null;
  const bin = atob(b), u = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
  return (urls[k] = URL.createObjectURL(new Blob([u], { type: 'audio/mpeg' })));
}
const player = new Audio(); let seq = 0;
// iOS/Safari: Ton erst nach einer Berührung erlaubt. Beim ersten Tippen kurz Stille abspielen, danach darf die App selbst abspielen.
(() => {
  const n = 800, b = new Uint8Array(44 + n * 2), v = new DataView(b.buffer), w = (o, t) => [...t].forEach((c, i) => b[o + i] = c.charCodeAt(0));
  w(0, 'RIFF'); v.setUint32(4, 36 + n * 2, true); w(8, 'WAVEfmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
  v.setUint32(24, 8000, true); v.setUint32(28, 16000, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); w(36, 'data'); v.setUint32(40, n * 2, true);
  const silent = URL.createObjectURL(new Blob([b], { type: 'audio/wav' }));
  const unlock = () => {
    document.removeEventListener('touchend', unlock, true); document.removeEventListener('click', unlock, true);
    if (player.src) return;
    try { player.src = silent; const p = player.play(); if (p && p.catch) p.catch(() => {}); } catch (e) {}
  };
  document.addEventListener('touchend', unlock, true); document.addEventListener('click', unlock, true);
})();
function speak(text, slow, onend) {
  const k = slug(text); if (!k) return;
  const my = ++seq, u = urlFor(k);
  if (!u) { const p = WHERE[k]; if (p && !DATA[k]) loadPack(p).then(() => { if (seq === my && urlFor(k)) speak(text, slow, onend); }); return; }
  try {
    player.onended = null; player.pause();
    player.src = u;
    player.preservesPitch = true;
    player.defaultPlaybackRate = player.playbackRate = slow || S.slow ? 0.7 : 1;
    player.onended = onend || null;
    const p = player.play(); if (p && p.catch) p.catch(() => {});
  } catch (e) {}
}
function speakAll(list, i = 0) {
  if (i >= list.length) return;
  speak(list[i], false, () => { const my = seq; setTimeout(() => { if (seq === my) speakAll(list, i + 1); }, 350); });
}
// Jedes [>] im Dokument spielt seinen data-n Text
document.addEventListener('click', e => {
  const b = e.target.closest('.p[data-n]'); if (!b) return;
  e.stopPropagation(); speak(b.dataset.n, b.classList.contains('slow'));
});
const P = (n, slow) => `<button class="p${slow ? ' slow' : ''}" data-n="${esc(n)}" aria-label="${slow ? 'Langsam anhören' : 'Anhören'}"></button>`;

// ---------- Antwort prüfen ----------
const norm = s => strip(s.toLowerCase()).replace(/[’']/g, '');
const translit = s => s.replace(/æ|ä/g, 'ae').replace(/ø|ö/g, 'oe').replace(/å/g, 'aa');
function lev(a, b) {
  const m = a.length, n = b.length, d = Array.from({ length: m + 1 }, (_, i) => [i]);
  for (let j = 1; j <= n; j++) d[0][j] = j;
  for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++)
    d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
  return d[m][n];
}
function check(input, answer) {
  const a = norm(input), b = norm(answer);
  if (!a) return 'empty';
  if (a === b) return 'ok';
  if (translit(a) === translit(b)) return 'chars';
  const allowed = b.length >= 12 ? 2 : b.length >= 4 ? 1 : 0;
  if (lev(a, b) <= allowed) return 'typo';
  return 'wrong';
}
// Zeigt die Eingabe Wort für Wort: falsche Wörter rot
function diff(input, answer) {
  const want = strip(answer).toLowerCase().split(' ');
  return strip(input).split(' ').map((w, i) => {
    const ok = want[i] !== undefined && norm(w) === norm(want[i]);
    return ok ? esc(w) : `<span class="err">${esc(w)}</span>`;
  }).join(' ');
}

// ---------- Navigation ----------
let mode = 'list', run = null;
function go(v, arg) {
  mode = v; if (v !== 'ex' && v !== 'rev') run = null;
  document.querySelectorAll('#nav button').forEach(b => b.classList.toggle('on', b.dataset.v === v || (v === 'lesson' || v === 'ex') && b.dataset.v === 'list' || v === 'rev' && b.dataset.v === 'review'));
  setBack(v !== 'list');
  ({ list: vList, lesson: vLesson, ex: vEx, review: vReview, rev: vRev, sounds: vSounds, settings: vSettings })[v](arg);
  const n = due().length; $('#due').textContent = n ? ' ' + n : '';
  window.scrollTo(0, 0);
}
$('#theme').onclick = () => { S.theme = { auto: 'dark', dark: 'light', light: 'auto' }[S.theme] || 'auto'; save(); applyTheme(); if (mode === 'settings') vSettings(); };
$('#nav').addEventListener('click', e => { const b = e.target.closest('button'); if (b) go(b.dataset.v); });
window.__back = () => {
  if (mode === 'ex' && run) { go('lesson', run.li); return true; }
  if (mode === 'rev') { go('review'); return true; }
  if (mode !== 'list') { go('list'); return true; }
  return false;
};

// ---------- Lektionsliste ----------
const LEVELS = { A1: 'A1 · anfänger', A2: 'A2 · grundlagen', B1: 'B1 · mittelstufe' };
function vList() {
  const lv = [...new Set(LESSONS.map(l => l.level))];
  view.innerHTML = `
  <h1>Lektionen</h1>
  <p class="mute">Wörter ansehen und anhören, dann schriftlich üben. Ab Lektion 6 mit Dialogen.</p>
  <table>
    ${lv.map(v => `<tr><th colspan="3" style="padding-top:18px">${esc(LEVELS[v] || v)}</th></tr>` +
      LESSONS.map((l, i) => l.level !== v ? '' : `<tr class="click" data-i="${i}">
      <td style="width:2.4em">${pad(l.id)}</td>
      <td>${esc(l.title)} <span class="mute">${esc(l.topic.toLowerCase())}</span></td>
      <td style="width:3em;text-align:right">${S.done[l.id] ? '[x]' : '[ ]'}</td></tr>`).join('')).join('')}
  </table>
  <p class="mute" style="margin-top:16px">[x] = Übungen einmal komplett durchgearbeitet</p>`;
  view.querySelector('table').onclick = e => { const r = e.target.closest('tr[data-i]'); if (r) go('lesson', +r.dataset.i); };
}

// ---------- Lektion ----------
function vLesson(i) {
  const l = LESSONS[i];
  loadPack('p' + l.id);
  view.innerHTML = `
  <h1>Lektion ${pad(l.id)} · ${esc(l.title)}</h1>
  <p class="mute">${esc(l.level)} · ${esc(l.topic)}${l.city ? ' · ' + esc(l.city) : ''}</p>
  <div class="row"><button class="b main" id="start">übungen starten</button>${l.dialogue ? '<a class="b" href="#" id="toD">zum dialog</a>' : ''}</div>

  <h2>Wörter</h2>
  <table>
    <tr><th></th><th>norsk</th><th>deutsch</th></tr>
    ${l.words.map(w => `<tr><td style="width:44px">${P(w.n)}</td><td><b>${esc(w.n)}</b>${w.h ? `<br><span class="hint">[${esc(w.h)}]</span>` : ''}</td><td>${esc(w.d)}</td></tr>`).join('')}
  </table>
  <div class="row"><button class="b" id="allW">alle wörter abspielen</button></div>

  ${l.sound ? `<h2>Aussprache</h2>
  <p>${esc(l.sound)}</p>` : ''}

  <h2>Grammatik / Notiz</h2>
  <p>${esc(l.tip)}</p>

  <h2>Sätze</h2>
  <table>${l.sentences.map(s => `<tr><td style="width:44px">${P(s.n)}</td><td><b>${esc(s.n)}</b><br><span class="mute">${esc(s.d)}</span></td></tr>`).join('')}</table>

  ${l.dialogue ? `<h2 id="dlg">Dialog</h2>
  <div class="row"><button class="b" id="playD">dialog abspielen</button><button class="b" id="tglD">übersetzung: ${S.de ? 'an' : 'aus'}</button></div>
  <table class="dlg ${S.de ? '' : 'hide-de'}">${l.dialogue.map(d => `<tr><td>${d.who}:</td><td style="width:44px">${P(d.n)}</td><td>${esc(d.n)}<div class="de">${esc(d.d)}</div></td></tr>`).join('')}</table>` : ''}

  <div class="row" style="margin-top:28px"><button class="b main" id="start2">übungen starten</button><button class="b" id="back">zurück</button></div>`;
  $('#start').onclick = $('#start2').onclick = () => go('ex', i);
  $('#back').onclick = () => go('list');
  $('#allW').onclick = () => speakAll(l.words.map(w => w.n));
  if (l.dialogue) {
    $('#toD').onclick = e => { e.preventDefault(); $('#dlg').scrollIntoView(); };
    $('#playD').onclick = () => speakAll(l.dialogue.map(d => d.n));
    $('#tglD').onclick = () => { S.de = !S.de; save(); view.querySelector('.dlg').classList.toggle('hide-de', !S.de); $('#tglD').textContent = 'übersetzung: ' + (S.de ? 'an' : 'aus'); };
  }
}

// ---------- Übungen erzeugen ----------
// t: write (DE→NO schreiben), dict (Diktat), gap (Lücke füllen), line (Dialogzeile übersetzen)
function gapOf(item) {
  const toks = item.n.split(' ');
  const idx = shuffle(toks.map((t, i) => i).filter(i => strip(toks[i]).length >= 3));
  const k = idx.length ? idx[0] : 0;
  return { ...item, k, ans: strip(toks[k]) };
}
function buildEx(l) {
  const q = [];
  shuffle(l.words).slice(0, 7).forEach(w => q.push({ t: 'write', n: w.n, d: w.d }));
  shuffle(l.words).slice(0, 3).forEach(w => q.push({ t: 'dict', n: w.n, d: w.d }));
  l.sentences.forEach((s, i) => q.push(i === 0 ? { t: 'dict', n: s.n, d: s.d } : { t: 'gap', ...gapOf(s) }));
  l.sentences.slice(0, 1).forEach(s => q.push({ t: 'write', n: s.n, d: s.d }));
  if (l.dialogue) {
    const d = shuffle(l.dialogue.map((x, i) => ({ ...x, i })));
    d.slice(0, 2).forEach(x => q.push({ t: 'line', n: x.n, d: x.d, i: x.i }));
    d.slice(2, 4).forEach(x => q.push({ t: 'gap', ...gapOf(x), i: x.i, dlg: true }));
  }
  return shuffle(q);
}

// ---------- Übungsdurchlauf ----------
function vEx(li) {
  const l = LESSONS[li];
  run = { li, l, q: buildEx(l), k: 0, first: 0, again: new Set() };
  run.total = run.q.length;
  const r = run;
  loadPack('p' + l.id).then(() => { if (run === r && r.k === 0) vItem(); });
}
const TITLE = { write: 'schreib auf norwegisch', dict: 'diktat: hör zu und schreib', gap: 'fülle die lücke', line: 'dialog: schreib die zeile auf norwegisch' };
function vItem() {
  const r = run;
  if (r.k >= r.q.length) return vExDone();
  const x = r.q[r.k], l = r.l;
  const answer = x.t === 'gap' ? x.ans : x.n;
  let body = '';
  if (x.t === 'write') body = `<div class="lbl">deutsch</div><div class="prompt">${esc(x.d)}</div>`;
  if (x.t === 'dict') body = `<div class="row">${P(x.n)} ${P(x.n, true)} <span class="mute">abspielen / langsam · ${x.n.trim().split(/\s+/).length} ${x.n.trim().split(/\s+/).length === 1 ? 'wort' : 'wörter'}</span></div>`;
  if (x.t === 'gap') {
    const toks = x.n.split(' ');
    const shown = toks.map((t, i) => i === x.k ? t.replace(strip(t), '<span class="gap">' + '_'.repeat(Math.max(4, strip(t).length)) + '</span>') : esc(t)).join(' ');
    body = (x.dlg ? ctx(l, x.i) : '') + `<div class="prompt">${shown}</div><div class="lbl">= ${esc(x.d)}</div>`;
  }
  if (x.t === 'line') body = ctx(l, x.i) + `<div class="lbl">${l.dialogue[x.i].who}: deutsch</div><div class="prompt">${esc(x.d)}</div>`;
  view.innerHTML = `<div class="ex">
    <div class="prog">lektion ${pad(l.id)} · aufgabe ${r.k + 1}/${r.q.length}${r.k >= r.total ? ' · wiederholung' : ''}</div>
    <h1 style="margin-top:8px">${TITLE[x.t]}</h1>
    ${body}
    <div class="inrow"><span>&gt;</span><input id="in" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" lang="nb" aria-label="Antwort"></div>
    <div class="row chars">${['æ', 'ø', 'å'].map(c => `<button class="b" data-c="${c}">${c}</button>`).join('')}
      <button class="b main" id="chk">prüfen [enter]</button><button class="b" id="sol">lösung</button></div>
    <div id="fb"></div>
    <div class="row"><button class="b" id="quit">abbrechen</button></div>
  </div>`;
  const inp = $('#in');
  inp.focus();
  if (x.t === 'dict') speak(x.n);
  view.querySelectorAll('[data-c]').forEach(b => b.onclick = () => {
    const s = inp.selectionStart ?? inp.value.length, e2 = inp.selectionEnd ?? s;
    inp.value = inp.value.slice(0, s) + b.dataset.c + inp.value.slice(e2);
    inp.focus(); inp.setSelectionRange(s + 1, s + 1);
  });
  let doneHere = false;
  const finish = (res, shownAnswer) => {
    doneHere = true;
    const good = res === 'ok' || res === 'chars' || res === 'typo';
    if (good && !r.again.has(r.k)) r.first++;
    if (!good) { r.again.add(r.q.length); r.q.push(x); } // falsch: kommt am Ende noch einmal
    const note = { ok: 'richtig.', chars: 'richtig, aber schreib æ / ø / å statt ae / oe / aa.', typo: 'fast richtig (tippfehler).', wrong: 'falsch.', sol: 'lösung angezeigt.' }[res];
    $('#fb').innerHTML = `<div class="fb ${good ? 'ok' : 'err'}">
      <div><span class="tag">${good ? '[ok]' : '[x]'} ${note}</span></div>
      ${res !== 'ok' && res !== 'sol' ? `<div>deine eingabe: <span class="ans">${diff(inp.value, answer)}</span></div>` : ''}
      <div>korrekt: <b class="ans">${esc(answer)}</b></div>
      ${x.t === 'gap' ? `<div class="ans">${P(x.n)} ${esc(x.n)}</div>` : ''}
      ${x.t === 'write' || x.t === 'line' ? `<div class="mute">${P(x.n)} ${P(x.n, true)}</div>` : ''}
      <div class="mute" style="margin-top:6px">[enter] weiter</div></div>`;
    $('#chk').textContent = 'weiter [enter]';
    inp.readOnly = true;
    speak(x.n);
  };
  const next = () => { r.k++; vItem(); };
  $('#chk').onclick = () => {
    if (doneHere) return next();
    const res = check(inp.value, answer);
    if (res === 'empty') { inp.focus(); return; }
    finish(res);
  };
  $('#sol').onclick = () => { if (!doneHere) finish('sol'); };
  inp.onkeydown = e => { if (e.key === 'Enter') { e.preventDefault(); $('#chk').click(); } };
  $('#quit').onclick = () => go('lesson', r.li);
}
function ctx(l, i) {
  const from = Math.max(0, i - 2);
  return `<table class="dlg" style="margin-bottom:10px">${l.dialogue.slice(from, i).map(d => `<tr><td>${d.who}:</td><td style="width:44px">${P(d.n)}</td><td>${esc(d.n)}</td></tr>`).join('')}</table>`;
}
function vExDone() {
  const r = run, l = r.l;
  S.done[l.id] = today();
  l.words.forEach(w => { if (!S.deck[w.n]) S.deck[w.n] = { d: w.d, box: 0, due: addDays(today(), 1) }; });
  save();
  view.innerHTML = `<h1>Lektion ${pad(l.id)} · fertig</h1>
  <pre>${r.first}/${r.total} beim ersten versuch richtig.
Die ${l.words.length} Wörter sind jetzt in den Karteikarten (ab morgen fällig).</pre>
  <div class="row"><button class="b main" id="nx">${LESSONS[r.li + 1] ? 'nächste lektion: ' + esc(LESSONS[r.li + 1].title.toLowerCase()) : 'zur liste'}</button>
  <button class="b" id="again">nochmal üben</button><button class="b" id="ls">zur liste</button></div>`;
  $('#nx').onclick = () => LESSONS[r.li + 1] ? go('lesson', r.li + 1) : go('list');
  $('#again').onclick = () => go('ex', r.li);
  $('#ls').onclick = () => applyTheme();
go('list');
if ('serviceWorker' in navigator && location.protocol === 'https:' && !/claude|claudeusercontent/.test(location.hostname)) {
  try { navigator.serviceWorker.register('sw.js').catch(() => {}); } catch (e) {}
}
}

// ---------- Wiederholen ----------
function vReview() {
  const d = due(), total = Object.keys(S.deck).length;
  view.innerHTML = `<h1>Wiederholen</h1>
  <p class="mute">Karteikarten: Deutsch sehen, Norwegisch schreiben. Gewusste Wörter kommen in immer größeren Abständen wieder (1, 2, 4, 7, 14, 30, 60 Tage).</p>
  <pre class="box">fällig heute : ${d.length}
karten gesamt: ${total}</pre>
  <div class="row">${d.length ? '<button class="b main" id="go">wiederholung starten</button>' : ''}
  ${total ? '<button class="b" id="rnd">10 zufällige karten</button>' : ''}</div>
  ${!total ? '<p>Noch keine Karten. Sie entstehen, wenn du die Übungen einer Lektion abschließt.</p>' : ''}
  ${total ? `<h2>Alle Karten</h2><table><tr><th>norsk</th><th>deutsch</th><th>fällig</th></tr>${Object.entries(S.deck).sort((a, b) => a[1].due.localeCompare(b[1].due)).map(([n, c]) => `<tr><td>${P(n)} ${esc(n)}</td><td>${esc(c.d)}</td><td class="mute">${c.due <= today() ? 'heute' : esc(c.due.slice(5).split('-').reverse().join('.'))}</td></tr>`).join('')}</table>` : ''}`;
  if ($('#go')) $('#go').onclick = () => go('rev', { cards: shuffle(d).slice(0, 25), real: true });
  if ($('#rnd')) $('#rnd').onclick = () => go('rev', { cards: shuffle(Object.entries(S.deck).map(([n, c]) => ({ n, ...c }))).slice(0, 10), real: false });
}
function vRev(opt) {
  new Set(opt.cards.map(c => WHERE[slug(c.n)]).filter(Boolean)).forEach(loadPack);
  run = { cards: opt.cards, real: opt.real, k: 0, ok: 0, again: new Set() };
  revItem();
}
function revItem() {
  const r = run;
  if (r.k >= r.cards.length) {
    view.innerHTML = `<h1>Wiederholung · fertig</h1><pre>${r.ok}/${r.cards.length - r.again.size} beim ersten versuch richtig.</pre><div class="row"><button class="b main" id="bk">zurück</button></div>`;
    $('#bk').onclick = () => go('review'); return;
  }
  const c = r.cards[r.k];
  view.innerHTML = `<div class="ex"><div class="prog">karte ${r.k + 1}/${r.cards.length}</div>
    <h1 style="margin-top:8px">schreib auf norwegisch</h1>
    <div class="prompt">${esc(c.d)}</div>
    <div class="inrow"><span>&gt;</span><input id="in" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" lang="nb" aria-label="Antwort"></div>
    <div class="row chars">${['æ', 'ø', 'å'].map(ch => `<button class="b" data-c="${ch}">${ch}</button>`).join('')}<button class="b main" id="chk">prüfen [enter]</button><button class="b" id="sol">lösung</button></div>
    <div id="fb"></div><div class="row"><button class="b" id="quit">abbrechen</button></div></div>`;
  const inp = $('#in'); inp.focus();
  view.querySelectorAll('[data-c]').forEach(b => b.onclick = () => { const s = inp.selectionStart ?? inp.value.length; inp.value = inp.value.slice(0, s) + b.dataset.c + inp.value.slice(inp.selectionEnd ?? s); inp.focus(); inp.setSelectionRange(s + 1, s + 1); });
  let done = false;
  const fin = res => {
    done = true;
    const good = res === 'ok' || res === 'chars' || res === 'typo';
    const firstTry = !r.again.has(r.k);
    if (firstTry && r.real) grade(c.n, good);
    if (good && firstTry) r.ok++;
    if (!good) { r.again.add(r.cards.length); r.cards.push(c); }
    $('#fb').innerHTML = `<div class="fb ${good ? 'ok' : 'err'}"><span class="tag">${good ? '[ok]' : '[x]'}</span> ${res === 'chars' ? 'richtig, aber mit æ / ø / å schreiben.' : res === 'typo' ? 'fast richtig (tippfehler).' : good ? 'richtig.' : 'falsch.'}
      <div>korrekt: <b class="ans">${esc(c.n)}</b> ${P(c.n)}</div><div class="mute">[enter] weiter</div></div>`;
    $('#chk').textContent = 'weiter [enter]'; inp.readOnly = true; speak(c.n);
  };
  $('#chk').onclick = () => { if (done) { r.k++; return revItem(); } const res = check(inp.value, c.n); if (res !== 'empty') fin(res); else inp.focus(); };
  $('#sol').onclick = () => { if (!done) fin('sol'); };
  inp.onkeydown = e => { if (e.key === 'Enter') { e.preventDefault(); $('#chk').click(); } };
  $('#quit').onclick = () => go('review');
}

// ---------- Aussprache ----------
function vSounds() {
  loadPack('p0');
  view.innerHTML = `<h1>Aussprache</h1>
  <p class="mute">Laute, die für Deutschsprachige ungewohnt sind. [&gt;] = normal, [&gt;&gt;] = langsam.</p>
  <table class="snd"><tr><th>laut</th><th>regel / beispiele</th></tr>
  ${SOUNDS.map(s => `<tr><td>${esc(s.s)}</td><td>${esc(s.d)}<div class="exw">${s.ex.map(([n, d]) => `<span>${P(n)}${P(n, true)} ${esc(n)} <span class="mute">&nbsp;${esc(d)}</span></span>`).join('')}</div></td></tr>`).join('')}
  </table>`;
}

// ---------- Einstellungen ----------
function vSettings() {
  loadPack('p0');
  view.innerHTML = `<h1>Einstellungen</h1>
  <table>
    <tr><td>farbschema</td><td><button class="b" id="th2">${THEMES[S.theme]}</button> <span class="mute">auto / dunkel / hell</span></td></tr>
    <tr><td>langsame aussprache</td><td><button class="b" id="slow">${S.slow ? '[x] an' : '[ ] aus'}</button></td></tr>
    <tr><td>übersetzung im dialog</td><td><button class="b" id="de">${S.de ? '[x] an' : '[ ] aus'}</button></td></tr>
    <tr><td>ton testen</td><td>${P('Hei! Velkommen til Norge.')} <span class="mute">hei! velkommen til norge.</span></td></tr>
  </table>
  <h2>Daten</h2>
  <p class="mute">Fortschritt (erledigte Lektionen, Karteikarten) wird nur auf diesem Gerät gespeichert.</p>
  <div class="row" id="rs"><button class="b" id="reset">alles zurücksetzen</button></div>
  <h2>Info</h2>
  <pre class="mute">hei norsk v0.3 · 40 lektionen (A1–B1)
ton: piper-stimme "talesyntese" (nasjonalbiblioteket, cc0)</pre>`;
  $('#th2').onclick = () => $('#theme').click();
  $('#slow').onclick = () => { S.slow = !S.slow; save(); vSettings(); };
  $('#de').onclick = () => { S.de = !S.de; save(); vSettings(); };
  $('#reset').onclick = () => {
    $('#rs').innerHTML = '<span>wirklich alles löschen?</span><button class="b" id="y">ja, löschen</button><button class="b" id="n">abbrechen</button>';
    $('#y').onclick = () => { S = fresh(); save(); go('settings'); };
    $('#n').onclick = vSettings;
  };
}

applyTheme();
go('list');
if ('serviceWorker' in navigator && location.protocol === 'https:' && !/claude|claudeusercontent/.test(location.hostname)) {
  try { navigator.serviceWorker.register('sw.js').catch(() => {}); } catch (e) {}
}
}
