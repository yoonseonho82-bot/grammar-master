// 듣기 단추: node t7.js a b (단원 범위) / node t7.js f (기능)
const{run,O}=require('./shot.js');run(async(b,u)=>{const c=await b.newContext({viewport:{width:390,height:740}}),_=await c.addInitScript(()=>{const A=Audio,all=[];window.Audio=function(...x){const a=new A(...x);all.push(a);return a};Object.defineProperty(window,'SA',{get:()=>all.find(a=>'n' in a.dataset)||all[1]||all[0]});fetch('say.json').then(r=>r.json()).then(j=>window.SAY=j).catch(()=>{})}),p=await c.newPage();let err=0;p.on('pageerror',e=>{err++;console.log('ERR',e.message)});
 const st=()=>p.evaluate(()=>[...document.querySelectorAll('.say')].map(x=>x.textContent+(x.classList.contains('on')?'*':'')).join(','));
 const first=async n=>{await p.goto(u+'#unit-'+n);await p.waitForSelector('.top h1');await p.waitForFunction(n=>document.querySelector('.top h1').textContent.startsWith(n+'.'),n)};
 if(process.argv[2]!=='f'){let ok=0,all=0;for(let n=+process.argv[2];n<=+process.argv[3];n++){await first(n);const k=await p.locator('.say').count();all+=k;if(!k){console.log(n,'단추 없음');continue}
   await p.locator('.say').first().click();try{await p.waitForFunction(()=>!SA.paused&&SA.currentTime>SAY[document.querySelector('.say').dataset.t][1]+.2,null,{timeout:4000});ok++}catch{console.log(n,'재생 안 됨',await st())}
   const w=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(w>0)console.log(n,'가로 넘침',w)}
  console.log(process.argv.slice(2),'재생',ok,'단추',all,'오류',err);return}
 await first(5);const S=p.locator('.say');console.log('처음',await st());
 await S.nth(0).click();await p.waitForFunction(()=>!SA.paused&&SA.currentTime>.5);console.log('재생',await st());
 await S.nth(1).click();await p.waitForTimeout(400);console.log('다른 문장',await st(),await p.evaluate(()=>{const s=SAY[document.querySelectorAll('.say')[1].dataset.t];return SA.currentTime>=s[1]-.05&&SA.currentTime<=s[2]}));
 await S.nth(1).click();await p.waitForTimeout(150);console.log('멈춤',await st(),await p.evaluate(()=>SA.paused));
 await S.nth(0).click();await p.waitForFunction(()=>SA.paused&&!document.querySelector('.say.on'),null,{timeout:15000});console.log('끝나면 저절로',await st(),await p.evaluate(()=>SA.currentTime-SAY[document.querySelector('.say').dataset.t][2]));
 await S.nth(0).click();await p.waitForTimeout(300);await p.evaluate(()=>{location.hash='units'});await p.waitForTimeout(300);console.log('화면 이동 시 멈춤',await p.evaluate(()=>SA.paused));
 await first(5);await p.screenshot({path:O+'say.png'});
 const d=await c.newPage();let bad=true;await d.route('**/say/06.mp3',r=>bad?r.abort():r.continue());await d.goto(u+'#unit-6');await d.waitForSelector('.say');await d.locator('.say').first().click();await d.waitForTimeout(600);console.log('실패',await d.locator('.say').first().textContent());bad=false;await d.locator('.say').first().click();await d.waitForTimeout(1000);console.log('재시도',await d.locator('.say').first().textContent());
 const e=await c.newPage();await e.route('**/say.json',r=>r.abort());await e.goto(u+'#unit-6');await e.waitForSelector('.top h1');console.log('목록 없음: 단추',await e.locator('.say').count());
 console.log('오류',err)});
