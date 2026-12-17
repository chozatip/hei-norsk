// Einfache Strichzeichnungen für die Kacheln (eigene Zeichnungen, 64×48, Strich in currentColor)
import { h } from './ui.js';

const R = '#ef5b4c', G = '#2ccf6c', Y = '#f6c343', B = '#6db8e8', P = '#f2a7bd', K = 'currentColor';
const A = {
  clock: `<circle cx="32" cy="27" r="15" fill="#fff"/><circle cx="32" cy="27" r="15" stroke="${R}" stroke-width="3.5"/><path d="M32 18v9l6 4"/><path d="M19 14l-4-3M45 14l4-3"/><path d="M22 43l-3 4M42 43l3 4"/>`,
  house: `<path d="M14 24 32 9l18 15" /><rect x="18" y="22" width="28" height="22" fill="#fff"/><rect x="28" y="31" width="8" height="13" fill="${Y}"/><rect x="21" y="27" width="6" height="6" fill="${B}"/><rect x="38" y="27" width="6" height="6" fill="${B}"/>`,
  bowl: `<circle cx="24" cy="21" r="5" fill="${G}"/><circle cx="33" cy="18" r="5" fill="#fff"/><circle cx="33" cy="18" r="2" fill="${Y}" stroke="none"/><circle cx="41" cy="22" r="5" fill="${Y}"/><path d="M12 26h40c0 10-8 18-20 18S12 36 12 26z" fill="#7a5a48"/>`,
  bag: `<path d="M16 18h32l-3 27H19z" fill="${Y}"/><path d="M25 22v-6a7 7 0 0 1 14 0v6"/><circle cx="32" cy="32" r="5" fill="#fff"/><path d="M32 29.5v5"/>`,
  laptop: `<rect x="16" y="12" width="32" height="22" rx="2" fill="#fff"/><path d="M20 30l10-12M27 30l9-11" stroke-width="1.6"/><path d="M10 38h44l-3 6H13z" fill="#fff"/>`,
  tree: `<path d="M32 6 20 22h6l-9 11h9l-8 9h28l-8-9h9l-9-11h6z" fill="${G}"/><path d="M32 42v5"/><path d="M44 12a5 5 0 0 1 9-1 4 4 0 0 1 2 8H44a4 4 0 0 1 0-7z" fill="#fff"/><path d="M14 10v3M12.5 11.5h3M52 30v3M50.5 31.5h3" stroke-width="1.6"/>`,
  people: `<circle cx="23" cy="16" r="6" fill="#fff"/><circle cx="42" cy="18" r="5" fill="#fff"/><path d="M12 44c0-9 5-15 11-15s11 6 11 15" fill="${B}"/><path d="M33 44c0-8 4-13 9-13s9 5 9 13" fill="${P}"/>`,
  heart: `<path d="M32 43S12 31 12 19a10 10 0 0 1 20-3 10 10 0 0 1 20 3c0 12-20 24-20 24z" fill="${P}"/>`,
  health: `<rect x="14" y="14" width="36" height="28" rx="4" fill="#fff"/><path d="M26 14v-4h12v4"/><path d="M32 21v14M25 28h14" stroke="${R}" stroke-width="4"/>`,
  bus: `<rect x="14" y="8" width="36" height="32" rx="5" fill="${Y}"/><rect x="18" y="13" width="28" height="12" rx="1.5" fill="#fff"/><circle cx="21" cy="33" r="2.5" fill="#fff"/><circle cx="43" cy="33" r="2.5" fill="#fff"/><path d="M20 40v5M44 40v5"/>`,
  chat: `<path d="M10 10h28a4 4 0 0 1 4 4v12a4 4 0 0 1-4 4H22l-7 6v-6h-5a4 4 0 0 1-4-4V14a4 4 0 0 1 4-4z" fill="#fff"/><path d="M44 20h10a4 4 0 0 1 4 4v10a4 4 0 0 1-4 4h-2v6l-7-6h-9a4 4 0 0 1-4-4v-2" fill="${G}"/><path d="M14 18h20M14 23h12" stroke-width="1.6"/>`,
  mail: `<rect x="12" y="12" width="40" height="28" rx="2" fill="#fff"/><path d="M12 14l20 15 20-15"/><circle cx="48" cy="14" r="5" fill="${R}"/>`,
  phone: `<rect x="22" y="6" width="20" height="38" rx="4" fill="#fff"/><path d="M29 10h6"/><rect x="25" y="14" width="14" height="22" fill="${B}"/><circle cx="32" cy="40" r="1.4"/>`,
  news: `<rect x="12" y="8" width="34" height="36" rx="2" fill="#fff"/><path d="M46 18h6v22a4 4 0 0 1-8 0"/><rect x="17" y="13" width="24" height="8" fill="${B}"/><path d="M17 27h24M17 32h24M17 37h16" stroke-width="1.6"/>`,
  pencil: `<rect x="12" y="10" width="30" height="34" rx="2" fill="#fff"/><path d="M17 18h20M17 24h20M17 30h12" stroke-width="1.6"/><path d="M50 12l5 5-17 17-7 2 2-7z" fill="${Y}"/>`,
  letters: `<rect x="10" y="10" width="26" height="30" rx="3" fill="#fff"/><rect x="28" y="16" width="26" height="30" rx="3" fill="${Y}"/><text x="23" y="32" font-size="15" font-weight="800" text-anchor="middle" fill="currentColor" stroke="none" font-family="system-ui,sans-serif">Aa</text><text x="41" y="38" font-size="15" font-weight="800" text-anchor="middle" fill="currentColor" stroke="none" font-family="system-ui,sans-serif">Å</text>`,
  ear: `<path d="M18 30V24a14 14 0 0 1 28 0v6" /><rect x="13" y="28" width="9" height="15" rx="3" fill="${G}"/><rect x="42" y="28" width="9" height="15" rx="3" fill="${G}"/>`,
  exam: `<rect x="16" y="9" width="32" height="37" rx="3" fill="#fff"/><rect x="25" y="5" width="14" height="7" rx="2" fill="${Y}"/><path d="M22 24l4 4 7-8" stroke="${G}" stroke-width="3"/><path d="M36 25h7M22 36h21" stroke-width="1.6"/>`,
  repeat: `<path d="M16 22a16 16 0 0 1 29-7l3 4" stroke-width="3"/><path d="M49 11v9h-9" stroke-width="3"/><path d="M48 28a16 16 0 0 1-29 7l-3-4" stroke="${G}" stroke-width="3"/><path d="M15 39v-9h9" stroke="${G}" stroke-width="3"/>`,
  hall: `<path d="M10 18 32 7l22 11z" fill="#fff"/><path d="M12 18h40"/><path d="M17 22v18M27 22v18M37 22v18M47 22v18" stroke-width="3"/><path d="M10 44h44" stroke-width="3"/><rect x="29" y="12" width="6" height="3" fill="${R}"/>`,
  palette: `<path d="M32 8C18 8 9 17 9 27s8 17 18 17c4 0 5-3 3-6s0-6 4-6h6c8 0 15-4 15-11C55 14 45 8 32 8z" fill="#fff"/><circle cx="21" cy="22" r="3" fill="${R}"/><circle cx="31" cy="16" r="3" fill="${Y}"/><circle cx="42" cy="18" r="3" fill="${B}"/><circle cx="19" cy="32" r="3" fill="${G}"/>`,
  bulb: `<path d="M32 6a13 13 0 0 0-8 23c2 2 3 4 3 7h10c0-3 1-5 3-7a13 13 0 0 0-8-23z" fill="${Y}"/><path d="M27 40h10M28 45h8"/><path d="M10 18h4M50 18h4M14 6l3 3M50 6l-3 3" stroke-width="1.6"/>`,
  book: `<path d="M8 12c8-3 17-3 24 2 7-5 16-5 24-2v30c-8-3-17-3-24 2-7-5-16-5-24-2z" fill="#fff"/><path d="M32 14v30"/><path d="M14 20h12M14 26h12M38 20h12M38 26h8" stroke-width="1.6"/><path d="M44 8v12l3-2 3 2V8" fill="${R}"/>`,
  scales: `<path d="M32 8v34M20 44h24M14 14h36" /><path d="M14 14 8 28h12z" fill="${B}"/><path d="M50 14l-6 14h12z" fill="${Y}"/><path d="M6 28a8 4 0 0 0 16 0M42 28a8 4 0 0 0 16 0"/>`,
  hourglass: `<path d="M18 7h28M18 44h28"/><path d="M21 7c0 11 11 13 11 18S21 32 21 44h22c0-12-11-14-11-19S43 18 43 7z" fill="#fff"/><path d="M25 40c2-5 5-7 7-7s5 2 7 7z" fill="${Y}"/>`,
  mic: `<rect x="25" y="6" width="14" height="24" rx="7" fill="${R}"/><path d="M18 24a14 14 0 0 0 28 0M32 38v7M24 45h16"/>`,
  wave: `<path d="M12 18c4-6 8 6 12 0s8 6 12 0 8 6 12 0" /><path d="M8 30c4-6 8 6 12 0s8 6 12 0 8 6 12 0 8 6 12 0" stroke="${B}" stroke-width="3"/><path d="M14 42c4-6 8 6 12 0s8 6 12 0 8 6 12 0"/>`,
  numbers: `<rect x="10" y="12" width="44" height="28" rx="3" fill="#fff"/><text x="32" y="32" font-size="15" font-weight="800" text-anchor="middle" fill="currentColor" stroke="none" font-family="system-ui,sans-serif">1 2 3</text><path d="M10 18h44" stroke="${R}" stroke-width="2.5"/>`
};

