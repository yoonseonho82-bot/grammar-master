const {run,O}=require('./shot.js');
run(async(b,u)=>{
 const rec={};for(let n=1;n<=4;n++){rec['u'+n]={q:{}};for(let i=0;i<30;i++)rec['u'+n].q[i]=[n===4&&i>11?-2:1,Date.now()-i*1000]}
 for(const [w,h] of [[390,844]]){
  const c=await b.newContext({viewport:{width:w,height:h},hasTouch:true,isMobile:true});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
  await p.addInitScript(r=>{if(!localStorage['grammar-master-v1'])localStorage['grammar-master-v1']=r},JSON.stringify(rec));
  const go=async(k,f,full)=>{await p.goto(u+'#'+k);await p.waitForTimeout(700);if(f)await f();await p.waitForTimeout(300);await p.screenshot({path:O+'v1-'+k+(f?'b':'')+'.png',fullPage:!!full})};
  await go('units');await go('unit-4');await go('review');await go('exams');await go('tables');await go('unit-4',async()=>{await p.click('[data-l="1"]');await p.waitForTimeout(500);await p.click('.o button >> nth=0')});
 }});
