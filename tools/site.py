"""app/ → docs/ (깃허브 페이지에 올리는 설치형 웹앱). 저장소 맨 위에서 실행"""
import os,re,json,shutil,hashlib,glob
A,D='app/','docs/';md=lambda b:hashlib.md5(b).hexdigest()[:10]
shutil.rmtree(D,ignore_errors=True);shutil.copytree(A,D);shutil.copytree('site-src/icons',D+'icons');shutil.copy('site-src/pwa.js',D)
s=open(D+'index.html').read()
def r(a,b,re_=0):
    global s;n=len(re.findall(a,s)) if re_ else s.count(a);assert n==1,(a,n);s=re.sub(a,lambda m:b,s) if re_ else s.replace(a,b)
T='왕초보부터 수능 어법과 서술형까지 네 권 72단원으로 짠 영어 문법 학습 앱입니다. 해설강의를 듣고, 설명을 읽고, 문제를 풀어 봅니다.'
r(r'<meta name="claude:search"[^>]*>',f'<meta name="description" content="{T}">\n<meta property="og:title" content="영어 문법 마스터"><meta property="og:description" content="{T}">\n<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icons/icon-192.png"><link rel="apple-touch-icon" href="icons/apple-180.png">\n<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme:light)"><meta name="theme-color" content="#1a2236" media="(prefers-color-scheme:dark)"><meta name="apple-mobile-web-app-title" content="영문법 마스터"><meta name="mobile-web-app-capable" content="yes">',1)
r('width=device-width,initial-scale=1','width=device-width,initial-scale=1,viewport-fit=cover')
r('<link rel="stylesheet" href="https://fonts','<link rel="stylesheet" crossorigin href="https://fonts')
r('</style></head>','''#bar{display:flex;gap:6px 4px;align-items:center;padding:10px max(16px,4vw);background:#ffe45c;color:#17181c;font-weight:700;font-size:15.5px}#bar[hidden]{display:none}#bar span{flex:1}#bar button{flex:none;padding-inline:12px}#pwa{margin:10px 0}.foot #pwa button{color:inherit;border:1.5px solid var(--line);margin:4px 6px 4px 0}#pm{margin:6px 0}#pm:empty{display:none}
header{padding-top:env(safe-area-inset-top)}.foot{padding-bottom:calc(40px + env(safe-area-inset-bottom))}
</style></head>''')
r('<script src="app.js"></script>','<script src="app.js"></script>\n<script src="pwa.js"></script>')
open(D+'index.html','w').write(s)
json.dump({'id':'./','name':'영어 문법 마스터','short_name':'영문법 마스터','description':T,'lang':'ko','start_url':'./','scope':'./','display':'standalone','background_color':'#f2f7fe','theme_color':'#ffffff','categories':['education'],'icons':[{'src':'icons/icon-192.png','sizes':'192x192','type':'image/png'},{'src':'icons/icon-512.png','sizes':'512x512','type':'image/png'},{'src':'icons/maskable-512.png','sizes':'512x512','type':'image/png','purpose':'maskable'}]},open(D+'manifest.webmanifest','w'),ensure_ascii=False,indent=1)
M={p[len(D):]:(md(open(p,'rb').read()),os.path.getsize(p)) for p in sorted(glob.glob(D+'**/*.mp3',recursive=True))}
json.dump(M,open(D+'media.json','w'),separators=(',',':'))
F=sorted(p[len(D):] for p in glob.glob(D+'**/*',recursive=True) if os.path.isfile(p) and not p.endswith('.mp3'))
w=open('site-src/sw.js').read();v=md(b''.join(open(D+p,'rb').read() for p in F)+w.encode())
for a,b in(('__V__',v),('__SHELL__',json.dumps(F)),('__MEDIA__',json.dumps({k:x[0] for k,x in M.items()}))):w=w.replace(a,b)
open(D+'sw.js','w').write(w);open(D+'.nojekyll','w').close()
print('판',v,'기본 파일',len(F),round(sum(os.path.getsize(D+p) for p in F)/1e6,1),'MB, 음성',len(M),round(sum(x[1] for x in M.values())/1e6,1),'MB')
