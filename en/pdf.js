// 사용: node en/pdf.js 폴더 → 폴더 안의 html을 모두 PDF로. 그림 글씨가 칸을 넘으면 줄인다
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const d=path.resolve(process.argv[2]),b=await chromium.launch();
await Promise.all(fs.readdirSync(d).filter(f=>f.endsWith('.html')&&(!process.argv[3]||f.startsWith(process.argv[3]))).map(async f=>{const p=await b.newPage({viewport:{width:673,height:1000}});await p.goto('file://'+d+'/'+f);await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));
const r=await p.evaluate(()=>{const o=[];let n=0;for(const s of document.querySelectorAll('.art svg')){const W=s.viewBox.baseVal.width,R=[...s.querySelectorAll('rect')].map(x=>x.getBBox()).filter(b=>b.width>30);
 for(const t of s.querySelectorAll('text')){if(t.closest('[transform]'))continue;const b=t.getBBox(),cx=b.x+b.width/2,cy=b.y+b.height/2;let w=2*Math.min(cx,W-cx)-6;for(const q of R)if(cx>q.x&&cx<q.x+q.width&&cy>q.y&&cy<q.y+q.height)w=Math.min(w,q.width-14);
  if(b.width>w&&w>0){const z=parseFloat(t.getAttribute('font-size')||getComputedStyle(t).fontSize),y=z*w/b.width;t.setAttribute('font-size',y);n++;if(y<z*.78)o.push('글씨가 많이 작아짐: '+t.textContent+' '+(y/z).toFixed(2))}}}
 for(const e of document.querySelectorAll('.rows')){let z=15;const c=[...e.querySelectorAll('.rc')];while(c.some(x=>x.scrollWidth>x.clientWidth+1)&&z>9){z-=.25;e.querySelectorAll('.rw').forEach(x=>x.style.fontSize=z+'pt')}if(z<11.5)o.push('문장 칸 글씨 작음 '+z+' '+e.textContent.slice(0,40))}
 for(const e of document.querySelectorAll('.cd')){for(const t of e.querySelectorAll(':scope>b')){let z=parseFloat(getComputedStyle(t).fontSize);t.style.whiteSpace='nowrap';while(t.scrollWidth>t.clientWidth+1&&z>16){z-=.5;t.style.fontSize=z+'px'}if(t.scrollWidth>t.clientWidth+1)t.style.whiteSpace='normal'}}
 // 넘치는 기차는 쉼표에서, 쉼표가 없으면 접속사 앞에서 두 대로 나눈다(곁가지와 큰 줄기)
 for(const e of [...document.querySelectorAll('.cars')])if(e.scrollWidth>e.clientWidth+1){const k=[...e.children];let j=k.findIndex(x=>x.querySelector('b').textContent.trim().endsWith(','));if(j<0)j=k.findIndex((x,i)=>i>1&&/^(because|when|while|as if|as long as|in case|until|if|that)$/i.test(x.querySelector('b').textContent.trim()))-1;if(j>=0&&j<k.length-1){const d=document.createElement('div');d.className='cars';k.slice(j+1).forEach(x=>d.append(x));e.after(d)}}
 for(const e of document.querySelectorAll('.cars'))if(e.scrollWidth>e.clientWidth+1)o.push('기차가 넘침 '+(e.scrollWidth-e.clientWidth)+': '+e.textContent.slice(0,50));
 for(const e of document.querySelectorAll('.open'))if(e.offsetHeight>1060)o.push('첫 쪽이 넘침: '+e.querySelector('h1').textContent+' '+e.offsetHeight);
 for(const e of document.querySelectorAll('table,.ck,.q'))if(e.scrollWidth>e.clientWidth+2)o.push('넘침: '+e.textContent.slice(0,40));
 
 // 첫 쪽이 넘치면 머리 그림 칸을 줄인다
 for(const e of document.querySelectorAll('.open')){const d=e.offsetHeight-996;if(d>0){const h=e.querySelector('.hero');h.style.height=(h.offsetHeight-d)+'px'}}
 // 문제를 쪽에 담기
 const H=974,mk=(t,c)=>{const e=document.createElement(t);e.className=c;return e},outer=e=>e.offsetHeight+parseFloat(getComputedStyle(e).marginBottom);
 for(const S of document.querySelectorAll('.qs')){
  const G=[...S.querySelectorAll('.lv')].map(l=>[l,[...l.nextElementSibling.children]]);
  const plan=t=>{S.classList.toggle('ti',t);const M=G.map(([l,q])=>[l.offsetHeight+(t?10:14),q.map(outer)]),P=[[]];let y=0;
   M.forEach(([lh,q],g)=>{let i=0;while(i<q.length){const head=i?0:lh+(y?30:0),R=H-y-head;let best=null;
     for(let k=q.length-i;k>0&&!best;k--)for(let a=Math.ceil(k/2)-3;a<=k;a++){if(a<1)continue;const s=(u,v)=>q.slice(i+u,i+v).reduce((x,z)=>x+z,0)-(v>u?(t?11:19):0),h=Math.max(s(0,a),s(a,k));if(h<=R&&(!best||h<best.h))best={k,a,h}}
     if(!best||(y&&best.k<2&&q.length-i>best.k)){P.push([]);y=0;if(!best&&R>H-lh-5)throw Error('문제 하나가 한 쪽보다 큼');continue}
     P[P.length-1].push([g,i,best.a,best.k,!i]);y+=head+best.h;i+=best.k;if(i<q.length){P.push([]);y=0}}});
   return[P,y]};
  let [P,y]=plan(false);if(y<H*.45){const[Q,z]=plan(true);if(Q.length<P.length)[P,y]=[Q,z];else plan(false)}
  const pages=P.map(p=>{const d=mk('div','pg');for(const[g,i,a,k,hd]of p){if(hd)d.append(G[g][0]);const c=mk('div','c2'),l=mk('div',''),r=mk('div','');l.append(...G[g][1].slice(i,i+a));r.append(...G[g][1].slice(i+a,i+k));c.append(l,r);d.append(c)}return d});
  S.replaceChildren(...pages);
  const n=S.classList.contains('exq')?0:Math.min(8,Math.floor((H-y-80)/42));if(n>1){const t=mk('table','wr');t.innerHTML='<tr><th>틀린 문제</th><th>틀린 까닭</th><th>다시 풀기</th></tr>'+'<tr><td></td><td></td><td>□</td></tr>'.repeat(n);pages[pages.length-1].append(t)}
  for(const d of pages)if(d.scrollHeight>d.clientHeight+1)o.push('문제 쪽이 넘침 '+d.textContent.slice(0,30)+d.scrollHeight);
  o.push('문제 '+S.querySelectorAll('.q').length+'개, '+pages.length+'쪽')}
 return o.concat('줄인 그림 글씨 '+n)});
console.log(f,r.join('\n  '));if(process.env.LAST)await p.evaluate(()=>document.querySelectorAll('.mk').forEach(e=>e.textContent=''));
const cv=await p.evaluate(()=>{const c=document.querySelector('.cover');if(!c)return '';const h=c.outerHTML,d=document.createElement('div');d.className='cover0';c.replaceWith(d);return document.querySelector('style').outerHTML+'<body class=B>'+h});
if(cv){const q=await b.newPage();const t=d+'/표지_'+f+'.tmp.html';fs.writeFileSync(t,'<!doctype html><meta charset=utf-8>'+cv);await q.goto('file://'+t);fs.unlinkSync(t);await q.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));await q.pdf({path:d+'/표지_'+f.replace('html','pdf'),width:'210mm',height:'297mm',pageRanges:'1',printBackground:true})}
await p.pdf({path:d+'/'+f.replace('html','pdf'),preferCSSPageSize:true,printBackground:true})}));await b.close()})()
