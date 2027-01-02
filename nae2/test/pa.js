// 수행평가 도구와 '누가 공부하나' 점검(jsdom, 브라우저 없이): npm i jsdom@26 한 뒤 node nae2/test/pa.js nae2/out  (python3 nae2/build.py 먼저)
const{JSDOM,VirtualConsole}=require('jsdom'),fs=require('fs'),path=require('path'),O=process.argv[2];let bad=0,errs=[];
const ck=(n,v,x='')=>{if(!v)bad++;console.log(v?'통과':'실패',n,v?'':x)};
const html=fs.readFileSync(O+'/index.html','utf8'),scripts=[...html.matchAll(/<script src="([^"]+)"><\/script>/g)].map(m=>m[1]);
function mk(store={}){const vc=new VirtualConsole();vc.on('jsdomError',e=>{if(!/Not implemented/.test(e.message))errs.push(e.message)});
 const d=new JSDOM(html.replace(/<script[^>]*><\/script>/g,''),{url:'https://example.test/app/',runScripts:'dangerously',virtualConsole:vc,pretendToBeVisual:true});const w=d.window;
 for(const[k,v]of Object.entries(store))w.localStorage.setItem(k,v);
 w.fetch=async u=>{const p=path.join(O,decodeURIComponent(String(u).split('?')[0]).replace(/^https:\/\/example\.test\/app\//,''));return fs.existsSync(p)?{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(p,'utf8')),text:async()=>fs.readFileSync(p,'utf8')}:{ok:false,status:404}};
 w.scrollTo=()=>{};w.HTMLElement.prototype.scrollIntoView=()=>{};w.matchMedia=()=>({matches:false,addEventListener(){}});w.requestAnimationFrame=f=>setTimeout(f,0);w.location.reload=()=>{w.__reloaded=1};
 w.addEventListener('error',e=>errs.push(e.message));
 for(const s of scripts){const e=w.document.createElement('script');e.textContent=fs.readFileSync(O+'/'+s,'utf8');w.document.body.appendChild(e)}return w}
const sleep=t=>new Promise(r=>setTimeout(r,t));
const go=async(w,h)=>{w.location.hash=h;await sleep(30)},$=(w,s)=>w.document.querySelector(s),$$=(w,s)=>[...w.document.querySelectorAll(s)],tx=(w,s='body')=>$(w,s)?.textContent||'';
const click=async(w,s)=>{const e=typeof s==='string'?$(w,s):s;if(!e)throw Error('없음 '+s);e.click();await sleep(30)};
const Rk=w=>JSON.parse(w.localStorage.getItem('naesin2-a'));
(async()=>{
 let w=mk();await sleep(50);
 ck('처음 화면 오류 없음',!errs.length,errs.join(' / '));
 ck('앱 이름',tx(w,'.a-top').includes('중등 내신 마스터 플러스'));
 ck('홈 첫 카드가 수행평가',$(w,'main.a-w > :first-child')?.classList.contains('a-pa'),$(w,'main.a-w > :first-child')?.className);
 const priv=true;
 ck('견본에 예시 표시',tx(w,'.a-pa').includes('예시')&&Rk(w).pa.it.every(x=>x.sample),tx(w,'.a-pa'));
 ck('홈 카드 단추',/부터: 채점기준 읽기|오늘 할 일: 채점기준 읽기/.test(tx(w,'.a-pa')),tx(w,'.a-pa'));
 ck('기록은 새 키에만',w.localStorage.getItem('naesin-v1')===null&&!!w.localStorage.getItem('naesin2-a'));
 await go(w,'exam');ck('시험 탭에 수행평가 칸',!!$(w,'#pa0'));await click(w,'#pa0');await sleep(30);ck('수행평가 목록',w.location.hash==='#pa'&&$$(w,'.a-again .a-row').length>=4+8,$$(w,'.a-again .a-row').length);
 ck('목록에 예시 안내와 부모님 화면 단추',tx(w,'.a-egbox').includes('작년(2026년)')&&!!$(w,'.a-egbox [href="#parent"]'));
 await click(w,'[data-e="1"]');ck('기말고사 칸으로 돌아감',w.location.hash==='#exam'&&tx(w,'.a-chs [aria-pressed=true]')==='기말고사');
 const x0=w.eval("paUp().find(x=>x.k==='lab')");const id=x0.id;
 w.eval(`(()=>{const x=pit('${id}');x.d=ds(day()+9);save()})()`);await go(w,'home');ck('7일 넘게 남으면 홈 카드는 날짜 안내',tx(w,'.a-pa .a-s').includes('부터: 채점기준 읽기'),tx(w,'.a-pa'));
 w.eval(`(()=>{const x=pit('${id}');x.d=ds(day()+6);save()})()`);await go(w,'pa/'+id);ck('한 수행평가 화면',tx(w,'.a-now').includes('채점기준 읽기')&&$$(w,'.a-now .a-p').length===1,tx(w,'.a-now'));
 await go(w,`pa/${id}/ck`);const n=$$(w,'.a-cb').length;ck('체크리스트 줄',n>=4,n);ck(priv?'학교 기준 없으면 짐작':'원문과 아이 말',priv?tx(w,'.a-note').includes('짐작'):tx(w,'.a-ckl').includes('평가계획 원문(예시)'),tx(w,'main'));
 await click(w,'.a-cb');ck('체크 누름',$(w,'.a-cb').getAttribute('aria-pressed')==='true');await click(w,'#ok');ck('다 읽으면 도장',Rk(w).pa.it.find(x=>x.id===id).st.ck>0&&w.location.hash==='#pa/'+id);
 ck('다음은 틀',tx(w,'.a-now').includes('틀 살펴보기'));await go(w,`pa/${id}/tpl`);ck('틀 칸 8개',$$(w,'.a-tpl li').length===8);ck('교재 연습 연결',$$(w,'.a-dt .a-row').length>0);await click(w,'#ok');
 w.eval(`(()=>{const x=pit('${id}');x.d=ds(day()+9);save()})()`);await go(w,'home');await go(w,'pa/'+id);ck('7일 넘게 남으면 쉬기',tx(w,'.a-now').includes('쉬어도')&&tx(w,'.a-now').includes('실전 연습'),tx(w,'.a-now'));
 w.eval(`(()=>{const x=pit('${id}');x.d=ds(day()+3);save()})()`);await go(w,'home');await go(w,'pa/'+id);ck('3일 전에는 실전 연습',tx(w,'.a-now h2')==='실전 연습',tx(w,'.a-now'));
 await go(w,`pa/${id}/go`);ck('시작 전 시간 고르기',$$(w,'[data-m]').length===2&&tx(w,'[data-m]').includes('45분'));await click(w,'[data-m="15"]');await click(w,'#go');
 ck('첫 칸',tx(w,'.a-bx h2')==='탐구 질문'&&tx(w,'#tl').startsWith('남은 시간 15:00')||tx(w,'#tl').startsWith('남은 시간 14:5'),tx(w,'#tl'));
 const ta=$(w,'#tx');ta.value='설탕물의 진하기에 따라 층이 생길까?';ta.dispatchEvent(new w.Event('input'));await click(w,'#nx');ck('다음 칸',tx(w,'.a-bx h2')==='가설'&&$(w,'[data-j="0"]').classList.contains('ok'));
 await click(w,'#pv');ck('앞 칸에 쓴 것 남음',$(w,'#tx').value.includes('설탕물'));
 await go(w,'home');await go(w,`pa/${id}/go`);ck('나갔다 와도 이어짐',tx(w,'.a-bx h2')==='탐구 질문'&&!!$(w,'#tl'));
 w.eval(`(()=>{const x=pit('${id}');x.dr.at=Date.now()-16*6e4;save()})()`);await go(w,'home');await go(w,`pa/${id}/go`);await sleep(20);ck('시간이 다 되면 알림',tx(w,'#tl').includes('시간이 다 됐어요')&&$(w,'.a-tm').classList.contains('end'));
 ck('녹음이 안 되는 곳에서는 말해 보기 안내',!$(w,'#rc')&&tx(w,'#rn').includes('소리 내어'),tx(w,'#rn'));
 await click(w,'#qt');ck('스스로 점검 화면',tx(w,'.a-lead').includes('8칸 가운데 1칸'),tx(w,'.a-lead'));$$(w,'.a-cb').slice(0,2).forEach(b=>b.click());await sleep(10);await click(w,'#ok');
 let x=Rk(w).pa.it.find(x=>x.id===id);ck('연습 기록',x.pr[0].c===2&&x.pr[0].f===1&&x.st.go>0,JSON.stringify(x.pr));ck('연습 끝 화면',tx(w,'main').includes('2개를 해냈어요')&&tx(w,'main').includes('먼저 챙길 것'));
 await go(w,'pa/'+id);ck('다음은 준비물(1일 전부터라 쉬기)',tx(w,'.a-now').includes('준비물'),tx(w,'.a-now'));
 await go(w,`pa/${id}/prep`);const wd=$$(w,'.a-wd');ck('용어 다섯 칸',wd.length===5);wd[0].value='밀도';wd[0].dispatchEvent(new w.Event('input'));await click(w,'#ok');x=Rk(w).pa.it.find(x=>x.id===id);ck('용어 저장',x.w[0]==='밀도'&&x.st.prep>0);
 await go(w,'pa/'+id);ck('준비 다 함',tx(w,'.a-now').includes('준비를 다 했어요'));
 w.eval(`(()=>{const x=pit('${id}');x.d=ds(day());save()})()`);await go(w,'home');await go(w,'pa/'+id);ck('당일',tx(w,'.a-now').includes('수행평가 날'));
 w.eval(`(()=>{const x=pit('${id}');x.d=ds(day()-1);save()})()`);await go(w,'home');await go(w,'pa/'+id);ck('지나면 되돌아보기',tx(w,'.a-now h2')==='되돌아보기');
 await go(w,`pa/${id}/back`);await click(w,'#ok');ck('한 줄 없으면 안 됨',tx(w,'#ms').includes('하나 적어'));$(w,'#g').value='16';$(w,'#nx').value='결론에 숫자 넣기';await click(w,'.a-cb');await click(w,'#ok');
 x=Rk(w).pa.it.find(x=>x.id===id);ck('되돌아보기 저장',x.got.g===16&&x.got.next==='결론에 숫자 넣기'&&x.got.ok[0]);ck('끝난 화면',tx(w,'.a-now').includes('16 /'));
 const id2=w.eval("paD().it.find(x=>x.k==='lab'&&!x.got)?.id");if(id2){await go(w,'pa/'+id2);ck('같은 유형에 지난 한 줄',tx(w,'.a-last').includes('결론에 숫자 넣기'))}else{w.eval("paD().it.push({id:'z9',sub:'과학',k:'lab',t:'t',d:ds(day()+5),pts:10,m:45,el:[]});save()");await go(w,'pa/z9');ck('같은 유형에 지난 한 줄',tx(w,'.a-last').includes('결론에 숫자 넣기'))}
 await go(w,'home');ck('홈 카드는 다가오는 것',!tx(w,'.a-pa').includes('지남'));
 // 틀 둘러보기 9가지
 for(const k of w.eval('Object.keys(PAK)')){await go(w,'tpl/'+k);if(!$(w,'.a-tpl li'))ck('틀 '+k,0);await go(w,`tpl/${k}/go`);await click(w,'#go');const N=w.eval(`PAK.${k}.box.length`);for(let i=0;i<N;i++)await click(w,'#nx');if(!tx(w,'.a-lead').includes('스스로')&&!tx(w,'main').includes('해낸 것'))ck('틀 연습 '+k,0,tx(w,'main'));await click(w,'#ok')}
 ck('틀 9가지 연습 오류 없음',!errs.length,errs.join(' / '));
 // 부모님 화면
 await go(w,'parent');ck('부모님 화면 이번 주 할 일',$$(w,'.a-pl2 li').length>0,tx(w,'main'));ck('부모님 화면',tx(w,'main').includes('이번 주 할 일')&&tx(w,'main').includes('달력')&&tx(w,'main').includes('지난 결과')&&tx(w,'main').includes('결론에 숫자 넣기'));
 await click(w,'#pc');ck('점검한 날',Rk(w).pa.pc.length===1&&tx(w,'#ms').includes('적어 두었어요'));
 await go(w,'pa/new/edit');await click(w,'#sv');ck('이름 없으면 저장 안 함',tx(w,'#ms').includes('이름'));$(w,'#ti').value='소개하는 글쓰기 연습';await click(w,'#sv');ck('날짜 없으면 저장 안 함',tx(w,'#ms').includes('날짜'));
 $(w,'#da').value=w.eval('ds(day()+20)');$(w,'#su').value='영어';$(w,'#ki').value='expl';$(w,'#pt').value='25';await click(w,'#ad');const o=$(w,'[data-o="0"]');o.value='주제에 맞는 내용을 조직하여 쓴다.';await click(w,'[data-q="0"]');
 ck('아이 말로 바꾸기',$(w,'[data-k="0"]').value==='주제에 맞는 내용을 조직하여 썼나?',$(w,'[data-k="0"]').value);await click(w,'#ad');$(w,'[data-o="1"]').value='';await click(w,'#sv');
 const nw=Rk(w).pa.it.find(x=>x.t==='소개하는 글쓰기 연습');ck('새 수행평가 저장',nw&&nw.k==='expl'&&nw.pts===25&&nw.el.length===1&&!nw.sample&&w.location.hash==='#parent',JSON.stringify(nw));
 await go(w,'pa/'+nw.id+'/ck');ck('넣은 기준이 체크리스트로',tx(w,'.a-ckl').includes('조직하여 썼나?')&&tx(w,'.a-ckl').includes('평가계획 원문: 주제에')&&!tx(w,'.a-ckl').includes('(예시)'));
 await go(w,'pa/'+nw.id+'/edit');$(w,'#pt').value='20';await click(w,'#sv');ck('고치기',Rk(w).pa.it.find(x=>x.id===nw.id).pts===20);
 await go(w,'parent');const E=Rk(w).pa.it.length;await click(w,'#eg');await click(w,'#eg');ck('예시 모두 지우기',Rk(w).pa.it.every(x=>!x.sample)&&Rk(w).pa.it.length<E);
 await go(w,'pa');ck('예시 안내 사라짐',!$(w,'.a-egbox'));
 await go(w,'pa/'+nw.id+'/edit');await click(w,'#dl');await click(w,'#dl');ck('지우기',!Rk(w).pa.it.some(x=>x.id===nw.id));
 ck('수행평가 화면들 오류 없음',!errs.length,errs.join(' / '));
 // 아이 말 바꾸기
 const K=w.eval(`[kidQ('가설을 세운다.'),kidQ('근거를 들어 설명할 수 있다'),kidQ('자료를 찾는다'),kidQ('표를 그린다'),kidQ('협력하여 참여하였는가'),kidQ('발표 태도')]`);ck('아이 말 바꾸기 규칙',K.join('|')==='가설을 세웠나?|근거를 들어 설명했나?|자료를 찾았나?|표를 그렸나?|협력하여 참여했나?|발표 태도 (했나?)',K.join('|'));
 // 기록 옮기기와 지우기에서 수행평가 남기기
 await go(w,'set');await click(w,'#ex1');const t=$(w,'#tx').value;const n0=Rk(w).pa.it.length;await click(w,'#rs');await click(w,'#rs');ck('기록 지워도 수행평가는 남음',Rk(w).pa.it.length===n0);
 await go(w,'set');$(w,'#tx').value=JSON.stringify({q:{'m2-1-sci-01#1':{v:1,ok:1,t:1}},u:{},day:{},set:{},ex:[]});await click(w,'#im');ck('수행평가 없는 기록을 불러와도 수행평가 남음',Rk(w).pa.it.length===n0&&Rk(w).q['m2-1-sci-01#1']);
 // 누가 공부하나
 ck('설정에 누가 공부하나',tx(w,'main').includes('누가 공부하나')&&$$(w,'[data-wh]').length===1);$(w,'#wn').value='첫째';$(w,'#wn').dispatchEvent(new w.Event('change'));await sleep(20);ck('이름 바꾸기',JSON.parse(w.localStorage.getItem('naesin2')).who[0].n==='첫째');
 await click(w,'#wa');const W=JSON.parse(w.localStorage.getItem('naesin2'));ck('한 사람 더하기',W.who.length===2&&W.cur!=='a',JSON.stringify(W));
 const st={};for(let i=0;i<w.localStorage.length;i++){const k=w.localStorage.key(i);st[k]=w.localStorage.getItem(k)}
 const w2=mk(st);await sleep(50);ck('둘째는 기록이 따로',w2.eval('Object.keys(R.q).length')===0&&w2.eval('RKEY')==='naesin2-'+W.cur);ck('이름 단추 보임',tx(w2,'.a-top').includes('학생 2'));
 await go(w2,'u/m2-1-sci-01/quiz');await sleep(50);await click(w2,'[data-g="1"]');await sleep(50);const q=w2.eval('(async()=>{const P=ply(),[a,b]=P.list[P.i];return(await load(a)).by[b]})()');const qq=await q;
 if(qq.t==='mc')await click(w2,`[data-c="${qq.a}"]`);else if(qq.t==='ox')await click(w2,`[data-c="${qq.a}"]`);else{$(w2,'#in').value=qq.t==='sa'?qq.a[0]:qq.a;await click(w2,'#sb')}
 ck('둘째가 푼 문제는 둘째 기록에',Object.keys(JSON.parse(w2.localStorage.getItem('naesin2-'+W.cur)).q).length===1&&Object.keys(JSON.parse(w2.localStorage.getItem('naesin2-a')).q).length===1,'');
 await go(w2,'set');await click(w2,'[data-wh="a"]');ck('사람 고르기',JSON.parse(w2.localStorage.getItem('naesin2')).cur==='a');
 // 기존 앱 기록 가져오기
 const old=JSON.stringify({q:{'m2-1-his-01#3':{v:2,ok:0,t:5,w:1,s:0,due:6}},u:{'m2-1-his-01':{book:1}},day:{5:1},set:{size:'1'},ex:[]});
 const w3=mk({'naesin-v1':old});await sleep(50);await go(w3,'set');ck('기존 앱 기록 단추',!!$(w3,'#og'));await click(w3,'#og');const r3=JSON.parse(w3.localStorage.getItem('naesin2-a'));
 ck('기존 기록 복사',r3.q['m2-1-his-01#3']&&r3.u['m2-1-his-01'].book&&r3.pa.it.length>0&&w3.localStorage.getItem('naesin-v1')===old,JSON.stringify(Object.keys(r3)));
 await go(w3,'bad');ck('가져온 오답이 오답노트에',tx(w3,'main').includes('틀린 문제 1개'));
 const w4=mk({'naesin-v1':old,'naesin2-a':JSON.stringify({q:{'m2-1-sci-01#1':{v:1,ok:1,t:1}},u:{},day:{},set:{},ex:[]})});await sleep(50);await go(w4,'set');await click(w4,'#og');ck('지금 기록이 있으면 한 번 더 물음',tx(w4,'#og').includes('한 번 더'));
 // 옛 견본 바꾸기, 실제 일정은 그대로
 {const w5=mk({'naesin2-a':JSON.stringify({q:{},u:{},day:{},set:{},ex:[],pa:{it:[{id:'eg1',sample:1,sub:'과학',k:'lab',t:'옛 예시',d:'2027-01-11',el:[]}],pc:[]}})});await sleep(50);ck('옛 견본은 새 견본으로',w5.eval('paD().it.length')===11&&w5.eval('paD().v')===2);
 const w6=mk({'naesin2-a':JSON.stringify({q:{},u:{},day:{},set:{},ex:[],pa:{it:[{id:'eg1',sample:1,sub:'과학',k:'lab',t:'옛 예시',d:'2027-01-11',el:[],st:{ck:1}},{id:'x',sub:'과학',k:'lab',t:'내 일정',d:'2027-03-11',el:[]}],pc:[]}})});await sleep(50);ck('쓰던 기록이 있으면 그대로',w6.eval('paD().it.length')===2);
 await go(w5,'parent');ck('부모님 화면 예시 안내',tx(w5,'.a-egbox').includes('수행평가 넣기'))}
 // 모든 화면
 w=mk();await sleep(50);const ids=w.eval("Object.values(UN).filter(u=>u.q&&!u.mock).map(u=>u.id)");for(const g of['home','room','bad','exam','set','pa','parent','sum/m2-1-sci/0','task/m2-1-his/0',...ids.flatMap(i=>[`u/${i}/book`,`u/${i}/quiz`])]){await go(w,g);await sleep(10)}
 ck('모든 화면 오류 없음('+ids.length+'단원)',!errs.length,errs.slice(0,5).join(' / '));
 console.log('실패',bad);process.exit(bad?1:0)})().catch(e=>{console.log('멈춤',e.stack);process.exit(2)});
