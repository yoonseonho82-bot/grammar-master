// 화면 확인: node shot.js 저장폴더 단원
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const root=path.join(__dirname,'../out'),D=process.argv[2],US=[process.argv[3]],PORT=8100+[...US[0]].reduce((a,c)=>a*7+c.charCodeAt(0),0)%800;
(async()=>{const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{if(e){r.statusCode=404;return r.end()}r.setHeader('content-type',{'.html':'text/html','.json':'application/json','.webp':'image/webp','.mp3':'audio/mpeg'}[path.extname(f)]||'');r.end(b)})}).listen(PORT);
const b=await chromium.launch(),errs=[];
for(const [w,h,th] of [[390,800,'light'],[820,1100,'light'],[1280,800,'dark']]){
 const c=await b.newContext({viewport:{width:w,height:h},colorScheme:th});
 await c.route(/fonts\.googleapis/,r=>r.abort());
 const p=await c.newPage();p.on('pageerror',e=>errs.push(w+' '+e));p.on('console',m=>m.type()==='error'&&!/ERR_FAILED/.test(m.text())&&errs.push(m.text()));
 await p.goto(`http://localhost:${PORT}/index.html`);
 const ff=fs.readFileSync(root+'/print_s11.html','utf8').match(/<style>([\s\S]*?):root/)[1].replace(/url\(file:\/\/([^)]+)\)/g,(m,f)=>{f=f.replace(/["']/g,'');return fs.existsSync(f)?'url(data:font/woff2;base64,'+fs.readFileSync(f).toString('base64')+')':m});
 const font=async()=>{await p.addStyleTag({content:ff});await p.evaluate(()=>document.fonts.ready)};await font();
 const over=async n=>{const o=await p.evaluate(()=>[document.documentElement.scrollWidth-innerWidth,[...document.querySelectorAll('#app *')].filter(e=>!e.closest('svg,.dots,.set')&&e.getBoundingClientRect().right>innerWidth+1).slice(0,3).map(e=>e.className||e.tagName)]);if(o[0]>0||o[1].length)errs.push(`넘침 ${w} ${n} ${JSON.stringify(o)}`)};
 await p.screenshot({path:`${D}/home_${w}.png`});await over('home');
 for(const u of US){
  await p.goto(`http://localhost:${PORT}/index.html#${u}-book`);await p.waitForTimeout(400);await over(u+'book');await p.screenshot({path:`${D}/${u}_book_${w}.png`,fullPage:true});
  if(fs.existsSync(`${root}/lec/${u}.json`)){await p.goto(`http://localhost:${PORT}/index.html#${u}-lec`);await p.waitForSelector('#bd h2');
  const d=JSON.parse(fs.readFileSync(`${root}/lec/${u}.json`));
  for(let s=0;s<d.s.length;s++){const e=Math.floor(d.l.filter(l=>l[2]===s).pop()[4])-.5;await p.evaluate(t=>{const k=document.querySelector('#sk');k.value=t;k.dispatchEvent(new Event('input'));k.dispatchEvent(new Event('change'))},e);await p.waitForTimeout(560);await over(u+'lec'+s);
   const cut=await p.evaluate(()=>{const b=document.querySelector('#bd');return b.scrollHeight-b.clientHeight});if(cut>4)errs.push(`칠판 넘침 ${w} ${u} ${s} ${cut}px`);
   if(w!==820)await (await p.$('.pl')).screenshot({path:`${D}/${u}_lec${s}_${w}.png`})}
  if(w===390)for(const l of d.l){const c=await p.evaluate(t=>{const c=document.querySelector('#cp');c.textContent=t;return c.scrollHeight-c.clientHeight},l[1]);if(c>2)errs.push('자막 넘침 '+c+' '+l[1])}}
  await p.goto(`http://localhost:${PORT}/index.html#${u}-quiz`);await p.waitForSelector('.qq');
  const N=await p.locator('.dots [data-i]').count();for(let i=0;i<N;i++){await p.click(`[data-i="${i}"]`);const q=await p.$('[data-c]');if(q)await q.click();else{await p.fill('#in',i%2?'겸애':'제자 백가');await p.click('#sb')}await over(u+'quiz'+i);if(w===390&&(US[0][1]==='0'||[13,14,15,16,17,20,28,29].includes(i)))await (await p.$('.qz')).screenshot({path:`${D}/${u}_q${i+1}.png`})}
  await p.click('[data-set="6"]');for(let i=0;i<5;i++){await p.click(`[data-i="${i}"]`);const q=await p.$('[data-c]');if(q)await q.click();else{await p.fill('#in','가');await p.click('#sb')}await over(u+'rev'+i);if(w===390)await (await p.$('.qz')).screenshot({path:`${D}/${u}_r${i+1}.png`})}
 }await c.close()}
for(const u of US){const p=await b.newPage();await p.goto('file://'+root+`/print_${u}.html`);await p.evaluate(()=>document.fonts.ready);await p.pdf({path:`${root}/${u}.pdf`,preferCSSPageSize:true,printBackground:true,displayHeaderFooter:true,headerTemplate:'<i></i>',footerTemplate:'<div style="width:100%;text-align:center;font-size:9px"><span class="pageNumber"></span></div>'})}
console.log(errs.length?[...new Set(errs)].join('\n'):'문제 없음');await b.close();srv.close()})();
