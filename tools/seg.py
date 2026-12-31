# 해설 속 영어 문장은 같은 선생님 목소리의 영어 음성으로 따로 읽어 이어 붙인다
import re,hashlib
from pron import ko,KEEP,en
S=sorted(KEEP,key=len,reverse=True)
PAT=re.compile(r"('?(?:%s)'?[.?!]?(?=[ ,.?!']|$)|'?(?:%s)'?[.?!])"%('|'.join(map(re.escape,S)),'|'.join(map(re.escape,S))))
def segs(ty,x):
    if ty=='e':return [('en',5,en(x))]
    o=[]
    for p in PAT.split(x):
        if not p or not re.search('[가-힣A-Za-z]',p):continue
        if PAT.fullmatch(p):o.append(('en',0,p.strip("' ")))
        else:o.append(('ko',0,ko(p.strip(" ,'") if len(p)<4 else p.lstrip(' ,'))))
    return o
def key(ty,x,slow=0):
    s=segs(ty,x)
    say=x if ty=='e' else ko(x)
    if len(s)>1:say='|'.join(a+b for a,_,b in s)
    return hashlib.md5((('느리게' if slow else '')+ty[0]+say).encode()).hexdigest()[:12],s,say
if __name__=='__main__':
    from lec import units
    for n,u in units().items():
        for t,x,*_ in u['l']:
            k,s,_=key(t,x)
            if len(s)>1:print(n,s)
