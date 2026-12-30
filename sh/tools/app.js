const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],app=$('#app');
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]),rich=s=>esc(s).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>');
const KEY='sh2-',get=(k,d)=>{try{return JSON.parse(localStorage.getItem(KEY+k))??d}catch{return d}},put=(k,v)=>{try{localStorage.setItem(KEY+k,JSON.stringify(v))}catch{}};
const clk=t=>`${Math.floor(t/60)}:${String(Math.floor(t%60)).padStart(2,'0')}`,NUM='①②③④⑤';
const PLAY='<svg viewBox="0 0 24 24"><path d="M7 4v16l13-8z"/></svg>',PAUSE='<svg viewBox="0 0 24 24"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>',PREV='<svg viewBox="0 0 24 24"><path d="M19 5v14L9 12zM5 5h3v14H5z"/></svg>',NEXT='<svg viewBox="0 0 24 24"><path d="M5 5v14l10-7zM16 5h3v14h-3z"/></svg>';
const TCH='<svg class="tch" viewBox="15 0 60 122" aria-hidden="true"><path d="M20 34h50v72H20z" fill="#ffd23c"/><path d="M36 34h18v72H36z" fill="#ffe57f"/><path d="M20 34 45 4l25 30z" fill="#f3d3a8"/><path d="M37.5 13 45 4l7.500 9z" fill="#23252d"/><path d="M20 100h50v6H20z" fill="#aeb6c6"/><path d="M20 106h50v5a7 7 0 0 1-7 7H27a7 7 0 0 1-7-7z" fill="#f08a8a"/><g fill="#fff" stroke="#23252d" stroke-width="2.500"><circle cx="34" cy="56" r="9"/><circle cx="56" cy="56" r="9"/></g><circle cx="35" cy="57" r="3" fill="#23252d"/><circle cx="55" cy="57" r="3" fill="#23252d"/><ellipse class="mou" cx="45" cy="78" rx="7" ry="6" fill="#8c2430"/></svg>';
let cur=null;
const stop=()=>{if(cur){cancelAnimationFrame(cur.raf);cur.a.pause();cur=null}};
function route(){
  stop();let [u,v,at]=location.hash.slice(1).split('-'),U=DATA.units[u];
  if(!U)return home();
  if(!v||v==='lec'&&!U.min)v=U.min?'lec':'book';document.body.className=u+' '+u[0]+'u';
  app.innerHTML=`<header class="bar"><h1><a href="#home" style="text-decoration:none">${U.t} <small>${U.sub} ${U.no}단원</small></a></h1><nav class="tabs">${[...(U.min?[['lec','강의']]:[]),['book','교재'],['quiz','문제']].map(([k,n])=>`<a href="#${u}-${k}" ${k===v?'aria-current="page"':''}>${n}</a>`).join('')}</nav></header><div id="main"></div>`;
  scrollTo(0,0);({lec,book,quiz}[v]||lec)(u,U,at)}
function home(){
  document.body.className='';
  app.innerHTML='<div class="home">'+Object.entries(DATA.units).map(([u,U])=>{const d=get(u,{}),N=U.q.filter(q=>q.k!==6).length,n=Object.keys(d).filter(i=>U.q[i]?.k!==6).length;
    return`<section class="${u} ${u[0]}u"><p>중2 ${U.sub} ${U.no}단원 · ${U.big}</p><h2>${U.t}</h2><div class="pic">${U.pic.length?`<div class="rk n${U.pic.length}">${U.pic.map(r=>`<img src="img/${r}.webp" alt="">`).join('')}</div>`:U.art?U.artsvg:`<div class="gl">${[['유','#2a6fdb'],['묵','#b8651b'],['도','#3f9142'],['법','#b23a48']].map(([c,k])=>`<i style="color:${k}">${c}</i>`).join('')}</div>`}</div><nav>${U.min?`<a href="#${u}-lec"><b>강의 듣기</b><span>${U.min}</span></a>`:""}<a href="#${u}-book"><b>교재 읽기</b><span>그림과 설명</span></a><a href="#${u}-quiz"><b>문제 풀기</b><span>${n?`${n} / ${N} 풂`:N+'문제'}</span></a></nav></section>`}).join('')+'</div>'}
function book(u,U,at){
  $('#main').innerHTML=`<main class="book">${U.q[0].k?"":`<p class="sub"><a href="#${u}-quiz">읽기 전에 앞 단원 되짚기 5문제 풀기</a></p>`}${U.b}<div class="go"><a class="bt" style="text-decoration:none;border-radius:12px" href="#${u}-quiz">문제 풀기</a></div></main>`;
  if(at)document.getElementById(at)?.scrollIntoView()}
