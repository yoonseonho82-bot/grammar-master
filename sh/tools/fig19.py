# 과학 19단원 빛의 반사의 그림
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig13 import go
from fig17 import lab
import math
RAY,RE,MI='#e08a00','#d6452b','#5f7f98'
def ray(x,y,X,Y,c=RAY,w=3.5,m=.55):
    """빛 한 줄기: 가운데에 화살촉"""
    g=math.atan2(Y-y,X-x);a,b=x+(X-x)*m,y+(Y-y)*m;r=3*w
    return f'<path d="M{x:.1f} {y:.1f}L{X:.1f} {Y:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><path d="M'+'L'.join(f'{a+r*math.cos(g+k):.1f} {b+r*math.sin(g+k):.1f}' for k in(0,2.45,-2.45))+f'Z" fill="{c}"/>'
def arc(x,y,r,a,b,c,fill=.25):
    """a도에서 b도까지의 각(위쪽 법선에서 오른쪽이 +)"""
    P=lambda d:(x+r*math.sin(math.radians(d)),y-r*math.cos(math.radians(d)));(p,q),(u,v)=P(a),P(b)
    return f'<path d="M{x} {y}L{p:.1f} {q:.1f}A{r} {r} 0 0 1 {u:.1f} {v:.1f}Z" fill="{c}" opacity="{fill}"/><path d="M{p:.1f} {q:.1f}A{r} {r} 0 0 1 {u:.1f} {v:.1f}" stroke="{c}" stroke-width="2.5" fill="none"/>'
def mirror(x,y,X):return f'<rect x="{x}" y="{y}" width="{X-x}" height="9" fill="#bcd3e2"/><path d="M{x} {y}H{X}" stroke="{MI}" stroke-width="4"/>'+''.join(f'<path d="M{i} {y+9}l-8 9" stroke="#9ab" stroke-width="1.5"/>' for i in range(int(x)+10,int(X),13))
P=lambda x,y,r,d:(x+r*math.sin(math.radians(d)),y-r*math.cos(math.radians(d)))
def lamp(x,y,k=1):
    b=''.join(f'<path d="M{x+25*k*math.cos(a):.1f} {y+25*k*math.sin(a):.1f}L{x+33*k*math.cos(a):.1f} {y+33*k*math.sin(a):.1f}" stroke="{RAY}" stroke-width="3" stroke-linecap="round"/>' for a in(.3,.95,1.57,2.2,2.85,3.7,5.7))
    return b+f'<rect x="{x-8*k}" y="{y-30*k}" width="{16*k}" height="{16*k}" rx="3" fill="#8a94a6"/><circle cx="{x}" cy="{y}" r="{18*k}" fill="#ffe27a" stroke="{RAY}" stroke-width="2"/>'
def eye(x,y,s=-1,k=1):
    """옆에서 본 눈: s=-1이면 왼쪽을 본다"""
    return f'<path d="M{x-s*18*k} {y-13*k}Q{x+s*4*k} {y-14*k} {x+s*17*k} {y}Q{x+s*4*k} {y+13*k} {x-s*18*k} {y+11*k}" fill="#fff" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/><ellipse cx="{x+s*9*k}" cy="{y-.5}" rx="{4*k}" ry="{8*k}" fill="#6b4a2c"/><path d="M{x-s*22*k} {y-22*k}Q{x} {y-28*k} {x+s*16*k} {y-18*k}" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
def book(x,y,k=1):return f'<path d="M{x-34*k} {y+10*k}L{x-28*k} {y-6*k}Q{x-12*k} {y-12*k} {x} {y-3*k}Q{x+12*k} {y-12*k} {x+28*k} {y-6*k}L{x+34*k} {y+10*k}Q{x+14*k} {y+3*k} {x} {y+12*k}Q{x-14*k} {y+3*k} {x-34*k} {y+10*k}Z" fill="#fff" stroke="{INK}" stroke-width="2.2"/><path d="M{x} {y-3*k}V{y+12*k}" stroke="{INK}" stroke-width="2"/><path d="M{x-22*k} {y-1*k}L{x-8*k} {y}M{x+22*k} {y-1*k}L{x+8*k} {y}" stroke="#9aa5b5" stroke-width="2"/>'
def see():
    b=bg(400,210,'#fdf8ea')+lamp(62,54)+book(196,164)+eye(338,58)
    b+=ray(82,74,176,146)+ray(214,146,318,68,RE)+t(62,112,'광원',18,OR,'middle')+t(196,200,'책(스스로 빛을 내지 못함)',15,INK,'middle')+t(338,104,'눈',18,INK,'middle')
    b+=lab(150,96,'① 나아간다',15)+lab(262,140,'② 반사한다',15,RE,'start')+lab(262,66,'③ 들어온다',15,RE,'end')
    return svg(400,210,b,'광원의 빛이 책에 부딪혀 반사된 뒤 눈으로 들어온다')
