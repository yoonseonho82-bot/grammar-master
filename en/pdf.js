// 사용: node en/pdf.js 폴더 → 폴더 안의 html을 모두 PDF로. 그림 글씨가 칸을 넘으면 줄인다
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const d=path.resolve(process.argv[2]),b=await chromium.launch();
await Promise.all(fs.readdirSync(d).filter(f=>f.endsWith('.html')).map(async f=>{const p=await b.newPage({viewport:{width:673,height:1000}});await p.goto('file://'+d+'/'+f);await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>{const o=[];let n=0;for(const s of document.querySelectorAll('.art svg')){const W=s.viewBox.baseVal.width,R=[...s.querySelectorAll('rect')].map(x=>x.getBBox()).filter(b=>b.width>30);
 for(const t of s.querySelectorAll('text')){if(t.closest('[transform]'))continue;const b=t.getBBox(),cx=b.x+b.width/2,cy=b.y+b.height/2;let w=2*Math.min(cx,W-cx)-6;for(const q of R)if(cx>q.x&&cx<q.x+q.width&&cy>q.y&&cy<q.y+q.height)w=Math.min(w,q.width-14);
  if(b.width>w&&w>0){const z=parseFloat(t.getAttribute('font-size')||getComputedStyle(t).fontSize),y=z*w/b.width;t.setAttribute('font-size',y);n++;if(y<z*.78)o.push('글씨가 많이 작아짐: '+t.textContent+' '+(y/z).toFixed(2))}}}
 for(const e of document.querySelectorAll('.cars'))if(e.scrollWidth>e.clientWidth+1)o.push('기차가 넘침: '+e.textContent.slice(0,50));
 for(const e of document.querySelectorAll('.open'))if(e.offsetHeight>1000)o.push('첫 쪽이 넘침: '+e.querySelector('h1').textContent+' '+e.offsetHeight);
 for(const e of document.querySelectorAll('table,.ck,.q'))if(e.scrollWidth>e.clientWidth+2)o.push('넘침: '+e.textContent.slice(0,40));
 return o.concat('줄인 그림 글씨 '+n)});
console.log(f,r.join('\n  '));await p.pdf({path:d+'/'+f.replace('html','pdf'),preferCSSPageSize:true,printBackground:true})}));await b.close()})()
