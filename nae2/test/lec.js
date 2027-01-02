// 강의 화면 검사: node nae2/test/lec.js 단원(s01 h01 …) [--shot 폴더]
// 장면마다 마지막 말까지 넘기며 넘침, 짚을 글자, 단계, 가려진 채 끝난 그림을 본다
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const O=path.join(__dirname,'../out'),A=process.argv.slice(2),k=A.indexOf('--shot'),shot=k<0?'':A[k+1],U=(k<0?A:A.slice(0,k));
const T={html:'text/html',js:'text/javascript',json:'application/json',webp:'image/webp'};
const sv=http.createServer((q,r)=>{const f=path.join(O,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));if(f.endsWith('.mp3')||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[f.split('.').pop()]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0,async()=>{
 const B=`http://localhost:${sv.address().port}/`,b=await chromium.launch();let bad=0;
 const one=async(u,[w,h])=>{const p=await b.newPage({viewport:{width:w,height:h}}),E=new Set;p.on('console',m=>m.type()==='error'&&!/404/.test(m.text())&&E.add(m.text()));p.on('pageerror',e=>E.add(e.message));
  const id=`m2-1-${u[0]==='s'?'sci':'his'}-${u.slice(1,3)}`,pt=u[3]?`/${'ab'.indexOf(u[3])+1}`:'',d=JSON.parse(fs.readFileSync(`${O}/lec/${id}${u.slice(3)}.json`));
  await p.goto(`${B}#u/${id}/lec${pt}`);await p.waitForSelector('[data-s]',{state:'attached'});await p.addStyleTag({content:'*{animation:none!important;transition:none!important}'});await p.evaluate(()=>document.fonts.ready);
  for(let s=0;s<d.s.length;s++){await p.evaluate(s=>document.querySelector(`[data-s="${s}"]`).click(),s);const L=d.l.filter(l=>l[2]===s);
   for(let i=0;i<L.length;i++){if(i)await p.click('#nx');
    if(shot&&w>900&&(i===L.length-1)){await p.waitForTimeout(60);await p.screenshot({path:`${shot}/${u}-${String(s).padStart(2,0)}.png`,clip:{x:0,y:60,width:940,height:h-60}})}}
   const r=await p.evaluate(()=>{const b=document.querySelector('#bd'),P=b.firstElementChild;return{over:b.scrollHeight-b.clientHeight,wide:P.scrollWidth-P.clientWidth,hid:document.querySelectorAll('.hid').length,fs:parseFloat(getComputedStyle(P).fontSize),cap:document.querySelector('#cp').scrollHeight-document.querySelector('#cp').clientHeight}});
   if(w>900&&r.over>2)E.add(`장면 ${s} 세로 넘침 ${r.over}`);if(r.wide>1)E.add(`장면 ${s} 가로 넘침 ${r.wide}`);if(r.hid)E.add(`장면 ${s} 가려진 채 끝남 ${r.hid}`);if(w>900&&r.fs<18)E.add(`장면 ${s} 글씨 작음 ${r.fs}`)}
  if(E.size){bad++;console.log(u,w+'x'+h,[...E].join(' / '))}await p.close()};
 const J=U.flatMap(u=>[[1280,820],[360,740]].map(v=>[u,v]));await Promise.all([0,1,2,3].map(async()=>{let j;while(j=J.shift())await one(...j)}));
 console.log('강의',U.length,'문제 있음',bad);await b.close();sv.close()});