def law(q=0):
    x,y,a=200,196,42;b=bg(400,232,'#f4f8fc');c=P(x,y,170,-a);d=P(x,y,170,a)
    b+=arc(x,y,62,-a,0,'#2467b3')+arc(x,y,62,0,a,'#2f7d3a')
    if q:b+=arc(x,y,46,-90,-a,'#9aa5b5',.18)+arc(x,y,46,a,90,'#9aa5b5',.18)
    b+=mirror(40,y,360)+f'<path d="M{x} {y}V22" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8 5"/>'+ray(*c,x,y,RAY,4,.4)+ray(x,y,*d,RE,4,.68)
    b+=f'<path d="M{x} {y-13}h13v13" fill="none" stroke="{INK}" stroke-width="1.8"/>' if not q else ''
    if q:b+=lab(174,120,'B',19)+lab(226,120,'C',19)+lab(137,182,'A',19)+lab(263,182,'D',19)+t(212,34,'법선',15)
    else:b+=lab(172,124,'입사각',16,'#2467b3')+lab(229,124,'반사각',16,'#2f7d3a')+t(210,36,'법선',18)+lab(66,52,'입사 광선',16,OR)+lab(334,52,'반사 광선',16,RE)+lab(200,227,'거울 면',15)
    return svg(400,232,b,'법선을 가운데에 두고 입사각과 반사각의 크기가 같다' if not q else '거울 면과 이루는 각 A와 D, 법선과 이루는 각 B와 C')
def angle(q=0,g=30):
    x,y,a=(200 if q else 130),166,90-g;b=bg(400,196,'#fdfdfb');c=P(x,y,140,-a);d=P(x,y,140,a)
    b+=arc(x,y,58,-90,-a,'#9aa5b5',.3)+('' if q else arc(x,y,44,-a,0,'#2467b3'))+mirror(x-124,y,x+124)+f'<path d="M{x} {y}V24" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8 5"/>'+ray(*c,x,y,RAY,4,.35)+(ray(x,y,*d,RE,4,.7) if not q else ray(x,y,*d,RE,4,.7))
    u=P(x,y,82,-90+g/2);b+=lab(u[0],u[1]+5,f'{g}°',18)
    if q:b+=lab(x+36,112,'?',22,RE)+t(x+10,38,'법선',15)
    else:
        v=P(x,y,62,-a/2);b+=lab(v[0]-2,v[1]+2,'60°',18,'#2467b3')+t(x+8,36,'법선',15)
        b+=t(268,48,'거울 면과 30°라면',15)+t(268,78,'90° − 30°',18)+t(268,106,'입사각 60°',18,'#2467b3')+t(268,134,'반사각 60°',18,RE)
    return svg(400,196,b,f'입사 광선이 거울 면과 {g}도를 이룬다')
def rough(x0,x1,y):
    import random;R=random.Random(4);p=[(x0,y)]
    while p[-1][0]<x1-10:p.append((p[-1][0]+R.uniform(13,20),y+R.uniform(-7,7)))
    p[-1]=(x1,y);return p
