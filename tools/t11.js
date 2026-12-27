// 새 단원 설명: 바로 확인, 외우는 방법, 듣기, 넘침
const{run,O}=require('./shot.js');run(async(b,u)=>{let err=0;for(const[W,H,cs]of[[360,740,'light'],[390,844,'dark'],[1280,800,'light']]){const c=await b.newContext({viewport:{width:W,height:H},colorScheme:cs}),p=await c.newPage();p.on('pageerror',e=>{err++;console.log('ERR',e.message)});
for(const n of(process.env.U||"6,43").split(",").map(Number)){await p.goto(u+'?'+n+'#unit-'+n);await p.waitForSelector('.chk');const k=await p.locator('.chk').count(),ex=await p.locator('.ex').count(),s=await p.locator('.ex .say').count();
 await p.locator('.chk summary').nth(0).click();const v=await p.locator('.chk p').nth(0).isVisible(),v2=await p.locator('.chk p').nth(1).isVisible();
 await p.locator('.ex .say').last().click();await p.waitForFunction(()=>[...document.querySelectorAll('.say')].some(e=>e.textContent.includes('멈춤')),null,{timeout:8000});
 console.log(W,n,'확인',k,'열림',v,'나머지 닫힘',!v2,'예문',ex,'듣기',s,'외우기',await p.locator('.memo').count(),'넘침',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));
 if(W<1000)await p.screenshot({path:O+`U${n}-${W}.png`,fullPage:true})}}console.log('오류',err)});
