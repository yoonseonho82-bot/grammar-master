const{run,O}=require('./shot.js');run(async(b,u)=>{
 const c=await b.newContext({viewport:{width:1280,height:720}}),p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
 const g=()=>p.evaluate(()=>({t:document.querySelector('#tm').textContent,pp:document.querySelector('#pp').getAttribute('aria-label'),cp:document.querySelector('#cp').textContent.slice(0,40),b:[...document.querySelectorAll('.it.on')].map(e=>e.textContent).join('/').slice(0,120),an:document.querySelectorAll('.an.on').length,thk:!!document.querySelector('.thk'),rec:JSON.stringify(JSON.parse(localStorage['grammar-master-v1']||'{}').u2?.l)}));
 await p.goto(u+'#lecture-2');await p.waitForSelector('#pp');await p.waitForTimeout(500);console.log('직접 열기(자동재생 없음)',await g());
 await p.click('#pp');await p.waitForTimeout(1500);console.log('재생',await g());
 const seek=s=>p.evaluate(s=>{const e=document.querySelector('#sk');e.value=s;e.dispatchEvent(new Event('input'));e.dispatchEvent(new Event('change'))},s);
 const d=await(await p.request.get(u+'lec/u02.json')).json();const i=d.l.findIndex(l=>l[0]==='a');
 await seek(d.l[i-1][4]+.6);await p.waitForTimeout(700);console.log('생각 시간',await g());await p.screenshot({path:O+'q1.png'});await p.waitForTimeout(3300);console.log('답',await g());await p.screenshot({path:O+'q2.png'});
 await p.evaluate(()=>document.activeElement.blur());await p.keyboard.press(' ');await p.waitForTimeout(200);console.log('스페이스 멈춤',await g());
 await p.keyboard.press('ArrowRight');await p.waitForTimeout(200);console.log('다음',await g());await p.keyboard.press('ArrowLeft');await p.keyboard.press('ArrowLeft');await p.waitForTimeout(200);console.log('이전x2',await g());
 await p.click('#sp');console.log(await p.textContent('#sp'));
 await p.goto(u+'#units');await p.waitForSelector('#lgo');await p.goto(u+'#lecture-2');await p.waitForSelector('#pp');await p.waitForTimeout(400);console.log('이어 듣기',await g());
 await p.click('.sc summary');await p.click('.sc [data-j="3"]');await p.waitForTimeout(600);console.log('글에서 이동',await g());
 await seek(Math.floor(d.d)-1);await p.waitForTimeout(2600);console.log('끝',await g());await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(300);await p.screenshot({path:O+'end.png'});
 await p.click('#e2');await p.waitForFunction(()=>location.hash==='#lecture-3'&&document.querySelector('#pp')?.getAttribute('aria-label')==='멈춤');await p.waitForTimeout(500);console.log('다음 강의 자동 재생',await g());
 await p.click('#bs');await p.waitForSelector('.quiz .q');console.log(await p.textContent('.quiz .qh'));
 await p.goto(u+'#lectures');await p.waitForSelector('#lgo');console.log(await p.textContent('#lgo'),'|',await p.textContent('[data-lec="2"] em'));
 await p.goto(u+'#lecture-8');await p.waitForTimeout(800);console.log('없는 자료:',await p.textContent('main h1'));
});
