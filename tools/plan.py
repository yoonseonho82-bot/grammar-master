# 기획서(md)들을 한 화면에서 보는 페이지로 묶는다. 고칠 때는 md를 고치고 다시 만든다.
# 쓰는 법: python3 tools/plan.py 내보낼_폴더   (pip install markdown 필요)
# 비공개 진도표가 들어가므로 만든 페이지는 이 공개 저장소에 넣지 않는다.
import markdown,re,sys,os,datetime
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));V=os.path.join(os.path.dirname(R),'study-private')
D=[('all','총괄',R+'/기획/총괄.md'),('common','공통 기준',R+'/기획/공통_기준.md'),('science','과학',R+'/기획/과학_중2-1.md'),('history','역사',R+'/기획/역사_중2-1.md'),('korean','국어',R+'/기획/국어_중2-1.md'),('dsci','과학 설계도',R+'/기획/설계_과학.md'),('dhis','역사 설계도',R+'/기획/설계_역사.md'),('memo','암기법',R+'/기획/암기법.md'),('app','앱 설계',R+'/기획/앱_중등내신.md'),('perf','수행평가',R+'/기획/수행평가.md'),('weekly','주별 진도표',V+'/학교자료/2학년1학기_진도표.md'),('english','영어 제작기준',R+'/제작기준.md'),('grammar','영어 커리큘럼',R+'/커리큘럼.md'),('sources','기출 출처',R+'/기획/기출_출처.md')]
D=[d for d in D if os.path.exists(d[2])]
L={os.path.basename(p):k for k,_,p in D}
def conv(p):
    out=[];pre=''
    for l in open(p,encoding='utf8').read().split('\n'):
        li=lambda s:re.match(r'\s*([-*]|\d+\.) ',s)
        if (li(l) and pre.strip() and not li(pre) and not pre.startswith('  ')) or (l.startswith('|') and pre.strip() and not pre.startswith('|')):out.append('')
        out.append(l.replace('- [ ] ','- ☐ ',1));pre=l
    h=markdown.markdown('\n'.join(out),extensions=['tables','sane_lists'],tab_length=2)
    h=h.replace('<table>','<div class="scroll"><table class="stack">').replace('</table>','</table></div>')
    return re.sub(r'href="(?:\.\./)?([^":]+\.md)"',lambda m:f'href="#{L[m[1]]}"' if m[1] in L else '',h)
now=(datetime.datetime.utcnow()+datetime.timedelta(hours=9)).strftime('%Y년 %-m월 %-d일 %H:%M')
nav=''.join(f'<a href="#{k}">{n}</a>' for k,n,_ in D);sec=''.join(f'<article id="{k}">{conv(p)}</article>' for k,_,p in D)
H='''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>교재 제작 기획서</title>
<meta name="claude:search" content="영어, 과학, 역사 교재와 강의를 만드는 기획서를 모은 문서 보기 페이지. 위의 탭을 눌러 총괄 현황, 공통 기준, 과목별 기획서, 주별 진도표를 바꿔 읽는다. 흰 종이에 파란 머리띠가 있는 문서 모음, 위키.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Jua&display=swap"><style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#14202b);--ink:light-dark(#1c2b36,#e8eef2);--line:light-dark(#d5dde2,#34444f);--head:light-dark(#ffe27a,#4a3f12);--link:light-dark(#0b5fb0,#8cc8ff)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 "Gowun Dodum","Malgun Gothic",sans-serif;word-break:keep-all;overflow-wrap:anywhere;overflow-x:clip}
header{background:#1766ad;color:#fff;padding:18px max(16px,4vw) 0}header p{margin:0;padding:0 0 12px;font-size:14px}header strong{font:400 24px/1.3 Jua,"Malgun Gothic",sans-serif;display:block}
nav{position:sticky;top:0;z-index:2;background:#1766ad;padding:0 max(12px,calc(4vw - 4px)) 0;display:flex;gap:4px;overflow-x:auto}
nav a{flex:none;color:#fff;text-decoration:none;padding:9px 14px;min-height:44px;border-radius:10px 10px 0 0}nav a[aria-current]{background:var(--bg);color:var(--ink);font-weight:700}
main{max-width:920px;padding:8px max(16px,4vw) 64px}article{display:none}article.on{display:block}
h1,h2,h3{font-family:Jua,"Malgun Gothic",sans-serif;font-weight:400;line-height:1.3}h1{font-size:32px;margin:24px 0 12px}h2{font-size:23px;margin:36px 0 8px}h3{font-size:18px;margin:24px 0 6px}
p,li{max-width:46em}ul,ol{padding-left:1.4em}li{margin:4px 0}a{color:var(--link)}:focus-visible{outline:3px solid #f0a800;outline-offset:-3px}
code{font:.92em ui-monospace,Consolas,monospace;background:light-dark(#eef2f4,#24333f);padding:1px 5px;border-radius:4px;overflow-wrap:anywhere}
.scroll{overflow-x:auto;margin:10px 0}table{border-collapse:collapse;width:100%;font-size:15px}th,td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}th{background:var(--head)}
@media(max-width:600px){.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;font-weight:700}.stack td:empty{display:none}}
</style></head><body><header><strong>교재 제작 기획서</strong><p>'''+now+''' 기준. 내용을 바꾸고 싶으면 대화창에서 말해 주세요.</p></header><nav aria-label="문서">'''+nav+'''</nav><main>'''+sec+'''</main><script>{
for(const c of document.querySelectorAll('.stack td'))c.dataset.l=c.closest('table').rows[0].cells[c.cellIndex]?.textContent||'';
const show=first=>{const k=location.hash.slice(1),a=[...document.querySelectorAll('article')],t=a.find(x=>x.id===k)||a[0];a.forEach(x=>x.classList.toggle('on',x===t));document.querySelectorAll('nav a').forEach(x=>{const on=x.hash==='#'+t.id;on?x.setAttribute('aria-current','page'):x.removeAttribute('aria-current');if(on)x.scrollIntoView({block:'nearest',inline:'center'})});scrollTo(0,0)};
addEventListener('hashchange',show);show();
}</script></body></html>'''
os.makedirs(sys.argv[1],exist_ok=True);open(sys.argv[1]+'/index.html','w',encoding='utf8').write(H);print(len(D),'문서',len(H)//1000,'KB')
