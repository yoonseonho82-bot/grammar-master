const{run,O}=require('./shot.js');const F=JSON.parse(require('fs').readFileSync('/tmp/claude-0/s/436651213635/scratchpad/fake.json'));const w=+process.argv[2],h=+process.argv[3];
run(async(b,u)=>{const c=await b.newContext({viewport:{width:w,height:h},reducedMotion:'reduce'});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
 await p.route('**/lec/*.json',r=>{const n=+/u(\d+)/.exec(r.request().url())[1];r.fulfill({json:F[n]})});await p.route('**/lec/*.mp3',r=>r.abort());
 await p.goto(u);let big=0,tot=0,cp=0;
 for(let n=1;n<=60;n++){await p.evaluate(n=>{location.hash='lecture-'+n},n);await p.waitForFunction(n=>document.querySelector('.lh a')?.textContent===n+'단원',n);if(n===1){await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500)}
  const r=await p.evaluate(async F=>{const o=[],bd=document.querySelector('#bd'),sk=document.querySelector('#sk'),cp=document.querySelector('#cp');let tall=0,cb=0;if(document.documentElement.scrollWidth>innerWidth)o.push('가로 넘침 페이지');
   for(let i=0;i<F.l.length;i++){sk.value=F.l[i][3]+1;sk.dispatchEvent(new Event('input'));if(cp.scrollHeight>cp.clientHeight+1){cb++;}
     if(i+1===F.l.length||F.l[i+1][2]!==F.l[i][2]){if(bd.scrollWidth>bd.clientWidth+1)o.push('가로 넘침 '+F.s[F.l[i][2]].t+' '+(bd.scrollWidth-bd.clientWidth));if([...bd.querySelectorAll('.it,tr[data-r],.an')].some(e=>!e.classList.contains('on')))o.push('안 나온 판서 '+F.s[F.l[i][2]].t);if(bd.scrollHeight>bd.clientHeight+1)tall++}}
   return{o,tall,cb,n:F.s.length}},F[n]);big+=r.tall;tot+=r.n;cp+=r.cb;if(r.o.length)console.log(n,r.o.join(' | '))}
 console.log(w,'장면',tot,'세로 스크롤 필요',big,'자막 스크롤',cp)});
