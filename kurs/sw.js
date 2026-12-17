// Offline-Cache für die neue Kursversion (Scope: /kurs/).
// App-Dateien und Inhalte: "stale-while-revalidate" (sofort aus dem Cache, im Hintergrund aktualisieren).
// Audio: "cache-first" – Aufnahmen ändern sich nicht, der Dateiname ist ein Hash des Textes.
const VERSION = 'kurs-v4';
const SHELL = [
  './', 'index.html', 'manifest.webmanifest', 'css/app.css',
  'js/main.js', 'js/ui.js', 'js/store.js', 'js/srs.js', 'js/audio.js', 'js/check.js',
  'js/content.js', 'js/texts.js', 'js/exercises.js', 'js/lesson.js', 'js/art.js',
  'content/curriculum.json', 'content/stats.json', 'audio/index.json',
  'icons/icon-180.png', 'icons/icon-192.png', 'icons/icon-512.png'
];

self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const c = await caches.open(VERSION);
    await c.addAll(SHELL);
    // Alle Lektionen vorab laden, damit der Kurs auch offline vollständig ist.
    try {
      const cur = await (await fetch('content/curriculum.json')).json();
      const ids = cur.levels.flatMap(l => l.modules.flatMap(m => (m.lessons || []).map(x => x.id)));
      await c.addAll(ids.map(id => `content/lessons/${id}.json`));
    } catch (_) {}
    self.skipWaiting();
  })());
});

self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k !== VERSION && k.startsWith('kurs-')) await caches.delete(k);
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  if (url.pathname.includes('/audio/') && url.pathname.endsWith('.mp3')) {
    e.respondWith((async () => {
      const c = await caches.open(VERSION);
      const hit = await c.match(req);
      if (hit) return hit;
      const res = await fetch(req);
      if (res.ok) c.put(req, res.clone());
      return res;
    })());
    return;
  }
  e.respondWith((async () => {
    const c = await caches.open(VERSION);
    const hit = await c.match(req, { ignoreSearch: true });
    const net = fetch(req).then(res => { if (res.ok) c.put(req, res.clone()); return res; }).catch(() => null);
    if (hit) { e.waitUntil(net); return hit; }
    const res = await net;
    return res || (req.mode === 'navigate' ? c.match('index.html') : Response.error());
  })());
});
