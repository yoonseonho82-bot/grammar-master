import re,json,glob
from pron import ko,miss
def units(root='/home/user/grammar-master/lec/'):
    B=[(0,b) for x in 'abc' for b in re.split(r'^#(?=\d)',open(root+x+'.txt').read(),flags=re.M)[1:]];R={}
    B+=[(1,b) for b in re.split(r'^#(?=\d)',open(root+'v2.txt').read(),flags=re.M)[1:]]
    for v2,b in B:
        n,b=b.split('\n',1);S=[];L=[];part=None;q=None
        for x in b.split('\n'):
            x=x.rstrip()
            if not x:continue
            if x[:3]=='=# ':part=x[3:];continue
            if x[:2]=='= ':
                S.append({'t':x[2:],'i':[]})
                if part:S[-1]['p']=part;part=None
                continue
            rep=x[:3]=='"" '
            if rep:x=x[1:]
            it=S[-1]['i'];k=len(L)
            if x[:2] in('- ','! ','" '):
                ty={'-':'k','!':'a','"':'e'}[x[0]]
                if ty=='a':
                    assert q is not None,(n,x);q[3]=k;q=None
                L.append([ty,x[2:],len(S)-1]+([1] if rep else []));continue
            m=re.match(r'(@@|@x|@o|@n|@s|@t|@p|@\?|@) (.*)',x);assert m,(n,x)
            ty,v=m[1],m[2]
            if ty=='@?':
                a,c=v.split(' >> ');q=['q',a,c,None,k];it.append(q)
            elif ty=='@s':
                P=[]
                for p in v.split(' / '):
                    if p.endswith('=='):P.append([p[:-2],'='])
                    else:
                        a,_,c=p.rpartition('=');assert a,(n,p);P.append([a,c])
                it.append(['s',P,k])
            elif ty=='@t':
                r=v.split('|')
                if it and it[-1][0]=='t': it[-1][1].append(r);it[-1][2].append(k);assert len(r)==len(it[-1][1][0]),(n,v)
                else: it.append(['t',[r],[k],k])
            else: it.append([{'@':'b','@@':'m','@x':'x','@o':'o','@n':'n','@p':'p'}[ty],v,k])
        assert q is None,n
        R[int(n)]={'s':S,'l':L}
        if v2:R[int(n)]['slow']=1
    return R
if __name__=='__main__':
    U=units();print(len(U),sum(len(u['l']) for u in U.values()),sum(len(l[1]) for u in U.values() for l in u['l']))
    import collections
    bad=collections.Counter()
    for n,u in U.items():
        for s in u['s']:
            if not s['i']:print(n,'빈 칠판',s['t'])
            for i in s['i']:
                j=i[-1]
                if j>=len(u['l']) or u['l'][j][2]!=u['s'].index(s):print(n,'짝없는 판서',i)
        for l in u['l']:
            if l[0]=='e':
                if re.search('[가-힣0-9]',l[1]):print(n,l[1])
            else:
                k=ko(l[1])
                for c in re.findall(r"[^가-힣A-Za-z ,.?!]",k):bad[c]+=1
                if re.search('[A-Za-z]',k):print(n,k[:110])
    print(bad);print('빠진 단어',sorted(miss))
