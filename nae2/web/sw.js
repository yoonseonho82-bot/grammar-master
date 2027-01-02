// 인터넷 없이 쓰기. __로 시작하는 값은 nae2/site.py가 채운다. 같은 주소(origin)에 기존 내신 앱(ns-)과 영어 앱(gm-)이 있으므로 이 앱의 저장소 이름은 n2-로 시작한다
const V='__V__',SHELL=__SHELL__,MEDIA=__MEDIA__,S='n2-shell-'+V,M='n2-media',F='n2-font',ROOT=new URL('./',location).href;
const key=p=>ROOT+p+'?v='+MEDIA[p];
addEventListener('install',e=>e.waitUntil(caches.open(S).then(c=>c.addAll(SHELL.map(p=>new Request(p,{cache:'reload'}))))));
addEventListener('activate',e=>e.waitUntil((async()=>{
  for(const k of await caches.keys())if(k.startsWith('n2-shell-')&&k!==S)await caches.delete(k);
  const c=await caches.open(M),ok=new Set(Object.keys(MEDIA).map(key));for(const r of await c.keys())if(!ok.has(r.url))await c.delete(r);
  await clients.claim()})()));
addEventListener('message',e=>{if(e.data==='skip')skipWaiting()});
const put=(c,k,r)=>c.put(k,r).catch(()=>{});   // 저장 공간이 모자라도 볼 수는 있다
addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET')return;
  if(/^fonts\.(googleapis|gstatic)\.com$/.test(u.host))return e.respondWith((async()=>{const c=await caches.open(F),h=await c.match(q.url);if(h)return h;const r=await fetch(q);if(r.ok)e.waitUntil(put(c,q.url,r.clone()));return r})());
  if(!q.url.startsWith(ROOT)||u.searchParams.has('v'))return;   // ?v=는 화면(pwa.js)이 직접 받아 저장하는 것
  const p=decodeURIComponent((u.origin+u.pathname).slice(ROOT.length))||'index.html';
  if(MEDIA[p])return e.respondWith((async()=>{const c=await caches.open(M),h=await c.match(key(p));if(h)return h;const r=await fetch(key(p));if(r.status===200)e.waitUntil(put(c,key(p),r.clone()));return r})());
  if(SHELL.includes(p))e.respondWith((async()=>await(await caches.open(S)).match(ROOT+p)||fetch(q))())});
