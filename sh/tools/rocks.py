# 암석 표면 그림 여섯 장과 화강암 확대 그림을 만든다 (그린 그림, 사진 아님)
import numpy as np,random,sys,os
from scipy.spatial import cKDTree
from PIL import Image,ImageFilter
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../img/')
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def tex(name,n,cols,seed,holes=0,N=360):
    r=np.random.default_rng(seed);S=N*2;p=r.uniform(-20,S+20,(n,2));t=cKDTree(p)
    y,x=np.mgrid[0:S,0:S];d,i=t.query(np.c_[x.ravel(),y.ravel()],k=2)
    C=np.array([hx(c) for c in cols],float)[r.integers(0,len(cols),n)]+r.normal(0,5,(n,1))
    a=C[i[:,0]].reshape(S,S,3);e=np.clip((d[:,1]-d[:,0]).reshape(S,S,1)/3,0,1);a=a*(.72+.28*e)+r.normal(0,4,(S,S,1))
    for _ in range(holes):
        cx,cy,rx=r.uniform(0,S),r.uniform(0,S),r.uniform(9,34);ry=rx*r.uniform(.6,.95);q=((x-cx)/rx)**2+((y-cy)/ry)**2
        a[q<1]=[18,19,23];m=(q>=1)&(q<1.35)&(y>cy);a[m]=a[m]*1.35
    Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((N,N),Image.LANCZOS).save(O+name+'.webp',quality=80)
D=['#2f333b','#3a3f48','#444a55','#262a31'];G=['#20242b','#39414b','#4a535d','#2c3a33','#8f979c'];L=['#d8cfc4','#e5ddd2','#cbbfb2','#efe8de'];H=['#f3e9e2','#e9b9a6','#f7f1ec','#e2cfc4','#2b2d33','#d6d8dc','#f0c9b8']
tex('hyun',16000,D,1,26);tex('an',16000,['#8b8f94','#7b8087','#9ca0a3','#6d7278'],5);tex('yu',16000,L,2)
tex('ban',190,G,3);tex('seom',190,['#3b4046','#e4e2dc','#8d9298','#5a6067','#c9c9c4','#2d3136'],6);tex('hwa',190,H,4)
