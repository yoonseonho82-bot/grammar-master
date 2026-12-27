// 문장 배열 문제의 듣기 단추: node t8.js 단원…
const{run,O}=require('./shot.js');run(async(b,u)=>{for(const n of process.argv.slice(2)){const c=await b.newContext({viewport:{width:390,height:740}});await c.addInitScript(()=>{const A=Audio,all=[];window.Audio=function(...x){const a=new A(...x);all.push(a);return a};window.playing=()=>all.some(a=>!a.paused&&a.currentTime>.3)});
 const p=await c.newPage();let err=0,seen=0,ok=0,cut=0;p.on('pageerror',e=>{err++;console.log('ERR',e.message)});await p.goto(u+'#unit-'+n);await p.click('[data-l="3"]');await p.waitForSelector('.quiz');
 for(let i=0;i<30;i++){await p.waitForSelector('#idk,.o button:not([disabled])');const k=await p.$('#idk');if(k)await k.click();else await p.click('.o button');await p.waitForSelector('#fb .fb');
  if(await p.$('#fb .say')){seen++;await p.click('#fb .say');if(await p.waitForFunction(()=>playing(),null,{timeout:4000}).then(()=>1,()=>0))ok++;if(seen===1)await p.screenshot({path:O+'say-o.png'})}
  const last=(await p.textContent('#nx'))==='결과 보기',had=!!await p.$('#fb .say.on');await p.click('#nx');if(had&&!last){await p.waitForTimeout(100);if(!await p.evaluate(()=>playing()))cut++}if(last)break}
 console.log(n+'단원 배열 문제',seen,'재생',ok,'넘기면 멈춤',cut,'오류',err);await c.close()}});
