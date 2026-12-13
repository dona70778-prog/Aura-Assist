'use strict';
const prefix='aura-assist-iphone-';
const cacheName=prefix+'c27084aa8ec4f4';
const files=["./", "./catalogo-15-en.html", "./catalogo-15.html", "./home.css", "./home.js", "./icon-192.png", "./icon-512.png", "./index.html", "./language.js", "./manifest.webmanifest", "./mappe-stile/01-en.html", "./mappe-stile/01.html", "./mappe-stile/02-en.html", "./mappe-stile/02.html", "./mappe-stile/03-en.html", "./mappe-stile/03.html", "./mappe-stile/04-en.html", "./mappe-stile/04.html", "./mappe-stile/05-en.html", "./mappe-stile/05.html", "./mappe-stile/06-en.html", "./mappe-stile/06.html", "./mappe-stile/07-en.html", "./mappe-stile/07.html", "./mappe-stile/08-en.html", "./mappe-stile/08.html", "./mappe-stile/09-en.html", "./mappe-stile/09.html", "./mappe-stile/10-en.html", "./mappe-stile/10.html", "./mappe-stile/11-en.html", "./mappe-stile/11.html", "./mappe-stile/12-en.html", "./mappe-stile/12.html", "./mappe-stile/13-en.html", "./mappe-stile/13.html", "./mappe-stile/14-en.html", "./mappe-stile/14.html", "./mappe-stile/15-en.html", "./mappe-stile/15.html", "./mappe-stile/fonts/inter.woff2", "./mappe-stile/fonts/OFL-Inter.txt", "./mappe-stile/img/01-batteria.jpg", "./mappe-stile/img/01-spaccato.jpg", "./mappe-stile/img/01-ventola.jpg", "./mappe-stile/img/02-flusso.jpg", "./mappe-stile/img/02-ripresa.jpg", "./mappe-stile/img/02-spaccato.jpg", "./mappe-stile/img/03-goccia.jpg", "./mappe-stile/img/03-spaccato.jpg", "./mappe-stile/img/03-tubo.jpg", "./mappe-stile/img/04-spaccato.jpg", "./mappe-stile/img/04-telecomando.jpg", "./mappe-stile/img/04-unita-esterna.jpg", "./mappe-stile/img/05-bocchetta.jpg", "./mappe-stile/img/05-sbrinamento.jpg", "./mappe-stile/img/05-spaccato.jpg", "./mappe-stile/img/05-spia.jpg", "./mappe-stile/img/06-aspetto.jpg", "./mappe-stile/img/06-base.jpg", "./mappe-stile/img/06-dopo-ciclo.jpg", "./mappe-stile/img/06-spaccato.jpg", "./mappe-stile/img/07-deflusso.jpg", "./mappe-stile/img/07-modalita.jpg", "./mappe-stile/img/07-origine.jpg", "./mappe-stile/img/07-spaccato.jpg", "./mappe-stile/img/08-appoggio.jpg", "./mappe-stile/img/08-spaccato.jpg", "./mappe-stile/img/08-spia.jpg", "./mappe-stile/img/08-ventola.jpg", "./mappe-stile/img/09-bocchetta.jpg", "./mappe-stile/img/09-filtri.jpg", "./mappe-stile/img/09-ripresa.jpg", "./mappe-stile/img/09-spaccato.jpg", "./mappe-stile/img/10-spaccato.jpg", "./mappe-stile/img/10-v1.jpg", "./mappe-stile/img/10-v2.jpg", "./mappe-stile/img/10-v3.jpg", "./mappe-stile/img/11-spaccato.jpg", "./mappe-stile/img/11-v1.jpg", "./mappe-stile/img/11-v2.jpg", "./mappe-stile/img/11-v3.jpg", "./mappe-stile/img/12-spaccato.jpg", "./mappe-stile/img/12-v1.jpg", "./mappe-stile/img/12-v2.jpg", "./mappe-stile/img/12-v3.jpg", "./mappe-stile/img/13-spaccato.jpg", "./mappe-stile/img/13-v1.jpg", "./mappe-stile/img/13-v2.jpg", "./mappe-stile/img/13-v3.jpg", "./mappe-stile/img/14-spaccato.jpg", "./mappe-stile/img/14-v1.jpg", "./mappe-stile/img/14-v2.jpg", "./mappe-stile/img/14-v3.jpg", "./mappe-stile/img/15-spaccato.jpg", "./mappe-stile/img/15-v1.jpg", "./mappe-stile/img/15-v2.jpg", "./mappe-stile/img/15-v3.jpg", "./mappe-stile/index-en.html", "./mappe-stile/index.html", "./touch.png"];
const allowed=new Set(files.map(path=>new URL(path,self.registration.scope).href));
self.addEventListener('install',event=>event.waitUntil((async()=>{
 const cache=await caches.open(cacheName);
 try{await cache.addAll(files.map(path=>new Request(path,{cache:'reload'})));}
 catch(error){await caches.delete(cacheName);throw error;}
 await self.skipWaiting();
})()));
self.addEventListener('activate',event=>event.waitUntil((async()=>{
 for(const key of await caches.keys())if(key.startsWith(prefix)&&key!==cacheName)await caches.delete(key);
 await self.clients.claim();
})()));
self.addEventListener('fetch',event=>{
 if(event.request.method!=='GET'||!allowed.has(event.request.url))return;
 event.respondWith((async()=>{
  const cache=await caches.open(cacheName);
  return await cache.match(event.request)||fetch(event.request);
 })());
});