def diffuse(q=0):
    b=''
    for i in range(2):
        x=i*204;b+=f'<rect x="{x}" width="196" height="196" rx="14" fill="#f4f8fc"/>';y=140
        if i==0:
            b+=mirror(x+12,y,x+184)
            for k in(0,1,2):
                X=x+66+k*30;c=P(X,y,92,-38);d=P(X,y,92,38);b+=ray(*c,X,y,RAY,3,.4)+ray(X,y,*d,RE,3,.7)
        else:
            S=[(x+12,141),(x+48,136),(x+80,144),(x+112,137),(x+146,143),(x+184,138)]
            b+='<path d="M'+'L'.join(f'{a} {c}' for a,c in S)+f'V158H{x+12}Z" fill="#e6dcc8"/><path d="M'+'L'.join(f'{a} {c}' for a,c in S)+f'" fill="none" stroke="#8a7a5c" stroke-width="3.5"/>'
            for a,c in zip(S[1:4],S[2:5]):
                X,Y=(a[0]+c[0])/2,(a[1]+c[1])/2;n=math.degrees(math.atan2(c[1]-a[1],c[0]-a[0]))  # 면이 기운 만큼 법선도 기운다
                r=2*n+38;e=P(X,Y,min(92,(Y-12)/max(.2,math.cos(math.radians(38)))),-38);f=P(X,Y,78,r)
                b+=ray(*e,X,Y,RAY,3,.4)+ray(X,Y,*f,RE,3,.72)
        b+=t(x+98,184,('(가)','(나)')[i] if q else ('정반사 · 매끄러운 면','난반사 · 거친 면')[i],17,INK,'middle')
    return svg(400,196,b,'매끄러운 면에서는 빛이 한 방향으로, 거친 면에서는 여러 방향으로 반사된다')
def seeq():
    b=''
    for i in range(3):
        x=i*136;b+=f'<rect x="{x}" width="128" height="164" rx="14" fill="#fdf8ea"/>'+lamp(x+30,38,.66)+book(x+60,116,.72)+eye(x+104,42,-1,.66)+t(x+64,154,('(가)','(나)','(다)')[i],18,INK,'middle')
        A,Bk,E=(x+38,52),(x+58,104),(x+94,50)
        if i==0:b+=ray(*E,x+68,104,RE,3)
        elif i==1:b+=ray(*A,x+52,104,RAY,3)+ray(x+68,104,*E,RE,3)
        else:b+=ray(x+52,104,*A,RAY,3)+ray(x+48,36,x+88,42,RE,3)
    return svg(400,164,b,'전등, 책, 눈 사이 빛의 길을 다르게 그린 세 그림')
def twomir():
    b=bg(400,236,'#f4f8fc');x,y=96,206;a=50;hx=x+130;c=P(hx,y,150,a)
    # 바닥 거울에 오른쪽 위에서 들어와 왼쪽 벽 거울로 간다
    wy=y-(hx-x)/math.tan(math.radians(a));d=(x+150,wy-150/math.tan(math.radians(a)))
    b+=mirror(x,y,380)+f'<rect x="{x-9}" y="18" width="9" height="{y-9}" fill="#bcd3e2"/><path d="M{x} 18V{y}H380" stroke="{MI}" stroke-width="4" fill="none"/>'
    b+=f'<path d="M{hx} {y}V104M{x} {wy:.1f}H{x+110}" stroke="{INK}" stroke-width="2.2" stroke-dasharray="7 5"/>'+arc(hx,y,44,0,a,'#2467b3')
    b+=ray(*c,hx,y,RAY,3.5,.35)+ray(hx,y,x,wy,RE,3.5)+ray(x,wy,x+104,wy-104/math.tan(math.radians(a)),RE,3.5,.75)
    b+=lab(hx+30,142,'50°',17,'#2467b3')+lab(x+58,wy-14,'?',20,RE)+t(330,230,'첫째 거울',15,INK,'middle')+t(x-14,40,'둘째',15,INK,'end')+t(x-14,59,'거울',15,INK,'end')
    return svg(400,236,b,'직각으로 놓인 두 거울. 첫째 거울에 입사각 50도로 들어온 빛이 둘째 거울에서 다시 반사된다')
F.update(pond=big('pond','','바람 없는 날의 연못. 위의 구름과 나무가 물에 거꾸로 비쳤습니다. 실제 사진','연못 물에 구름과 나무가 거꾸로 비친 사진'),see19=see(),law19=law(),lawq=law(1),angle19=angle(),ang35=angle(1,35),diffuse19=diffuse(),diffq=diffuse(1),seeq=seeq(),twomir=twomir())
