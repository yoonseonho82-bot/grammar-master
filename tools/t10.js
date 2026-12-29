// 새 강의 화면: node t10.js 폭 높이 — 모든 장면의 넘침, 따라 말하기 표시, 끝까지 이동
const{run,O}=require('./shot.js'),W=+process.argv[2],H=+process.argv[3];run(async(b,u)=>{const c=await b.newContext({viewport:{width:W,height:H}}),p=await c.newPage();let err=0;p.on('pageerror',e=>{err++;console.log('ERR',e.message)});
for(const n of(process.env.U||"103,104,105").split(",").map(Number)){await p.goto(u+'?'+n+'#home');await p.waitForSelector('#go');await p.goto(u+'?'+n+'#lecture-'+await p.evaluate(n=>IDX[n].u+(IDX[n].p?'-'+IDX[n].p:''),n));await p.waitForSelector('#pp');const d=await(await p.request.get(u+`lec/u${String(n).padStart(2,'0')}.json`)).json();let bad=0,rp=0,sc=0;
 console.log(n,'길이',d.d,'토막',await p.locator('.ls h3').allTextContents());
 for(let j=0;j<d.l.length;j++){const l=d.l[j],last=!d.l[j+1]||d.l[j+1][2]!==l[2];if(!last&&!l[5])continue;
  await p.evaluate(j=>document.querySelector(`.sc [data-j="${j}"]`).click(),j);await p.waitForTimeout(120);
  const r=await p.evaluate(()=>{const b=document.querySelector('#bd'),c=document.querySelector('#cp');return[document.documentElement.scrollWidth-innerWidth,b.scrollWidth-b.clientWidth,b.scrollHeight-b.clientHeight,c.scrollHeight-c.clientHeight,c.textContent]});
  if(r[0]>0||r[1]>1||r[4]!==l[1]){bad++;console.log('문제',j,r)}if(last&&r[2]>1)sc++;
  if(last)await p.screenshot({path:O+`L${n}-${W}-${String(l[2]).padStart(2,'0')}.png`});
  if(l[5]){await p.evaluate(v=>{const s=document.querySelector('#sk');s.value=v;},0);await p.evaluate(t=>{const s=document.querySelector('#sk');s.step='any';s.value=t;s.oninput();s.onchange();s.step=1},l[4]+.5);await p.waitForTimeout(60);if(await p.locator('#rp').isVisible())rp++;if(rp===2)await p.screenshot({path:O+`L${n}-${W}-rp.png`})}}
 console.log(n,'문제',bad,'따라 말하기 표시',rp,'/',d.l.filter(l=>l[5]).length,'칠판 스크롤 장면',sc)}
console.log('오류',err)});