// Schlüsselwörter (Deutsch und Norwegisch) → Zeichnung; zuerst Lektionstitel, dann Modultitel
const MAP = [
  [/prüfung|test|eksamen/i, 'exam'], [/wiederholung|repeter/i, 'repeat'],
  [/alphabet|buchstab|vokal|diphthong|laut|aussprache|betonung|rettskriv|rechtschreib/i, 'letters'],
  [/zahl|tall|uhr|klokk|datum|dato/i, 'numbers'], [/zeit|tid|vergangen|zukunft|preteritum|perfekt|pluskv|futur|fortid|framtid/i, 'hourglass'],
  [/famili|mensch|person|beziehung|psycholog|freund|venn/i, 'people'], [/gefühl|følelse|wünsch|vorlieb|liebe/i, 'heart'],
  [/gesundheit|befinden|arzt|lege|kropp|körper|helse/i, 'health'], [/essen|mat|einkauf|butikk|restaurant|kaffe|frokost|middag/i, 'bowl'],
  [/geld|finanz|ökonom|wirtschaft|økonomi|lønn|bank|preis/i, 'bag'], [/wohn|haus|bolig|leilighet|hjem|umgebung|nachbar/i, 'house'],
  [/verkehr|reise|hotel|stadt|transport|buss|tog|fly/i, 'bus'], [/arbeit|beruf|jobb|ausbildung|møte|meeting|bewerb|søknad/i, 'laptop'],
  [/technik|wissenschaft|forskning|digital/i, 'bulb'], [/wetter|natur|umwelt|klima|vær|årstid/i, 'tree'],
  [/telefon/i, 'phone'], [/brief|korrespondenz|schriftverkehr|e-post|mail|klage|offizi/i, 'mail'],
  [/nachricht|medien|interview|zeitung|nyhet|informat|kildekrit|graf/i, 'news'], [/hören|lytt|gesprochen|dialekt|uttale/i, 'ear'],
  [/politik|gesellschaft|behörde|samfunn|kommune|nav|stat/i, 'hall'], [/kultur|kunst|tradition|freizeit|fest|film|musik|litteratur/i, 'palette'],
  [/argument|verhandl|konflikt|entscheid|debatt|diskussion|meinung|zustimm|widerspruch|essay|drøft/i, 'scales'],
  [/gespräch|dialog|begrüß|ausdrück|wendung|redewend|idiom|umgangs|smalltalk|hilsen|samtale|register/i, 'chat'],
  [/präsentation|sprechen|vortrag|tale/i, 'mic'], [/schreib|text|satz|zusammenfass|nacherz|skriv/i, 'pencil'],
  [/bedingung|hypothet|modal|nuanc|wenn|hvis/i, 'bulb'], [/fluss|wort|synonym|antonym|bedeutung/i, 'wave']
];
const FALLBACK = ['pencil', 'book', 'bulb', 'letters', 'chat'];
export const BGS = ['#f8f5ea', '#ffffff', '#eef6fb', '#fbf0f3', '#f3f8ea', '#f2f0fa'];

