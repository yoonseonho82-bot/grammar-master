"""설명이 끝난 쪽에 빈 곳이 60mm 넘게 남으면 써 보기 칸의 높이(mm)를 note.json에 적는다. en/make.sh가 부른다."""
import sys,re,subprocess,json,os
d,r=sys.argv[1:3];B=[];
for l in open('src/curriculum.txt',encoding='utf8'):
    if l[0]=='*':B.append([])
    elif re.match(r'\d+\|',l):B[-1].append(int(l.split('|')[0]))
if r[0]=='v':ns=B[int(r[1:])-1]
else:lo,hi=(r.split('-')*2)[:2];ns=list(range(int(lo),int(hi)+1))
x=subprocess.run(['pdftotext','-bbox',f'{d}/본책.pdf','-'],capture_output=True,text=True).stdout.split('<page ')[1:]
W=[[(float(a),t) for a,t in re.findall(r'yMax="([\d.]+)">([^<]*)<',p)] for p in x]
Q=[i for i,p in enumerate(W) if any(t=='STEP' for _,t in p) and any(t=='기본' for _,t in p)]
assert len(Q)==len(ns),len(Q)
y=lambda i:max(a for a,_ in W[i] if a<790)*.3528
PG={}
for i,p in enumerate(W,1):
    for _,t in p:
        for k in re.findall(r'@@(\w+)@@',t):PG[k]=i
json.dump(PG,open(f'{d}/pages.json','w'))
N=json.load(open(f'{d}/note.json')) if os.path.exists(f'{d}/note.json') else {}
for k,n in enumerate(ns):
    v=N.setdefault(str(n),{});h=round(261-y(Q[k]-1))
    if h>60:v['m']=h
json.dump(N,open(f'{d}/note.json','w'));print('빈 곳',N)
if os.path.exists(f'{d}/정답과해설.pdf'):
    x=subprocess.run(['pdftotext','-layout',f'{d}/정답과해설.pdf','-'],capture_output=True,text=True).stdout.split('\f');json.dump({k:i for i,p in enumerate(x,1) for k in re.findall(r'@@(\w+)@@',p)},open(f'{d}/apages.json','w'))
