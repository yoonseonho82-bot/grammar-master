"""강의와 앱이 교재와 같은 그림을 쓰게 한다: python3 en/lec/gen.py 나갈파일.js   (저장소 맨 위에서)
BK 그림 이름→그림, BH 단원→소제목→[번호나 꼬리표, 아이콘], BR 끊어 읽기 문장→칸 색"""
import sys,json,re,os
out=sys.argv[1];os.environ.setdefault('ENFONT','.');sys.argv=['x','1-72','/nonexistent']
src=open('en/build.py',encoding='utf8').read();exec(src[:src.index('def ck(')])
BK={k:pic(k,'') for k in sorted(set(ROW)|{x[:-4] for x in os.listdir('src/art') if x.endswith('.svg')}) if k in CARD or k in ROW and ROW[k][0]=='rows' or os.path.exists(f'src/art/{k}.svg')}
BH={}
for n in ALL:
    r=BH[n]={};i=0
    for b in ALL[n]['body']:
        if b[0]!='h' or b[1]=='되짚기':continue
        h=b[1]
        t=next((v for k,v in {'먼저 보기':['먼저 보기','k'],'자주 틀리는':['실수 잡기','r'],'시험에는':['내신 대비','i'],'끊어 읽기':['문장은 기차','k'],'한눈에':['한눈에 정리','k']}.items() if h.startswith(k)),None)
        if t:r[h]=t+['']
        else:i+=1;r[h]=[i,'n',next((P[v] for k,v in SP.get(n,{}).items() if h.startswith(k)),'')]
BR={}
for l in open('en/lec/role.txt',encoding='utf8'):
    if not l[0].isdigit():continue
    n,r=l.strip().split('|');S=[i for s in json.load(open(f'docs/lec/u{int(n):02d}.json'))['s'] for i in s['i'] if i[0]=='s'];r=r.split()
    assert [len(i[1]) for i in S]==[len(x) for x in r],(n,[i[1] for i in S],r)
    for i,x in zip(S,r):BR[' '.join(a for a,_ in i[1])]=x
o=owl('talk').replace('class="owl"','class="owl tch"').replace('<path d="M61 62L54','<ellipse class="mou" cx="61" cy="80" rx="6.500" ry="6" fill="#c0392b" stroke="#26304a" stroke-width="2.500"/><path d="M61 62L54',1)
o=o.replace('<circle cx="45" cy="56" r="8"','<g class="eye"><circle cx="45" cy="56" r="8"').replace('<circle cx="80" cy="53" r="3" fill="#fff"/>','<circle cx="80" cy="53" r="3" fill="#fff"/></g>')
assert 'class="eye"' in o and 'mou' in o
open(out,'w',encoding='utf8').write('const '+',\n'.join(f'{k}={json.dumps(v,ensure_ascii=False)}' for k,v in dict(BK=BK,BH=BH,BR=BR,OWL=o,OWLK=owl('ok')).items())+';\n')
print('그림',len(BK),'크기',os.path.getsize(out)//1024,'KB')
