// HWPX를 rhwp로 열어 구역별 시작 쪽을 적고, 고른 쪽을 PNG로 뽑는다
// 사용: node tools/render.js <권번호> <hwpx> [쪽,쪽,...] [png폴더]
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const [,,vol,file,want='',dir='']=process.argv,R=process.env.RHWP;
(async()=>{
 const srv=http.createServer((q,r)=>{const u=q.url;if(u==='/')return r.setHeader('content-type','text/html;charset=utf-8'),r.end(`<style>@font-face{font-family:"맑은 고딕";src:url(/f4)}@font-face{font-family:"맑은 고딕";font-weight:700;src:url(/f7)}@font-face{font-family:"Malgun Gothic";src:url(/f4)}@font-face{font-family:"Malgun Gothic";font-weight:700;src:url(/f7)}body{margin:0}</style><div id=v></div>`);
  const m={'/doc':file,'/f4':R+'/k4.ttf','/f7':R+'/k7.ttf'};const f=m[u]||path.join(R,'node_modules/@rhwp/core',u);if(u.endsWith('.js'))r.setHeader('content-type','text/javascript');if(u.endsWith('.wasm'))r.setHeader('content-type','application/wasm');r.end(fs.existsSync(f)?fs.readFileSync(f):'')}).listen(0);
 const b=await chromium.launch(),p=await b.newPage({viewport:{width:800,height:1130}});p.on('pageerror',e=>console.log('오류',e.message));
 await p.goto(`http://localhost:${srv.address().port}/`);
 const info=await p.evaluate(async()=>{
  await Promise.all(['400 12px "맑은 고딕"','700 12px "맑은 고딕"','400 12px "Malgun Gothic"','700 12px "Malgun Gothic"'].map(f=>document.fonts.load(f,'가a')));
  const c=document.createElement('canvas').getContext('2d');globalThis.measureTextWidth=(f,t)=>{c.font=f;return c.measureText(t).width};
  const m=await import('/rhwp.js');await m.default({module_or_path:'/rhwp_bg.wasm'});
  globalThis.D=new m.HwpDocument(new Uint8Array(await(await fetch('/doc')).arrayBuffer()));
  const n=D.pageCount(),o=[];for(let i=0;i<n;i++){const x=JSON.parse(D.getPageInfo(i));o.push(x.sectionIndex??x.section??x)}return{n,o}});
 console.log(vol,'쪽수',info.n,typeof info.o[0]==='object'?JSON.stringify(info.o[0]):'');
 const st={};info.o.forEach((s,i)=>{if(!(s in st))st[s]=i+1});
 const marks=JSON.parse(fs.readFileSync(`out/marks-${vol}.json`)),pg={};for(const[s,k]of marks)pg[k]=st[s];
 fs.writeFileSync(`out/pages-${vol}.json`,JSON.stringify(pg));fs.writeFileSync(`out/secs-${vol}.json`,JSON.stringify(info.o));
 const list=want==='all'?[...Array(info.n).keys()].map(x=>x+1):want.split(',').filter(Boolean).map(x=>/^\d+$/.test(x)?+x:pg[x]);
 for(const k of list){await p.evaluate(k=>{document.querySelector('#v').innerHTML=D.renderPageSvg(k-1)},k);await p.locator('#v svg').first().screenshot({path:`${dir}/${vol}-${String(k).padStart(3,'0')}.png`})}
 await b.close();srv.close()})()
