// 수행평가 도구와 '누가 공부하나'. app.js보다 먼저 읽는다. 맨 위에서는 app.js의 것을 쓰지 않고, 함수 안에서만 쓴다.
// 지킬 것: 한 화면에 한 단계. 빈 종이가 아니라 칸이 나뉜 틀에서 시작. 앱은 글을 대신 쓰지 않는다.
// 채점기준과 날짜는 학교 평가계획에 있는 것만 쓰고, 짐작한 기준은 '짐작', 견본은 '예시'라고 적는다.

/* ---- 누가 공부하나: 기록은 사람마다 따로. 이름은 이 기기에만 남는다 ---- */
const WK='naesin2';let WHO;try{WHO=JSON.parse(localStorage.getItem(WK))}catch{}
if(!WHO?.who?.length)WHO={cur:'a',who:[{id:'a',n:'학생 1'}]};if(!WHO.who.some(w=>w.id===WHO.cur))WHO.cur=WHO.who[0].id;
const whoSave=()=>{try{localStorage.setItem(WK,JSON.stringify(WHO))}catch{}},whoNow=()=>WHO.who.find(w=>w.id===WHO.cur),RKEY=WK+'-'+WHO.cur;
const OLDKEY='naesin-v1',APPNAME='중등 내신 마스터 플러스'; // OLDKEY: 기존 '중등 내신 마스터'의 기록. 읽기만 하고 고치지 않는다

/* ---- 유형별 틀. box: [이름표, 칸 이름, 도움말], ck: 학교 기준이 없을 때 쓰는 짐작 체크리스트 ---- */
const PAK={
 lab:{n:'실험 보고서',box:[['q','탐구 질문','무엇을 알아보려고 하나요? 물음표로 끝나는 한 문장'],['h','가설','"~하면 ~할 것이다"처럼 써요'],['v1','바꾸는 것','일부러 다르게 하는 것 하나(조작 변인)'],['v2','같게 하는 것','바꾸는 것 말고는 모두 같게 둘 것(통제 변인)'],['v3','재는 것','바꾼 것 때문에 달라지는지 보는 것(종속 변인)'],['p','과정','순서대로 1, 2, 3으로'],['r','결과','표로 적어요. 예: 바꾼 것 | 잰 값'],['c','결론','가설이 맞았나요? 결과의 숫자나 모습을 들어 써요']],
  ck:['탐구 질문을 한 문장으로 썼나?','가설을 "~하면 ~할 것이다"로 썼나?','바꾸는 것, 같게 하는 것, 재는 것을 나눠 썼나?','결과를 표로 정리했나?','결론에 결과를 들어 가설이 맞았는지 썼나?']},
 essay:{n:'논술',box:[['cl','내 주장 한 줄','무엇이 옳다고, 또는 어떻다고 생각하나요? 한 문장으로'],['r1','근거 1','배운 사실이나 예를 하나 들어요'],['r2','근거 2','또 다른 사실이나 예를 들어요'],['ob','반대 의견','나와 다르게 생각하는 사람은 무엇이라고 할까요?'],['an','반대 의견에 대한 내 답','그 말에 어떻게 답할까요?'],['en','마무리','주장을 한 번 더, 짧게']],
  ck:['첫 부분에 내 주장을 분명히 썼나?','근거를 두 개 들었나?','근거마다 배운 사실이나 예를 붙였나?','반대 의견을 하나 다루고 답했나?','배운 용어를 정확히 썼나?','마무리에서 주장을 다시 정리했나?']},
 talk:{n:'발표',box:[['o','첫마디','오늘 무엇을 말할지 한 문장으로'],['k1','핵심 1','가장 중요한 것 하나와 예'],['k2','핵심 2','두 번째로 중요한 것과 예'],['k3','핵심 3','없으면 비워 두어도 돼요'],['e','끝마디','한 문장으로 정리하거나 질문을 받아요']],
  ck:['첫마디로 무엇을 말할지 알렸나?','핵심을 셋 이하로 말했나?','핵심마다 예나 자료를 하나씩 들었나?','끝마디로 정리했나?','정해진 시간 안에 끝냈나?','듣는 사람을 보며 또박또박 말했나?']},
 debate:{n:'토의·토론',box:[['me','내 입장','찬성인지 반대인지, 또는 내 생각을 한 문장으로'],['why','내 근거','그렇게 생각하는 까닭과 예'],['they','상대가 할 말','상대는 어떤 근거를 들까요?'],['back','내 반박','상대 근거의 약한 곳은 어디일까요?'],['ask','상대에게 물을 것','질문 하나를 미리 준비해요']],
  ck:['내 입장을 한 문장으로 말했나?','근거를 들어 말했나?','상대의 말을 끝까지 듣고 답했나?','상대 근거의 약한 곳을 짚어 반박했나?','말을 끊거나 놀리지 않았나?']},
 group:{n:'모둠 활동',box:[['role','내 역할','모둠에서 내가 맡은 자리(예: 기록, 자료 찾기, 발표)'],['job','내가 맡은 일','언제까지 무엇을 하기로 했나요?'],['did','오늘 내가 낸 것','생각, 자료, 글 가운데 내가 낸 것'],['next','다음에 할 것','다음 시간까지 할 일 하나']],
  ck:['내 역할을 알고 있나?','맡은 일을 정해진 날까지 했나?','내가 낸 것을 날짜와 함께 적었나?','친구 의견을 듣고 내 생각을 더했나?']},
 port:{n:'포트폴리오',box:[['did','오늘 한 것 한 줄','날짜마다 한 줄씩'],['good','잘된 점','처음보다 나아진 것'],['fix','다음에 고칠 점','하나만'],['pic','사진 메모','찍은 사진이 무엇인지 적어요. 사진은 기기의 사진첩에 저장돼요']],
  ck:['날짜마다 한 줄씩 기록했나?','잘된 점과 고칠 점을 나눠 썼나?','처음과 지금이 어떻게 달라졌는지 보이나?']},
 expl:{n:'설명하는 글',box:[['topic','설명할 대상','무엇을 설명하나요?'],['who','읽을 사람','누가 읽나요? 그 사람이 모르는 말은 풀어 써요'],['open','처음','무엇을 설명할지 밝혀요'],['m1','중간 1','첫째 내용'],['m2','중간 2','둘째 내용'],['way','쓸 설명 방법','정의, 예시, 비교·대조, 분류, 과정 가운데 골라요'],['end','끝','중요한 것을 한 번 더 정리해요']],
  ck:['처음에 무엇을 설명할지 밝혔나?','읽을 사람이 알기 쉬운 말로 썼나?','설명 방법(정의, 예시, 비교 등)을 하나 이상 썼나?','중간 내용을 문단으로 나눴나?','끝에서 중요한 것을 정리했나?']},
 math:{n:'수학 풀이 서술',box:[['ask','묻는 것','무엇을 구하라고 하나요?'],['know','주어진 것','문제에 나온 조건을 모두 적어요'],['idea','쓸 개념이나 공식','어떤 개념으로 풀지 밝혀요'],['step','풀이 과정','한 줄에 한 단계씩, 등호(=)를 맞춰 써요'],['ans','답','단위나 조건을 맞춰요'],['chk','확인','답을 처음 식이나 조건에 넣어 맞는지 봐요']],
  ck:['묻는 것이 무엇인지 적었나?','쓸 개념이나 공식을 밝혔나?','풀이 과정을 한 줄에 한 단계씩 썼나?','등호(=)를 바르게 이어 썼나?','답에 단위나 조건을 맞게 썼나?','답을 넣어 확인했나?']},
 read:{n:'독서 기록',box:[['pg','읽은 쪽','예: 35~62쪽'],['line','인상 깊은 문장','책에 있는 그대로 옮겨 적어요'],['why','그 문장을 고른 까닭','왜 마음에 남았나요?'],['me','내 생각 한 줄','내 경험이나 생각과 이어서 써요']],
  ck:['읽은 쪽을 적었나?','인상 깊은 문장을 그대로 옮겨 적었나?','그 문장을 고른 까닭을 썼나?','내 생각을 내 말로 썼나?']}};
