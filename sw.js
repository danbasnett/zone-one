const CACHE='zone-one-shell-v05', MAPS='zone-one-maps-v1', SHELL=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('zone-one-shell-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
 if(e.request.method!=='GET')return;
 const url=new URL(e.request.url),scope=new URL(self.registration.scope);
 if(url.origin!==scope.origin||!url.pathname.startsWith(scope.pathname))return;
 if(/^data\/area-\d+\.json$/.test(url.pathname.slice(scope.pathname.length))){
 e.respondWith((async()=>{const cache=await caches.open(MAPS);try{const res=await fetch(e.request);if(res.ok){await cache.put(e.request,res.clone());return res}return await cache.match(e.request)||res}catch(err){const saved=await cache.match(e.request);if(saved)return saved;throw err}})());return;
 }
 if(e.request.mode==='navigate'){e.respondWith(fetch(e.request).catch(()=>caches.match('./index.html')));return;}
 e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)));
});