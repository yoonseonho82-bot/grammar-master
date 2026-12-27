/* ---------- 해설강의 ----------
   lec/uNN.json = {d:길이, s:[{t:제목, i:[[종류, 내용, (답이 나오는 줄,) 나타나는 줄]]}], l:[[종류, 말, 장면, 시작, 끝]]} */
const PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>',PAUSE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>';
const SKIP=d=>`<svg viewBox="0 0 24 24" aria-hidden="true"${d<0?' style="transform:scaleX(-1)"':''}><path d="M5 5v14l10-7zM16 5h3v14h-3z"/></svg>`;
const TEACHER=`<svg class="tch" viewBox="0 0 90 120" aria-hidden="true"><path d="M20 34h50v72H20z" fill="#ffd23c"/><path d="M36 34h18v72H36z" fill="#ffe57f"/><path d="M20 34 45 4l25 30z" fill="#f3d3a8"/><path d="M37.500 13 45 4l7.500 9z" fill="#23252d"/><path d="M20 100h50v6H20z" fill="#aeb6c6"/><path d="M20 106h50v5a7 7 0 0 1-7 7H27a7 7 0 0 1-7-7z" fill="#f08a8a"/><g fill="none" stroke="#23252d" stroke-width="2.500"><circle cx="34" cy="56" r="9" fill="#fff"/><circle cx="56" cy="56" r="9" fill="#fff"/><path d="M43 56h4"/></g><g class="eye" fill="#23252d"><circle cx="35" cy="57" r="3.200"/><circle cx="55" cy="57" r="3.200"/></g><ellipse class="mou" cx="45" cy="78" rx="7" ry="6" fill="#8c2430"/><g fill="#f08a8a" opacity=".6"><circle cx="26" cy="70" r="4"/><circle cx="64" cy="70" r="4"/></g></svg>`;
const min=d=>`${Math.max(1,Math.round(d/60))}분`, clk=t=>`${Math.floor(t/60)}:${String(Math.floor(t%60)).padStart(2,'0')}`;
const hand=s=>bold(s).replace(/~~(.+?)~~/g,'<s>$1</s>');
let L=null, wantPlay=false;
const openLec=n=>{wantPlay=true;location.hash==='#lecture-'+n?route():location.hash='lecture-'+n};
function lecSave(end){
  if(!L||!L.n||!L.a)return;const t=L.a.currentTime,o=doc('u'+L.n),was=o.l?.[2]?1:0;if(!end&&(t<3||L.saved===Math.round(t)))return;
  L.saved=Math.round(t);o.l=[Date.now(),end?0:Math.round(t),end?1:was];touch('u'+L.n)}
function lecStop(){if(!L)return;const a=L.a;if(a){if(!a.ended)lecSave();a.pause();a.removeAttribute('src');a.load()}cancelAnimationFrame(L.raf);L=null}

function lectures(){
  nav('lectures');const tot=LEC.reduce((a,b)=>a+b,0),fin=IDX.filter(u=>rec['u'+u.n]?.l?.[2]).length,
   next=IDX.find(u=>{const l=rec['u'+u.n]?.l;return l&&!l[2]&&l[1]})||IDX.find(u=>!rec['u'+u.n]?.l?.[2])||IDX[0];
  show(`<div class="in"><h1>해설강의</h1><p>단원마다 짧은 강의가 하나씩 있습니다. 연필 선생님이 칠판에 쓰면서 쉬운 말로 풀어 줍니다. 모두 ${Math.floor(tot/3600)}시간 ${Math.round(tot%3600/60)}분입니다.${fin?` 지금까지 ${fin}강을 들었습니다.`:''}</p>
  <div class="act"><button class="pri lecgo" id="lgo">${PLAY}<span>${next.n}강 ${esc(next.title)}</span><small>${min(LEC[next.n-1])}</small></button></div>
  ${PARTS.map(p=>{const us=IDX.filter(u=>u.part===p);return`<section class="part"><div><h2>${esc(p)}</h2><p>${us[0].n}~${us[us.length-1].n}강</p></div><div class="units">${us.map(u=>{const l=rec['u'+u.n]?.l,d=LEC[u.n-1];return`<a href="#lecture-${u.n}" data-lec="${u.n}" class="${u===next?'now':l?.[2]?'full':''}"><i>${u.n}</i><span>${esc(u.title)}</span><em>${l?.[2]?'들음':min(d)}</em>${l&&!l[2]&&l[1]?`<span class="bar"><u style="width:${Math.min(100,l[1]/d*100)}%"></u></span>`:''}</a>`}).join('')}</div></section>`}).join('')}</div>`);
  $('#lgo').onclick=()=>openLec(next.n);
  app.querySelectorAll('[data-lec]').forEach(a=>a.onclick=()=>{wantPlay=true})}

