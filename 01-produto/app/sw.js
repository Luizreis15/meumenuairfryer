/* Meu Menu Air Fryer — service worker (cache do app p/ abrir offline após 1ª visita) */
const CACHE = "meu-menu-air-fryer-v2";
const ARQUIVOS = [
  ".", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png",
  "dados/receitas-1.json","dados/receitas-2.json","dados/receitas-3.json","dados/receitas-4.json","dados/receitas-5.json","dados/receitas-6.json","dados/receitas-7.json","dados/receitas-8.json","dados/receitas-9.json","dados/receitas-10.json",
  "img/almondegas.jpg", "img/asinha.jpg", "img/banana.jpg", "img/batata.jpg",
  "img/bolo-cenoura.jpg", "img/chips.jpg", "img/escondidinho.jpg", "img/frango.jpg",
  "img/legumes.jpg", "img/omelete.jpg", "img/pao-queijo.jpg", "img/peixe.jpg"
];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ARQUIVOS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks =>
    Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))
  ).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  e.respondWith(
    caches.match(e.request).then(hit => hit || fetch(e.request).then(resp => {
      const copia = resp.clone();
      caches.open(CACHE).then(c => c.put(e.request, copia));
      return resp;
    }))
  );
});
