// 강의 중 화면 켜 두기 시험: node tools/t20wake.js (두 앱의 설치판)
const{chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),R=__dirname+'/../',T={'.html':'text/html','.js':'text/javascript','.json':'application/json','.mp3':'audio/mpeg','.webp':'image/webp','.png':'image/png'};let bad=0;
const run=async(b,name,D,first,other)=>{const sv=http.createServer((q,s)=>{const p=decodeURIComponent(q.url.split('?')[0]).slice(1)||'index.html';fs.readFile(path.join(D,p),(e,x)=>{s.writeHead(e?404:200,{'content-type':T[path.extname(p)]||'text/plain'});s.end(x)})});await new Promise(r=>sv.listen(0,r));
 const ck=(n,v,x='')=>{if(!v)bad++;console.log(v?'통과':'실패',name,n,x)},c=await b.newContext({viewport:{width:390,height:844}}),p=await c.newPage();p.on('pageerror',e=>{bad++;console.log(name,'오류',e.message)});
 await p.addInitScript(()=>{window.W={on:0,n:0};let hid=false;Object.defineProperty(document,'hidden',{get:()=>hid});window.hide=v=>{hid=v;if(v)W.cur?.release();document.dispatchEvent(new Event('visibilitychange'))};
  Object.defineProperty(navigator,'wakeLock',{value:{request:async()=>{if(window.deny)throw new DOMException('x','NotAllowedError');const e=new EventTarget;let live=1;W.on++;W.n++;e.release=async()=>{if(live){live=0;W.on--;e.dispatchEvent(new Event('release'))}};return W.cur=e}}})});
 const u=`http://localhost:${sv.address().port}/`,on=()=>p.evaluate(()=>W.on),want=async(n,v)=>{await p.waitForFunction(v=>W.on===v,v,{timeout:5000}).catch(()=>{});const x=await on();ck(n,x===v,x===v?'':x)};
 const play=async()=>{await p.waitForSelector('#cv');await p.click('#cv');await p.waitForFunction(()=>/^0:0[1-9]/.test(document.querySelector('#tm')?.textContent||''),null,{timeout:15000})};
 await p.goto(u+first);await p.waitForSelector('#cv');await want('시작 전에는 안 잡음',0);await play();await want('재생하면 켜 둠',1);
 await p.click('#pp');await want('멈추면 놓음',0);await p.click('#pp');await want('다시 재생하면 켜 둠',1);
 await p.evaluate(()=>hide(true));await want('다른 앱으로 가면 놓음',0);await p.evaluate(()=>hide(false));await want('돌아오면 다시 켜 둠',1);
 await p.evaluate(h=>{location.hash=h},other);await want('강의를 나가면 놓음',0);
 await p.evaluate(()=>{window.deny=1});await p.evaluate(h=>{location.hash=h},first);await play();ck('안 되는 기기에서도 강의는 재생',true);await c.close();sv.close()};
(async()=>{const b=await chromium.launch();try{await Promise.all([run(b,'영어',R+'docs','#lecture-4','#units'),run(b,'중등',R+'../naesin-master','#u/m2-1-sci-20/lec','#room')])}catch(e){bad++;console.log(e.message.slice(0,300))}console.log('실패',bad);await b.close()})();