const PAS=['국어','수학','영어','과학','역사','사회','도덕','기술·가정','정보','음악','미술','체육','기타'];
const PAST=[['ck','채점기준 읽기','무엇을 보고 점수를 주는지 내 말로 읽어요'],['tpl','틀 살펴보기','칸이 나뉜 틀을 미리 봐요'],['go','실전 연습','수업과 같은 시간을 재고 틀에 써 봐요'],['prep','준비물과 꼭 쓸 용어','준비물과 꼭 쓸 낱말 다섯 개를 챙겨요'],['back','되돌아보기','받은 점수와 채점기준을 견주고 다음에 할 것 하나를 적어요']];
const PAO={ck:7,tpl:7,go:3,prep:1}; // 며칠 전부터 하는 단계인지(설계: 7일 전 기준 읽고 틀 고르기, 3일 전 실전 연습, 1일 전 준비물과 용어). 먼저 해 보는 것은 언제든 된다

/* ---- 자료 ---- */
const paD=()=>{if(!R.pa||(R.pa.v||1)<PAV&&R.pa.it.every(x=>x.sample&&!x.st&&!x.got&&!x.pr)){R.pa={it:paSeed(),pc:R.pa?.pc||[],v:PAV};save()}return R.pa},pit=id=>paD().it.find(x=>x.id===id);
const dn=s=>s?Math.round(Date.parse(s)/864e5):NaN,ds=n=>new Date(n*864e5).toISOString().slice(0,10),left=x=>dn(x.d)-day();
const when=x=>{const n=dn(x.d);if(!x.ap)return dt(n);const d=new Date(n*864e5);return`${d.getUTCMonth()+1}월 ${['첫','둘','셋','넷','다섯'][Math.ceil(d.getUTCDate()/7)-1]}째 주쯤`};
const dleft=x=>{const L=left(x);return L>0?`${L}일 남음`:L===0?'오늘':`${-L}일 지남`};
const paCls=x=>{const s=subs().find(s=>s.name===x.sub);return s?cls(s.key):'a-pn'};
const paTag=x=>x.sample?'<em class="a-eg">예시</em>':'',paEgT=()=>'작년(2026년) 학교 평가계획을 바탕으로 날짜를 올해 같은 주로 옮긴 예시예요';
const paEl=x=>x.el?.length?x.el.map(e=>({o:e.o,k:e.k||e.o,g:0})):PAK[x.k].ck.map(k=>({o:'',k,g:1})); // g: 짐작
const paUid=()=>'p'+Date.now().toString(36)+Math.random().toString(36).slice(2,5);
// 견본: 작년(2026년) 중2 1학기 학교 평가계획의 과목, 영역 이름, 배점, 주를 올해 같은 주로 옮긴 것. 채점기준 원문은 넣지 않는다(체크리스트는 '짐작').
// 틀(유형)은 영역 이름을 보고 고른 것이다. PAV가 바뀌면 손대지 않은 예만 있는 기록은 새 견본으로 바꾼다
const PAV=2;function paSeed(){return[
 {"id":"eg1","sub":"과학","k":"lab","t":"밀도를 이용한 무지개탑","d":"2027-03-24","ap":1,"pts":20,"m":45,"prep":"","sample":1,"el":[]},
 {"id":"eg2","sub":"역사","k":"essay","t":"농업 혁명 역사 글쓰기","d":"2027-03-24","ap":1,"pts":15,"m":45,"prep":"","sample":1,"el":[]},
 {"id":"eg3","sub":"국어","k":"talk","t":"책 광고 만들기(4월 1~2주)","d":"2027-04-07","ap":1,"pts":20,"m":45,"prep":"","sample":1,"el":[]},
 {"id":"eg4","sub":"영어","k":"expl","t":"소개하는 글쓰기","d":"2027-04-14","ap":1,"pts":25,"m":45,"prep":"","sample":1,"el":[]},
 {"id":"eg5","sub":"도덕","k":"essay","t":"삶과 죽음에 관한 글쓰기","d":"2027-04-21","ap":1,"pts":30,"m":45,"prep":"","sample":1,"el":[]},
 {"id":"eg6","sub":"과학","k":"lab","t":"암석의 분류","d":"2027-04-28","ap":1,"pts":20,"m":45,"prep":"","sample":1,"el":[]},
 {"id":"eg7","sub":"수학","k":"math","t":"개념원리 서술 1","d":"2027-04-28","ap":1,"pts":20,"m":45,"prep":"","sample":1,"el":[]},
 {"id":"eg8","sub":"역사","k":"essay","t":"제자백가로 문제 해결하기","d":"2027-05-06","ap":1,"pts":15,"m":45,"prep":"","sample":1,"el":[]},
 {"id":"eg9","sub":"영어","k":"talk","t":"실생활 인터뷰","d":"2027-05-26","ap":1,"pts":15,"m":45,"prep":"","sample":1,"el":[]},
 {"id":"eg10","sub":"국어","k":"expl","t":"설명하는 글 쓰기","d":"2027-06-16","ap":1,"pts":20,"m":45,"prep":"","sample":1,"el":[]},
 {"id":"eg11","sub":"수학","k":"math","t":"개념원리 서술 2","d":"2027-06-16","ap":1,"pts":20,"m":45,"prep":"","sample":1,"el":[]}]}
