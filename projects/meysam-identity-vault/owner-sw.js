const CACHE = "miv-owner-root-v1";
const CORE = [
  "./app/index.html", "./app/app.js", "./app/style.css", "./app/manifest.webmanifest",
  "./app/claims.html", "./app/claims-ui.js", "./app/claims-ui.css",
  "./engine/identity/claims.js"
];
self.addEventListener("install", event => event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(CORE)).then(() => self.skipWaiting())));
self.addEventListener("activate", event => event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key !== CACHE && key.startsWith("miv-owner-root-")).map(key => caches.delete(key)))).then(() => self.clients.claim())));
self.addEventListener("fetch", event => {
  const url = new URL(event.request.url);
  if (event.request.method !== "GET" || url.origin !== self.location.origin || url.pathname.includes("/api/")) return;
  const appRoot = new URL("./app/", self.location.href).pathname;
  if (url.pathname === appRoot) {
    event.respondWith(caches.match(new URL("./app/index.html", self.location.href)));
    return;
  }
  const allowed = CORE.some(path => url.pathname.endsWith(path.replace("./", "")));
  if (!allowed) return;
  event.respondWith(caches.match(event.request).then(hit => hit || fetch(event.request).then(response => {
    if (response.ok) caches.open(CACHE).then(cache => cache.put(event.request, response.clone()));
    return response;
  })));
});
