// 기기별 화면 (태블릿, 노트북, 큰 모니터, 눕힌 휴대폰): node t16dev.js
const{run}=require('./shot.js');run(async(b,u)=>{const D=[['tabP',820,1180,1],['tabL',1180,820,1],['tabS',1024,768,1],['tabM',800,1280,1],['note',1366,640,0],['noteB',1536,730,0],['big',1920,950,0],['phL',844,390,1]];
await Promise.all(D.map(async([n,w,h,t])=>{const c=await b.newContext({viewport:{width:w,height:h},hasTouch:!!t}),p=await c.newPage();p.on('pageerror',e=>console.log('ERR',n,e.message));
for(const v of['home','units','lecture-1','unit-1','test-1','review','exams','tables','settings']){await p.goto(u+'?'+v+'#'+v);await p.waitForTimeout(500);if(v==='lecture-1'){await p.evaluate(()=>document.querySelector('[data-s="7"]').click());await p.waitForTimeout(700);await p.evaluate(()=>document.querySelector('#pp').click())}
const r=await p.evaluate(()=>{const o=[...document.querySelectorAll('button,a,summary')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height<38&&!e.closest('p,.paper')}).length,c=document.querySelector('.ct');return[document.documentElement.scrollWidth-innerWidth,o,c?Math.round(c.getBoundingClientRect().bottom-innerHeight):'',document.querySelector('.bd')?.clientHeight||'']});
if(r[0]>0||r[1]||v==='lecture-1')console.log(n,v,'넘침',r[0],'작은 단추',r[1],'재생줄 넘침',r[2],'칠판 높이',r[3]);
if(['home','lecture-1','unit-1','test-1','units'].includes(v))await p.screenshot({path:`/tmp/d-${n}-${v}.png`})}
await p.goto(u+'?q#test-1');await p.click('[data-l="1"]');await p.waitForSelector('.o');await p.screenshot({path:`/tmp/d-${n}-quiz.png`})}))})