// 평가계획 원문을 아이 말 물음으로 바꾼다. 맞지 않으면 부모가 고친다
function kidQ(o){let s=String(o).trim().replace(/[.。]$/,'').replace(/(할 수 있는가|할 수 있다|하였는가|하는가|하였다|함)$/,'한다');
 const T=[['한다','했나?'],['쓴다','썼나?'],['든다','들었나?'],['세운다','세웠나?'],['낸다','냈나?'],['본다','봤나?'],['그린다','그렸나?'],['만든다','만들었나?'],['밝힌다','밝혔나?'],['읽는다','읽었나?'],['찾는다','찾았나?'],['나눈다','나눴나?'],['지킨다','지켰나?'],['맞춘다','맞췄나?'],['말한다','말했나?'],['이다','인가?']];
 for(const[a,b]of T)if(s.endsWith(a))return s.slice(0,-a.length)+b;return s?s+' (했나?)':''}

/* ---- 어느 단계를 할 차례인가: 한 번에 하나만 ---- */
function paNow(x){const L=left(x),s=x.st||{};if(x.got)return{k:'done'};if(L<0)return{k:'back'};if(L===0)return{k:'ck',day:1};
 for(const k of['ck','tpl','go','prep'])if(!s[k])return L<=PAO[k]?{k}:{k:'wait',next:k,on:dn(x.d)-PAO[k]};return{k:'rest'}}
const pst=k=>PAST.find(s=>s[0]===k);
const paLast=x=>paD().it.filter(y=>y!==x&&y.k===x.k&&y.got?.next).sort((a,b)=>b.got.t-a.got.t)[0]; // 같은 유형에서 지난번에 정한 한 줄
const paUp=()=>paD().it.filter(x=>!x.got&&!isNaN(dn(x.d))).sort((a,b)=>{const A=left(a),B=left(b);return(A<0)-(B<0)||(A<0?B-A:A-B)});

/* ---- 홈 첫 카드 ---- */
function paHome(){const U=paUp();if(!U.length)return'';const x=U.find(x=>left(x)>=0)||U[0],n=paNow(x),p=n.k==='wait'?pst(n.next):pst(n.k);
 return`<section class="a-card a-pa ${paCls(x)}"><small>다음 수행평가 · ${esc(x.sub)} ${PAK[x.k].n} · 배점 ${x.pts||'?'}점 ${paTag(x)}</small><h2>${esc(x.t)}</h2><p><b class="a-dl">${dleft(x)}</b> ${when(x)}</p>${n.k==='wait'?`<a class="a-s" href="#pa/${x.id}">${dt(n.on)}부터: ${p[1]}</a>`:`<a class="a-p" href="#pa/${x.id}">오늘 할 일: ${p[1]}</a>`}${U.length>1?`<p class="a-more"><a href="#pa">수행평가 모두 보기(${U.length}개)</a></p>`:''}</section>`}

/* ---- 수행평가 목록(시험 탭 안) ---- */
function paList(){const D=paD(),U=paUp(),P=D.it.filter(x=>x.got).sort((a,b)=>dn(b.d)-dn(a.d)),S=subs(),names=S[0].exams.map(e=>e[0]),eg=D.it.some(x=>x.sample);
 const it=x=>{const n=paNow(x);return`<a class="a-row ${paCls(x)}" href="#pa/${x.id}"><span class="a-ic a-dk">${x.got?IC.ok:left(x)>=0?left(x):'!'}</span><span><b>${esc(x.t)} ${paTag(x)}</b><small>${esc(x.sub)} ${PAK[x.k].n} · ${when(x)} · ${x.got?`받은 점수 ${x.got.g??'?'} / ${x.pts||'?'}`:n.k==='wait'?`${dt(n.on)}부터 ${pst(n.next)[1]}`:n.k==='rest'?'준비를 다 했어요':`오늘 할 일: ${pst(n.k)[1]}`}</small></span>${IC.next}</a>`};
 page('exam',hero('수행평가','수업 시간에 혼자 해낼 수 있도록 미리 연습해요.',owl('paper'),1)+`<main class="a-w"><div class="a-chs">${names.map((n,i)=>`<button data-e="${i}" aria-pressed="false">${n}</button>`).join('')}<button aria-pressed="true">수행평가</button></div>
 ${eg?`<div class="a-card a-egbox"><p><em class="a-eg">예시</em> 표시가 붙은 것은 ${paEgT()}. 실제 일정이 나오면 부모님 화면에서 <b>수행평가 넣기</b>로 넣고, 예시는 <b>예시 모두 지우기</b>로 한 번에 지워요.</p><a class="a-s" href="#parent">부모님 화면에서 실제 일정 넣기</a></div>`:''}
 ${U.length?`<h2 class="a-h">다가오는 수행평가</h2><div class="a-again">${U.map(it).join('')}</div>`:`<div class="a-card a-ex"><h2>넣은 수행평가가 없어요</h2><p>학교 평가계획의 날짜와 평가 요소를 부모님 화면에서 넣어요.</p><a class="a-p" href="#parent">부모님 화면으로</a></div>`}
 ${P.length?`<h2 class="a-h">끝난 수행평가</h2><div class="a-again">${P.map(it).join('')}</div>`:''}
 <h2 class="a-h">유형별 틀로 연습하기</h2><div class="a-again">${Object.entries(PAK).map(([k,v])=>row('#tpl/'+k,null,IC.pen,v.n,v.box.map(b=>b[1]).slice(0,4).join(' → ')+(v.box.length>4?' …':''))).join('')}</div>
 <p class="a-more"><a href="#parent">부모님 화면(날짜와 평가 요소 넣기)</a></p></main>`);
 $$('[data-e]').forEach(b=>b.onclick=()=>{ek=+b.dataset.e;location.hash='#exam'})}

