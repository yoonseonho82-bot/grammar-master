"""중등 내신 마스터 플러스 만들기: python3 nae2/build.py [--private] (저장소 맨 위에서) → nae2/out/
--private: Claude 안의 비공개 판. ../study-private의 수행평가 예시를 넣는다. 설치 주소(site.py)용으로는 쓰지 않는다
단원 원고와 그림은 sh/, 부엉이와 배경은 app/pic.js, 화면은 nae2/src/, 차례는 nae2/menu.py"""
import os,re,sys,json,shutil,io,contextlib
sys.path[:0]=['sh/tools','nae2']
with contextlib.redirect_stdout(io.StringIO()):import build as sh
from menu import TERMS
O='nae2/out/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O+'u');os.makedirs(O+'lec')
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
T=[]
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
        M=[] # 모의시험
        for k,m in sh.MOCK.items():
            E=[e[0] for e in s['exams']]
            if k[0]!=s['src'] or m['ex'] not in E:continue
            i=f"{t['id']}-{s['id']}-{k[1:]}";M.append(dict(id=i,e=E.index(m['ex']),t=f"{m['ex']} 모의시험 {m['n']}회",n=m['n'],lv=m['lv']))
            open(f"{O}u/{i}.json",'w').write(J(dict(q=[q|dict(u=f"{t['id']}-{s['id']}-{q['u'][1:]}") for q in m['q']])))
        subs.append({k:v for k,v in s.items() if k not in('groups','src')}|dict(groups=G,mocks=M))
    T.append(dict(id=t['id'],name=t['name'],subs=subs))
shutil.copytree('sh/img',O+'img',ignore=shutil.ignore_patterns('*.md'))
EG='' # 수행평가 견본: --private일 때만 비공개 저장소의 작년 학교 계획 기준 예시를 넣는다. 공개 주소(site.py)에는 넣지 않는다
if '--private' in sys.argv:EG='const PA_EG='+J(json.load(open('../study-private/학교자료/수행평가_예시.json'))['it'])+';\n'
open(O+'menu.js','w').write('const KIND='+J(sh.KIND)+';\nconst TERMS='+J(T)+';\n'+EG)
shutil.copy('app/pic.js',O+'owl.js')
for f in('teacher.js','pa.js','app.js'):shutil.copy('nae2/src/'+f,O+f)
open(O+'index.html','w').write(open('nae2/src/index.html').read().replace('/*BOOK*/',open('sh/tools/style.css').read()).replace('/*APP*/',open('nae2/src/app.css').read()))
n=[e for t in T for s in t['subs'] for g in s['groups'] for e in g[1]]
print('단원',len(n),'만든 단원',sum('q' in e for e in n),'강의',sum('lec' in e for e in n),'크기',round(sum(os.path.getsize(os.path.join(a,f)) for a,_,c in os.walk(O) for f in c)/1e6,1),'MB')
