import json,re
from pron import en
U=json.load(open('../build/units.json'));X=json.load(open('../app/exams.json'));A=json.load(open('../app/units.json'));K=json.load(open('../app/book.json'))
def clean(t):return t.replace('**','')
def jobs():
    J={}
    for i,u in enumerate(K):
        for b in u['body']:
            if b[0]=='x' and not re.search(r'[가-힣+~→/]',b[1]):J.setdefault(clean(b[1]),i+1)
            if b[0]=='r':J.setdefault(' '.join(b[1]),i+1)
    for i,u in enumerate(A):
        for q in u['qs']:
            if q['t']=='o':J.setdefault(clean(q['a'][0]),i+1)
    for e in X:
        for q in e['qs']:
            if q['t']=='o':J.setdefault(clean(q['a'][0]),99)
    return J
def spoken(t):
    t=en(t)
    for x,y in(('as(so)','as'),('20th','twentieth'),('1443','fourteen forty-three'),('Hangeul','Hangul'),(' / ',' '),(' - ',' '),(';','.')):t=t.replace(x,y)
    return re.sub(r'\s+',' ',re.sub(r'[()]','',t)).strip()
if __name__=='__main__':
    J=jobs();print(len(J),sum(map(len,J)));print([t for t in J if re.search(r"[^A-Za-z ,.?!'\"]",t)])