/* ---- 한 수행평가: 오늘 할 일 하나 ---- */
function paHead(x,back,t){return`<header class="a-hd"><a class="a-g" href="${back}" aria-label="뒤로">${IC.back}</a><h1><small>${esc(x?x.sub:'연습')}</small>${esc(t)}</h1></header>`}
function paItem(x){const n=paNow(x),s=x.st||{},last=paLast(x),p=pst(n.k==='wait'?n.next:n.k);
 const big=n.k==='done'?`<h2>이 수행평가는 끝났어요</h2><p>받은 점수 ${x.got.g??'?'} / ${x.pts||'?'}점. 다음엔 이것 하나: <b>${esc(x.got.next)}</b></p><a class="a-s" href="#pa/${x.id}/back">되돌아보기 고치기</a>`
  :n.k==='rest'?`<h2>준비를 다 했어요</h2><p>${dt(dn(x.d))}에 체크리스트를 한 번 더 훑어보면 돼요.</p><a class="a-s" href="#pa/${x.id}/ck">체크리스트 보기</a>`
  :n.k==='wait'?`<h2>오늘은 쉬어도 돼요</h2><p>다음 할 일은 ${dt(n.on)}에 하는 <b>${p[1]}</b>이에요. ${p[2]}.</p><a class="a-s" href="#pa/${x.id}/${n.next}">지금 먼저 해 보기</a>`
  :`<small>오늘 할 일</small><h2>${n.day?'오늘이 수행평가 날이에요':p[1]}</h2><p>${n.day?'체크리스트를 한 번 훑어보고 가요.':p[2]+'.'}</p><a class="a-p" href="#pa/${x.id}/${n.k}">${n.day?'체크리스트 보기':'시작하기'}</a>`;
 show(paHead(x,'#pa',x.t)+`<main class="a-w pa"><p class="a-meta">${PAK[x.k].n} · 배점 ${x.pts||'?'}점 · 수업 ${x.m||45}분 · ${when(x)} <b class="a-dl">${dleft(x)}</b> ${paTag(x)}</p>
 ${last&&!x.got?`<div class="a-tip a-last"><small>지난 ${PAK[x.k].n}에서 정한 것</small><p>${esc(last.got.next)}</p></div>`:''}
 <section class="a-card a-now ${paCls(x)}">${big}</section>
 <ol class="a-stp" aria-label="도장">${PAST.map(([k,t])=>{const on=k==='back'?x.got:s[k];return`<li class="${on?'on':''}"><a href="#pa/${x.id}/${k}"><i>${on?IC.ok:''}</i>${t}</a></li>`}).join('')}</ol></main>`,'a-in '+paCls(x))}

/* ---- 채점기준을 아이 말 체크리스트로 ---- */
function paCk(x){const E=paEl(x),g=E.some(e=>e.g),o=x.ck||[];
 show(paHead(x,'#pa/'+x.id,'채점기준 읽기')+`<main class="a-w pa"><p class="a-lead">무엇을 보고 점수를 주는지 읽어요. 뜻을 알겠으면 ✓를 눌러요.</p>${g?`<p class="a-note">학교 채점기준을 아직 넣지 않아, 이 유형에서 흔히 보는 것을 <b>짐작</b>으로 적었어요.</p>`:''}
 <ul class="a-ckl">${E.map((e,i)=>`<li><button class="a-cb" data-i="${i}" aria-pressed="${!!o[i]}" aria-label="${esc(e.k)}">${IC.ok}</button><div><b>${esc(e.k)}</b>${e.g?'<small>짐작</small>':`<small>평가계획 원문${x.sample?'(예시)':''}: ${esc(e.o)}</small>`}</div></li>`).join('')}</ul>
 <button class="a-p" id="ok">다 읽었어요</button></main>`,'a-in '+paCls(x));
 $$('.a-cb').forEach(b=>b.onclick=()=>{const i=+b.dataset.i;(x.ck??=[])[i]=!x.ck[i];b.setAttribute('aria-pressed',!!x.ck[i]);save()});
 $('#ok').onclick=()=>{(x.st??={}).ck??=day();stamp();save();location.hash='#pa/'+x.id}}

/* ---- 틀 살펴보기 ---- */
function paTplView(k,x){const K=PAK[k],T=x?subs().find(s=>s.name===x.sub):null,U=T?T.list.filter(u=>u.task):[];
 show(paHead(x,x?'#pa/'+x.id:'#pa',`${K.n} 틀`)+`<main class="a-w pa"><p class="a-lead">빈 종이 대신 이 칸들을 차례로 채워요. 한 칸에 한두 문장이면 충분해요.</p>
 <ol class="a-tpl">${K.box.map(([,b,h])=>`<li><b>${b}</b><small>${h}</small></li>`).join('')}</ol>
 ${x?`<button class="a-p" id="ok">틀을 살펴봤어요</button>`:`<a class="a-p" href="#tpl/${k}/go">이 틀로 연습하기</a>`}
 ${U.length?`<details class="a-dt"><summary>교재에 있는 ${esc(x.sub)} 수행평가 연습(${U.length}개)</summary><div class="a-again">${U.map(u=>row(`#u/${u.id}/book`,u.sub,u.no,u.task,u.t)).join('')}</div></details>`:''}</main>`,'a-in '+(x?paCls(x):'a-pn'));
 if(x)$('#ok').onclick=()=>{(x.st??={}).tpl??=day();stamp();save();location.hash='#pa/'+x.id}}

