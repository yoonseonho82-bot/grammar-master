// 수학 단원 점검(수식, 채점, 기호 단추, 서술형 빠진 칸). jsdom 필요: node nae2/test/math.js nae2/out (python3 nae2/build.py 먼저)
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
(async()=>{
 const w=mk();await sleep(50);const U='m2-1-mat-04';
 ck('수학 과목이 차림표에',w.eval("TERMS[0].subs.some(s=>s.id==='mat'&&s.groups.flatMap(g=>g[1]).filter(u=>u.q).length===22)"));
 await go(w,'u/m2-1-mat-03/book');await sleep(80);ck('교재에 분수와 순환소수 점',$$(w,'.book .fr').length>0&&$$(w,'.book .rd').length>0,tx(w,'.book').slice(0,80));
 await go(w,'u/m2-1-mat-16/book');await sleep(80);ck('교재에 좌표평면 그림',$$(w,'.book svg.mg').length>0);
 const sa=async(n,v)=>{w.eval(`start({list:[['${U}',${n}]],title:'점검',back:'home'})`);await sleep(80);ck(n+'번: 기호 단추',$$(w,'.mk [data-k]').length===10);$(w,'#in').value=v;await click(w,'#sb');await sleep(50);return tx(w,'.a-re h3')};
 ck('단답 4에 "x=4"는 정답',(await sa(35,'x=4')).includes('맞았어요'));
 ck('단답 4에 "14"는 오답',(await sa(35,'14')).includes('다시 볼까요'));
 ck('오답이면 정답을 보임',tx(w,'.a-re').includes('답은 4'),tx(w,'.a-re').slice(0,60));
 ck('단답 x^12에 "x12"도 정답',(await sa(8,'x12')).includes('맞았어요'));
 w.eval(`start({list:[['${U}',26]],title:'점검',back:'home'})`);await sleep(80);$(w,'#in').value='풀어 쓰면 a를 10개 곱한다';await click(w,'#sb');await sleep(50);
 ck('서술형: 빠진 칸 세기',!!$(w,'#mks')&&tx(w,'#mks').includes('3개'),tx(w,'#mks'));
 const c=$$(w,'[data-p]');if(c[0]){c[0].checked=true;c[0].onchange()}ck('표시하면 줄어듦',tx(w,'#mks').includes('2개'),tx(w,'#mks'));
 for(const k of['m2-1-mat-04','m2-1-mat-17']){w.eval(`start({list:[['${k}',7]],title:'점검',back:'home'})`);await sleep(60)}
 ck('오류 없음',!errs.length,errs.join(' / '));
 console.log('실패',bad);process.exit(bad?1:0)})();
