// 설치 안내, 새 내용 알림, 강의 모두 저장
(()=>{
const $=s=>document.querySelector(s),K='grammar-master-v1-pwa',ua=navigator.userAgent;
const app=matchMedia('(display-mode:standalone)').matches||navigator.standalone===true;
const ios=/iPhone|iPad|iPod/.test(ua)||/Macintosh/.test(ua)&&navigator.maxTouchPoints>1,inapp=/KAKAOTALK|NAVER\(|Instagram|FBAN|FBAV|Line\//i.test(ua);
let ask=null,off=false;try{off=!!localStorage.getItem(K)}catch{}
const bar=document.createElement('div');bar.id='bar';bar.hidden=true;$('header').after(bar);
function show(t,b,f,x){bar.innerHTML='<span></span><button class="pri"></button><button class="cl">닫기</button>';bar.querySelector('span').textContent=t;const g=bar.querySelector('.pri');if(b){g.textContent=b;g.onclick=f}else g.remove();bar.querySelector('.cl').onclick=()=>{bar.hidden=true;if(x)try{localStorage.setItem(K,'1')}catch{}};bar.hidden=false}
const how=()=>inapp?"여기서는 설치할 수 없습니다. 메뉴에서 '다른 브라우저로 열기'를 누른 뒤 설치하세요.":ios?"아래나 위의 공유 단추를 누르고 '홈 화면에 추가'를 고르면 앱처럼 쓸 수 있습니다.":"브라우저 메뉴에서 '앱 설치' 또는 '홈 화면에 추가'를 고르면 앱처럼 쓸 수 있습니다.";
const install=async()=>{if(ask){const a=ask;ask=null;a.prompt();const r=await a.userChoice.catch(()=>null);if(r?.outcome==='accepted')bar.hidden=true}else show(how())};
addEventListener('beforeinstallprompt',e=>{e.preventDefault();ask=e;if(!off&&!app)show('앱으로 설치하면 홈 화면에서 바로 열 수 있습니다.','설치',install,true)});
addEventListener('appinstalled',()=>{bar.hidden=true;$('#pi')?.remove()});
if(!app&&!off&&(ios||inapp))show(how(),null,null,true);
const box=document.createElement('div');box.id='pwa';$('#size').after(box);
box.innerHTML=(app?'':'<button id="pi">앱으로 설치하기</button>')+'<button id="pa" hidden></button><p id="pm" role="status"></p>';if($('#pi'))$('#pi').onclick=install;
const pa=$('#pa'),pm=$('#pm');
if(!('serviceWorker'in navigator))return;
async function state(){const m=await(await fetch('media.json')).json(),c=await caches.open('gm-media'),have=new Set((await c.keys()).map(r=>r.url)),root=new URL('./',location.href.split('#')[0]).href;
  const need=Object.keys(m).filter(p=>!have.has(root+p+'?v='+m[p][0]));return{need,mb:Math.max(1,Math.round(need.reduce((s,p)=>s+m[p][1],0)/1048576))}}
async function label(){try{const{need,mb}=await state();pa.hidden=!need.length;pa.textContent=`강의와 음성 모두 저장 (약 ${mb}MB)`;if(!need.length)pm.textContent='강의와 음성이 모두 저장되어 인터넷 없이도 쓸 수 있습니다.'}catch{}}
let stop=null;
pa.onclick=async()=>{if(stop){stop();return}
  let halt=false,done=0,bad=0;stop=()=>{halt=true};const{need}=await state();pa.textContent='저장 멈추기';navigator.storage?.persist?.().catch(()=>{});
  const tick=()=>{pm.textContent=`저장하는 중입니다. ${need.length}개 가운데 ${done}개`};tick();
  try{const T=await Promise.all(['units.json','book.json','exams.json','appendix.json'].map(f=>fetch(f).then(r=>r.text()))),ch=[...new Set(T.join('')+document.body.textContent)].join('');await Promise.all(['400 16px Andika','700 16px Andika','400 16px "Gothic A1"','600 16px "Gothic A1"','800 16px "Gothic A1"','700 16px Gaegu','16px Jua','16px "Patrick Hand"'].map(f=>document.fonts.load(f,ch).catch(()=>{})))}catch{}
  const q=[...need];await Promise.all([1,2,3].map(async()=>{while(q.length&&!halt){try{const r=await fetch(q.shift());if(!r.ok)throw 0;await r.arrayBuffer();done++}catch{bad++;if(bad>5)halt=true}tick()}}));
  await new Promise(r=>setTimeout(r,500));stop=null;await label();if(!pa.hidden)pm.textContent=bad?'저장하지 못한 것이 있습니다. 인터넷 연결과 남은 저장 공간을 확인하고 다시 누르세요.':'저장을 멈췄습니다. 다시 누르면 이어서 저장합니다.'};
let turn=false;const had=!!navigator.serviceWorker.controller;
navigator.serviceWorker.addEventListener('controllerchange',()=>{if(turn)location.reload();else if(!had)label()});
const fresh=w=>show('새 내용이 있습니다.','지금 바꾸기',()=>{turn=true;w.postMessage('skip')});
navigator.serviceWorker.register('sw.js').then(r=>{if(r.waiting&&had)fresh(r.waiting);r.addEventListener('updatefound',()=>{const w=r.installing;w?.addEventListener('statechange',()=>{if(w.state==='installed'&&navigator.serviceWorker.controller)fresh(w)})});
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)r.update().catch(()=>{})})}).catch(()=>{});
if(had)label()})();
