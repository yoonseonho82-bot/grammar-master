const{run,O}=require('./shot.js');run(async(b,u)=>{
 for(const[w,h,dk]of[[1280,800,0],[360,740,1]]){const c=await b.newContext({viewport:{width:w,height:h},colorScheme:dk?'dark':'light'}),p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()==='error'&&!/ERR_|Failed to load/.test(m.text())&&console.log(m.text()));
 await p.goto(u+'#unit-1');await p.waitForSelector('#lecgo');await p.screenshot({path:O+w+'-unit.png'});await p.click('#lecgo');await p.waitForSelector('#pp');await p.waitForTimeout(2500);
 console.log(await p.evaluate(()=>[document.querySelector('#tm').textContent,document.querySelector('#pp').getAttribute('aria-label'),document.querySelector('#cp').textContent,document.documentElement.scrollWidth]));
 await p.screenshot({path:O+w+'-a.png'});
 for(const[k,s]of[['b',40],['c',80],['d',140]]){await p.evaluate(s=>{const e=document.querySelector('#sk');e.value=s;e.dispatchEvent(new Event('input'));e.dispatchEvent(new Event('change'))},s);await p.waitForTimeout(1300);await p.screenshot({path:O+w+'-'+k+'.png'})}
 await p.goto(u+'#lectures');await p.waitForSelector('#lgo');await p.waitForTimeout(300);await p.screenshot({path:O+w+'-l.png'});await c.close()}
});
