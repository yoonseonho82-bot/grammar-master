"""src/book/NN.txt 72개를 읽어 검사한다. 문제는 단원마다 =1 =2 =3 =4 모두 이 파일에 있고 10, 10, 10, 5개다(제작기준.md)."""
import re,glob,sys,os,collections,tempfile
sys.path.insert(0,'tools')
import parse as P
from cur import load
NEED=['자주 틀리는 것','시험에는 이렇게 나옵니다','끊어 읽기','한눈에 정리']
nm=lambda s:' '.join(re.findall(r"[a-z']+",re.sub(r'\*\*|[\[\]]','',s).lower()))
def book():
    B,CU=load();O={};P.errs.clear()
    for c in CU:
        f=f"src/book/{c['n']:02d}.txt"
        if not os.path.exists(f):continue
        s=re.sub(r'^%\+ .*\n','',open(f,encoding='utf8').read(),flags=re.M);s=re.sub(r'^(%\w+\|.+)\|(rows|pan|time)$',r'\1',s,flags=re.M);s=re.sub(r'^(#U[^|\n]*\|[^|\n]*)$',r'\1|1',s,flags=re.M)
        t=os.path.join(tempfile.gettempdir(),f"b{c['n']:02d}.txt");open(t,'w',encoding='utf8').write(s)
        u=P.parse(t);P.whys(u['qs'],f"{c['n']:02d}");u['N']=c['n'];O[c['n']]=u;e=lambda x:P.errs.append(f"{c['n']}단원: {x}")
        H=[b[1] for b in u['body'] if b[0]=='h'];k=collections.Counter(q['l'] for q in u['qs'])
        if u['title']!=c['title']:e(f"제목 다름 {u['title']} / {c['title']}")
        for h in NEED:
            if h not in H:e('없음 '+h)
        if c['n']>1 and H[0]!='되짚기':e('되짚기 없음')
        if not any(h.startswith('먼저 보기') for h in H):e('먼저 보기 없음')
        if not any(b[0]=='i' for b in u['body']):e('그림 없음')
        if not any(b[0]=='s' for b in u['body']):e('~ 없음')
        T=''.join(q['t'] for q in u['qs'])
        if T!='c'*20+'w'*6+'o'*4+'www'+'cc':e(f'문제 구성 {dict(k)} {T}')
        X={nm(b[1]) for b in u['body'] if b[0]=='x'}|{nm(y) for b in u['body'] if b[0]=='c' for y in re.split(r' / |[()]',b[1])}
        for i,q in enumerate(u['qs'],1):
            for y in re.split(r'\n| / | :: ',q['q'])+(q['o'] if q['t']=='c' else q['a']):
                if len(nm(y).split())>3 and nm(y) in X:e(f'{i}번 본문과 같은 문장: {y[:60]}')
            if not re.search(r'[다요까]\.\)?$',q['e']):e(f'{i}번 해설 끝: {q["e"][-20:]}')
        if sum(b[0]=='r' for b in u['body'])<3:e('끊어 읽기 3개 미만')
    return O
if __name__=='__main__':
    import art2;art2.run();O=book();S={}
    for n,u in O.items():
        for q in u['qs']:
            k=(q['q'],str(sorted(q.get('o',q['a']))))
            if k in S :P.errs.append(f'중복 {n}단원 {S[k]} {q["q"][:40]}')
            S[k]=f'{n}단원'
    print('쓴 단원',len(O),'새 문제',sum(len(u['qs']) for u in O.values()));print('\n'.join(P.errs) or '오류 없음')
