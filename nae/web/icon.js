// 아이콘 그리기: node nae/web/icon.js (두 선생님 얼굴)
const{chromium}=require('playwright'),fs=require('fs'),R=__dirname+'/../../';
(async()=>{const b=await chromium.launch();for(const[n,s,r,k]of[['icon-192',192,.2,.98],['icon-512',512,.2,.98],['maskable-512',512,0,.76],['apple-180',180,0,.94]]){const p=await b.newPage({viewport:{width:s,height:s}});
await p.setContent(`<style>*{animation:none!important}body{margin:0}main{width:${s}px;height:${s}px;border-radius:${s*r}px;background:linear-gradient(160deg,#fff3cf,#ffd766);display:grid;place-items:center;overflow:hidden}div{width:${s*k}px;height:${s*k}px;position:relative}svg.owl{position:absolute;width:62%;height:auto;overflow:visible}svg.owl:nth-child(1){left:2%;top:6%}svg.owl:nth-child(2){right:4%;bottom:4%}</style><main><div></div></main>`);
await p.addScriptTag({content:fs.readFileSync(R+'app/pic.js','utf8')+fs.readFileSync(R+'nae/src/teacher.js','utf8')+`;document.body.insertAdjacentHTML('afterbegin',DEFS+DEFT);document.querySelector('main div').innerHTML=teacher('sci','face')+teacher('his','face')`});
await p.screenshot({path:`${__dirname}/icons/${n}.png`,omitBackground:true})}await b.close()})()
