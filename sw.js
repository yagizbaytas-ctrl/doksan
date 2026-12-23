// Röveşata service worker: oyun dosyalarını önbelleğe alır.
// Sayfa önce ağdan istenir (güncelleme hemen gelsin), ağ yoksa önbellekteki sürüm açılır.
const ONBELLEK = 'rovesata-v25';
const DOSYALAR = ['./', './index.html', './tema.css', './sahne.js', './yazi/sofia-latin.woff2', './yazi/sofia-ek.woff2', './yazi/sofia-dar-latin.woff2', './yazi/sofia-dar-ek.woff2', './manifest.webmanifest', './simge/simge-192.png', './simge/simge-512.png', './simge/apple-touch-icon.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(ONBELLEK).then(c => c.addAll(DOSYALAR)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== ONBELLEK).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;   // PeerJS: tarayıcıya bırak
  e.respondWith(
    fetch(e.request).then(r => {
      if (r.ok) { const kopya = r.clone(); caches.open(ONBELLEK).then(c => c.put(e.request, kopya)); }
      return r;
    }).catch(() => caches.match(e.request).then(r => r || caches.match('./index.html')))
  );
});
