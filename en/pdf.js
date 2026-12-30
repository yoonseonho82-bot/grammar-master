// 사용: node en/pdf.js 화면.html 나갈.pdf
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://'+require('path').resolve(process.argv[2]));await p.evaluate(()=>document.fonts.ready);await p.pdf({path:process.argv[3],preferCSSPageSize:true,printBackground:true});await b.close()})()
