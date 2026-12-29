{
const $=s=>document.querySelector(s), app=$('#app');
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
// 원고 기호: **굵게**, [밑줄], ___ 빈칸
const bold=s=>esc(s).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>');
const mark=s=>bold(s).replace(/\[([^\]]+)\]/g,'<u>$1</u>').replace(/_{3,}/g,'<span class="bl" role="img" aria-label="빈칸"></span>');
const CIR='①②③④⑤', LV=['','기본','응용','실전','서술형·도전'], TOTAL=IDX.reduce((s,u)=>s+u.c,0);
const PARTS=BOOK.map((b,i)=>`${i+1}권 ${b.t.replace(/^\d권 /,'')}`);
/* 단원(CUR, 72개)과 자료(IDX)는 다르다. 단원 하나에 자료가 하나나 둘 들어 있고, 없으면 '준비 중'이다.
   학습 기록과 음성 파일은 자료 번호(n)로, 화면과 주소는 단원 번호(N)로 쓴다. */
const N_=n=>IDX[n-1].u, U_=N=>CUR[N-1], adr=n=>N_(n)+(IDX[n-1].p>1?'-'+IDX[n-1].p:''), lecN=n=>IDX[n-1].p?IDX[n-1].p+'강':'강의';
const ORD=CUR.flatMap(u=>u.m), READY=CUR.filter(u=>u.m.length), near=(n,k)=>ORD[ORD.indexOf(n)+k];
const sum=(a,f)=>a.reduce((s,x)=>s+f(x),0);

/* ---------- 학습 기록 ----------
   rec[문서] = {q:{문항번호:[상태,시각]}, runs:[{t,score,sec,p}], z:초기화 시각}
   rec[문서].l = [시각, 들은 위치(초), 끝까지 들었으면 1]
   상태 1 맞힘, -2 틀림, -1 틀린 뒤 한 번 맞힘 */
const KEY='grammar-master-v1';
let rec={}, ses=null;
try{rec=JSON.parse(localStorage.getItem(KEY))||{};ses=JSON.parse(localStorage.getItem(KEY+'-s'))}catch{}
const keep=()=>{try{localStorage.setItem(KEY,JSON.stringify(rec));localStorage.setItem(KEY+'-s',JSON.stringify(ses))}catch{}};
const doc=id=>rec[id]||(rec[id]={q:{}});
function merge(a,b){
  const z=Math.max(a?.z||0,b?.z||0),q={},runs={};
  for(const d of[a,b])if(d){
    for(const k in d.q||{}){const v=d.q[k];if(v[1]>z&&(!q[k]||v[1]>q[k][1]))q[k]=v}
    for(const r of d.runs||[])if(r.t>z)runs[r.t]=r}
  const o={q};if(z)o.z=z;
  const l=[a?.l,b?.l].filter(x=>x&&x[0]>z).sort((x,y)=>y[0]-x[0]);if(l.length)o.l=[l[0][0],l[0][1],l.some(x=>x[2])?1:0];
  const rs=Object.values(runs).sort((x,y)=>y.t-x.t).slice(0,10);if(rs.length)o.runs=rs;
  return o}
let col=null, dirty=new Set(), busy=false, timer=0;
const sync=t=>{$('#sync').textContent=t};
const touch=id=>{dirty.add(id);keep();clearTimeout(timer);timer=setTimeout(flush,1200)};
async function flush(){
  if(!col||busy)return;busy=true;let ok=true;
  for(const id of[...dirty]){dirty.delete(id);
    try{await col.doc(id).set(JSON.parse(JSON.stringify(doc(id))));sync('학습 기록이 내 계정에 저장되었습니다.')}
    catch{dirty.add(id);sync('저장하지 못한 기록이 있습니다. 이 기기에는 남아 있고 자동으로 다시 저장합니다.');ok=false;break}}
  busy=false;if(dirty.size){clearTimeout(timer);timer=setTimeout(flush,ok?1200:20000)}}
const limit=(p,ms)=>Promise.race([p,new Promise((_,no)=>setTimeout(()=>no(Error('시간 초과')),ms))]);
async function connect(){
  try{
    const[db,user]=await Promise.all([claude.use('db'),claude.use('user')]);if(!db||!user)return;
    const c=db.collection('data/users/'+await user.id());
    const snap=await limit(c.get(),10000);
    if(snap.metadata?.fromCache)throw Error('임시 사본');
    const seen=new Set();
    for(const d of snap.docs){const v=d.data();seen.add(d.id);const m=merge(rec[d.id],v);rec[d.id]=m;if(JSON.stringify(m.q)!==JSON.stringify(v.q||{})||(m.runs||[]).length!==(v.runs||[]).length||String(m.l)!==String(v.l))dirty.add(d.id)}
    for(const id in rec)if(!seen.has(id)&&(Object.keys(rec[id].q).length||rec[id].runs||rec[id].l))dirty.add(id);
    col=c;keep();sync('학습 기록이 내 계정에 저장되어 다른 기기에서도 이어집니다.');
    if(dirty.size)flush();
    if(!view.startsWith('quiz')&&!view.startsWith('lecture-')&&!busyInput())route()
  }catch{sync('계정에 연결하지 못해 학습 기록을 이 기기에만 저장합니다.')}}
const busyInput=()=>/INPUT|TEXTAREA/.test(document.activeElement?.tagName);

const got=n=>Object.values(rec['u'+n]?.q||{}).filter(v=>v[0]===1).length;
const wrongs=()=>{const w=[];for(const id in rec)for(const k in rec[id].q)if(rec[id].q[k][0]<0)w.push([id,+k,rec[id].q[k]]);return w.sort((a,b)=>b[2][1]-a[2][1])};
function note(id,k,ok,cleared,a){
  const q=doc(id).q,old=q[k]?.[0];
  const v=ok?(cleared||!(old<0)?1:old===-2?-1:1):-2,w=v===-2?a:v===-1?q[k][2]:null;q[k]=[v,Date.now()];if(w!=null&&w!=='')q[k].push(w);touch(id);stamp()}
// 고른 번호나 쓴 글을 한 값으로
const flat=(q,a)=>Array.isArray(a)?a.map(i=>q.w[i]).join(' '):a??null;

/* ---------- 자료 ---------- */
const cache={};
function load(name,size){
  return cache[name]||(cache[name]=(async()=>{
    const r=await fetch(name+'.json');if(!r.ok)throw Error(r.status);
    const rd=r.body.getReader(),a=[];let n=0;
    for(;;){const{done,value}=await rd.read();if(done)break;a.push(value);n+=value.length;const e=$('#load');if(e)e.textContent=`교재를 불러오는 중입니다. ${Math.round(n/1024)}KB`}
    return JSON.parse(await new Blob(a).text())})().catch(e=>{delete cache[name];throw e}))}
const units=()=>load('units'), exams=()=>load('exams');
async function item(id,k){return id[0]==='u'?(await units())[id.slice(1)-1].qs[k]:(await exams()).find(e=>e.id===id).qs[k]}

/* ---------- 읽어 주기 ---------- */
// say.json = {문장:[묶음, 시작, 끝]}, say/NN.mp3 = 묶음 음성
const EAR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9v6h4l5 5V4L7 9z"/><path d="M15.500 8.500a5 5 0 0 1 0 7M18 6a8.500 8.500 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';
const sayT=(b,t)=>{(b.querySelector('span')||b).textContent=t};
let SAY={}, sayN=0;const SA=new Audio(), clips={};
const sayBtn=t=>SAY[t=t.replace(/\*\*/g,'')]?`<button class="say" data-t="${esc(t)}" aria-label="${esc(t)} 듣기">${EAR}<span>듣기</span></button>`:'';
const clip=n=>clips[n]||(clips[n]=fetch(`say/${String(n).padStart(2,'0')}.mp3`).then(async r=>{if(!r.ok)throw Error(r.status);return URL.createObjectURL(new Blob([await r.arrayBuffer()],{type:'audio/mpeg'}))}).catch(e=>{delete clips[n];throw e}));
function hush(){sayN++;SA.pause();document.querySelectorAll('.say.on').forEach(b=>{b.classList.remove('on');sayT(b,'듣기')})}
app.addEventListener('click',async e=>{const b=e.target.closest('.say');if(!b)return;
  const was=b.classList.contains('on');hush();if(was)return;
  const me=sayN,[n,from,to]=SAY[b.dataset.t];b.classList.add('on');sayT(b,'멈춤');
  try{
    if(SA.dataset.n!==String(n)){SA.src=MUTE;SA.dataset.n='';SA.play().catch(()=>{});const u=await clip(n);if(me!==sayN)return;
      SA.src=u;SA.dataset.n=n;await new Promise((y,x)=>{SA.onloadedmetadata=y;SA.onerror=()=>x(Error('음성 오류'))})}
    if(me!==sayN)return;SA.currentTime=from;await SA.play();
    const end=()=>{if(me!==sayN)return;SA.currentTime>=to||SA.ended?hush():setTimeout(end,40)};end()
  }catch{if(me===sayN){hush();sayT(b,'다시 듣기')}}});

