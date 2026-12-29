// 사용 편의 기능: node t9.js
const {run,O}=require('./shot.js'),K='grammar-master-v1';
run(async(b,u)=>{const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true}),p=await c.newPage();let err=0;p.on('pageerror',e=>{err++;console.log('ERR',e.message)});
 const U=await(await p.request.get(u+'units.json')).json(),X=await(await p.request.get(u+'exams.json')).json();
 let bad=0;const ck=(n,v,x)=>{if(!v)bad++;console.log(v?'통과':'실패',n,v?'':x??'')};
 const T=s=>p.textContent(s),w=ms=>p.waitForTimeout(ms),shot=n=>p.screenshot({path:O+'n-'+n+'.png'});
 const home=async()=>{await p.goto(u+'#home');await p.waitForSelector('#go')};
 const ans=async ok=>{const q=await p.evaluate(()=>{const s=JSON.parse(localStorage['grammar-master-v1-s']);return s.list[s.i].concat(s.i)});const Q=(q[0][0]==='q'?U[q[0].slice(1)-1]:X.find(e=>e.id===q[0])).qs[q[1]];
   await p.waitForFunction(i=>document.querySelector('.quiz')&&[...document.querySelectorAll('.qh span')].some(e=>e.textContent.startsWith(i+1+' / ')),q[2]);
   if(!ok){await p.click('#idk')}else if(Q.t==='c')await p.click(`.o button[data-i="${Q.a}"]`);else if(Q.t==='w'){await p.fill('#ans',Q.a[0]);await p.click('#chk')}
   else{const left=Q.w.map((x,i)=>i),want=Q.a[ok===2?Q.a.length-1:0].replace(/[.?!,]/g,'').toLowerCase().split(' ');for(const t of want){const i=left.findIndex(i=>i!=null&&Q.w[i].replace(/[.?!,]/g,'').toLowerCase()===t);await p.click(`[data-w="${left[i]}"]`);left[i]=null}await p.click('#chk')}
   await p.waitForSelector('#fb .fb');return Q};
 const next=()=>p.click('#nx');
 await p.goto(u);await p.waitForSelector('#go');ck('처음에는 이어 풀기 없음',!await p.locator('.res').count());
 await p.goto(u+'#unit-2');await p.waitForSelector('.lesson');await p.click('.ch [data-tab="test"]');await p.waitForSelector('.lv');ck('문제 탭으로 바로',true);
 await p.click('[data-l="1"]');await p.waitForSelector('.o');await shot('quiz');await ans(false);ck('모르겠어요 → 틀림, 설명 링크',(await T('#fb')).includes('2단원 교재 보기'));await shot('wrong');await next();await ans(true);ck('맞으면 링크 없음',!(await T('#fb')).includes('교재 보기'));
 await home();ck('첫 화면에 이어 풀기',(await T('.res')).includes('2단원 기본: 10문항 중 2문항까지'),await T('.res'));await shot('home');await p.click('.res button');await p.waitForSelector('.quiz');await next();for(let i=2;i<10;i++){await ans(true);await next()}
 await p.waitForSelector('.score');ck('결과에서 응용으로',await T('#fw')==='응용 10문항 풀기');await shot('result');await p.click('#re');await p.waitForSelector('.o');ck('틀린 문제만',(await T('.quiz')).includes('1 / 1'));await ans(true);await next();await p.waitForSelector('.score');ck('다시 푼 뒤에도 응용으로',await T('#fw')==='응용 10문항 풀기');
 await p.goto(u+'#test-39');await p.waitForSelector('[data-l="3"]');await p.click('[data-l="3"]');await p.waitForSelector('.quiz');let n=0;for(let i=0;i<10;i++){const Q=await ans(2);if(!(await T('#fb h3')).trim().startsWith('맞'))console.log('  대안 틀림',Q.a);else n++;await next()}ck('다른 어순 정답 인정 '+n,n===10);ck('실전 다음은 서술형',(await T('#fw')).startsWith('서술형·도전 5문항'),await T('#fw'));await p.click('#fw');await p.waitForSelector('.quiz');for(let i=0;i<5;i++){await ans(true);await next()}await p.waitForSelector('.score');ck('서술형 다음은 다음 단원',await T('#fw')==='다음 40단원으로 가기',await T('#fw'));await p.click('#fw');await p.waitForFunction(()=>(document.querySelector('h1')?.textContent||'').startsWith('40.'));await p.click('[data-tab="test"]');await p.waitForSelector('.lv');
 // 모두 빼기
 await p.click('[data-l="3"]');await p.waitForSelector('.quiz');while(!await p.locator('.chips').count()){await ans(true);await next();await w(60)}
 await p.click('[data-w="0"]');await p.click('[data-w="1"]');await shot('order');await p.keyboard.press('Backspace');ck('지우기 키',await p.locator('.tray button').count()===1);await p.click('#clr');ck('모두 빼기',await p.locator('.tray button').count()===0);
 // 시험을 풀다가 연습
 await p.goto(u+'#exams');await p.waitForSelector('[data-e="m1"]');await p.click('[data-e="m1"]');await p.waitForSelector('.clock');await p.click('.o button');await w(100);
 await p.goto(u+'#test-5');await p.waitForSelector('[data-l="1"]');ck('단원 화면에 시험 안내',(await T('.res')).includes('모의고사 1회'));await p.click('[data-l="1"]');await p.waitForSelector('#idk');await ans(true);
 await p.goto(u+'#exams');await p.waitForSelector('.res');await p.click('.res button');await p.waitForSelector('.clock');ck('연습 뒤에도 시험이 남음',await p.locator('.pal .did').count()===1);
 await p.evaluate(()=>{const s=JSON.parse(localStorage['grammar-master-v1-s']);s.end=Date.now()-1;localStorage['grammar-master-v1-s']=JSON.stringify(s)});await p.goto(u+'?a#exams');await p.waitForSelector('.res');ck('시간 끝난 시험',(await T('.res')).includes('채점 결과 보기'));await p.click('.res button');await p.waitForSelector('.score');ck('채점됨',(await T('.score')).includes('30'));
 // 진단평가 안내
 await p.goto(u+'#exams');await p.click('[data-e="dx"]');await p.waitForSelector('.clock');await p.click('#end');await p.click('#yes');await p.waitForSelector('.score');ck('진단평가 → 1단원',await T('#fw')==='1단원으로 가기',await T('.act'));
 // 오답노트
 await p.goto(u+'#review');await p.waitForSelector('.rv');await shot('review');ck('정답은 가려짐',!await p.locator('.rv details p').first().isVisible());await p.click('.rv summary >> nth=0');ck('누르면 보임',await p.locator('.rv details p').first().isVisible());
 await p.click('#all');await p.waitForSelector('.quiz');await ans(true);
 // 뒤로 가기 위치
 await p.goto(u+'#units');await p.waitForSelector('.cs .ur');await p.click('.chs [data-p="2"]');await p.evaluate(()=>scrollTo(0,300));await w(200);await p.click('[data-u="48"]');await p.waitForFunction(()=>/^\d+\./.test((document.querySelector('h1')?.textContent||'')));await w(200);const y0=await p.evaluate(()=>scrollY);await p.goBack();await p.waitForSelector('.cs .ur');await w(300);const y1=await p.evaluate(()=>scrollY);ck('새 화면은 맨 위, 뒤로 가면 보던 자리',y0===0&&y1>=250&&await p.locator('[data-u="48"]').count()===1,[y0,y1]);await p.goto(u+'#settings');await w(200);
 // 글자 크기
 for(const z of['1.15','1.3']){await p.goto(u+'#settings');await w(200);await p.click(`#size [data-z="${z}"]`);for(const h of['home','units','settings','test-1','test-2','lecture-1','unit-6-2','unit-42','test-3','lecture-6-2','unit-23','review','exams','tables','lecture-3','quiz'])for(const W of[360,390]){await p.setViewportSize({width:W,height:780});await p.goto(u+'#'+h);await w(350);const o=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(o>0){bad++;console.log('넘침',z,h,W,o)}if(z==='1.3'&&W===390)await shot('z-'+h)}}
 await p.reload();await w(400);ck('글자 크기 기억',await p.getAttribute('#size [data-z="1.3"]','aria-pressed')==='true');
 console.log('실패',bad,'오류',err)});
