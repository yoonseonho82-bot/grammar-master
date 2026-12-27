"""쪽마다 채운 높이를 재서 넘칠 위험이 있는 쪽과 거의 빈 쪽을 찾는다"""
import json,sys,glob
from PIL import Image
import numpy as np
D=sys.argv[1]
for v in(1,2):
    secs=json.load(open(f'out/secs-{v}.json'));m={a:k for a,k in json.load(open(f'out/marks-{v}.json'))}
    for i,s in enumerate(secs):
        a=np.array(Image.open(f'{D}/{v}-{i+1:03d}.png').convert('L'));H,W=a.shape
        t,b=int(H*(7087/84186)),int(H*(77099/84186));body=a[t-3:b+int(H*.02)]
        f=[]
        for x0,x1 in((.09,.49),(.51,.91)):
            r=np.where((body[:,int(W*x0):int(W*x1)]<200).any(1))[0];f.append((r[-1]/(b-t)) if len(r) else 0)
        last=i+1==len(secs) or secs[i+1]!=s
        if max(f)>1.0 or (last and max(f)<.12) or (last and str(m.get(s)).startswith('u') and max(f)>.95): print(v,i+1,m.get(s),[round(x,2) for x in f],'마지막' if last else '')
