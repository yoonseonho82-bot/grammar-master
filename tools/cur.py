"""src/curriculum.txt → 권, 단원, 자료의 짝. 앱(app.py)과 교재(book.py)가 함께 쓴다"""
import re,collections
def load(f='src/curriculum.txt'):
    B=[];C=[]
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#':continue
        a=l.split('|')
        if l[0]=='*':B.append(dict(t=a[0][1:],w=a[1],d=a[2]));continue
        u=dict(n=int(a[0]),title=a[1],b=len(B)-1,m=[]);assert u['n']==len(C)+1,l
        if a[2]=='-':u['see']=[int(x) for x in a[3].split(',') if x];u['d']=a[4]
        else:
            P=[x.strip().split('=') for x in a[2].split(';')];u['m']=[int(p[0]) for p in P]
            if len(P)>1:u['p']=[p[1] for p in P]
            if a[3:]==['new']:u['new']=1
        C.append(u)
    M={m:(u,i) for u in C for i,m in enumerate(u['m'])}
    assert len(C)==72 and sorted(M)==list(range(1,len(M)+1)) and sum(len(u['m']) for u in C)==len(M)
    assert all(C[s-1]['m'] for u in C for s in u.get('see',[]))
    return B,C,M
def exams(X,M):
    """원고의 문항(e0~e5)을 새 단원 범위에 맞춰 다시 묶는다. 문항의 이름표(원고 이름, 순서)는 그대로라 풀던 기록이 이어진다"""
    un=lambda q:M[q['u']][0]['n'];P=[(e['id'],i,un(q)) for e in X[1:5] for i,q in enumerate(e['qs'])]
    R=[('m1',1,14,'1권 앞부분',30),('m2',15,21,'1권 뒷부분',30),('m3',22,38,'2권 내신 잡기',35),('m4',39,55,'3권 고등 준비',35)];O=[]
    k=collections.Counter(M[q['u']][0]['b'] for q in X[0]['qs'])
    O.append(dict(id='dx',title='진단평가',desc='어디서부터 시작할지 알아보는 시험입니다. '+', '.join(f'{b+1}권 {k[b]}문항' for b in range(4))+'이 나옵니다.',min=X[0]['min'],l=[['dx',i] for i in range(30)]))
    for id,a,b,t,mn in R:
        L=sorted([p for p in P if a<=p[2]<=b],key=lambda p:p[2])
        while len(L)>30:   # 넘치면 문항이 가장 많은 단원에서 하나씩 뺀다
            c=collections.Counter(p[2] for p in L);w=max(c,key=lambda x:(c[x],x));L.remove([p for p in L if p[2]==w][-1])
        assert len(L)==30,(id,len(L))
        O.append(dict(id=id,title=f'모의고사 {id[1]}회: {t}',desc=f'{a}~{b}단원에서 나오는 내신형 시험입니다.',min=mn,l=[[p[0],p[1]] for p in L]))
    O.append(dict(id='m5',title='모의고사 5회: 수능 어법 실전',desc=X[5]['desc'],min=X[5]['min'],l=[['m5',i] for i in range(30)]))
    return O
