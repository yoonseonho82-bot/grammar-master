// 서술형·도전 단계: 모두 맞게 풀기, 다른 답 인정, 다음 단원으로 이어지기
const{run}=require('./shot.js');run(async(b,u)=>{let bad=0;const ck=(n,v,x)=>{if(!v)bad++;console.log(v?'통과':'실패',n,v?'':x??'')};
for(const n of[1,2]){const p=await(await b.newContext({viewport:{width:390,height:844}})).newPage();p.on('pageerror',e=>{bad++;console.log('ERR',e.message)});
const U=await(await p.request.get(u+'units.json')).json();for(const last of[0,1]){await p.goto(u+'?'+n+last+'#test-'+n);await p.waitForSelector('[data-l="4"]');await p.click('[data-l="4"]');
for(let i=0;i<5;i++){await p.waitForFunction(i=>[...document.querySelectorAll('.qh span')].some(e=>e.textContent.startsWith(i+1+' / 5')),i);
const s=await p.evaluate(()=>{const s=JSON.parse(localStorage['grammar-master-v1-s']);return s.list[s.i]});const Q=U[n-1].qs[s[1]];
if(i==0||i==4)await p.screenshot({path:`/tmp/lv4-${n}-${i}.png`});
if(Q.t==='c')await p.click(`.o button[data-i="${Q.a}"]`);else{await p.fill('#ans',Q.a[last?Q.a.length-1:0]);await p.click('#chk')}
await p.waitForSelector('#fb .fb');const t=await p.textContent('#fb');ck(`${n}단원 ${i+1}번`,/맞았|정답입니다|맞습니다/.test(t)&&!/틀렸/.test(t),t.slice(0,60));
ck('넘침',await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await p.click('#nx')}
await p.waitForTimeout(400);const r=await p.textContent('main');ck('결과',/5/.test(r)&&r.includes('다음'),r.slice(0,150))}}
console.log('실패',bad)});
