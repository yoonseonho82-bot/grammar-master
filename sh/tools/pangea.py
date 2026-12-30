# 대륙을 떼어 옮겨 맞추기: 온 세계 윤곽(world.json)에서 대륙을 잘라 공 위에서 돌린다. 17·18단원이 함께 쓴다
import json,os,math
W=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/world.json'))
def V(p):a,b=math.radians(p[0]),math.radians(p[1]);return(math.cos(b)*math.cos(a),math.cos(b)*math.sin(a),math.sin(b))
def P(v):return math.degrees(math.atan2(v[1],v[0])),math.degrees(math.asin(max(-1,min(1,v[2]))))
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
cross=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def nm(a):d=math.sqrt(dot(a,a));return tuple(x/d for x in a)
def fr(a,b):  # 두 점으로 만든 좌표틀
    m=nm(tuple(x+y for x,y in zip(a,b)));n=nm(cross(a,b));return m,n,cross(m,n)
def turn(pairs):
    """두 점이 각각 새 자리로 가도록 공 위에서 돌린다"""
    (a,A),(b,B)=pairs;f,g=fr(V(a),V(b)),fr(V(A),V(B))
    return lambda p:P(tuple(sum(g[k][i]*dot(f[k],V(p)) for k in range(3)) for i in range(3)))
big=sorted(W,key=len,reverse=True)
def near(R,q):return min(range(len(R)),key=lambda i:(R[i][0]-q[0])**2+(R[i][1]-q[1])**2)
def run(R,a,b):  # a에서 b까지, 짧은 쪽과 긴 쪽
    i,j=near(R,a),near(R,b);return (R[i:j+1] if i<=j else R[i:]+R[:j+1]),(R[j:i+1] if j<=i else R[j:]+R[:i+1])
EA,AM=big[0],big[1]
_a=run(EA,(32.3,31.2),(32.5,29.9));AF=min(_a,key=lambda r:abs(sum(p[1] for p in r)/len(r)))
_s=run(AM,(-77.4,8.6),(-77.9,7.3));SA=min(_s,key=lambda r:sum(p[1] for p in r)/len(r));NA=max(_s,key=lambda r:sum(p[1] for p in r)/len(r))
_e=[r for r in _a if r is not AF][0]
_i=run(_e,(67.2,24.6),(90,22));IN=min(_i,key=len);_x=max(_i,key=len);IN=IN+[(91,26),(88,27.3),(83,29),(78,32),(74,34),(70,32)] if IN[0][0]<IN[-1][0] else IN+[(70,32),(74,34),(78,32),(83,29),(88,27.3),(91,26)]
EU=_x
AU=[r for r in W if min(p[0] for p in r)>113 and len(r)>150 and max(p[1] for p in r)<0][0]
AN=max((r for r in W if min(p[1] for p in r)<-80),key=len)
TS=[r for r in W if 144<r[0][0]<149 and r[0][1]<-39]
MG=[r for r in W if min(p[0] for p in r)>43 and max(p[0] for p in r)<51 and max(p[1] for p in r)<-11][0]
GR=[r for r in W if min(p[0] for p in r)<-70 and max(p[0] for p in r)>-15 and min(p[1] for p in r)>58][0]
def proj(lon,lat,k,cx,cy):
    """그 점을 가운데로 보는 등적 투영"""
    c=V((lon,lat));e=(-math.sin(math.radians(lon)),math.cos(math.radians(lon)),0);n=cross(c,e)
    def f(p):
        v=V(p);s=math.sqrt(2/max(.02,1+dot(v,c)));return cx+k*s*dot(v,e),cy-k*s*dot(v,n)
    return f
def path(R,f):
    q=[]
    for p in R:
        x,y=f(p)
        if not q or abs(x-q[-1][0])+abs(y-q[-1][1])>1:q.append((x,y))
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q)+'Z'
AN=[p for p in AN if p[1]>-84.5]
def pole(la,lo,an):
    """위도 la, 경도 lo인 점을 축으로 an도 돌린다"""
    k=V((lo,la));a=math.radians(an)
    def f(p):
        v=V(p);c=cross(k,v);d=dot(k,v);return P(tuple(v[i]*math.cos(a)+c[i]*math.sin(a)+k[i]*d*(1-math.cos(a)) for i in range(3)))
    return f
# 판게아로 모으는 돌리기(아프리카는 그대로). 해안선이 맞도록 눈으로 맞춘 값이라 대략의 모습이다
FIT=dict(SA=turn([((-35,-8),(11,3)),((-53,-33.5),(16,-29))]),MG=turn([((49.2,-12),(43.5,-4)),((45.5,-25.5),(39.5,-16.5))]),IN=turn([((72.8,19),(48.5,-7)),((77.5,8),(45.5,-20))]),AN=turn([((-5,-70.5),(32.5,-30.5)),((50,-67),(54,-26))]),NA=pole(67.6,-14,74.8))
FIT['AU']=lambda p,u=turn([((115,-35),(103,-65.5)),((147,-43.5),(153,-69))]):FIT['AN'](u(p))
FIT['GR']=lambda p,u=pole(70.5,-94.4,-18):FIT['NA'](u(p));FIT['EU']=lambda p,u=pole(88,27.7,-38):FIT['NA'](u(p))
COL=dict(EU='#b7b3d6',NA='#9bb8d3',GR='#dfe7ee',AF='#e9c46a',SA='#8ab17d',AN='#cfd8e3',IN='#e76f51',AU='#f4a261',MG='#d4a373')
R=dict(AF=AF,SA=SA,NA=NA,EU=EU,IN=IN,AU=AU,AN=AN,MG=MG,GR=GR)
def part(k,s):
    """s=1이면 판게아, s=0이면 오늘날. 그 사이는 세 점을 따라 단단한 채로 옮긴다"""
    if k not in FIT:return lambda p:p
    if s==1:return FIT[k]
    # s=-1이면 거꾸로 돌리기(판게아 자리를 오늘날 자리로)
    if s==0:return lambda p:p
    # 돌리기 전체를 축과 각으로 바꾸어 각을 줄인다
    e=[V(FIT[k](P(u))) for u in((1,0,0),(0,1,0),(0,0,1))];tr=e[0][0]+e[1][1]+e[2][2];an=math.acos(max(-1,min(1,(tr-1)/2)))
    ax=nm((e[1][2]-e[2][1],e[2][0]-e[0][2],e[0][1]-e[1][0]));la=math.degrees(math.asin(ax[2]));lo=math.degrees(math.atan2(ax[1],ax[0]));return pole(la,lo,math.degrees(an)*s)
def draw(ks,s,f,st='#6d6a5c',w=.8,col=COL):return ''.join(f'<path d="{path([part(k,s)(p) for p in R[k]],f)}" fill="{col[k]}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round"/>' for k in ks)
def back(k):
    """판게아 자리를 오늘날 자리로 되돌린다"""
    if k not in FIT:return lambda p:p
    e=[V(FIT[k](P(u))) for u in((1,0,0),(0,1,0),(0,0,1))];return lambda p:P(tuple(dot(e[i],V(p)) for i in range(3)))
