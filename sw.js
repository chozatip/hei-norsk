// Offline-Cache: beim ersten Öffnen wird alles gespeichert, danach läuft die App ohne Internet.
const V = 'heinorsk-v0.3';
const FILES = ["./", "index.html", "style.css", "app.js", "content.js", "content2.js", "manifest.webmanifest", "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png", "audio/p0.json", "audio/p1.json", "audio/p10.json", "audio/p11.json", "audio/p12.json", "audio/p13.json", "audio/p14.json", "audio/p15.json", "audio/p16.json", "audio/p17.json", "audio/p18.json", "audio/p19.json", "audio/p2.json", "audio/p20.json", "audio/p21.json", "audio/p22.json", "audio/p23.json", "audio/p24.json", "audio/p25.json", "audio/p26.json", "audio/p27.json", "audio/p28.json", "audio/p29.json", "audio/p3.json", "audio/p30.json", "audio/p31.json", "audio/p32.json", "audio/p33.json", "audio/p34.json", "audio/p35.json", "audio/p36.json", "audio/p37.json", "audio/p38.json", "audio/p39.json", "audio/p4.json", "audio/p40.json", "audio/p5.json", "audio/p6.json", "audio/p7.json", "audio/p8.json", "audio/p9.json"];
self.addEventListener('install', e => e.waitUntil(caches.open(V).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(r => r || fetch(e.request).then(res => {
    if (res.ok && new URL(e.request.url).origin === location.origin) { const cp = res.clone(); caches.open(V).then(c => c.put(e.request, cp)); }
    return res;
  })));
});
