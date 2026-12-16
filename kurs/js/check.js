// Antwortprüfung mit Fehlerklassifikation.
// æ, ø, å werden NICHT mit a/o gleichgesetzt. Groß-/Kleinschreibung und Satzzeichen am Ende zählen nicht.

export const KINDS = {
  spelling: 'Rechtschreibfehler',
  letters: 'Rechtschreibfehler (æ, ø, å)',
  grammar: 'Grammatikfehler',
  order: 'Falsche Wortstellung',
  word: 'Falsches Wort',
  form: 'Falsche Wortform',
  meaning: 'Bedeutungsfehler'
};

const KIND_HELP = {
  spelling: 'Das Wort ist fast richtig, aber falsch geschrieben.',
  letters: 'Die Buchstaben æ, ø und å sind eigene Buchstaben und können nicht durch a, o, ae, oe oder aa ersetzt werden. Nutze die Tasten Æ Ø Å.',
  grammar: 'Ein Wort fehlt oder ist überflüssig.',
  order: 'Die Wörter sind richtig, aber die Reihenfolge stimmt nicht.',
  word: 'An dieser Stelle passt ein anderes Wort.',
  form: 'Das Wort ist richtig gewählt, aber die Form (Endung) stimmt nicht.',
  meaning: 'Die Übersetzung gibt den Sinn nicht richtig wieder.'
};
export const kindHelp = k => KIND_HELP[k] || '';