/* ---- 실전 연습: 수업과 같은 시간, 한 화면에 한 칸 ---- */
let paRec=null;const paCanRec=()=>!!navigator.mediaDevices?.getUserMedia&&typeof MediaRecorder!=='undefined'&&(document.permissionsPolicy||document.featurePolicy)?.allowsFeature?.('microphone')!==false;const paRecStop=()=>{try{paRec?.r?.state==='recording'&&paRec.r.stop();paRec?.s?.getTracks().forEach(t=>t.stop())}catch{}paRec=null};
function paGo(k,x){const D=paD(),K=PAK[k],dr=x?(x.dr??={b:{}}):((D.free??={})[k]??={b:{}});dr.b??={};
 const back=x?'#pa/'+x.id:'#tpl/'+k,cl='a-in '+(x?paCls(x):'a-pn'),M=x?.m||45;
 if(!dr.at){ // 시작 전
  show(paHead(x,back,'실전 연습')+`<main class="a-w pa"><p class="a-lead">수업에서처럼 시간을 재고, 틀의 칸을 하나씩 채워요. 먼저 소리 내어 말해 보고 쓰면 더 쉬워요.</p>
  <div class="a-card"><h2>얼마 동안 할까요?</h2><div class="a-seg">${[[M,`수업과 같게 ${M}분`],...(M>15?[[15,'짧게 15분']]:[])].map(([v,t],i)=>`<button data-m="${v}" aria-pressed="${!i}">${t}</button>`).join('')}</div></div>
  <button class="a-p" id="go">${IC.play}시작하기</button></main>`,cl);
  let m=M;$$('[data-m]').forEach(b=>b.onclick=()=>{m=+b.dataset.m;$$('[data-m]').forEach(c=>c.setAttribute('aria-pressed',c===b))});
  $('#go').onclick=()=>{Object.assign(dr,{at:Date.now(),m,i:0});save();paGo(k,x)};return}
 if(dr.i==null||dr.i>=K.box.length){paSelf(k,x,dr);return}
 const[id,b,h]=K.box[dr.i],n=K.box.length;
 show(paHead(x,back,'실전 연습')+`<div class="a-tm" role="timer"><span id="tl"></span><button class="a-s" id="qt">그만하기</button></div><main class="a-w pa"><ol class="a-dots2" aria-label="칸">${K.box.map((c,j)=>`<li><button data-j="${j}" class="${j===dr.i?'on':''} ${dr.b[c[0]]?'ok':''}" aria-label="${c[1]}">${j+1}</button></li>`).join('')}</ol>
 <section class="a-card a-bx"><small>${dr.i+1} / ${n}</small><h2>${b}</h2><p>${h}</p><textarea id="tx" aria-label="${b}" placeholder="여기에 써요">${esc(dr.b[id]||'')}</textarea>
 ${paCanRec()?'<div class="a-act"><button class="a-s" id="rc">말해 보기(녹음)</button><audio id="au" controls hidden></audio></div>':''}<p class="a-note" id="rn" role="status">${paCanRec()?'':'쓰기 전에 소리 내어 한 번 말해 봐요.'}</p></section>
 <div class="a-act">${dr.i?'<button class="a-s" id="pv">앞 칸</button>':''}<button class="a-p" id="nx">${dr.i<n-1?'다음 칸':'다 썼어요, 점검하기'}</button></div></main>`,cl);
 const keep=()=>{dr.b[id]=$('#tx').value;save()};$('#tx').oninput=keep;
 const tick=()=>{if(!$('#tl'))return clearInterval(paGo.t);const r=dr.m*60-(Date.now()-dr.at)/1e3;$('#tl').textContent=r>0?'남은 시간 '+clk(r):'시간이 다 됐어요. 수업에서는 여기까지예요. 마무리하고 점검으로 가요.';$('.a-tm').classList.toggle('end',r<=0)};clearInterval(paGo.t);tick();paGo.t=setInterval(tick,1000);
 const to=j=>{keep();paRecStop();dr.i=j;save();paGo(k,x)};$('#nx').onclick=()=>to(dr.i+1);if($('#pv'))$('#pv').onclick=()=>to(dr.i-1);$$('[data-j]').forEach(e=>e.onclick=()=>to(+e.dataset.j));
 $('#qt').onclick=()=>{keep();paRecStop();to(K.box.length)};
 if($('#rc'))$('#rc').onclick=async()=>{const B=$('#rc'),N=$('#rn');if(paRec){paRec.r.stop();return}
  try{const s=await navigator.mediaDevices.getUserMedia({audio:true}),r=new MediaRecorder(s),c=[];paRec={r,s};r.ondataavailable=e=>c.push(e.data);
   r.onstop=()=>{s.getTracks().forEach(t=>t.stop());paRec=null;const a=$('#au');if(!a)return;a.src=URL.createObjectURL(new Blob(c,{type:r.mimeType}));a.hidden=false;B.textContent='다시 말해 보기';N.textContent='들어 보고, 말한 것을 칸에 옮겨 써요. 녹음은 저장하지 않아요.'};
   r.start();B.textContent='말하기 끝';N.textContent='말하는 중이에요. 다 말했으면 "말하기 끝"을 눌러요.'}catch{N.textContent='이 화면에서는 녹음할 수 없어요. 소리 내어 한 번 말해 본 뒤 써요.'}}}
function paSelf(k,x,dr){const E=x?paEl(x):PAK[k].ck.map(k=>({k,g:1})),back=x?'#pa/'+x.id:'#tpl/'+k,used=Math.round((Date.now()-dr.at)/1e3),fill=PAK[k].box.filter(b=>(dr.b[b[0]]||'').trim()).length;clearInterval(paGo.t);
 show(paHead(x,back,'스스로 점검')+`<main class="a-w pa"><p class="a-lead">쓴 것을 다시 읽고, 해낸 것에 ✓를 눌러요. ${clk(Math.min(used,dr.m*60))} 동안 ${PAK[k].box.length}칸 가운데 ${fill}칸을 채웠어요.</p>
 <ul class="a-ckl">${E.map((e,i)=>`<li><button class="a-cb" data-i="${i}" aria-pressed="false" aria-label="${esc(e.k)}">${IC.ok}</button><div><b>${esc(e.k)}</b>${e.g?'<small>짐작</small>':''}</div></li>`).join('')}</ul>
 <details class="a-dt"><summary>내가 쓴 것 다시 보기</summary>${PAK[k].box.map(([id,b])=>`<h3>${b}</h3><p>${esc(dr.b[id]||'(비어 있음)')}</p>`).join('')}</details>
 <button class="a-p" id="ok">점검 끝</button></main>`,'a-in '+(x?paCls(x):'a-pn'));
 const C=[];$$('.a-cb').forEach(b=>b.onclick=()=>{const i=+b.dataset.i;C[i]=!C[i];b.setAttribute('aria-pressed',!!C[i])});
 $('#ok').onclick=()=>{const c=E.filter((_,i)=>C[i]).length,miss=E.filter((_,i)=>!C[i]).map(e=>e.k),log={t:day(),s:used,m:dr.m,f:fill,c,N:E.length,b:dr.b};
  if(x){(x.pr??=[]).unshift(log);x.pr.length=Math.min(x.pr.length,3);(x.st??={}).go??=day();x.dr={b:dr.b}}else{const D=paD();D.free[k]={b:dr.b}}stamp();save();
  show(paHead(x,back,'연습 끝')+`<main class="a-w pa"><section class="a-card a-now"><h2>연습 한 번 끝! ${face(subs()[0].key,'cheer')}</h2><p>체크리스트 ${E.length}개 가운데 ${c}개를 해냈어요.</p>${miss.length?`<p>다음 연습에서 먼저 챙길 것: <b>“${esc(miss[0])}”</b></p>`:'<p>빠진 것 없이 다 챙겼어요.</p>'}<a class="a-p" href="${back}">돌아가기</a><button class="a-s" id="re">처음부터 다시 연습</button></section></main>`,'a-in '+(x?paCls(x):'a-pn'));
  $('#re').onclick=()=>{const d=x?x.dr:paD().free[k];delete d.at;delete d.i;save();paGo(k,x)}}}