const lit=(i,d,big)=>{const[k,v]=i;
  return k==='n'?`<div class="mem"><small>외우는 방법</small><p class="w">${hand(v)}</p></div>`:k==='b'?`<p class="w">${hand(v)}</p>`:k==='m'?`<p class="m">${hand(v)}</p>`
  :k==='x'||k==='o'?`<p class="ox ${k}"><i role="img" aria-label="${k==='x'?'틀린 표현':'맞는 표현'}">${k==='x'?'✕':'○'}</i><span>${hand(v)}</span></p>`
  :k==='s'?`<div class="blk">${v.map(([a,b])=>`<span><b>${hand(a)}</b><small>${hand(b)}</small></span>`).join('')}</div>`
  :k==='t'?`<table><thead><tr>${v[0].map(c=>`<th>${hand(c)}</th>`).join('')}</tr></thead><tbody>${v.slice(1).map(r=>`<tr>${r.map(c=>`<td>${hand(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`
  :`<div class="ck"><small>확인 문제</small><p class="w">${hand(v)}</p><p class="an" data-a="${i[3]}">${hand(i[2])}</p><p class="th"><i></i>잠깐 생각해 보세요</p></div>`};

async function lecture(n){
  nav('lectures');wait();const go=wantPlay;wantPlay=false;lecStop();const me=L={};
  const id='lec/u'+String(n).padStart(2,'0'),d=await load(id);if(L!==me)return;
  const old=rec['u'+n]?.l,from=old&&!old[2]&&old[1]<d.d-8?old[1]:0;
  const a=new Audio(id+'.mp3');a.preload='auto';
  Object.assign(L,{n,d,a,line:-2,sc:-1,raf:0});
  let sp=1;try{sp=+localStorage.getItem(KEY+'-sp')||1}catch{}
  const start=d.s.map((_,i)=>d.l.find(l=>l[2]===i)[3]);
  show(`<div class="lecw"><section class="pl" aria-label="강의 화면">
  <div class="lh"><a href="#unit-${n}">${n}단원</a><h1>${esc(IDX[n-1].title)}</h1></div>
  <div class="bd" id="bd" tabindex="0" aria-label="칠판"></div>
  <div class="cp">${TEACHER}<p id="cp"></p><div class="rp" id="rp"><i></i>따라 말해 보세요</div></div>
  <div class="ct"><input type="range" id="sk" min="0" max="${Math.floor(d.d)}" step="1" value="0" aria-label="강의 위치">
  <div class="cr"><span id="tm"></span><span class="mid"><button id="pv" aria-label="앞의 말 다시 듣기">${SKIP(-1)}</button><button class="pri" id="pp" aria-label="재생">${PLAY}</button><button id="nx" aria-label="다음 말로">${SKIP(1)}</button></span><button class="sec" id="sp"></button></div></div>
  </section><aside class="ls"><h2>강의 차례</h2><ol>${d.s.map((s,i)=>`<li>${s.p?`<h3>${esc(s.p)}</h3>`:''}<button data-s="${i}"><span>${esc(s.t)}</span><small>${clk(start[i])}</small></button></li>`).join('')}</ol>
  <div class="ln"><button class="pri" id="bs">기본 문제 풀기</button><a href="#unit-${n}">단원 설명 읽기</a>${n>1?`<a href="#lecture-${n-1}">이전 강의</a>`:''}${n<60?`<a href="#lecture-${n+1}">다음 강의</a>`:''}</div></aside>
  <details class="sc"><summary>강의 내용 글로 보기</summary>${d.s.map((s,i)=>`<h3>${esc(s.t)}</h3>${d.l.map((l,j)=>l[2]===i?`<p><button data-j="${j}" ${l[0]==='e'?'lang="en" class="en"':''}>${esc(l[1])}</button></p>`:'').join('')}`).join('')}</details>
  <p class="ai">강의 음성은 AI가 읽은 것입니다.</p></div>`);
  const bd=$('#bd'),cp=$('#cp'),pl=app.querySelector('.pl'),sk=$('#sk'),pp=$('#pp');
  const at=t=>{let i=-1;while(i+1<d.l.length&&d.l[i+1][3]<=t+.02)i++;return i};
  let drag=false,pending=from,ended=false;
  function scene(k){
    L.sc=k;const s=d.s[k];bd.innerHTML=`<div class="paper"><h2>${esc(s.t)}</h2>${s.i.map(i=>`<div class="it" data-k="${i[i.length-1]}">${lit(i)}</div>`).join('')}</div>`;bd.scrollTop=0;
    app.querySelectorAll('[data-s]').forEach(b=>+b.dataset.s===k?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'))}
  function paint(t){
    const i=Math.max(0,at(t)),l=d.l[i],on=!a.paused&&!ended;
    if(l[2]!==L.sc){scene(l[2]);L.line=-2}
    if(i!==L.line){const jump=i!==L.line+1&&L.line!==-2;L.line=i;let last=null;
      bd.querySelectorAll('.it').forEach(e=>{const s=+e.dataset.k<=i;if(s&&!e.classList.contains('on'))last=e;e.classList.toggle('on',s);e.classList.toggle('now',!jump&&s&&+e.dataset.k===i)});
      bd.querySelectorAll('.an').forEach(e=>{const s=+e.dataset.a<=i;if(s&&!e.classList.contains('on'))last=e;e.classList.toggle('on',s)});
      if(last)bd.scrollTo({top:last.offsetTop+last.offsetHeight-bd.clientHeight+40,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
      cp.textContent=l[1];cp.lang=l[0]==='e'?'en':'ko';cp.className=l[0]==='e'?'en':'';
      app.querySelectorAll('.sc [aria-current]').forEach(b=>b.removeAttribute('aria-current'));app.querySelector(`[data-j="${i}"]`)?.setAttribute('aria-current','true')}
    const nx=d.l[i+1],think=nx&&nx[0]==='a'&&t>l[4]&&nx[2]===l[2];
    bd.querySelectorAll('.ck').forEach(e=>{const an=+e.querySelector('.an').dataset.a===i+1&&think;e.classList.toggle('thk',!!an);if(an)e.querySelector('.th i').style.width=(1-(t-l[4])/(nx[3]-l[4]))*100+'%'});
    const rp=l[5]&&nx&&t>l[4]&&!ended;pl.classList.toggle('rep',!!rp);if(rp)$('#rp i').style.width=(1-(t-l[4])/(nx[3]-l[4]))*100+'%';
    pl.classList.toggle('talk',on&&t>=l[3]&&t<l[4]);
    if(!drag){sk.value=t;sk.style.setProperty('--p',t/d.d*100+'%');sk.setAttribute('aria-valuetext',clk(t))}
    $('#tm').textContent=clk(t)+' / '+clk(d.d)}
  const now=()=>pending??a.currentTime;
  const loop=()=>{if(L!==me)return;paint(now());if(!a.paused)L.raf=requestAnimationFrame(loop)};
  const seek=t=>{t=Math.max(0,Math.min(t,d.d-.1));ended=false;pl.classList.remove('fin');bd.querySelector('.end')?.remove();if(a.readyState){a.currentTime=t;pending=null}else pending=t;L.line=-2;paint(t)};
  const play=()=>{if(ended)seek(0);if(pending!=null&&a.readyState){a.currentTime=pending;pending=null}
    return a.play().catch(e=>{if(L!==me)return;if(e.name==='NotAllowedError')cp.textContent='가운데 파란 단추를 누르면 강의가 시작됩니다.';else if(e.name!=='AbortError')bad()})};
  const bad=()=>{cp.className='';cp.lang='ko';cp.textContent='음성을 불러오지 못했습니다. 인터넷 연결을 확인하고 재생을 다시 누르세요. 강의 내용은 아래에서 글로도 볼 수 있습니다.';L.err=true};
  const tog=()=>{if(L.err){L.err=false;pending=now()||pending;a.load();L.line=-2}a.paused?play():a.pause()};
  const step=k=>{const t=now(),i=Math.max(0,at(t));let j=i+k;if(k<0&&t-d.l[i][3]>1.5)j=i;if(j<0)j=0;if(j<d.l.length)seek(d.l[j][3])};
  L.tog=tog;L.step=step;
  const state=()=>{const p=!a.paused;pp.innerHTML=p?PAUSE:PLAY;pp.setAttribute('aria-label',p?'멈춤':'재생');pl.classList.toggle('on',p)};
  a.onloadedmetadata=()=>{if(L!==me)return;a.playbackRate=sp;if(pending!=null){a.currentTime=pending;pending=null}};
  a.onplay=()=>{state();cancelAnimationFrame(L.raf);loop()};
  a.onpause=()=>{if(L!==me)return;state();paint(now());if(!a.ended)lecSave()};
  a.onerror=()=>{if(L===me&&a.getAttribute('src'))bad()};
  a.onended=()=>{if(L!==me)return;ended=true;state();lecSave(true);pl.classList.add('fin');
    bd.insertAdjacentHTML('beforeend',`<div class="end"><h2>${n}강을 마쳤습니다</h2><p>바로 문제를 풀면 오래 기억에 남습니다.</p><div class="act"><button class="pri" id="e1">기본 문제 풀기</button>${n<60?'<button class="sec" id="e2">다음 강의</button>':''}<button class="sec" id="e3">다시 보기</button></div></div>`);
    $('#e1').onclick=basic;if($('#e2'))$('#e2').onclick=()=>openLec(n+1);$('#e3').onclick=()=>{seek(0);play()}};
  const basic=async()=>{const u=(await units())[n-1];drill(n,u,1)};
  pp.onclick=tog;$('#pv').onclick=()=>step(-1);$('#nx').onclick=()=>step(1);$('#bs').onclick=basic;
  sk.oninput=()=>{drag=true;seek(+sk.value);sk.style.setProperty('--p',sk.value/d.d*100+'%')};sk.onchange=()=>{drag=false};
  const SP=[1,1.2,1.5,.8],spb=$('#sp'),spt=()=>{spb.textContent=sp+'배속';spb.setAttribute('aria-label',`말하기 속도 ${sp}배, 누르면 바뀜`)};
  spb.onclick=()=>{sp=SP[(SP.indexOf(sp)+1)%4];a.defaultPlaybackRate=a.playbackRate=sp;spt();try{localStorage.setItem(KEY+'-sp',sp)}catch{}};a.defaultPlaybackRate=sp;spt();
  app.querySelectorAll('[data-s]').forEach(b=>b.onclick=()=>{seek(start[b.dataset.s]);play();if(innerWidth<900)top0()});
  app.querySelectorAll('[data-j]').forEach(b=>b.onclick=()=>{seek(d.l[b.dataset.j][3]);play()});
  app.querySelectorAll('.ln a[href^="#lecture"]').forEach(x=>x.onclick=()=>{wantPlay=true});
  if('mediaSession'in navigator)try{navigator.mediaSession.metadata=new MediaMetadata({title:`${n}강 ${IDX[n-1].title}`,artist:'영어 문법 마스터'});navigator.mediaSession.setActionHandler('previoustrack',()=>L===me&&step(-1));navigator.mediaSession.setActionHandler('nexttrack',()=>L===me&&step(1))}catch{}
  paint(from);if(go)play();else cp.textContent=from?'재생을 누르면 멈춘 곳부터 이어집니다.':'재생을 누르면 강의가 시작됩니다.'}
function lecKey(e){
  if(!L?.tog||e.metaKey||e.ctrlKey||e.altKey)return;const g=e.target.tagName;
  if(e.key===' '&&!/BUTTON|INPUT|SUMMARY|A/.test(g)){e.preventDefault();L.tog()}
  if((e.key==='ArrowLeft'||e.key==='ArrowRight')&&g!=='INPUT'){e.preventDefault();L.step(e.key==='ArrowLeft'?-1:1)}}

