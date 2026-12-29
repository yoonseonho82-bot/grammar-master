# 교재와 강의 대조: 소제목, 예문이 모두 강의에 있는지. python3 cover.py 6 43
import json,re,sys
from lec import units
U=units();sys.path.insert(0,'.');from cur import load;K=json.load(open('../build/book.json'));A={m:K[i['n']-1] for m,(i,_) in load('../src/curriculum.txt')[2].items()};q=lambda s:re.sub(r'\s+',' ',re.sub("[^a-z ]",' ',re.sub(r'\*|~','',s).lower())).strip()
for n in map(int,sys.argv[1:]):
    B=A[n]['body'];L=U[n];say=q(' | '.join(l[1] for l in L['l'] if l[0]=='e'));P=[s.get('p') for s in L['s'] if s.get('p')]
    H=[b[1].replace('**','') for b in B if b[0]=='h'];X=[b[1] for b in B if b[0]=='x']
    print(n,'소제목 없음',[h for h in H if h not in P],'| 강의에만',[p for p in P if p not in H]);print('  예문',len(X),'빠짐',[x for x in X if not all(q(y) in say for y in re.split(r'\+',x))])
    print('  차례 순서',[p for p in P if p in H]==[h for h in H if h in P],'줄',len(L['l']),'글자',sum(len(re.findall('[가-힣]',l[1])) for l in L['l']))
