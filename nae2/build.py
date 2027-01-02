"""중등 내신 마스터 플러스 만들기: python3 nae2/build.py (저장소 맨 위에서) → nae2/out/
단원 원고와 그림은 sh/, 부엉이와 배경은 app/pic.js, 화면은 nae2/src/, 차례는 nae2/menu.py"""
import os,re,sys,json,shutil,io,contextlib,base64
sys.path[:0]=['sh/tools','nae2']
with contextlib.redirect_stdout(io.StringIO()):import build as sh
from menu import TERMS
O='nae2/out/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O+'u');os.makedirs(O+'lec')
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
T=[]
# 가족 암호로 잠근 교과서 단원. 원문이 든 원고는 ../study-private/교과서/<과목 id>/ 에만 둔다(units.json, book/, q/).
# 암호와 소금은 ../study-private/앱/가족암호.txt (첫 줄 암호, 둘째 줄 소금 hex). 공개 주소에는 암호문(u/<id>.enc)만 올라간다.
PRIV=os.environ.get('NAE_PRIV','../study-private/');LOCK=None  # NAE_PRIV: 시험할 때만 다른 폴더
def lockkey():
    global LOCK
    f=PRIV+'앱/가족암호.txt'
    if not os.path.exists(f):return None
    pw,salt=[x.strip() for x in open(f,encoding='utf8').read().split('\n')[:2]];salt=bytes.fromhex(salt);n=200000
    import unicodedata;pw=unicodedata.normalize('NFC',pw)
    import hashlib;k=hashlib.pbkdf2_hmac('sha256',pw.encode(),salt,n,32)
    if LOCK is None:LOCK=dict(s=base64.b64encode(salt).decode(),n=n,v=base64.b64encode(enc(k,b'ok')).decode())
    return k
def enc(k,b):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    iv=os.urandom(12);return iv+AESGCM(k).encrypt(iv,b,None)
def lock_units(t,s):
    d=f"{PRIV}교과서/{s['id']}/"
    if not os.path.exists(d+'units.json'):return []
    k=lockkey()
    if not k:print('가족암호.txt가 없어 교과서 단원을 넣지 않음');return []
    L=[]
    for x in json.load(open(d+'units.json',encoding='utf8')):
        u=x['src'];e=dict(id=f"{t['id']}-{s['id']}-{u}",no=x.get('no','교과서'),t=x['t'],lock=1)
        rp=os.path.relpath(os.path.abspath(d),os.path.abspath("sh"));Q=sh.quiz(u,f"{rp}/q");b=sh.book(f"../{rp}/book/{u}")
        sec=lambda c:re.findall(rf'<section class="{c}">.*?</section>',b,re.S)
        e['q']={k2:[q['id'] for q in Q if q['k']==k2] for k2 in range(7) if any(q['k']==k2 for q in Q)}
        D=dict(b=b,q=Q,fill=(sec('fill') or [''])[0],sum=sec('sum'),trap=sec('trap'),tip=sec('tip'),task=[])
        open(f"{O}u/{e['id']}.enc",'wb').write(enc(k,J(D).encode()));L.append(e)
    return L
for t in TERMS:
    subs=[]
    for s in t['subs']:
        no=0;G=[]
        for g,names in s['groups']:
            L=[]
            for n in names:
                no+=1;src=f"{s['src']}{no:02d}";e=dict(id=f"{t['id']}-{s['id']}-{no:02d}",no=no,t=n)
                if src in sh.U:
                    m=sh.U[src];b=m['b'];sec=lambda c:re.findall(rf'<section class="{c}">.*?</section>',b,re.S)
                    e['q']={k:[q['id'] for q in m['q'] if q['k']==k] for k in range(7) if any(q['k']==k for q in m['q'])}
                    if m['pic']:e['pic']=m['pic'][0]
                    task=[x for x in sec('note') if '수행평가' in x]
                    if task:e['task']=re.search(r'연습: (.*?)</h3>',task[0])[1]
                    d=dict(b=b,q=m['q'],fill=sec('fill')[0],sum=sec('sum'),trap=sec('trap'),tip=sec('tip'),task=task)
                    if src in sh.LEC:
                        l=[json.load(open(f'sh/out/lec/{x}.json')) for x in sh.LEC[src]];e['lec']=[round(x['d']) for x in l]
                        d['fig']={i[1]:sh.F[i[1]] if i[0]=='f' else sh.WORD[i[1]] for y in l for x in y['s'] for i in x['i'] if i[0] in 'fh'}
                        for x in sh.LEC[src]:
                            for k in('json','mp3'):shutil.copy(f'sh/out/lec/{x}.{k}',f"{O}lec/{e['id']}{x[3:]}.{k}")
                    open(f"{O}u/{e['id']}.json",'w').write(J(d))
                L.append(e)
            G.append([g,L])
        L=lock_units(t,s)   # 교과서 단원: 비공개 저장소에만 원고가 있고, 가족 암호로 잠가 넣는다
        if not L and s.get('wait',{}).get('book'):L=[dict(id=f"{t['id']}-{s['id']}-w{i}",no='준비 중',t=a,wait=b) for i,(a,b) in enumerate(s['wait']['book'],1)]
        if L:G.append(['교과서 작품',L])
        M=[] # 모의시험
        for k,m in sh.MOCK.items():
            E=[e[0] for e in s['exams']]
            if k[0]!=s['src'] or m['ex'] not in E:continue
            i=f"{t['id']}-{s['id']}-{k[1:]}";M.append(dict(id=i,e=E.index(m['ex']),t=f"{m['ex']} 모의시험 {m['n']}회",n=m['n'],lv=m['lv']))
            open(f"{O}u/{i}.json",'w').write(J(dict(q=[q|dict(u=f"{t['id']}-{s['id']}-{q['u'][1:]}") for q in m['q']])))
        subs.append({k:v for k,v in s.items() if k not in('groups','src','wait')}|dict(groups=G,mocks=M)|({'lecWait':s['wait']['lec']} if s.get('wait',{}).get('lec') else {}))
    T.append(dict(id=t['id'],name=t['name'],subs=subs))
shutil.copytree('sh/img',O+'img',ignore=shutil.ignore_patterns('*.md'))
open(O+'menu.js','w').write('const KIND='+J(sh.KIND)+';\nconst TERMS='+J(T)+';\nconst LOCK='+J(LOCK)+';\n')
shutil.copy('app/pic.js',O+'owl.js')
for f in('teacher.js','pa.js','app.js'):shutil.copy('nae2/src/'+f,O+f)
open(O+'index.html','w').write(open('nae2/src/index.html').read().replace('/*BOOK*/',open('sh/tools/style.css').read()).replace('/*APP*/',open('nae2/src/app.css').read()))
n=[e for t in T for s in t['subs'] for g in s['groups'] for e in g[1]]
print('단원',len(n),'만든 단원',sum('q' in e for e in n),'강의',sum('lec' in e for e in n),'크기',round(sum(os.path.getsize(os.path.join(a,f)) for a,_,c in os.walk(O) for f in c)/1e6,1),'MB')
