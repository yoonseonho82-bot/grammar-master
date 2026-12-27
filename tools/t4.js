const{run,O}=require('./shot.js');run(async(b,u)=>{const st=Date.now();const A=[+process.argv[2],+process.argv[3]];
 const c=await b.newContext({viewport:{width:1100,height:760}}),p=await c.newPage();let err=0;p.on('pageerror',e=>{err++;console.log('ERR',e.message)});await p.goto(u+'#units');await p.waitForSelector('#lgo');
 let ok=0;for(let n=A[0];n<=A[1];n++){await p.evaluate(n=>{location.hash='unit-'+n},n);await p.waitForFunction(n=>document.querySelector('.top h1')?.textContent.startsWith(n+'.'),n);await p.click('#lecgo');await p.waitForFunction(n=>document.querySelector('.lh a')?.textContent===n+'단원'&&document.querySelector('#pp').getAttribute('aria-label')==='멈춤'&&!document.querySelector('#tm').textContent.startsWith('0:00'),n,{timeout:15000});
  const d=await(await p.request.get(u+`lec/u${String(n).padStart(2,'0')}.json`)).json();
  const j=Math.floor(d.l.length*.6);await p.evaluate(j=>document.querySelector(`.sc [data-j="${j}"]`).click(),j);await p.waitForTimeout(500);
  const r=await p.evaluate(()=>[document.querySelector('#cp').textContent,document.querySelector('#pp').getAttribute('aria-label')]);
  if(r[0]===d.l[j][1]&&r[1]==='멈춤')ok++;else console.log(n,r,d.l[j][1])}
 console.log(A,'재생과 이동 정상',ok,'오류',err)});