/* ---- 준비물과 꼭 쓸 용어 다섯 개 ---- */
function paPrep(x){const w=x.w??=['','','','',''];
 show(paHead(x,'#pa/'+x.id,'준비물과 꼭 쓸 용어')+`<main class="a-w pa"><section class="a-card"><h2>준비물</h2><p>${x.prep?esc(x.prep):'학교 안내에 준비물이 없으면 비워 두어요.'}</p></section>
 <section class="a-card"><h2>꼭 쓸 용어 다섯 개</h2><p>배운 낱말 가운데 이번에 꼭 넣을 것을 적어요.</p>${w.map((v,i)=>`<input type="text" class="a-wd" data-i="${i}" aria-label="용어 ${i+1}" placeholder="용어 ${i+1}" value="${esc(v)}">`).join('')}</section>
 <button class="a-p" id="ok">챙겼어요</button></main>`,'a-in '+paCls(x));
 $$('.a-wd').forEach(e=>e.oninput=()=>{w[+e.dataset.i]=e.value;save()});$('#ok').onclick=()=>{(x.st??={}).prep??=day();stamp();save();location.hash='#pa/'+x.id}}

/* ---- 되돌아보기 ---- */
function paBack(x){const g=x.got||{},E=paEl(x);
 show(paHead(x,'#pa/'+x.id,'되돌아보기')+`<main class="a-w pa"><p class="a-lead">받은 점수와 채점기준을 견주어, 다음에 할 것을 하나만 정해요.</p>
 <section class="a-card"><h2>받은 점수</h2><div class="a-sc2"><input type="number" id="g" inputmode="numeric" min="0" ${x.pts?`max="${x.pts}"`:''} aria-label="받은 점수" value="${g.g??''}"><span>/ ${x.pts||'?'}점</span></div><p class="a-note">아직 모르면 비워 두고, 알게 되면 고쳐요.</p></section>
 <section class="a-card"><h2>잘된 것</h2><ul class="a-ckl">${E.map((e,i)=>`<li><button class="a-cb" data-i="${i}" aria-pressed="${!!g.ok?.[i]}" aria-label="${esc(e.k)}">${IC.ok}</button><div><b>${esc(e.k)}</b></div></li>`).join('')}</ul></section>
 <section class="a-card"><h2>다음엔 이것 하나</h2><input type="text" id="nx" aria-label="다음엔 이것 하나" placeholder="예: 결론에 숫자를 꼭 넣기" value="${esc(g.next||'')}"><p class="a-note" id="ms" role="status"></p></section>
 <button class="a-p" id="ok">다 적었어요</button></main>`,'a-in '+paCls(x));
 const ok=g.ok?[...g.ok]:[];$$('.a-cb').forEach(b=>b.onclick=()=>{const i=+b.dataset.i;ok[i]=!ok[i];b.setAttribute('aria-pressed',!!ok[i])});
 $('#ok').onclick=()=>{const n=$('#nx').value.trim(),v=$('#g').value;if(!n){$('#ms').textContent='다음에 할 것을 하나 적어 주세요.';return $('#nx').focus()}x.got={g:v===''?null:+v,ok,next:n,t:day()};stamp();save();location.hash='#pa/'+x.id}}

