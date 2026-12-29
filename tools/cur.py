"""src/curriculum.txt → 권과 단원. 앱(app.py)과 교재(book.py)가 함께 쓴다"""
import collections
def load(f='src/curriculum.txt'):
    """B 네 권, C 72단원(b = 몇 번째 권)"""
    B=[];C=[]
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#':continue
        a=l.split('|')
        if l[0]=='*':B.append(dict(t=a[0][1:],w=a[1],d=a[2]));continue
        u=dict(n=int(a[0]),title=a[1],b=len(B)-1);assert u['n']==len(C)+1,l
        C.append(u)
    assert len(C)==72
    return B,C
def exams(X,C):
    """시험 목록. 진단평가 소개에는 권마다 몇 문항인지 덧붙인다"""
    k=collections.Counter(C[q['u']-1]['b'] for q in X[0]['qs']);O=[]
    for e in X:O.append(dict(id=e['id'],title=e['title'],desc=e['desc']+(' '+', '.join(f'{b+1}권 {k[b]}문항' for b in range(4))+'이 나옵니다.' if e['id']=='dx' else ''),min=e['min'],c=len(e['qs'])))
    return O