const item=i=>{const[k,v]=i,g=i[i.length-1];
  const h=k==='h'?DATA.fig[v]:k==='f'?`<div class="fig st f-${v}">${DATA.fig[v]}</div>`:k==='q'?`<div class="q"><p>${rich(v)}</p><p class="an" data-a="${i[3]}">${rich(i[2])}</p><div class="th"></div></div>`:k==='x'||k==='o'?`<div class="${k}"><small class="tg">${k==='x'?'틀린 말':'맞는 말'}</small><span>${rich(v)}</span></div>`:`<div class="${k}">${rich(v)}</div>`;
  return`<div class="it" data-k="${g}">${h}</div>`};
async function lec(u,U){
  const M=$('#main');let d;
  try{const r=await fetch(`lec/${u}.json`);if(!r.ok)throw 0;d=await r.json()}catch{M.innerHTML='<p class="qz">강의를 불러오지 못했습니다. 인터넷 연결을 확인하고 새로 고쳐 주세요.</p>';return}
  if(location.hash.slice(1).split('-')[0]!==u||!M.isConnected)return;
  const a=new Audio(`lec/${u}.mp3`),me=cur={a,raf:0},start=d.s.map((_,i)=>d.l.find(l=>l[2]===i)[3]);
  let pend=get('at-'+u,0),line=-2,sc=-1,sp=get('sp',1),drag=false;if(pend>d.d-8)pend=0;
  M.innerHTML=`<div class="lec"><section class="pl" aria-label="강의 화면"><div class="bd" id="bd" tabindex="0"></div><div class="cp">${TCH}<p id="cp"></p></div><div><input type="range" id="sk" min="0" max="${Math.floor(d.d)}" value="0" aria-label="강의 위치"><div class="cr"><span id="tm"></span><div><button class="b2" id="pv" aria-label="앞의 말 다시 듣기">${PREV}</button><button class="bt" id="pp" aria-label="재생">${PLAY}</button><button class="b2" id="nx" aria-label="다음 말로">${NEXT}</button></div><button class="b2" id="sp"></button></div></div></section>
  <aside class="ls"><h2>강의 차례</h2>${d.s.map((s,i)=>`<button data-s="${i}"><span>${esc(s.t)}</span><small>${clk(start[i])}</small></button>`).join('')}</aside>
  <details class="txt"><summary>강의 내용 글로 보기</summary>${d.s.map((s,i)=>`<h3>${esc(s.t)}</h3><p>${d.l.filter(l=>l[2]===i).map(l=>esc(l[1])).join(' ')}</p>`).join('')}</details><p class="ai">강의 음성은 AI가 읽은 것입니다.</p></div>`;
  const bd=$('#bd'),cp=$('#cp'),sk=$('#sk'),pp=$('#pp'),pl=$('.pl');
  const at=t=>{let i=0;while(i+1<d.l.length&&d.l[i+1][3]<=t+.02)i++;return i};
  const paint=t=>{const i=at(t),l=d.l[i],s=d.s[l[2]];
    if(l[2]!==sc){sc=l[2];bd.innerHTML=`<h2>${esc(s.t)}</h2>`+s.i.filter(x=>x[0]!=='step').map(item).join('');bd.scrollTop=0;$$('[data-s]').forEach(b=>+b.dataset.s===sc?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'))}
    if(i!==line){line=i;let last;
      bd.querySelectorAll('.it').forEach(e=>{const on=+e.dataset.k<=i;if(on&&!e.classList.contains('on'))last=e;e.classList.toggle('on',on)});
      bd.querySelectorAll('.an').forEach(e=>e.classList.toggle('on',+e.dataset.a<=i));
      const n=Math.max(0,...s.i.filter(x=>x[0]==='step'&&x[2]<=i).map(x=>+x[1]));
      bd.querySelectorAll('.st').forEach(f=>f.querySelectorAll('.k1,.k2,.k3,.k4,.k5').forEach(e=>e.classList.toggle('hid',+e.getAttribute('class').match(/k(\d)/)[1]>n)));
      if(last)bd.scrollTo({top:Math.max(0,last.offsetTop+last.offsetHeight-bd.clientHeight+24)});cp.textContent=l[1]}
    const nx=d.l[i+1];bd.querySelectorAll('.q').forEach(e=>{const th=nx&&+e.querySelector('.an').dataset.a===i+1&&t>l[4];e.querySelector('.th').style.width=th?(1-(t-l[4])/(nx[3]-l[4]))*100+'%':0});
    pl.classList.toggle('talk',!a.paused&&t<l[4]);if(!drag)sk.value=t;$('#tm').textContent=clk(t)+' / '+clk(d.d)};
  const now=()=>pend??a.currentTime,loop=()=>{if(cur!==me)return;paint(now());if(!a.paused)me.raf=requestAnimationFrame(loop)};
  const seek=t=>{t=Math.max(0,Math.min(t,d.d-.1));if(a.readyState){a.currentTime=t;pend=null}else pend=t;line=-2;paint(t)};
  const play=()=>a.play().catch(e=>{if(e.name!=='AbortError')cp.textContent=e.name==='NotAllowedError'?'재생 단추를 누르면 강의가 시작됩니다.':'음성을 불러오지 못했습니다. 인터넷 연결을 확인해 주세요. 내용은 아래에서 글로도 볼 수 있습니다.'});
  me.tog=()=>a.paused?play():a.pause();me.step=k=>{const i=at(now());seek(d.l[Math.max(0,Math.min(d.l.length-1,i+k))][3])};
  a.onloadedmetadata=()=>{a.playbackRate=sp;if(pend!=null){a.currentTime=pend;pend=null}};
  a.onplay=a.onpause=()=>{pp.innerHTML=a.paused?PLAY:PAUSE;pp.setAttribute('aria-label',a.paused?'재생':'멈춤');put('at-'+u,Math.round(a.currentTime));cancelAnimationFrame(me.raf);loop()};
  let tk=0;a.ontimeupdate=()=>{if(Math.abs(a.currentTime-tk)>5){tk=a.currentTime;put('at-'+u,Math.round(tk))}};
  a.onended=()=>{put('at-'+u,0);cp.innerHTML=`<span>강의를 마쳤습니다. <a href="#${u}-quiz">바로 문제 풀기</a></span>`};
  pp.onclick=me.tog;$('#pv').onclick=()=>me.step(-1);$('#nx').onclick=()=>me.step(1);
  sk.oninput=()=>{drag=true;seek(+sk.value)};sk.onchange=()=>{drag=false};
  const spb=$('#sp'),st=()=>{spb.textContent=sp+'배속';a.defaultPlaybackRate=a.playbackRate=sp};st();spb.onclick=()=>{const S=[1,1.2,1.5,.8];sp=S[(S.indexOf(sp)+1)%4];put('sp',sp);st()};
  $$('[data-s]').forEach(b=>b.onclick=()=>{seek(start[b.dataset.s]);play();if(innerWidth<861)scrollTo(0,0)});
  paint(pend);cp.textContent=pend?'재생을 누르면 멈춘 곳부터 이어집니다.':'재생을 누르면 강의가 시작됩니다.'}
function quiz(u,U){
  let S=get(u,{}),set='all',i=0;const Q=U.q,M=$('#main'),ids=()=>Q.map((_,n)=>n).filter(n=>set==='all'?Q[n].k!==6:set==='bad'?bad.includes(n):Q[n].k===+set);let bad=[];
  const first=Q.findIndex((q,n)=>!S[n]&&q.k!==6);let L=ids();i=first<0?0:first;
  const save=(n,v)=>{S[n]=v;put(u,S)};
  function draw(){
    const n=L[i],q=Q[n],s=set==='bad'&&!redo.has(n)?null:S[n],done=Object.keys(S).length,ok=Object.values(S).filter(x=>x.ok).length,W=Q.map((_,n)=>n).filter(n=>S[n]&&!S[n].ok);
    let b='';
    if(q.t==='mc')b=`<div class="ch">${q.c.map((c,j)=>`<button data-c="${j}" ${s?'disabled':''} class="${s?(j===q.a?'g':j===s.v?'r':''):''}"><span>${NUM[j]}</span><span>${c}</span></button>`).join('')}</div>`;
    if(q.t==='ox')b=`<div class="ch two">${['O','X'].map(c=>`<button data-c="${c}" ${s?'disabled':''} class="${s?(c===q.a?'g':c===s.v?'r':''):''}">${c}</button>`).join('')}</div>`;
    if(q.t==='sa')b=s?`<div class="bx"><p>내 답: ${esc(s.v)}</p></div>`:`<input id="in" autocomplete="off" aria-label="답" placeholder="답을 쓰세요" value="${esc(get('dr-'+u+n,''))}"><div class="go"><button class="bt" id="sb">채점하기</button></div>`;
    if(q.t==='es')b=s?`<div class="bx"><p>내 답: ${esc(s.v)}</p></div>`:`<textarea id="in" aria-label="답" placeholder="먼저 스스로 써 보세요">${esc(get('dr-'+u+n,''))}</textarea><div class="go"><button class="bt" id="sb">모범 답안과 견주기</button></div>`;
    const right=q.t==='mc'?NUM[q.a]+' '+q.c[q.a]:q.t==='sa'?q.a[0]:q.a;
    const r=!s?'':`<div class="re ${q.t==='es'?'':s.ok?'ok':'bad'}" role="status"><h3>${q.t==='es'?'모범 답안':s.ok?'맞았어요':'다시 볼까요?'}</h3>${q.t==='es'?`<p>${q.a}</p><p><b>꼭 들어갈 말</b>: ${q.w}</p><p><b>내 답에 있는 것을 표시하세요</b></p>${q.p.map((p,j)=>`<label><input type="checkbox" data-p="${j}" ${s.p?.includes(j)?'checked':''}>${p}</label>`).join('')}`:s.ok?'':`<p>답은 <b>${right}</b></p>`}<p>${q.e}</p>${q.ref?`<p><a href="#${u}-book-${q.ref}">교재에서 이 내용 보기</a></p>`:''}</div>`;
    M.innerHTML=`<main class="qz"><div class="set">${[['all','전체'],...Object.entries(DATA.kind).filter(([k])=>Q.some(q=>q.k===+k))].map(([k,t])=>`<button data-set="${k}" aria-pressed="${k===set}">${t}</button>`).join('')}${W.length?`<button data-set="bad" aria-pressed="${set==='bad'}">틀린 문제 ${W.length}</button>`:''}</div>
    <div class="dots">${L.map((m,j)=>`<button data-i="${j}" class="${S[m]?S[m].ok?'g':'r':''}" ${j===i?'aria-current="true"':''} aria-label="${m+1}번${S[m]?S[m].ok?' 맞음':' 틀림':''}">${m+1}</button>`).join('')}</div>
    <p class="sub">${set==='6'?'일주일쯤 지나서 푸는 새 문제입니다. ':''}${done?`${done}문제를 풀어 ${ok}문제를 맞혔습니다.`:Q[0].k?'':'5번까지는 앞 단원을 되짚는 문제입니다.'}</p>
    <div class="qq"><b>${n+1}</b>${q.q}</div>${q.x}${b}${r}
    <div class="go">${i?'<button class="b2" id="bk">이전</button>':''}${i<L.length-1?`<button class="${s?'bt':'b2'}" id="nxq">다음 문제</button>`:''}${done?'<button class="b2" id="rs">기록 지우고 처음부터</button>':''}</div></main>`;
    const D=$('.dots'),C=D.querySelector('[aria-current]');D.scrollLeft=C.offsetLeft-D.offsetLeft-D.clientWidth/2+22;
    const mark=(v,good)=>{redo.add(n);save(n,{v,ok:good});put('dr-'+u+n,'');draw();$('.re').scrollIntoView({block:'nearest'})};
    $$('[data-c]').forEach(e=>e.onclick=()=>{const v=q.t==='mc'?+e.dataset.c:e.dataset.c;mark(v,v===q.a)});
    if($('#in'))$('#in').oninput=e=>put('dr-'+u+n,e.target.value);
    const sub=()=>{const v=$('#in').value.trim();if(!v)return $('#in').focus();const z=x=>x.replace(/[\s.()]/g,'');mark(v,q.t==='es'?false:q.a.some(x=>z(x)===z(v)))};
    if($('#sb'))$('#sb').onclick=sub;if(q.t==='sa'&&$('#in'))$('#in').onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing)sub()};
    $$('[data-p]').forEach(e=>e.onchange=()=>{const p=$$('[data-p]').filter(x=>x.checked).map(x=>+x.dataset.p);save(n,{...S[n],p,ok:p.length===q.p.length});const g=$('.dots [aria-current]');g.className=S[n].ok?'g':'r'});
    $$('[data-i]').forEach(e=>e.onclick=()=>{i=+e.dataset.i;draw()});
    $$('[data-set]').forEach(e=>e.onclick=()=>{set=e.dataset.set;if(set==='bad'){bad=W;redo.clear()}L=ids();i=0;draw()});
    if($('#bk'))$('#bk').onclick=()=>{i--;draw();scrollTo(0,0)};if($('#nxq'))$('#nxq').onclick=()=>{i++;draw();scrollTo(0,0)};
    if($('#rs')){let sure=0;$('#rs').onclick=e=>{if(!sure++){e.target.textContent='한 번 더 누르면 지워집니다';return}S={};put(u,S);set='all';L=ids();i=0;draw()}}}
  const redo=new Set();draw()}
addEventListener('keydown',e=>{if(!cur?.tog||/BUTTON|INPUT|TEXTAREA|SUMMARY|A/.test(e.target.tagName))return;if(e.key===' '){e.preventDefault();cur.tog()}if(e.key==='ArrowLeft')cur.step(-1);if(e.key==='ArrowRight')cur.step(1)});
addEventListener('click',e=>{const b=e.target.closest('.bk');if(b)b.setAttribute('aria-label',b.classList.toggle('on')?b.textContent:'빈칸, 누르면 답이 보임')});
addEventListener('hashchange',route);route();
