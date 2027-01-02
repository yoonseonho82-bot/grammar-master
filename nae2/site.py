"""설치하는 웹앱 만들기: python3 nae2/build.py && python3 nae2/site.py [내보낼 곳]
nae2/out/ + nae2/web/ → 깃허브 페이지에 올리는 저장소(기본 ../naesin-plus). 거기 있는 파일은 직접 고치지 않는다.
기존 '중등 내신 마스터'(nae/, ../naesin-master)는 건드리지 않는다. --private로 만든 판은 올리지 않는다"""
import os,re,sys,json,shutil,hashlib,glob
A,W,NAME='nae2/out/','nae2/web/','naesin-plus'
assert 'PA_EG' not in open(A+'menu.js').read(),'비공개 예시가 든 판입니다. python3 nae2/build.py 로 다시 만든 뒤 올리세요'
D=(sys.argv[1] if len(sys.argv)>1 else '../'+NAME).rstrip('/')+'/';md=lambda b:hashlib.md5(b).hexdigest()[:10]
os.makedirs(D,exist_ok=True)
for x in('u','img','lec','icons'):shutil.rmtree(D+x,ignore_errors=True)   # 이 도구가 만든 폴더만 비운다
shutil.copytree(A,D,dirs_exist_ok=True);shutil.copytree(W+'icons',D+'icons');shutil.copy(W+'pwa.js',D)
s=open(D+'index.html').read()
def r(a,b,re_=0):
    global s;n=len(re.findall(a,s)) if re_ else s.count(a);assert n==1,(a,n);s=re.sub(a,lambda m:b,s) if re_ else s.replace(a,b)
T='중학교 내신과 수행평가를 준비하는 학습 앱입니다. 칠판 강의를 듣고, 그림 교재를 읽고, 문제를 풀고, 수행평가를 같은 형식으로 미리 연습합니다.'
r(r'<meta name="claude:search"[^>]*>',f'<meta name="description" content="{T}">\n<meta property="og:title" content="중등 내신 마스터 플러스"><meta property="og:description" content="{T}">\n<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icons/icon-192.png"><link rel="apple-touch-icon" href="icons/apple-180.png">\n<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme:light)"><meta name="theme-color" content="#1a2130" media="(prefers-color-scheme:dark)"><meta name="apple-mobile-web-app-title" content="내신 플러스"><meta name="mobile-web-app-capable" content="yes">',1)
r('<link rel="stylesheet" href="https://fonts','<link rel="stylesheet" crossorigin href="https://fonts')
r('</style></head>','''
#bar{display:flex;gap:6px 8px;align-items:center;padding:10px max(16px,3vw);background:#ffe45c;color:#17181c;font-weight:600}#bar[hidden],body.a-in #bar{display:none}#bar span{flex:1}#bar button{flex:none}#bar .a-p{min-height:44px;font-size:17px;padding:6px 18px}#bar .cl{padding-inline:10px}
.kp{display:flex;align-items:center;gap:8px;padding:10px 0;border-top:1px solid var(--line)}.kp span{flex:1}.kp b,.kp small{display:block}.kp small{color:var(--dim);font-size:15px}.kp button{flex:none}.kp button:disabled{opacity:.45}
</style></head>''')
r('<script src="app.js"></script>','<script src="app.js"></script><script src="pwa.js"></script>')
open(D+'index.html','w').write(s)
# id는 주소의 맨 앞부터 읽으므로 './'로 쓰면 같은 주소의 영어 앱과 같은 앱이 된다. 꼭 저장소 이름을 넣는다
json.dump({'id':f'/{NAME}/','name':'중등 내신 마스터 플러스','short_name':'내신 플러스','description':T,'lang':'ko','start_url':'./','scope':'./','display':'standalone','background_color':'#f3f7fd','theme_color':'#ffffff','categories':['education'],'icons':[{'src':'icons/icon-192.png','sizes':'192x192','type':'image/png'},{'src':'icons/icon-512.png','sizes':'512x512','type':'image/png'},{'src':'icons/maskable-512.png','sizes':'512x512','type':'image/png','purpose':'maskable'}]},open(D+'manifest.webmanifest','w'),ensure_ascii=False,indent=1)
P=lambda *x:sorted(p[len(D):] for d in x for p in glob.glob(D+d+'/*'))
M={p:(md(open(D+p,'rb').read()),os.path.getsize(D+p)) for p in P('u','img','lec')}
json.dump(M,open(D+'media.json','w'),separators=(',',':'))
F=['index.html','menu.js','owl.js','teacher.js','pa.js','app.js','pwa.js','manifest.webmanifest','media.json']+P('icons')
w=open(W+'sw.js').read();v=md(b''.join(open(D+p,'rb').read() for p in F)+w.encode())
for a,b in(('__V__',v),('__SHELL__',json.dumps(F)),('__MEDIA__',json.dumps({k:x[0] for k,x in M.items()}))):w=w.replace(a,b)
open(D+'sw.js','w').write(w);open(D+'.nojekyll','w').close()
open(D+'README.md','w').write('# 중등 내신 마스터 플러스\n\n중학교 내신과 수행평가 학습 앱(설치형 웹앱)입니다. 여기 있는 파일은 `grammar-master` 저장소의 `nae2/site.py`가 만듭니다. 직접 고치지 않습니다. 강의 음성은 AI가 읽은 것입니다.\n')
z=lambda e:round(sum(x[1] for p,x in M.items() if p.endswith('.mp3')==e)/1e6,1)
print('판',v,'첫 화면',len(F),round(sum(os.path.getsize(D+p) for p in F)/1e6,2),'MB, 교재와 그림',z(False),'MB, 강의',z(True),'MB')
