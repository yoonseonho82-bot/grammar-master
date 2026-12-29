const{chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:2});
const src=fs.readFileSync('/home/user/grammar-master/app/pic.js','utf8');await p.goto('file://'+__dirname+'/s.html');
await p.evaluate(s=>{const f=new Function(s+';return [DEFS,owlSvg]');const[d,o]=f();document.body.insertAdjacentHTML('afterbegin',d);document.querySelectorAll('.ask').forEach(a=>{const t=[...a.childNodes].find(n=>n.nodeType===3&&n.data.includes('OWL1'));const s=document.createElement('span');s.innerHTML=o('point','');t.replaceWith(s.firstChild)})},src);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.p')].map(s=>{const q=s.querySelector('.q').getBoundingClientRect(),f=s.querySelector('.ft').getBoundingClientRect();return[Math.round(f.top-q.bottom),s.scrollHeight-s.clientHeight]})));
await p.pdf({path:'견본.pdf',width:'210mm',height:'297mm',printBackground:true,preferCSSPageSize:true});let i=0;for(const s of await p.$$('.p'))await s.screenshot({path:`p${++i}.png`});await b.close()})()
