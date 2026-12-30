# 과학 24단원 파동의 그림. 물결은 모두 사인 곡선으로 셈해 그린다. wave는 25단원도 쓴다
import math
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig13 import go
from fig17 import lab
from fig20 import dash
BL='#1f6fb8';RE='#c22f2f'
def wave(x0,x1,y,A,L,p=0,c=BL,w=3.5,f=math.sin,close=None):
    """y를 가운데로 하는 물결. p는 0~1 (오른쪽으로 민 정도)"""
    n=int(x1-x0);P=[(x0+i*(x1-x0)/n) for i in range(n+1)];d='M'+'L'.join(f'{x:.1f} {y-A*f(2*math.pi*((x-x0)/L-p)):.1f}' for x in P)
    return f'<path d="{d}L{x1} {close}L{x0} {close}Z" fill="{c}" opacity=".25"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>' if close else f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
def both(x,y,X,Y,c):
    """양쪽 화살표"""
    g=math.atan2(Y-y,X-x);b=f'<path d="M{x} {y}L{X} {Y}" stroke="{c}" stroke-width="2.8"/>'
    for a,e,h in((x,y,g+math.pi),(X,Y,g)):b+='<path d="M'+'L'.join(f'{a+9*math.cos(h+k)-0:.1f} {e+9*math.sin(h+k):.1f}' if k else f'{a} {e}' for k in(0,math.pi-.45,math.pi+.45))+f'Z" fill="{c}"/>'
    return b
def ball():
    b=''
    for i,(p,n) in enumerate(((0,'처음'),(.25,'조금 뒤'),(.5,'더 뒤'))):
        x=i*136;y=78;Y=y-20*math.sin(2*math.pi*((64)/96-p-.42+.0))
        b+=f'<rect x="{x}" width="128" height="164" rx="14" fill="#eaf5fc"/><g>'+wave(x,x+128,y,20,96,p+.42,BL,3.5,close=130)+f'</g><path d="M{x+64} 40V116" stroke="{RE}" stroke-width="2" stroke-dasharray="5 5"/><circle cx="{x+64}" cy="{Y-9:.1f}" r="12" fill="{OR}" stroke="#fff" stroke-width="2.5"/>'+t(x+64,154,n,16,INK,'middle')
        X=x+64+96*p
        b+=f'<path d="M{X-7:.1f} 18H{X+7:.1f}L{X:.1f} 30Z" fill="{BL}"/>'
    return svg(400,164,b,'물결의 높은 곳은 오른쪽으로 나아가지만 공은 제자리에서 오르내린다')+'<p class="cap">파란 세모는 물결의 가장 높은 곳, 빨간 점선은 공의 자리예요. 물결은 나아가도 공은 점선을 벗어나지 않습니다.</p>'
def rope():
    b=bg(400,176,'#fdf8ea')+dash(24,84,380,84);A,L=34,170
    b+=wave(24,380,84,A,L,0,BL,5)
    for k in range(9):
        x=45+k*40;s=2*math.pi*((x-24)/L);y=84-A*math.sin(s);u=-math.cos(s)  # 오른쪽으로 갈 때 위아래 빠르기
        b+=f'<circle cx="{x}" cy="{y:.1f}" r="6.5" fill="{RE}" stroke="#fff" stroke-width="2"/>'
        if abs(u)>.35:Y=y-26*u/abs(u)*1;b+=go(x,y-(9 if u>0 else -9),x,Y-(6 if u>0 else -6),RE)
    b+=go(140,22,260,22,BL)+t(270,27,'파동의 방향',15.5,BL)+t(200,164,'빨간 점(매질)은 위아래로만 움직인다',16,RE,'middle')
    return svg(400,176,b,'파동은 오른쪽으로 나아가고 줄의 각 점은 위아래로만 움직인다')
def spring(x0,x1,y,h,L,p):
    """빽빽한 곳과 성긴 곳이 있는 용수철"""
    P=[];n=38
    for i in range(n+1):
        u=x0+(x1-x0)*i/n;P.append(u+9*math.sin(2*math.pi*((u-x0)/L-p)))
    return ''.join(f'<ellipse cx="{x:.1f}" cy="{y}" rx="4.5" ry="{h}" fill="none" stroke="{BL}" stroke-width="2.4"/>' for x in P)
def two(q=0):
    b=f'<rect width="400" height="126" rx="14" fill="#f4f8fc"/><rect y="134" width="400" height="126" rx="14" fill="#f4f8fc"/>'
    b+=wave(96,388,62,24,110,0,BL,4.5)+spring(100,384,194,24,112,0)
    b+=t(14,54,'(가)' if q else '횡파',20,OR)+t(14,188,'(나)' if q else '종파',20,OR)+('' if q else t(14,78,'수직',16,INK)+t(14,212,'나란',16,INK))
    b+=both(123,20,123,100,RE)+go(200,18,300,18,GR)+go(200,152,300,152,GR)+both(150,236,204,236,RE)
    b+=t(308,23,'진행',15,GR)+t(308,157,'진행',15,GR)+t(140,114,'매질의 진동',15,RE)+t(214,242,'매질의 진동',15,RE)
    return svg(400,260,b,'횡파는 매질이 진행 방향에 수직으로, 종파는 나란하게 진동한다')
