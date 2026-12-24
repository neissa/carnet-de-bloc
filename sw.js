// Réseau d'abord (pour recevoir les mises à jour), cache en secours quand on est hors ligne.
importScripts('guide.js'); // pour connaître la liste des illustrations à garder hors ligne
const CACHE = 'bloc-v1';
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c =>
  c.addAll(['./', 'guide.js', 'fiches.js', 'manifest.webmanifest', 'icon.svg', 'icon-192.png', 'icon-512.png', ...IMAGES.map(n => `img/${n}.jpg`)]))));
self.addEventListener('fetch', e => e.respondWith(
  fetch(e.request, { cache: 'no-cache' }).then(r => { // no-cache : toujours revérifier auprès du site, sinon une mise à jour peut attendre 10 minutes
    const copie = r.clone();
    caches.open(CACHE).then(c => c.put(e.request, copie));
    return r;
  }).catch(() => caches.match(e.request, { ignoreSearch: true }))
));
