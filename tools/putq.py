"""stdin의 문제를 src/book/NN.txt에 넣는다. '#N'으로 단원 시작, '=1' '=2' '=3' ('=4'도 쓰면 바꾼다).
'#N 1,2,3,5,9' 처럼 쓰면 지금 =4에서 그 번호만 남긴다. '+4' 줄은 지금 =4의 넷째 문제를 그 자리로 옮긴다."""
import sys,re
for b in re.split(r'^#(?=\d)',sys.stdin.read(),flags=re.M)[1:]:
    h,t=b.split('\n',1);n,*k=h.split();f=f'src/book/{int(n):02d}.txt';s=open(f,encoding='utf8').read()
    body,*Q=re.split(r'\n(?==\d\n)',s.rstrip('\n'));L={q[1]:q.split('\n')[1:] for q in Q};N={q[1]:q.strip('\n').split('\n')[1:] for q in re.split(r'\n(?==\d\n)','\n'+t) if q.strip()}
    four=L['4']
    for x in N:N[x]=[four[int(l[1:])-1] if re.match(r'\+\d+$',l) else l for l in N[x] if l.strip()]
    if k:N['4']=[four[int(i)-1] for i in k[0].split(',')]
    L.update(N);open(f,'w',encoding='utf8').write(body+'\n'+'\n'.join(f'={i}\n'+'\n'.join(L[i]) for i in '1234' if i in L)+'\n');print(n,{i:len(L[i]) for i in sorted(L)})