const match = t => { for (const [re, n] of MAP) if (t && re.test(t)) return n; return null; };
// Lektionstitel zuerst; den Modultitel nur für die erste Lektion, damit sich die Kacheln eines Moduls unterscheiden
export function pick(lessonTitle, moduleTitle, k = 0, n = 0) {
  const own = match(lessonTitle); if (own) return own;
  const mod = match(moduleTitle);
  if (k === 0 && mod) return mod;
  const pool = FALLBACK.filter(x => x !== mod);
  return pool[(k + n) % pool.length];
}
// Kurzer Kacheltitel: der Teil vor dem Doppelpunkt
export const shortTitle = t => { const i = t.indexOf(': '); return i > 3 ? t.slice(0, i) : t; };
// Leere Felder füllen, damit das Raster immer volle Reihen hat
export function fill(tiles, cols = 3) { while (tiles.length % cols) tiles.push(h('span.tile.empty', { 'aria-hidden': 'true' })); return tiles; }

export function art(name) {
  return h('span.art', { 'aria-hidden': 'true', html: `<svg viewBox="0 0 64 48" fill="none" stroke="${K}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${A[name] || A.book}</svg>` });
}

const CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m6 12.5 4 4 8-9"/></svg>';
const MINUS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="8.5"/><path d="M8 12h8"/></svg>';
const LINES = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M5 7h14M5 12h14M5 17h14"/></svg>';

// Eine Kachel: Titel oben, Zeichnung unten, dunkles Häkchen, wenn erledigt
export function tile({ href, onclick, title, sub, artName, bg, done, started, tag, mark, cur }) {
  const t = h(href ? 'a.tile' : 'button.tile', { href, onclick, type: href ? null : 'button', style: `--tbg:${bg || '#fff'}`, class: [done ? 'done' : '', cur ? 'cur' : ''].filter(Boolean).join(' ') || null },
    tag ? h('span.ttag', {}, tag) : null,
    mark === 'started' || (started && !done) ? h('span.tmark', { title: 'Begonnen', html: MINUS }) : mark === 'lines' ? h('span.tmark', { html: LINES }) : null,
    h('span.ttitle', {}, title, sub ? h('small', {}, sub) : null),
    art(artName),
    done ? h('span.tcheck', { title: 'Erledigt', html: CHECK }) : null);
  return t;
}
