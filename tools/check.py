import json,re,collections
B='/home/user/grammar-master/build/'
U=json.load(open(B+'units.json'));X=json.load(open(B+'exams.json'))
allq=[(f"u{u['n']}-{i}",x) for u in U for i,x in enumerate(u['qs'],1)]+[(f"{d['id']}-{i}",x) for d in X for i,x in enumerate(d['qs'],1)]
pos=collections.Counter();lng=0;nc=0
for k,x in allq:
    q=x['q']
    if x['t']=='c':
        nc+=1;pos[x['a']]+=1
        L=[len(o) for o in x['o']]; lng+= L[x['a']]==max(L) and L.count(max(L))==1
        b=q.count('___'); d=[o.count(' - ') for o in x['o']]
        if b>=2 and '차례로' not in q and '\n' not in q and '=' not in q: print(k,'빈칸2',q[:60])
        if '차례로' in q and any(n!=b-1 for n in d): print(k,'짝수불일치',q[:70],x['o'])
        if '빈칸' in q and b==0 and not any('___' in o for o in x['o']): print(k,'빈칸없음',q[:60])
        if '밑줄' in q and '[' not in q and not any('[' in o for o in x['o']): print(k,'밑줄없음',q[:60])
    else:
        if '고쳐 다시' in q or '고쳐 문장' in q:
            s=q.split('쓰세요.',1)[1].strip()
            if any(s==a for a in x['a']): print(k,'원문=정답',s)
        if x['t']=='w' and '빈칸' in q and '___' not in q: print(k,'빈칸없음',q)
    e=x['e']
    if x['t']=='o':
        for a in x['a']:
            if not re.search(r'[.?!]$',a): print(k,'문장부호',a)
    if re.search(r'  |\?\?|:: ',q+e): print(k,'서식',q[:50])
print(nc,'객관식, 정답 위치',dict(pos),'정답이 유일하게 가장 긴 비율',round(lng/nc,2))
print(collections.Counter(x['t'] for _,x in allq))
