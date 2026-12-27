"""설명이 다음 쪽으로 조금만 넘친 단원은 간격만 살짝 줄인다. 글씨 크기는 건드리지 않는다.
사용: fit.py try|keep  (try: 후보에 1을 줌, keep: 그래도 쪽수가 안 줄면 되돌림)"""
import json,sys,subprocess,glob,os,shutil
from PIL import Image
import numpy as np
D='/tmp/fit';S=json.load(open('out/secs-1.json'));K=[(a,k[1:]) for a,k in json.load(open('out/marks-1.json')) if k[0]=='u']
P={k:[i+1 for i,s in enumerate(S) if s==a] for a,k in K}
if sys.argv[1]=='try':
    shutil.rmtree(D,ignore_errors=True);os.makedirs(D);L=[p[-1] for p in P.values() if len(p)>1]
    subprocess.run(['node','tools/render.js','1','out/영어문법마스터_본책.hwpx',','.join(map(str,L)),D],check=True)
    F={}
    for k,p in P.items():
        if len(p)<2: continue
        a=np.array(Image.open(f'{D}/1-{p[-1]:03d}.png').convert('L'))[90:1030]<150;f=np.where(a.any(1))[0][-1]/940
        print(k,len(p),round(f,2),end=' | ')
        if f<.3: F[k]=1
    json.dump({'F':F,'n':{k:len(p) for k,p in P.items()}},open(D+'/s.json','w'));json.dump(F,open('out/fit.json','w'));print('\n후보',list(F))
else:
    s=json.load(open(D+'/s.json'));F={k:1 for k in s['F'] if len(P[k])<s['n'][k]};json.dump(F,open('out/fit.json','w'));print('줄어든 단원',list(F),'그대로',[k for k in s['F'] if k not in F])
