"""단원 뼈대만 보기(한 책처럼 이어지는지 볼 때): bone.py 1 24"""
import sys,re
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    b=open(f'src/book/{n:02d}.txt',encoding='utf8').read().split('\n=1\n')[0].split('\n');r=0
    for l in b:
        if l.startswith('#'):r=('되짚기' in l);print(('\n' if l[:2]=='#U' else '')+l)
        elif r and l[:1]=='?' or l[:1] in '&~':print(l)