export function tokens(s, lang = 'no') {
  let t = String(s).normalize('NFC').toLowerCase()
    .replace(/[’‘`´]/g, "'").replace(/[«»„“”"]/g, ' ')
    .replace(/[.,!?;:()–—…]/g, ' ').replace(/\s-\s/g, ' ');
  if (lang === 'de') t = t.replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss');
  return t.split(/\s+/).filter(Boolean);
}
export const normalize = (s, lang) => tokens(s, lang).join(' ');
// Wörter in Originalschreibung (gleiche Aufteilung wie tokens)
export function rawTokens(s) {
  return String(s).normalize('NFC').replace(/[’‘`´]/g, "'").replace(/[«»„“”"]/g, ' ')
    .replace(/[.,!?;:()–—…]/g, ' ').replace(/\s-\s/g, ' ').split(/\s+/).filter(Boolean);
}

function lev(a, b) {
  const m = a.length, n = b.length;
  if (!m) return n; if (!n) return m;
  let prev = Array.from({ length: n + 1 }, (_, j) => j);
  for (let i = 1; i <= m; i++) {
    const cur = [i];
    for (let j = 1; j <= n; j++) cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    prev = cur;
  }
  return prev[n];
}
const fold = w => w.replace(/æ/g, 'ae').replace(/ø/g, 'o').replace(/å/g, 'a').replace(/aa/g, 'a').replace(/oe/g, 'o');

// Wortweise Ausrichtung (LCS) -> Operationen
function align(u, c) {
  const m = u.length, n = c.length;
  const dp = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(0));
  for (let i = m - 1; i >= 0; i--) for (let j = n - 1; j >= 0; j--)
    dp[i][j] = u[i] === c[j] ? dp[i + 1][j + 1] + 1 : Math.max(dp[i + 1][j], dp[i][j + 1]);
  const ops = []; let i = 0, j = 0;
  while (i < m || j < n) {
    if (i < m && j < n && u[i] === c[j]) { ops.push({ op: 'eq', u: u[i], c: c[j], i, j }); i++; j++; }
    else if (j < n && (i >= m || dp[i][j + 1] >= dp[i + 1][j])) { ops.push({ op: 'miss', c: c[j], j }); j++; }
    else { ops.push({ op: 'extra', u: u[i], i }); i++; }
  }
  // benachbarte extra+miss zu Ersetzungen zusammenfassen
  const out = [];
  for (let k = 0; k < ops.length; k++) {
    const a = ops[k], b = ops[k + 1];
    if (b && ((a.op === 'extra' && b.op === 'miss') || (a.op === 'miss' && b.op === 'extra'))) {
      out.push({ op: 'sub', u: a.u ?? b.u, c: a.c ?? b.c, i: a.i ?? b.i, j: a.j ?? b.j }); k++;
    } else out.push(a);
  }
  return out;
}

const SUFFIX = new Set(['', 'e', 'en', 'et', 'a', 'er', 'ene', 'ne', 't', 'r', 'te', 'de', 'dde', 'tt', 's', 'ere', 'est', 'este', 'ste']);
const ARTICLES = new Set(['en', 'ei', 'et', 'den', 'det', 'de']);
function subKind(u, c, lang) {
  if (fold(u) === fold(c)) return 'letters';
  if (lang !== 'de' && ARTICLES.has(u) && ARTICLES.has(c)) return 'form';
  const p = commonPrefix(u, c);
  const ru = u.slice(p), rc = c.slice(p);
  const doubled = (ru === '' && rc.length === 1 && rc === c[p - 1]) || (rc === '' && ru.length === 1 && ru === u[p - 1]);
  if (lang !== 'de' && p >= 2 && !doubled && SUFFIX.has(ru) && SUFFIX.has(rc)) return 'form';
  const d = lev(u, c);
  if (Math.min(u.length, c.length) <= 3) return d <= 1 && !doubled && lang !== 'de' ? 'word' : (doubled || d <= 1 ? 'spelling' : (lang === 'de' ? 'meaning' : 'word'));
  if (d <= (c.length >= 6 ? 2 : 1)) return 'spelling';
  if (p >= 3) return lang === 'de' ? 'spelling' : 'form';
  return lang === 'de' ? 'meaning' : 'word';
}
function commonPrefix(a, b) { let i = 0; while (i < a.length && i < b.length && a[i] === b[i]) i++; return i; }

const SEVERITY = ['meaning', 'order', 'word', 'grammar', 'form', 'letters', 'spelling'];

/**
 * Prüft eine freie Eingabe.
 * @returns {ok, kind, kinds, best, ops, hint}
 */
export function checkAnswer(user, accepted, { lang = 'no', hints = [] } = {}) {
  const ut = tokens(user, lang);
  if (!ut.length) return { ok: false, empty: true, kind: null, best: accepted[0], ops: [] };
  let best = null, bestScore = Infinity, bestTok = null;
  for (const a of accepted) {
    const at = tokens(a, lang);
    if (at.join(' ') === ut.join(' ')) return { ok: true, best: a, exact: user.trim() === a.trim() };
    const ops = align(ut, at);
    const score = ops.reduce((s, o) => s + (o.op === 'eq' ? 0 : o.op === 'sub' ? Math.min(1, lev(o.u, o.c) / Math.max(o.c.length, 1)) + 0.5 : 1), 0);
    if (score < bestScore) { bestScore = score; best = a; bestTok = at; }
  }
  const ops = align(ut, bestTok);
  // Autor-Hinweise (z. B. typische Fehler) haben Vorrang
  const un = ' ' + ut.join(' ') + ' ';
  for (const h of hints) {
    if (un.includes(' ' + tokens(h.match, lang).join(' ') + ' ')) return { ok: false, kind: h.kind || 'grammar', kinds: [h.kind || 'grammar'], best, ops, hint: h.explanation };
  }
  const kinds = new Set();
  if (ut.length === bestTok.length && [...ut].sort().join(' ') === [...bestTok].sort().join(' ')) kinds.add('order');
  else {
    // gleiche Wörter, nur verschoben + kleine Abweichungen?
    const moved = ops.filter(o => o.op === 'extra').some(o => ops.some(p => p.op === 'miss' && p.c === o.u));
    if (moved) kinds.add('order');
    for (const o of ops) {
      if (o.op === 'sub') kinds.add(subKind(o.u, o.c, lang));
      else if ((o.op === 'miss' || o.op === 'extra') && !moved) kinds.add(lang === 'de' ? 'meaning' : 'grammar');
    }
  }
  const list = SEVERITY.filter(k => kinds.has(k));
  return { ok: false, kind: list[0] || 'word', kinds: list, best, ops };
}

// Nur Rechtschreibung/Sonderzeichen? (dann als "fast richtig" markieren)
export const nearlyRight = r => !r.ok && r.kinds && r.kinds.length && r.kinds.every(k => k === 'spelling' || k === 'letters');
