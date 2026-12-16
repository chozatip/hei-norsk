// Gibt alle zu vertonenden Texte als {pack: [texte]} aus. p0 = Aussprache-Trainer und Sonstiges.
global.window = {};
require('../content.js'); require('../content2.js');
const out = { p0: [] };
window.SOUNDS.forEach(s => s.ex.forEach(([n]) => out.p0.push(n)));
out.p0.push('Hei! Velkommen til Norge.');
for (const l of window.LESSONS) out['p' + l.id] = [...l.words, ...l.sentences, ...(l.dialogue || [])].map(x => x.n);
console.log(JSON.stringify(out));
