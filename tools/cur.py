"""src/curriculum.txt → 권, 단원, 자료의 짝. 앱(app.py)과 교재(book.py)가 함께 쓴다"""
import collections
def load(f='src/curriculum.txt'):
    """B 권, C 72단원(m = 옛 강의 번호들, p = 앞뒤 강의 이름), M 강의 번호 → (단원, 몇 번째). 새 강의 번호는 100 + 단원, 60 아래는 옛 번호"""
    B=[];C=[]
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#':continue
        a=l.split('|')
        if l[0]=='*':B.append(dict(t=a[0][1:],w=a[1],d=a[2]));continue
        u=dict(n=int(a[0]),title=a[1],b=len(B)-1,m=[]);assert u['n']==len(C)+1,l
        if len(a)>2:
            P=[x.strip().split('=') for x in a[2].split(';')];u['m']=[int(p[0]) for p in P]
            if len(P)>1:u['p']=[p[1] for p in P]
        C.append(u)
    M={m:(u,i) for u in C for i,m in enumerate(u['m'])}
    assert len(C)==72 and sum(len(u['m']) for u in C)==len(M) and all(m<=60 or m==100+M[m][0]['n'] for m in M)
    return B,C,M
def exams(X,C):
    """시험 목록. 진단평가 소개에는 권마다 몇 문항인지 덧붙인다"""
    k=collections.Counter(C[q['u']-1]['b'] for q in X[0]['qs']);O=[]
    for e in X:O.append(dict(id=e['id'],title=e['title'],desc=e['desc']+(' '+', '.join(f'{b+1}권 {k[b]}문항' for b in range(4))+'이 나옵니다.' if e['id']=='dx' else ''),min=e['min'],c=len(e['qs'])))
    return O
