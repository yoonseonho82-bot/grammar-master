"""통독용: 되짚기와 그림 지시, 문제를 뺀 본문. read.py 1 4"""
import sys
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    b=open(f'src/book/{n:02d}.txt',encoding='utf8').read().split('\n=1\n')[0].split('\n');r=0
    for l in b:
        if l.startswith('#'):r='되짚기' in l
        if r or l[:2] in('%+','%{') or not l.strip():continue
        print(l)
