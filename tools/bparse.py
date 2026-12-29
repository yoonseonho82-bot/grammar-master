"""src/book/NN.txt 72개를 읽어 검사한다. 문제: 옛 자료(src/uNN.txt)의 30개 + 이 파일의 =4. 새 단원은 =1~=4가 모두 이 파일에 있다."""
import re,glob,sys,os,collections,tempfile
sys.path.insert(0,'tools')
import parse as P
from cur import load
NEED=['자주 틀리는 것','시험에는 이렇게 나옵니다','끊어 읽기','한눈에 정리']
def book():
    B,CU,M=load();O={};P.errs.clear()
    for c in CU:
        f=f"src/book/{c['n']:02d}.txt"
        if not os.path.exists(f):continue
        s=re.sub(r'^%\+ .*\n','',open(f,encoding='utf8').read(),flags=re.M);s=re.sub(r'^(%\w+\|.+)\|(rows|pan|time)$',r'\1',s,flags=re.M);s=re.sub(r'^(#U[^|\n]*\|[^|\n]*)$',r'\1|1',s,flags=re.M)
        t=os.path.join(tempfile.gettempdir(),f"b{c['n']:02d}.txt");open(t,'w',encoding='utf8').write(s)
        u=P.parse(t);u['N']=c['n'];O[c['n']]=u;e=lambda x:P.errs.append(f"{c['n']}단원: {x}")
        H=[b[1] for b in u['body'] if b[0]=='h'];k=collections.Counter(q['l'] for q in u['qs'])
        if u['title']!=c['title']:e(f"제목 다름 {u['title']} / {c['title']}")
        for h in NEED:
            if h not in H:e('없음 '+h)
        if c['n']>1 and H[0]!='되짚기':e('되짚기 없음')
        if not any(h.startswith('먼저 보기') for h in H):e('먼저 보기 없음')
        if not any(b[0]=='i' for b in u['body']):e('그림 없음')
        if not any(b[0]=='s' for b in u['body']):e('~ 없음')
        w=[0,0,0] if c['m'][0]<=60 else [10,10,10]
        if [k[i] for i in(1,2,3)]!=w or not 5<=k[4]<=10:e(f'문항 수 {dict(k)}')
        if sum(b[0]=='r' for b in u['body'])<3:e('끊어 읽기 3개 미만')
    return O
if __name__=='__main__':
    import art2;art2.run();O=book();S={}
    for f in sorted(glob.glob('src/u*.txt')):
        for q in P.parse(f)['qs']:S[(q['q'],str(sorted(q.get('o',q['a']))))]=f[-7:]
    for n,u in O.items():
        for q in u['qs']:
            k=(q['q'],str(sorted(q.get('o',q['a']))))
            if k in S and not(n<3):P.errs.append(f'중복 {n}단원 {S[k]} {q["q"][:40]}')
            S[k]=f'{n}단원'
    print('쓴 단원',len(O),'새 문제',sum(len(u['qs']) for u in O.values()));print('\n'.join(P.errs) or '오류 없음')
