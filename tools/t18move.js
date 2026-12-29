// 기록 옮기기: 도장과 틀린 답까지 옮겨지는지. node t18move.js
const{run}=require('./shot.js');run(async(b,u)=>{const R={q1:{q:{0:[-2,5e11,2],21:[-2,5e11,'She run.'],33:[1,5e11]}},l1:{q:{},l:[5e11,30,0]},day:{q:{20261228:[1,5e11]}}};const mk=async()=>{const c=await b.newContext({permissions:['clipboard-read','clipboard-write']});return c.newPage()};
const a=await mk();await a.goto(u);await a.evaluate(r=>localStorage['grammar-master-v1']=JSON.stringify(r),R);await a.goto(u+'?1#settings');await a.click('#mo');await a.click('#mc');await a.waitForTimeout(500);const t=await a.evaluate(()=>navigator.clipboard.readText());
const c=await mk();await c.goto(u+'#settings');await c.click('#mo');await c.fill('#mt',t);await c.click('#mi');await c.waitForTimeout(500);const g=JSON.parse(await c.evaluate(()=>localStorage['grammar-master-v1']));
console.log(JSON.stringify(g.q1.q)===JSON.stringify(R.q1.q)&&JSON.stringify(g.day.q)===JSON.stringify(R.day.q)?'통과':'실패 '+JSON.stringify(g));
await c.goto(u+'?2#review');await c.waitForSelector('.rv');await c.click('.rv summary >> nth=0');console.log(await c.textContent('.vs >> nth=0'))});
