// src/art/*.svg → build/art/*.png (한글 교재용, 회색조) . COLOR=1이면 색 그대로
const{chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:940,height:400},deviceScaleFactor:2.2});fs.mkdirSync('build/art',{recursive:true});
const F=w=>`data:font/ttf;base64,${fs.readFileSync(process.env.RHWP+`/k${w}.ttf`).toString('base64')}`;
for(const f of fs.readdirSync('src/art')){await p.setContent(`<style>@font-face{font-family:M;font-weight:400;src:url(${F(4)})}@font-face{font-family:M;font-weight:700;src:url(${F(7)})}body{margin:0;background:#fff}svg{width:900px;display:block;${process.env.COLOR?'':'filter:grayscale(1) contrast(1.08)'}}</style>`+fs.readFileSync('src/art/'+f,'utf8').replace(/font-family="[^"]*"/,'font-family="M"'));
await p.evaluate(()=>Promise.all(['400 20px M','700 20px M'].map(f=>document.fonts.load(f,'가a'))));await p.locator('svg').screenshot({path:'build/art/'+f.replace('.svg','.png')})}await b.close()})()