/* ---- 부모님 화면: 주 1회 10분 ---- */
function paParent(){const D=paD(),t=day(),U=paUp(),wk=[];
 for(const x of U){for(const[k,o]of Object.entries(PAO)){if(x.st?.[k])continue;const on=Math.max(t,dn(x.d)-o);if(on<=t+7&&dn(x.d)>=t)wk.push([Math.min(on,dn(x.d)),x,pst(k)[1]])}if(left(x)<0)wk.push([t,x,'되돌아보기'])}
 wk.sort((a,b)=>a[0]-b[0]);const P=D.it.filter(x=>x.got),M={};U.forEach(x=>{const d=new Date(dn(x.d)*864e5),m=`${d.getUTCFullYear()}년 ${d.getUTCMonth()+1}월`;(M[m]??=[]).push(x)});
 const pr=D.it.flatMap(x=>(x.pr||[]).filter(p=>p.t>t-7)).length,lc=D.pc.at(-1);
 show(`<header class="a-hd"><a class="a-g" href="#set" aria-label="설정으로">${IC.back}</a><h1><small>${esc(whoNow().n)}</small>부모님 화면</h1></header><main class="a-w pa">
 <p class="a-lead">일주일에 한 번, 10분이면 돼요. 잘한 것 하나를 먼저 말하고, 고칠 것은 하나만 말해 주세요.${lc?` 지난 점검: ${dt(lc)}.`:''}</p>
 ${D.it.some(x=>x.sample)?`<div class="a-card a-egbox"><p>지금 달력에는 ${paEgT()}. 올해 학교 평가계획이 나오면 아래 <b>수행평가 넣기</b>로 실제 일정을 넣고, <b>예시 모두 지우기</b>로 예시를 지워 주세요. 예시를 눌러 날짜와 평가 요소만 고쳐 써도 돼요(그때 '예시로 표시'를 꺼 주세요).</p></div>`:''}
 <section class="a-card"><h2>이번 주 할 일</h2>${wk.length?`<ul class="a-pl2">${wk.map(([d,x,s])=>`<li><b>${dt(d)}</b> ${esc(x.sub)} ${esc(x.t)}: ${s}</li>`).join('')}</ul>`:'<p>이번 주에 할 단계가 없어요.</p>'}<p class="a-note">지난 7일 동안 실전 연습 ${pr}번, 공부 도장 ${Object.keys(R.day).filter(d=>+d>t-7).length}일.</p></section>
 <section class="a-card"><h2>달력</h2>${U.length?Object.entries(M).map(([m,L])=>`<h3>${m}</h3><div class="a-again">${L.map(x=>`<a class="a-row ${paCls(x)}" href="#pa/${x.id}/edit"><span><b>${when(x)} ${esc(x.sub)} ${esc(x.t)} ${paTag(x)}</b><small>${PAK[x.k].n} · 배점 ${x.pts||'?'}점 · ${x.el?.length?`평가 요소 ${x.el.length}개`:'평가 요소 아직 없음'} · ${dleft(x)}</small></span>${IC.pen}</a>`).join('')}</div>`).join(''):'<p>넣은 수행평가가 없어요.</p>'}
 <div class="a-act"><a class="a-p" href="#pa/new/edit">수행평가 넣기</a>${D.it.some(x=>x.sample)?'<button class="a-s" id="eg">예시 모두 지우기</button>':''}</div></section>
 <section class="a-card"><h2>지난 결과</h2>${P.length?`<ul class="a-pl2">${P.map(x=>`<li><b>${esc(x.sub)} ${esc(x.t)}</b> ${x.got.g??'?'} / ${x.pts||'?'}점. 다음엔: ${esc(x.got.next)} <a href="#pa/${x.id}/edit">고치기</a></li>`).join('')}</ul>`:'<p>아직 끝난 수행평가가 없어요.</p>'}</section>
 <button class="a-p" id="pc">이번 주 점검했어요</button><p class="a-note" id="ms" role="status"></p></main>`,'a-in a-pn');
 $('#pc').onclick=()=>{if(D.pc.at(-1)!==t)D.pc.push(t);D.pc=D.pc.slice(-20);save();$('#ms').textContent='점검한 날을 적어 두었어요.'};
 if($('#eg'))$('#eg').onclick=e=>{if(!e.target.dataset.y){e.target.dataset.y=1;e.target.textContent='한 번 더 누르면 예시가 지워집니다';return}D.it=D.it.filter(x=>!x.sample);save();paParent()}}

/* ---- 수행평가 넣기와 고치기(부모님) ---- */
function paEdit(id){const D=paD(),x=id==='new'?{id:'',sub:'',k:'lab',t:'',d:'',pts:'',m:45,prep:'',el:[]}:pit(id);if(!x)return location.replace('#parent');
 const S=[...new Set([...subs().map(s=>s.name),...PAS])],E=(x.el||[]).map(e=>({...e}));
 const elh=()=>E.map((e,i)=>`<li class="a-el"><label class="a-f"><span>원문</span><textarea data-o="${i}" rows="2" placeholder="평가계획에 적힌 평가 요소 그대로">${esc(e.o)}</textarea></label><label class="a-f"><span>아이 말</span><input type="text" data-k="${i}" value="${esc(e.k||'')}" placeholder="~했나?로 바꾼 말"></label><div class="a-act"><button class="a-s" data-q="${i}">아이 말로 바꾸기</button><button class="a-s" data-x="${i}">이 줄 지우기</button></div></li>`).join('');
 show(`<header class="a-hd"><a class="a-g" href="#parent" aria-label="부모님 화면으로">${IC.back}</a><h1><small>부모님</small>${id==='new'?'수행평가 넣기':'수행평가 고치기'}</h1></header><main class="a-w pa"><form id="fm" class="a-card a-fm" novalidate>
 <label class="a-f"><span>과목</span><select id="su">${S.map(s=>`<option ${s===x.sub?'selected':''}>${s}</option>`).join('')}${x.sub&&!S.includes(x.sub)?`<option selected>${esc(x.sub)}</option>`:''}</select></label>
 <label class="a-f"><span>유형</span><select id="ki">${Object.entries(PAK).map(([k,v])=>`<option value="${k}" ${k===x.k?'selected':''}>${v.n}</option>`).join('')}</select></label>
 <label class="a-f"><span>이름</span><input type="text" id="ti" value="${esc(x.t)}" placeholder="예: 무지개탑 쌓기 실험 보고서"></label>
 <label class="a-f"><span>날짜</span><input type="date" id="da" value="${x.d||''}"></label>
 <label class="a-c"><input type="checkbox" id="ap" ${x.ap?'checked':''}> 평가계획에 주만 나와 있어요(그 주의 날짜 하나를 고르면 '~째 주쯤'으로 보여요)</label>
 <label class="a-f"><span>배점</span><input type="number" id="pt" inputmode="numeric" min="0" value="${x.pts??''}" placeholder="점"></label>
 <label class="a-f"><span>수업 시간</span><input type="number" id="mi" inputmode="numeric" min="1" value="${x.m||45}" placeholder="분"></label>
 <label class="a-f"><span>준비물</span><input type="text" id="pr" value="${esc(x.prep||'')}"></label>
 <h2>평가 요소</h2><p class="a-note">평가계획에 적힌 평가 요소(채점기준)를 한 줄씩 그대로 옮기고, 옆에 아이가 알아듣는 말로 바꿔 주세요. 비워 두면 아이 화면에 이 유형의 짐작 체크리스트가 '짐작'이라고 나와요.</p>
 <ul id="el" class="a-els">${elh()}</ul><button type="button" class="a-s" id="ad">평가 요소 한 줄 더하기</button>
 ${x.sample?`<label class="a-c"><input type="checkbox" id="eg" checked> 예시로 표시(학교 평가계획으로 바꾸면 끄세요)</label>`:''}
 <p class="a-note" id="ms" role="status"></p><div class="a-act"><button class="a-p" id="sv">저장</button>${id!=='new'?'<button type="button" class="a-s" id="dl">이 수행평가 지우기</button>':''}</div></form></main>`,'a-in a-pn');
 const sync=()=>{$$('[data-o]').forEach(e=>E[+e.dataset.o].o=e.value);$$('[data-k]').forEach(e=>E[+e.dataset.k].k=e.value)};
 const redraw=()=>{$('#el').innerHTML=elh();bind()},bind=()=>{$$('[data-q]').forEach(b=>b.onclick=()=>{sync();const i=+b.dataset.q;E[i].k=kidQ(E[i].o);redraw()});$$('[data-x]').forEach(b=>b.onclick=()=>{sync();E.splice(+b.dataset.x,1);redraw()})};bind();
 $('#ad').onclick=()=>{sync();E.push({o:'',k:''});redraw();$$('[data-o]').at(-1).focus()};
 $('#fm').onsubmit=e=>{e.preventDefault();sync();const t=$('#ti').value.trim(),d=$('#da').value;if(!t||!d){$('#ms').textContent=!t?'이름을 적어 주세요.':'날짜를 골라 주세요.';return($(!t?'#ti':'#da')).focus()}
  const y=id==='new'?{id:paUid()}:x;Object.assign(y,{sub:$('#su').value,k:$('#ki').value,t,d,ap:$('#ap').checked?1:0,pts:$('#pt').value===''?null:+$('#pt').value,m:Math.max(1,+$('#mi').value||45),prep:$('#pr').value.trim(),el:E.filter(e=>e.o.trim()||e.k.trim()).map(e=>({o:e.o.trim(),k:(e.k||'').trim()||kidQ(e.o)}))});
  if(x.sample&&!$('#eg').checked)delete y.sample;if(id==='new')D.it.push(y);save();location.hash='#parent'};
 if($('#dl'))$('#dl').onclick=e=>{if(!e.target.dataset.y){e.target.dataset.y=1;e.target.textContent='한 번 더 누르면 지워집니다';return}D.it=D.it.filter(y=>y!==x);save();location.hash='#parent'}}

