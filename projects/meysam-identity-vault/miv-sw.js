const CACHE = "miv-network-v1";
const ASSETS = [
  "./network/index.html",
  "./network/network.css",
  "./network/network.js",
  "./network/manifest.webmanifest",
  "./network/icon.svg",
  "./engine/social/indexeddb-network-store.js",
  "./engine/social/directory.js",
  "./engine/social/backup.js",
  "./engine/social/relationships.js"
];
const STATIC_PATHS = new Set(ASSETS.map(asset => new URL(asset, self.location.href).pathname));

self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", event => {
  event.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(key => key.startsWith("miv-network-") && key !== CACHE).map(key => caches.delete(key))))
    .then(() => self.clients.claim()));
});
self.addEventListener("fetch", event => {
  const request = event.request;
  const url = new URL(request.url);
  // Never cache API, authenticated, or arbitrary dynamic responses.
  if (request.method !== "GET" || url.origin !== self.location.origin || url.pathname.includes("/api/")) return;
  if (!STATIC_PATHS.has(url.pathname)) return;
  event.respondWith(caches.match(request).then(cached => cached || fetch(request).then(response => {
    if (response.ok && response.type === "basic") {
      const copy = response.clone();
      caches.open(CACHE).then(cache => cache.put(request, copy));
    }
    return response;
  })));
});
