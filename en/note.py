"""빈 곳을 재서 note.json에 적는다: m 설명 뒤 써 보기 칸(mm), t 문제 간격 줄이기, w 문제 뒤 틀린 문제 표(mm).
사용: build → pdf → note 폴더 1-6 t → build → pdf → note 폴더 1-6 → build → pdf (en/make.sh가 차례대로 함)"""
import sys,re,subprocess,json,os
d,r=sys.argv[1:3];first=len(sys.argv)>3;lo,hi=(r.split('-')*2)[:2]
x=subprocess.run(['pdftotext','-bbox',f'{d}/본책.pdf','-'],capture_output=True,text=True).stdout.split('<page ')[1:]
W=[[(float(a),t) for a,t in re.findall(r'yMax="([\d.]+)">([^<]*)<',p)] for p in x]
Q=[i for i,p in enumerate(W) if any(t=='STEP' for _,t in p) and any(t=='기본' for _,t in p)]
O=[i for i,p in enumerate(W) if any(t.startswith('UNIT') for _,t in p[:14])]+[len(W)]
ns=list(range(int(lo),int(hi)+1));assert len(Q)==len(ns)==len(O)-1,(len(Q),len(O))
y=lambda i:max(a for a,_ in W[i] if a<790)*.3528
N=json.load(open(f'{d}/note.json')) if os.path.exists(f'{d}/note.json') else {}
for k,n in enumerate(ns):
    v=N.setdefault(str(n),{});h=round(261-y(Q[k]-1));e=O[k+1]-1
    if first:
        if y(e)<150:v['t']=1
    else:
        if h>60:v['m']=h
        g=round(258-y(e))
        if g>45:v['w']=g
json.dump(N,open(f'{d}/note.json','w'));print('빈 곳',N)