/* ---- 길 찾기: #pa, #pa/ID, #pa/ID/단계, #pa/ID/edit, #tpl/유형, #tpl/유형/go, #parent ---- */
function paRoute(a,b){paRecStop();if(!a)return paList();if(a==='new'&&b==='edit')return paEdit('new');const x=pit(a);if(!x)return location.replace('#pa');
 ({ck:()=>paCk(x),tpl:()=>paTplView(x.k,x),go:()=>paGo(x.k,x),prep:()=>paPrep(x),back:()=>paBack(x),edit:()=>paEdit(a)}[b]||(()=>paItem(x)))()}
function paTpl(k,b){paRecStop();if(!PAK[k])return location.replace('#pa');b==='go'?paGo(k,null):paTplView(k,null)}

/* ---- 설정에 더하는 칸: 누가 공부하나, 기존 앱 기록, 부모님 화면 ---- */
function paSet(){let old=null;try{old=localStorage.getItem(OLDKEY)}catch{}
 return`<section class="a-card"><h2>누가 공부하나</h2><p>기록은 사람마다 따로 남아요. 이름은 이 기기에만 저장돼요.</p><div class="a-seg">${WHO.who.map(w=>`<button data-wh="${w.id}" aria-pressed="${w.id===WHO.cur}">${esc(w.n)}</button>`).join('')}<button id="wa">한 사람 더하기</button></div>
 <label>이름<input type="text" id="wn" value="${esc(whoNow().n)}" aria-label="지금 공부하는 사람 이름"></label>${WHO.who.length>1?'<div class="a-act"><button class="a-s" id="wd">이 사람과 기록 지우기</button></div>':''}</section>
 <section class="a-card"><h2>부모님 화면</h2><p>수행평가 날짜와 평가 요소를 넣고, 일주일에 한 번 함께 살펴봐요.</p><a class="a-s" href="#parent">부모님 화면 열기</a></section>
 <section class="a-card"><h2>기존 앱 기록 가져오기</h2>${old?`<p>이 기기에 있는 '중등 내신 마스터'의 기록을 ${esc(whoNow().n)}의 기록으로 복사해요. 기존 앱의 기록은 그대로 남아요.</p><button class="a-s" id="og">기존 앱 기록 가져오기</button>`:`<p>기존 '중등 내신 마스터'의 설정에서 '내 기록 꺼내기'를 누르고, 복사한 글자를 아래 '기록 옮기기' 칸에 붙여 넣으세요. 기존 앱의 기록은 그대로 남아요.</p>`}<p id="om" role="status"></p></section>`}
function paSetBind(){$$('[data-wh]').forEach(b=>b.onclick=()=>{if(b.dataset.wh===WHO.cur)return;WHO.cur=b.dataset.wh;whoSave();location.hash='#home';location.reload()});
 $('#wa').onclick=()=>{let i=WHO.who.length+1;while(WHO.who.some(w=>w.n==='학생 '+i))i++;const id='w'+Date.now().toString(36);WHO.who.push({id,n:'학생 '+i});WHO.cur=id;whoSave();location.hash='#set';location.reload()};
 $('#wn').onchange=()=>{const v=$('#wn').value.trim();if(v){whoNow().n=v;whoSave();setting()}};
 if($('#wd'))$('#wd').onclick=e=>{if(!e.target.dataset.y){e.target.dataset.y=1;e.target.textContent=`한 번 더 누르면 ${whoNow().n}의 기록이 모두 지워집니다`;return}const id=WHO.cur;try{localStorage.removeItem(WK+'-'+id);localStorage.removeItem(WK+'-'+id+'-p')}catch{}WHO.who=WHO.who.filter(w=>w.id!==id);WHO.cur=WHO.who[0].id;whoSave();location.hash='#home';location.reload()};
 if($('#og'))$('#og').onclick=e=>{let o;try{o=JSON.parse(localStorage.getItem(OLDKEY))}catch{}if(!o?.q){$('#om').textContent='기존 앱의 기록을 읽지 못했어요.';return}
  if(Object.keys(R.q).length&&!e.target.dataset.y){e.target.dataset.y=1;e.target.textContent='한 번 더 누르면 지금 기록 대신 기존 기록이 들어갑니다';return}
  R={q:{},u:{},day:{},set:{},ex:[],...o,pa:R.pa};save();look();setting();$('#om').textContent='기존 앱의 기록을 가져왔어요.'}}
