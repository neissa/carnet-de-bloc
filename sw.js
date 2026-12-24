// Réseau d'abord (pour recevoir les mises à jour), cache en secours quand on est hors ligne.
const CACHE = 'bloc-v1';
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(['./', 'guide.js', 'manifest.webmanifest', 'icon.svg']))));
self.addEventListener('fetch', e => e.respondWith(
  fetch(e.request).then(r => {
    const copie = r.clone();
    caches.open(CACHE).then(c => c.put(e.request, copie));
    return r;
  }).catch(() => caches.match(e.request, { ignoreSearch: true }))
));
