"""단원 설명이 한 쪽을 넘거나 꽉 차면 간격 단계를 올린다(3이면 두 쪽으로 나눔)"""
import json,sys,os
from PIL import Image
import numpy as np
D=sys.argv[1];F=json.load(open('out/fit.json')) if os.path.exists('out/fit.json') else {}
NEW={u['n'] for u in json.load(open('build/units.json')) if any(b[0]=='c' for b in u['body'])}  # 새 설명은 여러 쪽
secs=json.load(open('out/secs-1.json'));ch=0
for a,k in json.load(open('out/marks-1.json')):
    if k[0]!='u': continue
    ps=[i for i,s in enumerate(secs) if s==a];l=F.get(k[1:],0)
    if l==3 or int(k[1:]) in NEW: continue
    im=np.array(Image.open(f'{D}/1-{ps[-1]+1:03d}.png').convert('L'));H,W=im.shape
    t,b=int(H*7087/84186),int(H*77099/84186);r=np.where((im[t:b+20,60:-60]<200).any(1))[0];f=r[-1]/(b-t)
    if len(ps)>1 or f>.955: F[k[1:]]=l+1;ch+=1
json.dump(F,open('out/fit.json','w'));print('바꾼 단원',ch,F)
