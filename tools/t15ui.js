// 화면 구조: 홈, 강의실, 단원 탭, 설정. node t15ui.js
const{run}=require('./shot.js');run(async(b,u)=>{let bad=0;const ck=(n,v,x)=>{if(!v)bad++;console.log(v?'통과':'실패',n,v?'':x??'')};
for(const[W,H,cs]of[[360,740,'light'],[390,844,'dark'],[768,1024,'light'],[1280,800,'light']]){const c=await b.newContext({viewport:{width:W,height:H},colorScheme:cs}),p=await c.newPage();p.on('pageerror',e=>{bad++;console.log('ERR',e.message)});
 const sh=n=>p.screenshot({path:`/tmp/ui-${W}-${n}.png`}),of=async n=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(o>0)ck(`${W} ${n} 넘침`,false,o)};
 await p.goto(u);await p.waitForSelector('#go');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await sh('home0');await of('home');
 await p.click('header nav [data-v="units"]');await p.waitForSelector('.cs .ur');ck(W+' 강의실은 한 과정만',await p.locator('.ur').count()===21);await sh('course');await of('course');
 await p.fill('#find','현재완료');ck('찾기',await p.locator('.ur').count()>1);await p.fill('#find','');
 await p.click('.ur >> nth=0');await p.waitForSelector('#cv');await p.waitForTimeout(300);await sh('lec0');await of('lec');ck('들어가자마자 소리 나지 않음',await p.getAttribute('#pp','aria-label')==='재생');
 const box=await p.evaluate(()=>document.querySelector('.ct').getBoundingClientRect().bottom<=innerHeight+1);ck('재생 단추가 첫 화면 안',box);
 await p.click('#cv');await p.waitForFunction(()=>/^0:0[2-9]/.test(document.querySelector('#tm').textContent));ck('표지 누르면 재생',!await p.locator('#cv').count());await p.waitForTimeout(2500);await sh('lec1');
 await p.click('[data-tab="unit"]');await p.waitForSelector('.lesson');await sh('text');await of('unit');ck('탭 표시',await p.textContent('.ch [aria-current]')==='교재');await p.evaluate(()=>scrollTo(0,1500));await p.waitForTimeout(100);ck('탭이 위에 붙어 있음',await p.evaluate(()=>{const r=document.querySelector('.ch').getBoundingClientRect();return r.top>=0&&r.top<70}));
 await p.click('.ch [data-tab="test"]');await p.waitForSelector('[data-l="1"]');await sh('test');await of('test');
 await p.click('[data-tab="lecture"]');await p.waitForSelector('#cv');ck('멈춘 곳부터',/0:0\d부터/.test(await p.textContent('#cv')));
 await p.goBack();await p.waitForSelector('.ur');ck('뒤로 가면 목록',true);
 // 문제 푼 뒤 홈
 await p.goto(u+'#test-1');await p.click('[data-l="1"]');await p.waitForSelector('.o,.type,.tray');await sh('quiz');await of('quiz');await p.click('#idk');await p.waitForSelector('#nx');await p.click('#quit');await p.waitForSelector('.lv');ck('그만하면 문제 탭으로',p.url().endsWith('#test-1'));ck('이 단원 틀린 문제',await p.locator('#ub').count()===1);
 await p.goto(u+'#home');await p.waitForSelector('#go');ck('복습 수 표시',await p.textContent('#wn0')==='1');await p.waitForTimeout(200);await sh('home1');
 await p.evaluate(()=>{const q={};for(let i=0;i<10;i++)q[i]=[1,Date.now()];localStorage['grammar-master-v1']=JSON.stringify({q1:{q},l1:{q:{},l:[Date.now(),0,1]}});localStorage.removeItem('grammar-master-v1-s')});await p.reload();await p.waitForSelector('#go');ck('다음 할 일은 응용',(await p.textContent('#go')).includes('응용 문제 풀기'));await p.click('#go');await p.waitForSelector('.quiz');ck('바로 문제로',(await p.textContent('.quiz')).includes('1단원 응용'));
 await p.goto(u+'#test-1');await p.waitForSelector('.lv');await sh('test1');
 await p.goto(u+'#settings');await p.waitForTimeout(150);ck('설정에 글자 크기',await p.isVisible('#size'));await sh('set');await p.goto(u+'#home');await p.waitForSelector('#go');ck('다른 화면에는 없음',!await p.isVisible('#size'));
 for(const h of['review','exams','tables']){await p.goto(u+'#'+h);await p.waitForTimeout(250);await of(h);await sh(h)}await c.close()}
console.log('실패',bad)});
