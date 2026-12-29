// 모든 단원과 암기표에 깨진 태그나 기호가 보이는지
const{run}=require('./shot.js');run(async(b,u)=>{const c=await b.newContext({viewport:{width:360,height:740}}),p=await c.newPage();let err=0,bad=0;p.on('pageerror',e=>{err++;console.log('ERR',e.message)});await p.goto(u);await p.waitForSelector('#go');
for(const h of[...Array(60).keys()].map(i=>'unit-'+(i+1)).concat([...Array(60).keys()].map(i=>'test-'+(i+1)),'tables')){await p.evaluate(h=>{location.hash=h},h);await p.waitForFunction(h=>h==='tables'?document.querySelector('td'):(document.querySelector('.ch h1')?.textContent||'').startsWith(h.slice(5)+'.')&&(h[0]==='u'?document.querySelector('.lesson'):document.querySelector('.lv')),h);
 const r=await p.evaluate(()=>[(document.querySelector('#app').innerText.match(/.{0,15}(strong|wbr|\*\*|undefined|&lt;|<\/).{0,10}/g)||[]),document.documentElement.scrollWidth-innerWidth]);if(r[0].length||r[1]>0){bad++;console.log(h,r)}}
console.log('이상 화면',bad,'오류',err)});
