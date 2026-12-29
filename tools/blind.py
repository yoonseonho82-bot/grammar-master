"""정답 가리고 다시 풀기: blind.py show 1 2 … → 문제, blind.py check < 답(예: 1 1234…) → 다른 것만"""
import sys,re,random
def qs(n):
    s=open(f'src/book/{int(n):02d}.txt',encoding='utf8').read();s=s[s.index('\n=1\n'):];r=[]
    for l in s.split('\n'):
        if l[:1]!='@':continue
        p=l[3:].split(' :: ')
        if l[1]=='c':
            o=p[1].split(' | ');a=o[0];random.Random(f'{n}{p[0]}').shuffle(o);r.append(('c',p[0],o,o.index(a)+1,p[-1]))
        else:r.append((l[1],p[0],p[1],0,p[-1]))
    return r
if sys.argv[1]=='show':
    for n in sys.argv[2:]:
        print('##',n)
        for i,(t,q,o,a,e) in enumerate(qs(n),1):print(i,q.replace('빈칸에 알맞은 말은? ','').replace('\\n',' / '),'→' if t!='c' else '‖',o if t!='c' else ' '.join(f'({j}){x}' for j,x in enumerate(o,1)))
else:
    N=0
    for l in sys.stdin:
        if not l.strip():continue
        n,*a=l.split();a=''.join(a);c=[(i,x) for i,x in enumerate(qs(n),1) if x[0]=='c']
        if len(a)!=len(c):print(n,'수',len(a),len(c))
        for (i,x),y in zip(c,a):
            N+=1
            if str(x[3])!=y:print(f'{n}단원 {i}번',x[1],'| 내 답',x[2][int(y)-1],'| 정답',x[2][x[3]-1],'|',x[4])
    print('비교',N)