/* ---------- 채점 ---------- */
function norm(s){
  s=s.toLowerCase().replace(/[‘’`´]/g,"'").replace(/[“”"]/g,'').replace(/[.,!?;:]/g,' ');
  return s.replace(/\bcannot\b/g,'can not').replace(/\bcan't\b/g,'can not').replace(/\bwon't\b/g,'will not').replace(/\b(\w+)n't\b/g,'$1 not')
   .replace(/\b(i)'m\b/g,'$1 am').replace(/'re\b/g,' are').replace(/'ll\b/g,' will').replace(/'ve\b/g,' have').replace(/\blet's\b/g,'let us')
   .replace(/\b(he|she|it|that|there|here|what|where|who|how|when)'s\b/g,'$1 is').replace(/\s+/g,' ').trim()}
const right=(q,a)=>q.t==='c'?a!=null&&a===q.a:!!a&&q.a.some(x=>norm(x)===norm(Array.isArray(a)?a.map(i=>q.w[i]).join(' '):a));
const said=(q,a)=>a==null||a===''||a.length===0?'답하지 않음':q.t==='c'?pick(q,a):Array.isArray(a)?a.map(i=>q.w[i]).join(' '):a;
const answer=q=>q.t==='c'?pick(q,q.a):q.a.join(' / ');

/* ---------- 이어 풀기 ----------
   연습을 시작할 때 풀던 시험이 있으면 ses.held에 넣어 두고, 시험 화면에서 다시 꺼낸다 */
const openExam=()=>ses?.exam&&!ses.done?ses:ses?.held||null;
const resume=()=>{
  const x=openExam();
  if(x)return`<p class="key res"><span>${esc(x.title)}${x.end>Date.now()?'를 풀던 중입니다. 시간이 계속 가고 있습니다.':'의 시간이 끝났습니다.'}</span><button class="pri" data-res="x">${x.end>Date.now()?'이어서 풀기':'채점 결과 보기'}</button></p>`;
  if(ses&&!ses.done&&!ses.exam&&(ses.ok.length||ses.ans.some(has)))return`<p class="key res"><span>${esc(ses.title)}: ${ses.list.length}문항 중 ${ses.ok.filter(v=>v!=null).length}문항까지 풀었습니다.</span><button class="pri" data-res="p">이어서 풀기</button></p>`;
  return''};
app.addEventListener('click',e=>{const b=e.target.closest('[data-res]');if(!b)return;if(b.dataset.res==='x')ses=openExam();keep();location.hash='quiz'});
const unitOf=(id,q)=>id[0]==='u'?+id.slice(1):q.u;
const toUnit=n=>`<a class="lk" href="#unit-${adr(n)}">${N_(n)}단원 교재 보기</a>`;

/* ---------- 화면 ---------- */
let view='';
function nav(v,focus=false){document.body.classList.toggle('fo',focus);document.body.classList.toggle('set',v==='settings');
  document.querySelectorAll('[data-v]').forEach(a=>{const on=a.dataset.v===v;a.classList.toggle('on',on);on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')});
  const w=wrongs().length,b=$('#wn0');b.textContent=w>99?'99+':w;b.hidden=!w}
const show=h=>{app.innerHTML=h};
const top0=()=>scrollTo(0,0);
const fail=()=>{show(`<div class="in"><h1>교재를 불러오지 못했습니다</h1><p>인터넷 연결을 확인한 뒤 다시 시도하세요.</p><button class="pri" id="again">다시 시도</button></div>`);$('#again').onclick=route};
const wait=()=>show('<div class="in"><h1 id="load">교재를 불러오는 중입니다.</h1></div>');

document.body.insertAdjacentHTML('afterbegin',DEFS);$('.name').insertAdjacentHTML('afterbegin',owl('face'));
const PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>',PAUSE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>';
const SKIP=d=>`<svg viewBox="0 0 24 24" aria-hidden="true"${d<0?' style="transform:scaleX(-1)"':''}><path d="M5 5v14l10-7zM16 5h3v14h-3z"/></svg>`;
const TEACHER=owl('point','tch');
/* 다음에 할 일: 가장 최근에 공부한 단원에서 강의 → 기본 → 응용 → 실전 → 서술형 차례로 고른다 */
const span=(n,l)=>[(l-1)*10,Math.min(l*10,IDX[n-1].c)];
const tried=(n,l)=>{const q=rec['u'+n]?.q||{},[a,b]=span(n,l);let k=0;for(let i=a;i<b;i++)if(q[i])k++;return k};
const heard=n=>!!rec['u'+n]?.l?.[2];
const openLv=n=>[1,2,3,4].find(l=>{const[a,b]=span(n,l);return b>a&&tried(n,l)<b-a})||0;
const fin=n=>!openLv(n)||got(n)>=IDX[n-1].c*.8;
const last=n=>{const d=rec['u'+n];return d?Math.max(d.l?.[0]||0,...Object.values(d.q).map(v=>v[1])):0};
function nextUnit(){let m=0,t=0;for(const n of ORD){const x=last(n);if(x>t){t=x;m=n}}
  if(m&&!fin(m))return m;const k=ORD.indexOf(m);return ORD.slice(k+1).find(n=>!fin(n))||ORD.find(n=>!fin(n))||ORD.at(-1)}
// 단원 전체로 본 진도
const gotU=N=>sum(U_(N).m,got),cntU=N=>sum(U_(N).m,n=>IDX[n-1].c),heardU=N=>U_(N).m.filter(heard).length,minU=N=>min(sum(U_(N).m,n=>LEC[n-1])),doneU=N=>U_(N).m.length>0&&U_(N).m.every(n=>fin(n)&&heard(n));
function todo(n){const l=rec['u'+n]?.l,k=openLv(n);
  if(!l?.[2]&&k<2&&k)return{lec:1,t:l?.[1]>3?`${clk(l[1])}부터 이어 보기`:lecN(n)+' 보기'};
  return k?{l:k,t:`${LV[k]} 문제 풀기`}:{t:'문제 다시 풀기'}}
const NEXT='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 5 7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const OK='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.500 4.500 4.500L19 7.500" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>';
// 강의 표지: 칠판 앞에 선 부엉이 선생님
const cover=(n,t)=>`<button class="cv" id="cv">${owl('point','tch')}<span class="grb"><small>${N_(n)}단원${IDX[n-1].p?' '+lecN(n):''}</small><b>${esc(IDX[n-1].title)}</b><span class="pill">${PLAY}${esc(t)}</span></span></button>`;
// 공부한 날: 새 기록은 rec.day에 남기고, 그 전 날짜는 남아 있는 기록에서 찾는다
const dkey=t=>{const d=new Date(t);return d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate()};
const stamp=()=>{const k=dkey(Date.now()),q=doc('day').q;if(!q[k]){q[k]=[1,Date.now()];touch('day')}};
const days=()=>{const s=new Set;for(const id in rec){const d=rec[id];if(id==='day'){for(const k in d.q)s.add(+k);continue}for(const k in d.q||{})s.add(dkey(d.q[k][1]));if(d.l?.[0])s.add(dkey(d.l[0]));for(const r of d.runs||[])s.add(dkey(r.t))}return s};
const shift=n=>{const d=new Date;d.setHours(12,0,0,0);d.setDate(d.getDate()+n);return d.getTime()};
function week(){const s=days(),w=(new Date().getDay()+6)%7;let run=0,i=s.has(dkey(shift(0)))?0:-1;while(s.has(dkey(shift(i)))){run++;i--}
  const on=[...'월화수목금토일'].map((t,k)=>[t,s.has(dkey(shift(k-w))),k-w]);return{on,run,cnt:on.filter(x=>x[1]).length}}
// 단원 진도: 강의 하나와 문제 단계들
const steps=N=>U_(N).m.flatMap(n=>{const a=[heard(n)];for(let l=1;l<5;l++){const[x,y]=span(n,l);if(y>x)a.push(tried(n,l)>=y-x)}return a});
const prog=N=>{const a=steps(N);return pct(a.filter(Boolean).length,a.length)};
const ring=p=>`<span class="ring" style="--p:${p}"><b>${p}%</b></span>`;
const HUE=['#c96a00','#1267ee','#8a45dd','#0c8562','#d0305f','#0a7d9f'],hue=n=>`--h:${HUE[(n-1)%6]}`;
const band=(k,t,s,p,x='')=>`<div class="band">${scene('',1)}<div class="in"><div class="bt"><h1>${TILE[k]||''}${t}</h1><p>${s}</p>${x}</div>${owl(p)}</div></div>`;
const uRow=u=>{const N=u.n;
  if(!u.m.length)return`<a class="ur soon" href="#unit-${N}" data-u="${N}"><i>${N}</i><b>${esc(u.title)}</b>${NEXT}<small><span>준비 중</span></small></a>`;
  const g=gotU(N),c=cntU(N),h=heardU(N),k=u.m.length,l=rec['u'+u.m[0]]?.l,done=doneU(N),any=g||h||u.m.some(n=>last(n)),p=prog(N);
  return`<a class="ur ${done?'done':''}" href="#lecture-${N}" data-u="${N}" style="${hue(N)}"><i>${done?OK:N}</i><b>${esc(u.title)}</b>${NEXT}<small><span class="${h===k?'g':''}">강의 ${h===k?'들음':h?`${k}개 중 ${h}개 들음`:l?.[1]>3?clk(l[1])+' / '+clk(LEC[u.m[0]-1]):(k>1?k+'개 ':'')+minU(N)}</span><span class="${g===c?'g':''}">문제 ${any?g+' / '+c:c+'개'}</span></small><span class="bar" role="img" aria-label="진도 ${p}%"><u style="width:${p}%"></u></span></a>`};
const pct=(a,b)=>Math.round(a/b*100);
let cpart=null;
function home(){
  nav('home');
  const right=IDX.reduce((s,u)=>s+got(u.n),0),hn=IDX.filter(u=>heard(u.n)).length,dn=CUR.filter(u=>doneU(u.n)).length,w=wrongs().length,n=nextUnit(),N=N_(n),u=U_(N),d=todo(n),dx=rec.dx?.runs?.length,fresh=!right&&!hn&&!w&&!rec['u'+n]?.l;
  const st=steps(N),ok=st.filter(Boolean).length,W=week(),ex=[...EX].flatMap(e=>(rec[e.id]?.runs||[])).sort((a,b)=>b.t-a.t)[0];
  show(`<div class="hero">${scene()}<div class="in"><div class="ht"><h1>${fresh?'안녕하세요!<br>같이 시작해요':W.on.find(x=>!x[2])[1]?'오늘도 공부했네요!<br>참 잘했어요':'안녕하세요!<br>오늘도 공부해요'}</h1><p>${fresh?'강의를 보고, 교재로 확인하고, 문제를 풀면 한 단원이 끝나요.':'하루에 조금씩, 꾸준히 하면 만점이 가까워져요.'}</p></div>
  ${owl('wave','big')}
  <section class="tdy" aria-label="오늘의 학습"><h2>오늘의 학습</h2><div class="tr">${ring(pct(ok,st.length))}<p><b>${N}. ${esc(u.title)}</b><small>${st.length}단계 중 ${ok}단계를 마쳤어요</small></p></div>
  <button class="pri" id="go">${d.lec?PLAY:''}${esc(d.t)}${d.lec?'':NEXT}</button>
  <nav class="st" aria-label="${N}단원에서 할 일"><a href="#lecture-${adr(n)}" class="${heard(n)?'ok':''}">${heard(n)?OK:''}${lecN(n)}<small>${heard(n)?'':min(LEC[n-1])}</small></a><a href="#unit-${adr(n)}">교재</a><a href="#test-${N}" class="${gotU(N)===cntU(N)?'ok':''}">${gotU(N)===cntU(N)?OK:''}문제<small>${gotU(N)} / ${cntU(N)}</small></a></nav></section></div></div>
  <div class="in hm">${resume()}
  <div class="duo"><section class="cd wk"><div class="hd"><h2>이번 주 공부</h2><span>${W.run>1?`${W.run}일 연속 공부 중`:W.cnt?`${W.cnt}일 공부했어요`:'첫 도장을 찍어 보세요'}</span></div><ol>${W.on.map(([t,v,k])=>`<li class="${v?'on':''} ${k?'':'td'}"><i>${v?OK:''}</i><span>${k?t:'오늘'}</span><em class="vh">${v?'공부함':k>0?'':'쉼'}</em></li>`).join('')}</ol></section>
  <nav class="cd tl" aria-label="바로 가기">${[['units','강의실',`${dn} / 72단원 마침`],['review','오답노트',w?`복습할 문제 ${w}개`:'틀린 문제 없음'],['exams','시험',ex?`최근 ${ex.score}점`:'진단, 모의고사'],['tables','암기표','동사, 숙어']].map(([k,t,s])=>`<a href="#${k}">${TILE[k]}<b>${t}</b><small>${s}</small></a>`).join('')}</nav></div>
  ${dx||right||hn||w?'':`<a class="dxb" href="#exams"><span><b>어디서부터 할지 모르겠나요?</b><small>진단평가 30문항으로 시작할 곳을 찾아 줍니다.</small></span>${NEXT}</a>`}
  <section><h2>다음 단원</h2><div class="ul">${(u=>u.length?u:READY.slice(-3))(READY.filter(u=>u.n>N).slice(0,3)).map(uRow).join('')}</div></section>
  <section class="cd"><div class="hd"><h2>전체 과정</h2><span>맞힌 문제 ${right.toLocaleString()} / ${TOTAL.toLocaleString()}</span></div><div class="pl0">${PARTS.map((p,i)=>{const us=CUR.filter(u=>u.b===i),k=sum(us,u=>gotU(u.n)),c=sum(us,u=>cntU(u.n));return`<a href="#units" data-p="${i}" style="${hue(i+1)}"><b>${esc(p)}<em>${us[0].n}~${us.at(-1).n}단원, ${esc(BOOK[i].w)}</em></b><small>${pct(k,c)}%</small><span class="bar"><u style="width:${k/c*100}%"></u></span></a>`}).join('')}</div></section></div>`);
  $('#go').onclick=()=>d.lec?openLec(n):d.l?units().then(X=>drill(n,X[n-1],d.l)).catch(fail):location.hash='test-'+N;
  app.querySelectorAll('[data-p]').forEach(a=>a.onclick=()=>{cpart=+a.dataset.p})}

function course(){
  nav('units');const n=N_(nextUnit());cpart??=U_(n).b;
  show(`${band('units','강의실','강의를 보고, 교재로 확인하고, 문제로 마무리해요.','point')}<div class="in cs"><div class="find"><input id="find" type="search" placeholder="단원 찾기: 현재완료, that, 비교급" aria-label="단원 찾기" autocomplete="off"></div>
  <div class="chs" role="group" aria-label="과정 고르기">${PARTS.map((p,i)=>`<button data-p="${i}">${esc(p)}</button>`).join('')}</div><div id="list"></div></div>`);
  const list=()=>{const f=$('#find').value.trim().toLowerCase();
    app.querySelectorAll('.chs button').forEach(b=>{const on=!f&&+b.dataset.p===cpart;b.setAttribute('aria-pressed',on);if(on)b.parentNode.scrollLeft=b.offsetLeft-60});
    const us=CUR.filter(u=>f?(u.n+' '+u.title+' '+(u.d||'')+' '+u.m.map(n=>IDX[n-1].title+' '+IDX[n-1].k).join(' ')).toLowerCase().includes(f):u.b===cpart),k=sum(us,u=>gotU(u.n)),c=sum(us,u=>cntU(u.n)),h=us.filter(u=>doneU(u.n)).length,x=us.filter(u=>!u.m.length).length,B=BOOK[cpart];
    $('#list').innerHTML=(f?`<p class="cp1" role="status">${us.length?`${us.length}개 단원을 찾았습니다.`:'맞는 단원이 없습니다. 다른 낱말로 찾아보세요.'}</p>`:`<p class="cp1"><b>${us[0].n}~${us.at(-1).n}단원, ${esc(B.w)}</b> ${esc(B.d)}<br>${us.length}단원 중 ${h}단원 마침, 문제 ${c.toLocaleString()}개 중 ${k.toLocaleString()}개 맞힘${x?`, 준비 중인 단원 ${x}개`:''}</p>`)+`<div class="ul">${us.map(uRow).join('')}</div>`;
    $('#list').querySelector(`[data-u="${n}"]`)?.classList.add('now')};
  list();$('#find').oninput=list;app.querySelectorAll('.chs button').forEach(b=>b.onclick=()=>{cpart=+b.dataset.p;$('#find').value='';list()})}

/* 단원 하나 = 위에 붙어 있는 제목과 [강의 | 교재 | 문제] 탭 */
const BACK=NEXT.replace('<svg','<svg style="transform:scaleX(-1)"');
function cls(N,tab,n){const u=U_(N),k=gotU(N),c=cntU(N);cpart=u.b;
  const T=[...u.m.map(m=>['lecture','lecture-'+adr(m),lecN(m),heard(m)?OK:min(LEC[m-1]),m===n]),['unit','unit-'+N,'교재','',1],['test','test-'+N,'문제',k===c?OK:`${k} / ${c}`,1]];
  return`<div class="ch"><div class="in"><a class="bk" href="#units" aria-label="강의실로 돌아가기">${BACK}</a><h1>${N}. ${esc(u.title)}</h1><nav aria-label="${N}단원" class="${T.length>3?'t4':''}">${T.map(([h,a,t,x,me])=>`<a href="#${a}" data-tab="${h}" ${h===tab&&me?'aria-current="page"':''}>${t}${x?`<small>${x}</small>`:''}</a>`).join('')}</nav></div></div>`}
// 탭끼리는 방문 기록을 쌓지 않는다. 뒤로 가기를 누르면 바로 목록으로 간다
app.addEventListener('click',e=>{const a=e.target.closest('[data-tab]');if(!a||e.metaKey||e.ctrlKey)return;e.preventDefault();if(location.hash!==a.getAttribute('href'))location.replace(a.getAttribute('href'))});
const around=(N,h)=>{const g=(k,t)=>{const u=CUR[N-1+k];return u?`<a href="#${u.m.length?h:'unit'}-${u.n}"><small>${t}${u.m.length?'':' (준비 중)'}</small>${u.n}. ${esc(u.title)}</a>`:'<span></span>'};return`<nav class="pn" aria-label="다른 단원">${g(-1,'이전 단원')}${g(1,'다음 단원')}</nav>`};
// 아직 자료가 없는 단원: 무엇을 배울지와, 지금 볼 수 있는 가까운 단원을 알려 준다
function soon(N){const u=U_(N);nav('units',true);cpart=u.b;
  show(`<div class="ch one"><div class="in"><a class="bk" href="#units" aria-label="강의실로 돌아가기">${BACK}</a><h1>${N}. ${esc(u.title)}</h1></div></div><div class="in sn"><div class="cd">${owl('paper')}<div><h2>아직 준비 중인 단원이에요</h2><p>${esc(u.d)}</p></div></div>
  ${u.see.length?`<h2 class="h2">이 내용을 조금 다룬 단원</h2><div class="ul">${u.see.map(x=>uRow(U_(x))).join('')}</div>`:''}${around(N,'lecture')}</div>`)}

// '-es'가 줄 끝에서 '-'와 'es'로 갈라지지 않게 한다
const nb=t=>bold(t).replace(/(^|[\s(>\/])-(?=[a-z])/g,'$1-\u2060');
const table=(r,c='')=>`<div class="scroll"><table class="${c}"><thead><tr>${r[0].map(x=>`<th>${bold(x)}</th>`).join('')}</tr></thead><tbody>${r.slice(1).map(a=>`<tr>${a.map(x=>`<td>${nb(x).replace(/\/(?!strong)/g,'/<wbr>')}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
async function unit(N,part){
  nav('units',true);wait();const v=view,X=await units();if(view!==v)return;const M=U_(N).m,toc=[];
  let ul=false,h='',cn=0;
  for(const n of M){const u=X[n-1];h+=(M.length>1?`<div class="ptt" id="pt${IDX[n-1].p}"><small>${lecN(n)} 내용</small><b>${esc(IDX[n-1].title)}</b></div>`:'')+`<p class="goal">${bold(u.goal)}</p>`;if(M.length>1)toc.push(`<b>${lecN(n)}. ${esc(IDX[n-1].title)}</b>`);
  for(const b of u.body){if(b[0]==='h')toc.push(`<button data-h="${toc.filter(x=>x[1]==='b'&&x[2]==='u').length}">${nb(b[1])}</button>`);
    if(b[0]==='b'&&!ul){h+='<ul>';ul=true}if(b[0]!=='b'&&ul){h+='</ul>';ul=false}
    h+=b[0]==='h'?`<h2>${nb(b[1])}</h2>`:b[0]==='p'?`<p>${nb(b[1])}</p>`:b[0]==='b'?`<li>${nb(b[1])}</li>`
     :b[0]==='x'?`<div class="ex"><b lang="en">${bold(b[1])}</b><span>${bold(b[2])}</span>${sayBtn(b[1])}</div>`
     :b[0]==='i'?`<figure class="art">${ART[b[1]]}</figure>`:b[0]==='r'?`<div class="cut"><div>${b[1].map((e,i)=>`<q><span><b lang="en">${bold(e)}</b><small>${bold(b[2][i])}</small></span>${i<b[1].length-1?'<i>/</i></q>':'</q>'}`).join('')}</div><p>${bold(b[3])}</p>${sayBtn(b[1].join(' '))}</div>`
     :b[0]==='t'?table(b[1]):b[0]==='m'?`<p class="memo"><strong>외우는 방법</strong>${nb(b[1])}</p>`:b[0]==='c'?`<details class="chk"><summary><small>바로 확인 ${++cn}</small><span>${nb(b[1])}</span><em></em></summary><p><b>${nb(b[2])}</b> ${nb(b[3])}</p></details>`:b[0]==='n'?`<p class="note"><strong>주의</strong> ${nb(b[1])}</p>`:`<p class="key">${nb(b[1])}</p>`}
  if(ul)h+='</ul>';ul=false}
  show(`${cls(N,'unit')}<div class="in bk2"><article class="lesson">${h}<div class="fwd"><p>여기까지 읽었으면 문제로 확인해 보세요.</p><a class="pri" href="#test-${N}" data-tab="test">문제 풀러 가기${NEXT}</a></div>${around(N,'unit')}</article><nav class="toc" aria-label="교재 차례"><h2>교재 차례</h2>${toc.join('')}</nav></div>`);
  app.querySelectorAll('[data-h]').forEach(b=>b.onclick=()=>app.querySelectorAll('.lesson h2')[b.dataset.h].scrollIntoView());if(part>1)$('#pt'+part)?.scrollIntoView();tocNow()}
// 지금 읽는 곳을 차례에 표시한다
function tocNow(){const t=app.querySelector('.toc');if(!t||!t.offsetParent)return;let k=0;app.querySelectorAll('.lesson h2').forEach((h,i)=>{if(h.getBoundingClientRect().top<180)k=i});
  t.querySelectorAll('button').forEach((b,i)=>{if(i!==k)b.removeAttribute('aria-current');else if(!b.hasAttribute('aria-current')){b.setAttribute('aria-current','true');inView(t,b)}})}
addEventListener('scroll',tocNow,{passive:true});
const inView=(box,e)=>{if(box.scrollHeight<=box.clientHeight)return;const a=box.getBoundingClientRect(),r=e.getBoundingClientRect();if(r.top<a.top+30||r.bottom>a.bottom-60)box.scrollTop+=r.top-a.top-a.height/3};
async function test(N){
  nav('units',true);wait();const v=view,X=await units();if(view!==v)return;const M=U_(N).m,cur=M.find(openLv);
  const lv=(n,l)=>X[n-1].qs.map((q,i)=>q.l===l?i:-1).filter(i=>i>=0),g=(n,l)=>lv(n,l).filter(i=>rec['u'+n]?.q[i]?.[0]===1).length,bad=M.flatMap(n=>Object.entries(rec['u'+n]?.q||{}).filter(x=>x[1][0]<0).map(x=>['u'+n,+x[0]]));
  show(`${cls(N,'test')}<div class="in tv">${resume()}<h2>한 단계씩 풀어 보세요</h2>
  ${M.map(n=>`${M.length>1?`<h3 class="pth">${lecN(n)}. ${esc(IDX[n-1].title)}</h3>`:''}<div class="lv">${[1,2,3,4].filter(l=>lv(n,l).length).map(l=>{const c=lv(n,l).length,t=tried(n,l),k=g(n,l);return`<button data-n="${n}" data-l="${l}" class="${n===cur&&l===openLv(n)?'now':t===c?'done':''}"><i>${t===c&&k===c?OK:l}</i><span><b>${LV[l]} ${c}문항</b><small>${['','개념을 바로 확인합니다.','비슷한 것을 구별합니다.','직접 쓰고 배열합니다.','시험처럼 쓰고, 한 단계 어려운 문제에 도전합니다.'][l]}</small>${t?`<small class="g">${c}문항 중 ${k}문항 맞힘</small>`:''}</span><em>${t===c?'다시 풀기':t?'이어서 풀기':'풀기'}${NEXT}</em></button>`}).join('')}</div>`).join('')}
  ${bad.length?`<p class="act"><button class="sec" id="ub">이 단원에서 틀린 ${bad.length}문항만 다시 풀기</button></p>`:''}${around(N,'test')}</div>`);
  if($('#ub'))$('#ub').onclick=()=>start({title:`${N}단원 틀린 문제`,back:'test-'+N,review:true,list:bad});
  document.querySelectorAll('[data-l]').forEach(b=>b.onclick=()=>drill(+b.dataset.n,X[b.dataset.n-1],+b.dataset.l))}
const ttl=(n,l)=>`${N_(n)}단원 ${IDX[n-1].p?lecN(n)+' ':''}${LV[l]}`;
const drill=(n,u,l)=>start({title:ttl(n,l),back:'test-'+N_(n),n,l,list:u.qs.map((q,i)=>q.l===l?i:-1).filter(i=>i>=0).map(i=>['u'+n,i])});
// 번호가 바뀌기 전에 풀다 만 문제도 새 단원 번호로 보여 준다
for(const s of[ses,ses?.held])if(s&&!s.exam){if(s.n&&IDX[s.n-1]){s.back='test-'+N_(s.n);if(!s.review)s.title=ttl(s.n,s.l)}else if(/^test-/.test(s.back)&&s.list?.[0]?.[0][0]==='u'){const N=N_(+s.list[0][0].slice(1));s.back='test-'+N;s.title=N+'단원 틀린 문제'}}

/* ---------- 해설강의 ----------
   lec/uNN.json = {d:길이, s:[{t:제목, i:[[종류, 내용, (답이 나오는 줄,) 나타나는 줄]]}], l:[[종류, 말, 장면, 시작, 끝]]} */
const min=d=>`${Math.max(1,Math.round(d/60))}분`, clk=t=>`${Math.floor(t/60)}:${String(Math.floor(t%60)).padStart(2,'0')}`;
const hand=s=>bold(s).replace(/~~(.+?)~~/g,'<s>$1</s>');
let L=null, wantPlay=false;
// 재생기는 하나만 쓴다. 누른 순간 소리 없는 음성을 한 번 틀어 두면 아이폰에서도 자료를 받은 뒤 바로 재생된다.
const AU=new Audio(), MUTE='data:audio/wav;base64,UklGRiwAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQgAAAAAAAAAAAAAAA==';
const wake=()=>{wantPlay=true;if(!L)AU.src=MUTE;AU.play().catch(()=>{})};
const openLec=n=>{lecStop();wake();{const h='lecture-'+adr(n);location.hash==='#'+h?route():location.hash=h}};
function lecSave(end){
  if(!L||!L.n||!L.ready)return;const t=L.a.currentTime,o=doc('u'+L.n),was=o.l?.[2]?1:0;if(!end&&(t<3||L.saved===Math.round(t)))return;
  L.saved=Math.round(t);o.l=[Date.now(),end?0:Math.round(t),end?1:was];touch('u'+L.n);stamp()}
function lecStop(){if(!L)return;const a=L.a;if(a){for(const k of['loadedmetadata','play','pause','error','ended'])a['on'+k]=null;if(L.ready&&!a.ended)lecSave();a.pause();if(L.url)URL.revokeObjectURL(L.url)}cancelAnimationFrame(L.raf);L=null}

const lit=(i,d,big)=>{const[k,v]=i;
  return k==='n'?`<div class="mem"><small>외우는 방법</small><p class="w">${hand(v)}</p></div>`:k==='b'?`<p class="w">${hand(v)}</p>`:k==='m'?`<p class="m">${hand(v)}</p>`
  :k==='x'||k==='o'?`<p class="ox ${k}"><i role="img" aria-label="${k==='x'?'틀린 표현':'맞는 표현'}">${k==='x'?'✕':'○'}</i><span>${hand(v)}</span></p>`
  :k==='p'?`<figure class="art">${ART[v]}</figure>`:k==='s'?`<div class="blk">${v.map(([a,b])=>`<span><b>${hand(a)}</b><small>${hand(b)}</small></span>`).join('')}</div>`
  :k==='t'?`<table><thead><tr>${v[0].map(c=>`<th>${hand(c)}</th>`).join('')}</tr></thead><tbody>${v.slice(1).map((r,j)=>`<tr data-r="${i[2][j+1]}">${r.map(c=>`<td>${hand(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`
  :`<div class="ck"><small>확인 문제</small><p class="w">${hand(v)}</p><p class="an" data-a="${i[3]}">${hand(i[2])}</p><p class="th"><i></i>잠깐 생각해 보세요</p></div>`};

async function lecture(n){
  nav('units',true);wait();const go=wantPlay;wantPlay=false;const me=L={};
  const id='lec/u'+String(n).padStart(2,'0'),d=await load(id);if(L!==me)return;
  const old=rec['u'+n]?.l,from=old&&!old[2]&&old[1]<d.d-8?old[1]:0;
  const a=AU;a.pause();
  Object.assign(L,{n,d,a,line:-2,sc:-1,raf:0});
  let sp=1;try{sp=+localStorage.getItem(KEY+'-sp')||1}catch{}
  const start=d.s.map((_,i)=>d.l.find(l=>l[2]===i)[3]);
  show(`${cls(N_(n),'lecture',n)}<div class="lecw"><section class="pl" aria-label="강의 화면">
  <div class="bd" id="bd" tabindex="0" aria-label="칠판"></div>${go?'':cover(n,from?`${clk(from)}부터 이어 보기`:heard(n)?'다시 보기':'강의 시작')}
  <div class="cp">${TEACHER}<p id="cp"></p><div class="rp" id="rp"><i></i>따라 말해 보세요</div></div>
  <div class="ct"><input type="range" id="sk" min="0" max="${Math.floor(d.d)}" step="1" value="0" aria-label="강의 위치">
  <div class="cr"><span id="tm"></span><span class="mid"><button id="pv" aria-label="앞의 말 다시 듣기">${SKIP(-1)}</button><button class="pri" id="pp" aria-label="재생">${PLAY}</button><button id="nx" aria-label="다음 말로">${SKIP(1)}</button></span><button class="sec" id="sp"></button></div></div>
  </section><aside class="ls"><h2>강의 차례</h2><ol>${d.s.map((s,i)=>`<li>${s.p?`<h3>${esc(s.p)}</h3>`:''}<button data-s="${i}"><span>${esc(s.t)}</span><small>${clk(start[i])}</small></button></li>`).join('')}</ol>
  <div class="ln">${near(n,-1)?`<a href="#lecture-${adr(near(n,-1))}">이전 강의</a>`:''}${near(n,1)?`<a href="#lecture-${adr(near(n,1))}">다음 강의</a>`:''}</div></aside>
  <details class="sc"><summary>강의 내용 글로 보기</summary>${d.s.map((s,i)=>`<h3>${esc(s.t)}</h3>${d.l.map((l,j)=>l[2]===i?`<p><button data-j="${j}" ${l[0]==='e'?'lang="en" class="en"':''}>${esc(l[1])}</button></p>`:'').join('')}`).join('')}</details>
  <p class="ai">강의 음성은 AI가 읽은 것입니다.</p></div>`);
  const bd=$('#bd'),cp=$('#cp'),pl=app.querySelector('.pl'),sk=$('#sk'),pp=$('#pp');
  const at=t=>{let i=-1;while(i+1<d.l.length&&d.l[i+1][3]<=t+.02)i++;return i};
  let drag=false,pending=from,ended=false;
  function scene(k){
    L.sc=k;const s=d.s[k];bd.innerHTML=`<div class="paper"><h2>${esc(s.t)}</h2>${s.i.map(i=>`<div class="it" data-k="${i[i.length-1]}">${lit(i)}</div>`).join('')}</div>`;bd.scrollTop=0;
    app.querySelectorAll('[data-s]').forEach(b=>{if(+b.dataset.s!==k)return b.removeAttribute('aria-current');b.setAttribute('aria-current','true');inView(app.querySelector('.ls'),b)})}
  function paint(t){
    const i=Math.max(0,at(t)),l=d.l[i],on=!a.paused&&!ended;
    if(l[2]!==L.sc){scene(l[2]);L.line=-2}
    if(i!==L.line){const jump=i!==L.line+1&&L.line!==-2;L.line=i;let last=null;const fresh=e=>{if(!last||e.getBoundingClientRect().bottom>last.getBoundingClientRect().bottom)last=e};
      bd.querySelectorAll('.it').forEach(e=>{const s=+e.dataset.k<=i;const f=s&&!e.classList.contains('on');e.classList.toggle('on',s);if(f)fresh(e);e.classList.toggle('now',!jump&&s&&+e.dataset.k===i)});
      bd.querySelectorAll('.an').forEach(e=>{const s=+e.dataset.a<=i;const f=s&&!e.classList.contains('on');e.classList.toggle('on',s);if(f)fresh(e)});
      bd.querySelectorAll('[data-r]').forEach(e=>{const s=+e.dataset.r<=i;const f=s&&!e.classList.contains('on');e.classList.toggle('on',s);if(f)fresh(e)});
      if(last)bd.scrollTo({top:last.getBoundingClientRect().bottom-bd.getBoundingClientRect().top+bd.scrollTop-bd.clientHeight+40,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
      cp.textContent=l[1];cp.lang=l[0]==='e'?'en':'ko';cp.className=l[0]==='e'?'en':'';
      app.querySelectorAll('.sc [aria-current]').forEach(b=>b.removeAttribute('aria-current'));app.querySelector(`[data-j="${i}"]`)?.setAttribute('aria-current','true')}
    const nx=d.l[i+1],think=nx&&nx[0]==='a'&&t>l[4]&&nx[2]===l[2];
    bd.querySelectorAll('.ck').forEach(e=>{const an=+e.querySelector('.an').dataset.a===i+1&&think;e.classList.toggle('thk',!!an);if(an)e.querySelector('.th i').style.width=(1-(t-l[4])/(nx[3]-l[4]))*100+'%'});
    if(on&&cp.scrollHeight>cp.clientHeight)cp.scrollTop=(cp.scrollHeight-cp.clientHeight)*Math.max(0,Math.min(1,((t-l[3])/(l[4]-l[3])-.45)*2.2));
    const rp=l[5]&&nx&&t>l[4]&&!ended;pl.classList.toggle('rep',!!rp);if(rp)$('#rp i').style.width=(1-(t-l[4])/(nx[3]-l[4]))*100+'%';
    pl.classList.toggle('talk',on&&t>=l[3]&&t<l[4]);
    if(!drag){sk.value=t;sk.style.setProperty('--p',t/d.d*100+'%');sk.setAttribute('aria-valuetext',clk(t))}
    $('#tm').textContent=clk(t)+' / '+clk(d.d)}
  const now=()=>pending??(L.ready?a.currentTime:0);
  const loop=()=>{if(L!==me)return;paint(now());if(!a.paused)L.raf=requestAnimationFrame(loop)};
  const seek=t=>{bare();t=Math.max(0,Math.min(t,d.d-.1));ended=false;pl.classList.remove('fin');bd.querySelector('.end')?.remove();if((L.ready&&a.readyState)){a.currentTime=t;pending=null}else pending=t;L.line=-2;paint(t)};
  const fetchA=async()=>{L.err=false;try{const q=await fetch(id+'.mp3');if(!q.ok)throw Error(q.status);const f=new Blob([await q.arrayBuffer()],{type:'audio/mpeg'});if(L!==me)return;pending??=0;a.src=L.url=URL.createObjectURL(f);L.ready=true;a.playbackRate=sp;if(L.want){L.want=false;L.line=-2;paint(pending);play()}}catch{if(L===me)bad()}};
  const bare=()=>$('#cv')?.remove();
  const play=()=>{bare();if(ended)seek(0);if(!L.ready){L.want=true;cp.className='';cp.lang='ko';cp.textContent='음성을 불러오는 중입니다.';if(L.err)fetchA();return}if(pending!=null&&(L.ready&&a.readyState)){a.currentTime=pending;pending=null}
    return a.play().catch(e=>{if(L!==me)return;if(e.name==='NotAllowedError')cp.textContent='가운데 파란 단추를 누르면 강의가 시작됩니다.';else if(e.name!=='AbortError')bad()})};
  const bad=()=>{cp.className='';cp.lang='ko';cp.textContent='음성을 불러오지 못했습니다. 인터넷 연결을 확인하고 재생을 다시 누르세요. 강의 내용은 아래에서 글로도 볼 수 있습니다.';L.err=true};
  const tog=()=>{if(L.err&&L.ready){pending=now();URL.revokeObjectURL(L.url);L.ready=false}a.paused?play():a.pause()};
  const step=k=>{const t=now(),i=Math.max(0,at(t));let j=i+k;if(k<0&&t-d.l[i][3]>1.5)j=i;if(j<0)j=0;if(j<d.l.length)seek(d.l[j][3])};
  L.tog=tog;L.step=step;
  const state=()=>{const p=!a.paused;pp.innerHTML=p?PAUSE:PLAY;pp.setAttribute('aria-label',p?'멈춤':'재생');pl.classList.toggle('on',p)};
  a.onloadedmetadata=()=>{if(L!==me)return;a.playbackRate=sp;if(pending!=null){a.currentTime=pending;pending=null}};
  a.onplay=()=>{if(!L.ready)return;L.line=-2;state();cancelAnimationFrame(L.raf);loop()};
  a.onpause=()=>{if(L!==me||!L.ready)return;state();paint(now());if(!a.ended)lecSave()};
  a.onerror=()=>{if(L===me&&L.ready)bad()};
  a.onended=()=>{if(L!==me||!L.ready)return;ended=true;state();lecSave(true);pl.classList.add('fin');
    bd.insertAdjacentHTML('beforeend',`<div class="end">${owl('cheer')}<h2>${N_(n)}단원 ${IDX[n-1].p?lecN(n)+'를':'강의를'} 마쳤습니다</h2><p>바로 문제를 풀면 오래 기억에 남습니다.</p><div class="act"><button class="pri" id="e1">기본 문제 풀기</button>${near(n,1)?'<button class="sec" id="e2">다음 강의</button>':''}<button class="sec" id="e3">다시 보기</button></div></div>`);
    $('#e1').onclick=basic;if($('#e2'))$('#e2').onclick=()=>openLec(near(n,1));$('#e3').onclick=()=>{seek(0);play()}};
  const basic=async()=>{const u=(await units())[n-1];drill(n,u,1)};
  pp.onclick=tog;$('#pv').onclick=()=>step(-1);$('#nx').onclick=()=>step(1);if($('#cv'))$('#cv').onclick=()=>play();
  sk.oninput=()=>{drag=true;seek(+sk.value);sk.style.setProperty('--p',sk.value/d.d*100+'%')};sk.onchange=()=>{drag=false};
  const SP=[1,1.2,1.5,.8],spb=$('#sp'),spt=()=>{spb.textContent=sp+'배속';spb.setAttribute('aria-label',`말하기 속도 ${sp}배, 누르면 바뀜`)};
  spb.onclick=()=>{sp=SP[(SP.indexOf(sp)+1)%4];a.defaultPlaybackRate=a.playbackRate=sp;spt();try{localStorage.setItem(KEY+'-sp',sp)}catch{}};a.defaultPlaybackRate=sp;spt();
  app.querySelectorAll('[data-s]').forEach(b=>b.onclick=()=>{seek(start[b.dataset.s]);play();if(innerWidth<900)top0()});
  app.querySelectorAll('[data-j]').forEach(b=>b.onclick=()=>{seek(d.l[b.dataset.j][3]);play()});
  app.querySelectorAll('.ln a[href^="#lecture"]').forEach(x=>x.onclick=()=>{lecStop();wake()});
  if('mediaSession'in navigator)try{navigator.mediaSession.metadata=new MediaMetadata({title:`${N_(n)}단원 ${IDX[n-1].title}`,artist:'영어 문법 마스터'});navigator.mediaSession.setActionHandler('previoustrack',()=>L===me&&step(-1));navigator.mediaSession.setActionHandler('nexttrack',()=>L===me&&step(1))}catch{}
  paint(from);fetchA();if(go)play();else cp.textContent=from?'멈춘 곳부터 이어서 볼 수 있습니다.':'재생을 누르면 강의가 시작됩니다.'}
function lecKey(e){
  if(!L?.tog||e.metaKey||e.ctrlKey||e.altKey)return;const g=e.target.tagName;
  if(e.key===' '&&!/BUTTON|INPUT|SUMMARY|A/.test(g)){e.preventDefault();L.tog()}
  if((e.key==='ArrowLeft'||e.key==='ArrowRight')&&!/INPUT|TEXTAREA/.test(g)){e.preventDefault();L.step(e.key==='ArrowLeft'?-1:1)}}



/* ---------- 문제 풀이 ----------
   ses={title,back,list:[[문서,번호]],i,ans:[],ok:[],exam,end,t0,done,review} */
function start(o){const x=o.exam?null:openExam();ses={i:0,ans:[],ok:[],...o};if(x)ses.held=x;keep();location.hash==='#quiz'?route():location.hash='quiz'}
let tick=0;
async function quiz(){
  nav('',true);clearInterval(tick);
  if(!ses){location.replace('#home');return}
  if(!app.querySelector('.quiz'))wait();
  const s=ses,qs=await Promise.all(s.list.map(([a,b])=>item(a,b)));if(view!=='quiz'||ses!==s)return;
  if(s.done)return result(s,qs);
  const q=qs[s.i],n=qs.length,graded=!s.exam&&s.ok[s.i]!=null,long=q.q.includes('\n');
  let a=s.ans[s.i];
  const body=q.t==='c'?`<div class="o">${q.o.map((o,i)=>`<button data-i="${i}" ${graded?'disabled':''} class="${graded?(i===q.a?'ok':i===a?'no':''):i===a?'pick':''}"><i>${CIR[i]}</i><span>${CIR.includes(o)?'번 밑줄':mark(o)}</span>${graded&&i===q.a?'<small>정답</small>':graded&&i===a?'<small>내 답</small>':''}</button>`).join('')}</div>`
   :q.t==='w'?`<input class="type" id="ans" lang="en" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="답을 영어로 쓰세요" aria-label="답" ${graded?'disabled':''}>`
   :`<div class="tray" aria-label="내가 만든 문장"></div><div class="chips"></div>${graded?'':'<button class="sec clr" id="clr">모두 빼기</button>'}`;
  show(`<div class="in quiz qw"><aside class="hi"><p>${s.exam?'차분하게,<br>아는 것부터!':graded?s.ok[s.i]?'정답이에요!':'괜찮아요,<br>다시 배우면 돼요':'화이팅!<br>할 수 있어요'}</p>${owl(graded&&!s.ok[s.i]?'paper':'cheer')}</aside><div class="qm"><div class="qh"><span>${esc(s.title)}</span>${s.exam?`<span class="clock" role="timer"></span>`:''}<button class="sec" id="quit">${s.exam?'나가기':'그만하기'}</button></div>
  <div class="track"><i style="width:${(s.i+(graded?1:0))/n*100}%"></i></div>
  <div class="qh"><span>${s.i+1} / ${n}${s.exam?'':q.t==='o'?' · 단어를 눌러 문장을 만드세요':''}</span></div>
  <div class="q ${long?'long':''}">${mark(q.q)}</div>${s.exam&&q.t==='o'?'<p>단어를 눌러 문장을 만드세요.</p>':''}${body}<div id="fb" aria-live="polite"></div>
  <div class="act" id="act"></div>${s.exam?`<div class="pal">${qs.map((_,i)=>`<button data-j="${i}" class="${has(s.ans[i])?'did':''} ${i===s.i?'cur':''}" aria-label="${i+1}번${has(s.ans[i])?' 답함':''}">${i+1}</button>`).join('')}</div><button class="sec" id="end">제출하기</button><div id="ask"></div>`:''}</div></div>`);
  const set=v=>{s.ans[s.i]=v;keep()};
  const go=i=>{hush();s.i=i;keep();quiz().then(top0)};
  const grade=v=>{set(v);const ok=right(q,v);s.ok[s.i]=ok;note(...s.list[s.i],ok,false,flat(q,v));keep();quiz()};
  if(q.t==='c')app.querySelectorAll('.o button').forEach(b=>b.onclick=()=>{const i=+b.dataset.i;if(s.exam){set(i);quiz()}else grade(i)});
  if(q.t==='w'){const e=$('#ans');e.value=a||'';if(!graded&&matchMedia('(hover:hover)').matches)e.focus();e.oninput=()=>{set(e.value);const b=$('#chk');if(b)b.disabled=!e.value.trim()}}
  if(q.t==='o'){a=a||[];const cap=(w,i)=>i?w:w[0].toUpperCase()+w.slice(1);
    const draw=()=>{app.querySelector('.tray').innerHTML=a.map((k,i)=>`<button data-k="${i}" ${graded?'disabled':''} aria-label="${esc(q.w[k])} 빼기">${esc(cap(q.w[k],i))}</button>`).join('');
      app.querySelector('.chips').innerHTML=graded?'':q.w.map((w,i)=>`<button data-w="${i}" ${a.includes(i)?'disabled':''}>${esc(w)}</button>`).join('');const b=$('#chk');if(b)b.disabled=a.length<q.w.length;if($('#clr'))$('#clr').disabled=!a.length};
    if($('#clr'))$('#clr').onclick=()=>{a=[];set(a);draw()};
    app.querySelector('.quiz').onclick=e=>{const w=e.target.closest('[data-w]'),k=e.target.closest('[data-k]');if(graded||!(w||k))return;a=w?[...a,+w.dataset.w]:a.filter((_,i)=>i!==+k.dataset.k);set(a);draw()};
    draw()}
  const act=$('#act');$('#quit').onclick=()=>{location.hash=s.back};
  if(s.exam){
    act.innerHTML=`<button class="sec" id="pv" ${s.i?'':'disabled'}>이전 문제</button><button class="pri" id="nx">${s.i<n-1?'다음 문제':'제출하기'}</button>`;
    $('#pv').onclick=()=>go(s.i-1);$('#nx').onclick=()=>s.i<n-1?go(s.i+1):ask();$('#end').onclick=ask;
    app.querySelectorAll('[data-j]').forEach(b=>b.onclick=()=>go(+b.dataset.j));
    function ask(){const m=qs.filter((_,i)=>!has(s.ans[i])).length;$('#ask').innerHTML=`<div class="fb"><p>${m?`아직 답하지 않은 문제가 ${m}개 있습니다.`:'모든 문제에 답했습니다.'} 제출하면 답을 고칠 수 없습니다.</p><button class="pri" id="yes">채점하기</button> <button class="sec" id="noo">계속 풀기</button></div>`;$('#yes').onclick=()=>finish(s,qs);$('#noo').onclick=()=>{$('#ask').innerHTML=''};$('#ask').scrollIntoView({block:'center'})}
    const clock=()=>{const l=Math.max(0,Math.round((s.end-Date.now())/1000)),c=app.querySelector('.clock');if(!c||view!=='quiz')return clearInterval(tick);c.textContent=`남은 시간 ${Math.floor(l/60)}:${String(l%60).padStart(2,'0')}`;c.classList.toggle('low',l<300);if(!l){clearInterval(tick);finish(s,qs)}};
    clock();tick=setInterval(clock,1000)
  }else{
    if(graded){const ok=s.ok[s.i];
      $('#fb').innerHTML=`<div class="fb ${ok?'':'x'}"><h3>${owl('face')}${ok?'맞았습니다':'틀렸습니다'}</h3>${q.t!=='c'?`<p><b lang="en">${esc(answer(q))}</b></p>`:''}<p>${bold(q.e)}</p>${!ok&&q.t!=='c'&&has(s.ans[s.i])?'<button class="sec" id="mine">내 답도 맞는 문장이면 정답으로 처리</button>':''}${q.t==='o'?sayBtn(q.a[0]):''}${ok?'':`<p>${toUnit(unitOf(s.list[s.i][0],q))}</p>`}</div>`;
      if($('#mine'))$('#mine').onclick=()=>{s.ok[s.i]=true;note(...s.list[s.i],true,!s.review);keep();quiz()};
      act.innerHTML=`<button class="pri" id="nx">${s.i<n-1?'다음 문제':'결과 보기'}</button>`;
      $('#nx').onclick=()=>{if(s.i<n-1)go(s.i+1);else{s.done=true;keep();quiz().then(top0)}};$('#nx').focus({preventScroll:true});$('#nx').scrollIntoView({block:'nearest'})
    }else if(q.t==='c'){act.innerHTML='<button class="sec" id="idk">모르겠어요</button><span class="tip">키보드 숫자 키로도 고를 수 있습니다. 다음 문제는 Enter입니다.</span>';$('#idk').onclick=()=>grade(null)
    }else{act.innerHTML='<button class="pri" id="chk">채점하기</button><button class="sec" id="idk">모르겠어요</button>';
      $('#chk').disabled=q.t==='w'?!(s.ans[s.i]||'').trim():(a||[]).length<q.w.length;$('#chk').onclick=()=>grade(s.ans[s.i]);$('#idk').onclick=()=>grade(null)}
  }}
const pick=(q,i)=>CIR[i]===q.o[i]?q.o[i]:`${CIR[i]} ${q.o[i]}`;
const has=a=>a!=null&&a!==''&&a.length!==0;
function finish(s,qs){
  if(s.done)return;clearInterval(tick);s.done=true;s.ok=qs.map((q,i)=>right(q,s.ans[i]));
  s.sec=Math.round((Math.min(Date.now(),s.end)-s.t0)/1000);s.rt=Date.now();
  s.list.forEach(([id,k],i)=>note(id,k,s.ok[i],false,flat(qs[i],s.ans[i])));saveRun(s,qs);quiz().then(top0)}
function saveRun(s,qs){const p={};qs.forEach((q,i)=>{const k=partOf(q.u);p[k]=p[k]||[0,0];p[k][1]++;if(s.ok[i])p[k][0]++});
  const d=doc(s.exam);d.runs=[{t:s.rt,score:s.ok.filter(Boolean).length,sec:s.sec,p},...(d.runs||[]).filter(r=>r.t!==s.rt)].slice(0,10);touch(s.exam)}
const dxWeak=(s,qs)=>{const by={};qs.forEach((q,i)=>{const b=by[partOf(q.u)]??=[0,0];b[1]++;if(s.ok[i])b[0]++});return+(Object.keys(by).find(k=>by[k][0]/by[k][1]<.8)??-1)};
const partOf=n=>U_(N_(n)).b;
const mmss=x=>`${Math.floor(x/60)}분 ${x%60}초`;
function result(s,qs){
  const n=qs.length,g=s.ok.filter(Boolean).length;let extra='';
  if(s.exam){
    const by={};qs.forEach((q,i)=>{const k=partOf(q.u);by[k]=by[k]||[0,0];by[k][1]++;if(s.ok[i])by[k][0]++});
    const us=[...new Set(qs.filter((_,i)=>!s.ok[i]).map(q=>N_(q.u)))].sort((a,b)=>a-b);
    const weak=Object.keys(by).map(Number).find(k=>by[k][0]/by[k][1]<.8);
    extra=`<p>걸린 시간 ${mmss(s.sec)}</p>${s.exam==='dx'?`<p class="key">${weak==null?'기초가 탄탄합니다. 4권 수능과 서술형부터 시작하세요.':`${esc(PARTS[weak])}부터 시작하세요.`}</p>`:''}
    ${Object.keys(by).map(k=>`<div class="pb"><b>${esc(PARTS[k])}</b><span><i style="width:${by[k][0]/by[k][1]*100}%"></i></span><em style="font-style:normal">${by[k][0]} / ${by[k][1]}</em></div>`).join('')}
    ${us.length?`<h2 style="margin-top:28px;font-size:22px">다시 볼 단원</h2><div class="units">${us.map(u=>`<a href="#unit-${u}"><i>${u}</i><span>${esc(U_(u).title)}</span><em></em></a>`).join('')}</div>`:''}`}
  const full=!s.exam&&s.n&&(!s.review||g===n),pass=g/n>=.7,nx=s.exam==='dx'?(k=>READY.find(u=>u.b===(k<0?3:k)).m[0])(dxWeak(s,qs)):0;
  const nt=full&&near(s.n,1);const fwd=nx?`${N_(nx)}단원으로 가기`:full?(s.l<(s.n&&IDX[s.n-1].c>30?4:3)?`${LV[s.l+1]} ${s.l===3?IDX[s.n-1].c-30:10}문항 풀기`:nt?N_(nt)===N_(s.n)?`이어서 ${lecN(nt)} 보기`:`다음 ${N_(nt)}단원으로 가기`:''):'',re=g<n&&!s.exam;
  const gd=g/n>=.7;
  show(`<div class="in quiz"><div class="cd rs ${gd?'gd':''}">${gd?CONF:''}<p>${esc(s.title)}</p>${gd?CUP:owl('paper')}<h1>${g===n?'만점이에요!':gd?'훌륭해요!':'끝까지 풀었어요!'}</h1><p class="score">${g}<small> / ${n}</small></p><dl><div><dt>맞힌 문제</dt><dd class="g">${g}</dd></div><div><dt>틀린 문제</dt><dd class="r">${n-g}</dd></div><div><dt>정답률</dt><dd>${pct(g,n)}%</dd></div></dl></div>${extra}
  ${full&&!pass?`<p class="key">7문항보다 적게 맞혔습니다. 강의나 교재를 한 번 더 보고 다시 풀면 훨씬 쉬워집니다.</p>`:''}<div class="act">${fwd?`<button class="${pass||nx?'pri':'sec'}" id="fw">${fwd}</button>`:''}${re?`<button class="${fwd&&pass?'sec':'pri'}" id="re">틀린 문제 다시 풀기</button>`:''}<button class="${fwd||re?'sec':'pri'}" id="bk">${/^(unit|test)/.test(s.back)?'단원으로 돌아가기':s.back==='review'?'오답노트로 돌아가기':'시험 목록으로 돌아가기'}</button></div>
  ${g<n?`<h2 style="margin:34px 0 12px;font-size:22px">틀린 문제</h2>${qs.map((q,i)=>s.ok[i]?'':card(q,s.ans[i],i,s.exam?i+1+'. ':'',s.exam&&q.t!=='c'&&has(s.ans[i]),s.n&&!s.review?0:unitOf(s.list[i][0],q))).join('')}`:''}</div>`);
  $('#bk').onclick=()=>{location.hash=s.back};
  if($('#fw'))$('#fw').onclick=async()=>{if(nx||s.l===(s.n&&IDX[s.n-1].c>30?4:3))location.hash='lecture-'+adr(nx||nt);else drill(s.n,(await units())[s.n-1],s.l+1)};
  if($('#re'))$('#re').onclick=()=>start({title:s.title.replace(/ 다시$/,'')+' 다시',back:s.back,review:true,n:s.n,l:s.l,list:s.list.filter((_,i)=>!s.ok[i])});
  app.querySelectorAll('[data-fix]').forEach(b=>b.onclick=()=>{const i=+b.dataset.fix;s.ok[i]=true;note(...s.list[i],true,true);saveRun(s,qs);keep();const y=scrollY;result(s,qs);scrollTo(0,y)})}
const CONF=`<svg class="cf" aria-hidden="true">${Array.from({length:30},(_,i)=>`<rect x="${i%2?70+i*37%29:i*41%28+1}%" y="${i*53%88+2}%" width="${7+i%3*3}" height="${11+i%4*2}" rx="2" fill="${['#ffc52e','#3d8bff','#35c79c','#ff7a7a','#a672f0'][i%5]}" style="transform-box:fill-box;transform-origin:center;rotate:${i*41%180}deg"/>`).join('')}</svg>`;
const card=(q,a,i,no,fix,un)=>`<div class="rev"><div class="q ${q.q.includes('\n')?'long':''}">${no}${mark(q.q)}</div>${vs(q,a)}<p class="why">${bold(q.e)}</p>${fix?`<button class="sec" data-fix="${i}">내 답도 맞는 문장이면 정답으로 처리</button>`:''}${un?`<p>${toUnit(un)}</p>`:''}</div>`;
// 내 답과 정답을 나란히
const vs=(q,a)=>`<div class="vs">${a!==undefined?`<p class="x"><b>내 답</b><span>${mark(said(q,a))}</span></p>`:''}<p class="o1"><b>정답</b><span>${mark(answer(q))}</span></p></div>`;
// 오답노트의 문항: 보기까지 보여 주고 정답은 눌러야 나온다
const quizCard=(q,un,once,a)=>`<div class="rev cd"><div class="q ${q.q.includes('\n')?'long':''}">${mark(q.q)}</div>${q.t==='c'&&!CIR.includes(q.o[0])?`<ol class="ops">${q.o.map((o,i)=>`<li><i>${CIR[i]}</i><span>${mark(o)}</span></li>`).join('')}</ol>`:q.t==='o'?`<p class="ops">${esc(q.w.join(' / '))}</p>`:''}
  <details><summary>정답과 해설 보기</summary>${vs(q,a)}<p class="why">${bold(q.e)}</p><p>${toUnit(un)}</p></details>${once?'<p class="once">한 번 맞혔습니다. 한 번 더 맞히면 지워집니다.</p>':''}</div>`;

async function review(){
  nav('review');const w=wrongs();
  if(!w.length)return show(`${band('review','오답노트','틀린 문제를 다시 풀어 내 것으로 만들어요.','paper')}<div class="in"><p>아직 틀린 문제가 없습니다. 문제를 풀다가 틀리면 여기에 모입니다. 다시 풀어 두 번 맞히면 지워집니다.</p><p><a href="#units">강의실로 가기</a></p></div>`);
  if(!app.querySelector('.rv'))wait();const by={};
  const qs=await Promise.all(w.slice(0,40).map(x=>item(x[0],x[1])));if(view!=='review')return;
  w.forEach(x=>{const k=x[0][0]==='u'?x[0]:'x';(by[k]=by[k]||[]).push(x)});
  const nm=id=>id[0]==='u'?(n=>`${N_(n)}. ${U_(N_(n)).title}${IDX[n-1].p?` (${lecN(n)})`:''}`)(+id.slice(1)):'시험에서 틀린 문제';
  show(`${band('review',`오답노트 ${w.length}문항`,'다시 풀어 두 번 맞히면 노트에서 지워져요.','paper',`<button class="pri" id="all">${w.length>20?'오래된 20문항 다시 풀기':'모두 다시 풀기'}</button>`)}<div class="in rv">
  <h2 class="h2">단원별로 풀기</h2><div class="cd rw">${Object.keys(by).sort((a,b)=>by[b].length-by[a].length).map(id=>`<div class="row"><h3 style="font-size:17px">${esc(nm(id))}</h3><button class="sec" data-id="${id}">${by[id].length}문항 풀기</button></div>`).join('')}</div>
  <h2 style="margin:36px 0 12px;font-size:22px">${w.length>40?'최근에 틀린 40문항':'틀린 문항'}</h2>${qs.map((q,i)=>quizCard(q,unitOf(w[i][0],q),w[i][2][0]===-1,w[i][2][2])).join('')}</div>`);
  const go=l=>start({title:'오답노트',back:'review',review:true,list:l.map(x=>[x[0],x[1]])});
  $('#all').onclick=()=>go(w.slice(-20).reverse());app.querySelectorAll('[data-id]').forEach(b=>b.onclick=()=>go(by[b.dataset.id].slice(0,30)))}

function examsView(){
  nav('exams');const live=!!openExam();
  show(`${band('exams','시험','한 회에 30문항이에요. 시간이 끝나면 자동으로 채점해요.','cheer')}<div class="in">${live?resume():''}<div class="xs">
  ${EX.map(e=>{const r=rec[e.id]?.runs;return`<div class="cd xc"><div><h3>${esc(e.title)}</h3><p>${esc(e.desc)}</p><p class="mi"><span>${e.l.length}문항</span><span>${e.min}분</span></p>${r?`<p>최근 점수 ${r.slice(0,5).map(x=>x.score).join(', ')} (${e.l.length}점 만점)</p>`:''}</div><button class="${r?'sec':'pri'}" data-e="${e.id}">${r?'다시 풀기':'시작하기'}</button></div>`}).join('')}</div></div>`);
  app.querySelectorAll('[data-e]').forEach(b=>{let sure=!live;b.onclick=()=>{
    if(!sure){sure=true;b.textContent='풀던 시험을 버리고 시작';return}
    const e=EX.find(x=>x.id===b.dataset.e),t=Date.now();start({title:e.title,back:'exams',exam:e.id,t0:t,end:t+e.min*6e4,list:e.l})}})}

let tab='irregular';
async function tables(){
  nav('tables');if(!app.querySelector('.tb'))wait();const d=await load('appendix');if(view!=='tables')return;
  const T={irregular:['불규칙동사',['원형','과거형','과거분사','뜻']],phrasal:['구동사',['표현','뜻']],prep:['전치사 숙어',['표현','뜻']],confuse:['헷갈리는 단어',['단어','구별하기']]};
  show(`${band('tables','암기표','가리고 외우기를 켜고 하나씩 맞혀 보세요.','wave')}<div class="in tb"><div class="tabs">${Object.keys(T).map(k=>`<button class="sec" data-k="${k}" aria-pressed="${k===tab}">${T[k][0]} ${d[k].length}</button>`).join('')}</div>
  <div class="find" style="margin-top:8px"><input id="tf" type="search" placeholder="영어나 뜻으로 찾기" aria-label="암기표에서 찾기" autocomplete="off"><button class="sec" id="hide" aria-pressed="false">가리고 외우기</button></div><div id="tt" class="cd"></div></div>`);
  let hide=false;const draw=()=>{const f=$('#tf').value.trim().toLowerCase(),r=d[tab].filter(x=>x.join(' ').toLowerCase().includes(f));
    $('#tt').innerHTML=r.length?table([T[tab][1],...r]):'<p>찾는 표현이 없습니다.</p>';
    if(hide)$('#tt').querySelectorAll('td:not(:first-child)').forEach(c=>{const t=c.textContent;c.innerHTML='<button class="sec" style="width:100%;padding:4px" aria-label="답 보기">보기</button>';c.firstChild.onclick=()=>{c.textContent=t}})};
  $('#tf').oninput=draw;$('#hide').onclick=e=>{hide=!hide;e.target.setAttribute('aria-pressed',hide);e.target.textContent=hide?'모두 보기':'가리고 외우기';draw()};
  app.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>{tab=b.dataset.k;tables()});draw()}

function settings(){nav('settings');show(band('','설정','글자 크기와 학습 기록을 관리해요.','face'))}

// 방문마다 번호를 붙여 두고, 뒤로 가기로 돌아오면 보던 위치를 되살린다
let vis=0,cur=0;const pos={};
try{history.scrollRestoration='manual'}catch{}
addEventListener('scroll',()=>{if(cur)pos[cur]=scrollY},{passive:true});
function visit(){let k=0;try{k=history.state?.gm||0;if(!k||!(k in pos)&&k!==cur){k=Date.now()+(vis++);history.replaceState({gm:k},'')}}catch{k=0}
  const y=k!==cur&&pos[k]||0;cur=k;return y}
function route(){
  const h=location.hash.slice(1),m=/^(unit|lecture|test)-(\d+)(?:-(\d))?$/.exec(h),u=m&&U_(+m[2]),moved=h!==view;clearInterval(tick);const y=moved?(cur=cur||0,visit()):0;if(moved){lecStop();hush()}view=h;
  const p=u?!u.m.length?soon(u.n):m[1]==='unit'?unit(u.n,+m[3]):m[1]==='test'?test(u.n):lecture(u.m[(m[3]||1)-1]||u.m[0]):h==='units'||h==='lectures'?course():h==='settings'?settings():h==='quiz'?quiz():h==='review'?review():h==='exams'?examsView():h==='tables'?tables():home();
  const back=()=>{if(moved&&view===h)scrollTo(0,y)};back();Promise.resolve(p).then(()=>{if(y)back()}).catch(fail)}
addEventListener('hashchange',route);
addEventListener('keydown',lecKey);
addEventListener('pagehide',()=>lecSave());
addEventListener('keydown',e=>{if(view!=='quiz'||e.target.tagName==='TEXTAREA'||e.metaKey||e.ctrlKey||e.altKey)return;
  if(/^[1-5]$/.test(e.key)&&e.target.tagName!=='INPUT')app.querySelector(`.o button[data-i="${e.key-1}"]:not(:disabled)`)?.click();
  if(e.key==='Backspace'&&e.target.tagName!=='INPUT'){const t=app.querySelectorAll('.tray button:not(:disabled)');if(t.length){e.preventDefault();t[t.length-1].click()}}
  if(e.key==='Enter'&&!/BUTTON|A|SUMMARY/.test(e.target.tagName)&&!e.isComposing){const b=$('#chk')||$('#nx');if(b&&!b.disabled){e.preventDefault();b.click()}}});
function wipe(){const w=$('#wipe');w.innerHTML='<button id="wipeAsk">학습 기록 모두 지우기</button>';
  $('#wipeAsk').onclick=()=>{w.innerHTML='푼 문제, 오답노트, 시험 점수, 강의 기록이 모두 지워지고 되돌릴 수 없습니다. <button id="wy">지우기</button><button id="wn" style="color:inherit">취소</button>';$('#wn').onclick=wipe;
    $('#wy').onclick=()=>{const z=Date.now();for(const id in rec){rec[id]={q:{},z};touch(id)}ses=null;keep();wipe();cpart=null;location.hash='home'}}}
wipe();
/* 기록 옮기기: 기록을 글자로 바꿔 복사하고, 다른 곳에서 붙여 넣으면 합친다 */
const pipe=async(b,T,k)=>new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new T(k))).arrayBuffer());
async function pack(){const b=new TextEncoder().encode(JSON.stringify(rec));let z=b,h='GM0.';if(self.CompressionStream)try{z=await pipe(b,CompressionStream,'deflate-raw');h='GM1.'}catch{}
  let s='';for(let i=0;i<z.length;i+=8192)s+=String.fromCharCode(...z.subarray(i,i+8192));return h+btoa(s)}
async function unpack(t){t=t.replace(/\s/g,'');if(!/^GM[01]\./.test(t))throw Error('형식');let b=Uint8Array.from(atob(t.slice(4)),c=>c.charCodeAt(0));if(t[2]==='1')b=await pipe(b,DecompressionStream,'deflate-raw');
  const o=JSON.parse(new TextDecoder().decode(b)),R={},N=x=>Number.isFinite(x)&&x>=0?x:0,now=Date.now();
  for(const k in o.day?.q||{})if(/^20\d{6}$/.test(k))(R.day??={q:{}}).q[k]=[1,Math.min(N(o.day.q[k]?.[1]),now)];
  for(const id in o)if(/^(u([1-9]|[1-5]\d|60)|dx|m[1-5])$/.test(id)){const d=o[id],r=R[id]={q:{}};
    for(const k in d.q||{}){const v=d.q[k];if(/^([1-3]?\d)$/.test(k)&&Array.isArray(v)&&[1,-1,-2].includes(v[0]))r.q[k]=[v[0],Math.min(N(v[1]),now)];if(typeof v[2]==='string')r.q[k].push(v[2].slice(0,300));else if([0,1,2,3,4].includes(v[2]))r.q[k].push(v[2])}
    if(Array.isArray(d.runs))r.runs=d.runs.filter(x=>x&&N(x.t)).slice(0,10).map(x=>({...x.p?{p:JSON.parse(JSON.stringify(x.p),(k,v)=>typeof v==='string'?N(+v):v)}:{},t:N(x.t),score:N(x.score),sec:N(x.sec)}));
    if(Array.isArray(d.l))r.l=[Math.min(N(d.l[0]),now),N(d.l[1]),d.l[2]?1:0]}
  return R}
function mover(){const w=$('#move');w.innerHTML='<button id="mo">학습 기록 옮기기</button>';
  $('#mo').onclick=()=>{w.innerHTML=`<p>기록이 있는 쪽에서 복사한 다음, 옮길 쪽에서 이 자리에 붙여 넣고 합칩니다. 양쪽 기록이 함께 남습니다.</p><button class="sec" id="mc">이 기록 복사</button><textarea id="mt" aria-label="붙여 넣는 곳" placeholder="복사한 기록을 여기에 붙여 넣으세요" autocomplete="off" spellcheck="false"></textarea><button class="sec" id="mi">기록 합치기</button><button id="mx">닫기</button><p id="mm" role="status"></p>`;
    const say=t=>{$('#mm').textContent=t};$('#mx').onclick=mover;
    $('#mc').onclick=async()=>{const t=await pack();try{await navigator.clipboard.writeText(t);say('복사했습니다. 옮길 쪽에서 붙여 넣으세요.')}catch{const a=$('#mt');a.value=t;a.focus();a.select();let ok=false;try{ok=document.execCommand('copy')}catch{}say(ok?'복사했습니다. 옮길 쪽에서 붙여 넣으세요.':'위 칸의 글자를 모두 골라 복사하세요.')}};
    $('#mi').onclick=async()=>{let R;try{R=await unpack($('#mt').value)}catch{return say('기록을 읽지 못했습니다. 처음부터 끝까지 빠짐없이 붙여 넣었는지 확인하세요.')}
      for(const id in R){rec[id]=merge(rec[id],R[id]);touch(id)}$('#mt').value='';say('기록을 합쳤습니다.');if(!view.startsWith('quiz')&&!view.startsWith('lecture-')){const y=scrollY;await route();scrollTo(0,y)}}}}
mover();
const SZ={1:'보통',1.15:'크게',1.3:'더 크게'};let sz=1;try{sz=+localStorage.getItem(KEY+'-fs')||1}catch{}
function size(){document.documentElement.style.setProperty('--fs',sz);$('#size').innerHTML='글자 크기 '+Object.keys(SZ).sort().map(k=>`<button data-z="${k}" aria-pressed="${+k===sz}">${SZ[k]}</button>`).join('');
  $('#size').querySelectorAll('button').forEach(b=>b.onclick=()=>{sz=+b.dataset.z;try{localStorage.setItem(KEY+'-fs',sz)}catch{}size();$('#size').scrollIntoView({block:'center'})})}
size();
const boot=async()=>{SAY=await limit(load('say'),6000).catch(()=>({}));route();connect()};
if(typeof claude==='undefined')self.claude={use:async()=>null};
const hot=self.claude?.hot;hot?.snapshot?.(()=>({ses,rec}));
if(hot?.ready)hot.ready(d=>{if(d?.rec)for(const id in d.rec)rec[id]=merge(rec[id],d.rec[id]);ses=ses||d?.ses||null;boot()});else boot();
}