def parts(q=0):
    x0,L,A,y=30,176,46,104;b=bg(400,212,'#fdfdfb')+dash(16,y,386,y)+wave(x0,382,y,A,L,0,BL,4.5);M=x0+L/4;M2=M+L;G=x0+L*.75
    if not q:
        b+=lab(M,y-A-8,'마루',17,INK)+lab(M2,y-A-8,'마루',17,INK)+lab(G,y+A+24,'골',17,INK)+both(M,28,M2,28,RE)+f'<path d="M{M} 22V{y-A-26}M{M2} 22V{y-A-26}" stroke="{RE}" stroke-width="1.6" stroke-dasharray="4 4"/>'+lab((M+M2)/2,22,'파장',18,RE)
        b+=both(M2,y,M2,y-A,GR)+lab(M2+7,y-7,'진폭',16,GR,'start')+both(G,y,G,y+A,GR)+lab(G+7,y+19,'진폭',16,GR,'start')+t(22,y+20,'진동의 중심',15,'#6b7590')
    else:
        b+=both(M,28,M2,28,INK)+f'<path d="M{M} 22V{y-A}M{M2} 22V{y-A}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 4"/>'+lab((M+M2)/2,22,'B',19,RE)+both(M,y,M,y-A,INK)+lab(M+9,y-14,'C',19,RE,'start')
        b+=both(M,178,G,178,INK)+f'<path d="M{M} {y}V184M{G} {y+A}V184" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 4"/>'+lab((M+G)/2,200,'A',19,RE)+both(M2+44,y-A,M2+44,y+A,INK)+f'<path d="M{M2} {y-A}H{M2+50}M{M2+50-6} {y+A}H{G+L}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 4"/>'+lab(M2+54,y-10,'D',19,RE,'start')
    return svg(400,212,b,'파동에서 마루와 골, 마루에서 마루까지의 파장, 중심에서 마루까지의 진폭' if not q else '마루에서 골까지의 가로 거리 A, 마루에서 마루까지 B, 중심에서 마루까지 C, 골에서 마루까지 D')
def plot(x0,y0,W,H,A,nx,ux,ny,xl,yl,L,p=0,ticks=1,c=BL):
    """눈금 있는 그래프. 가로 nx칸(칸마다 ux), 가운데 y0"""
    k=W/nx;b=''.join(f'<path d="M{x0+i*k:.1f} {y0-H}V{y0+H}" stroke="#dde3ec" stroke-width="1.3"/>' for i in range(nx+1))+''.join(f'<path d="M{x0} {y0+j*H/ny:.1f}H{x0+W}" stroke="#dde3ec" stroke-width="1.3"/>' for j in range(-ny,ny+1))
    b+=f'<path d="M{x0} {y0-H-8}V{y0+H+4}M{x0} {y0}H{x0+W+8}" stroke="{INK}" stroke-width="2.2"/>'+wave(x0,x0+W,y0,A,L*k,p,c,4)
    if ticks:b+=''.join(t(x0+i*k,y0+H+22,f'{i*ux:g}',14.5,INK,'middle') for i in range(0,nx+1))
    return b+t(x0+W+8,y0+H+42,xl,15,INK,'end')+t(x0-30,y0-H-14,yl,15,INK)
def dist():return svg(400,216,bg(400,216,'#fdfdfb')+plot(50,96,320,60,45,8,2,4,'거리(cm)','높이(cm)',4)+t(44,56,'3',14.5,INK,'end')+t(44,101,'0',14.5,INK,'end')+t(44,146,'-3',14.5,INK,'end'),'가로축이 거리인 그래프. 마루가 2 cm와 10 cm에 있고 높이는 3 cm이다')
def time():return svg(400,216,bg(400,216,'#fdfdfb')+plot(50,96,320,60,40,8,.5,3,'시간(초)','높이(cm)',4)+t(44,61,'2',14.5,INK,'end')+t(44,101,'0',14.5,INK,'end')+t(44,141,'-2',14.5,INK,'end'),'가로축이 시간인 그래프. 마루가 0.5초와 2.5초에 있다')
def graph():
    b=''
    for i,(n,xl,s,c) in enumerate((('찰칵, 사진','거리(m)','파장',RE),('한 점을 지켜보기','시간(초)','주기','#8a5a9c'))):
        x=i*204;b+=f'<rect x="{x}" width="196" height="204" rx="14" fill="#f4f8fc"/>'+t(x+98,28,n,16.5,INK,'middle')+f'<path d="M{x+22} 56V164M{x+22} 116H{x+184}" stroke="{INK}" stroke-width="2.2"/>'+wave(x+22,x+178,116,30,88,0,BL,4)+both(x+44,70,x+132,70,c)+f'<path d="M{x+44} 70V86M{x+132} 70V86" stroke="{c}" stroke-width="1.6" stroke-dasharray="3 3"/>'+lab(x+88,64,s,17,c)+t(x+184,190,xl,16,c,'end')
    return svg(400,204,b,'가로축이 거리면 마루 사이가 파장, 시간이면 주기이다')
def nxt():
    x0,L,A,y=30,176,40,96;P=x0+L/2+L;b=bg(400,176,'#fdfdfb')+dash(16,y,386,y)+wave(x0,382,y,A,L,0,BL,4.5);px=x0+L/2
    return svg(400,176,b+f'<circle cx="{px}" cy="{y}" r="8" fill="{RE}" stroke="#fff" stroke-width="2.5"/>'+lab(px+14,y-12,'P',20,RE,'start')+go(150,26,250,26,GR)+t(258,31,'진행 방향',15.5,GR),'오른쪽으로 나아가는 물결. 점 P는 마루의 오른쪽, 골의 왼쪽에 있는 중심점이다')
F.update(ball24=ball(),rope24=rope(),two24=two(),twoq24=two(1),parts24=parts(),partsq24=parts(1),graph24=graph(),distq=dist(),timeq24=time(),nextq24=nxt())
