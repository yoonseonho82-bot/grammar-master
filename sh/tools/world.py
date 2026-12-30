# 온 세계의 대륙 윤곽 만들기: python3 -I sh/tools/world.py land-110m.json  → sh/tools/world.json
# 자료: Natural Earth(퍼블릭 도메인)를 담은 npm world-atlas. 소수 한 자리로 줄인다
import json,sys,os
T=json.load(open(sys.argv[1]));s,o=T['transform']['scale'],T['transform']['translate'];A=[]
for a in T['arcs']:
    x=y=0;L=[]
    for d in a:x+=d[0];y+=d[1];L.append((round(x*s[0]+o[0],1),round(y*s[1]+o[1],1)))
    A.append(L)
R=[]
for g in T['objects']['land']['geometries']:
    for poly in g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]:
        P=[]
        for i in poly[0]:a=A[i] if i>=0 else A[~i][::-1];P+=a[1:] if P else a
        if abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2>2:R.append(P)
json.dump(R,open(os.path.dirname(os.path.abspath(__file__))+'/world.json','w'),separators=(',',':'))
for r in sorted(R,key=len,reverse=True)[:14]:print(R.index(r),len(r),min(p[0] for p in r),max(p[0] for p in r),min(p[1] for p in r),max(p[1] for p in r))
print(len(R),sum(map(len,R)))
