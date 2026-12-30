# 지도 바탕(육지) 만들기: python3 -I sh/tools/land.py land-50m.json  → sh/tools/land.json
# 자료: Natural Earth(퍼블릭 도메인)를 담은 npm world-atlas. 경도 -20~150, 위도 -12~62만 남기고 소수 한 자리로 줄인다
import json,sys,os
T=json.load(open(sys.argv[1]));s,o=T['transform']['scale'],T['transform']['translate'];A=[]
for a in T['arcs']:
    x=y=0;L=[]
    for d in a:x+=d[0];y+=d[1];L.append((x*s[0]+o[0],y*s[1]+o[1]))
    A.append(L)
def ring(r):
    P=[]
    for i in r:
        a=A[i] if i>=0 else A[~i][::-1];P+=a[1:] if P else a
    return P
def clip(P,f,g):  # 한쪽 면으로 자르기
    O=[]
    for i,q in enumerate(P):
        p=P[i-1]
        if f(q):
            if not f(p):O.append(g(p,q))
            O.append(q)
        elif f(p):O.append(g(p,q))
    return O
def cx(v):return lambda p,q:(v,p[1]+(q[1]-p[1])*(v-p[0])/(q[0]-p[0]))
def cy(v):return lambda p,q:(p[0]+(q[0]-p[0])*(v-p[1])/(q[1]-p[1]),v)
R=[]
for g in T['objects']['land']['geometries']:
    for poly in g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]:
        for r in poly:
            P=ring(r)
            for f,h in((lambda p:p[0]>=-20,cx(-20)),(lambda p:p[0]<=150,cx(150)),(lambda p:p[1]>=-12,cy(-12)),(lambda p:p[1]<=62,cy(62))):
                if P:P=clip(P,f,h)
            Q=[]
            for p in P:
                p=(round(p[0],1),round(p[1],1))
                if not Q or p!=Q[-1]:Q.append(p)
            if len(Q)>5:
                area=abs(sum(Q[i-1][0]*Q[i][1]-Q[i][0]*Q[i-1][1] for i in range(len(Q))))/2
                if area>.6:R.append(Q)
json.dump(R,open(os.path.dirname(os.path.abspath(__file__))+'/land.json','w'),separators=(',',':'))
print(len(R),sum(map(len,R)))
