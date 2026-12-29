"""원고를 읽기 좋게 보기: python3 tools/view.py 3 [q=문제도 정답과 함께 | b=정답 가리고 문제만]"""
import sys,re,random
a=sys.argv[1:];m=[x for x in a if not x.isdigit()]
for n in[x for x in a if x.isdigit()]:
    s=open(f'src/book/{int(n):02d}.txt',encoding='utf8').read();b,*q=re.split(r'\n(?==\d\n)',s)
    if 'b' not in m:print(re.sub(r'\n%\+[^\n]*','',b))
    for x in q:
        l=x.split('\n')
        if not m:
            if x[1]=='4':print('\n'.join(re.sub(r' :: [^:]*$','',y) for y in l))
        elif 'q' in m:print(x)
        else:
            print(l[0])
            for i,y in enumerate(l[1:],1):
                p=y.split(' :: ')
                if y.startswith('@c'):o=p[1].split(' | ');random.Random(i+int(n)).shuffle(o);print(i,p[0],'||',' | '.join(o))
                elif y.startswith('@w'):print(i,p[0])
