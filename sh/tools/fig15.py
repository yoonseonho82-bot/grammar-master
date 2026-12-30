# 과학 15단원 광합성이 잘 일어나는 조건의 그림
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig4 import pl
from fig13 import go
from fig14 import sun,DG,BL
import math
sat=lambda x,y,w,h,k=6.5:[(x+w*i/40,y-h*(1-math.exp(-k*i/40))/(1-math.exp(-k))) for i in range(41)]
T=[(0,.1),(10,.27),(20,.55),(28,.8),(33,.95),(36,1),(39,.93),(42,.68),(45,.36),(50,.05)]
def smooth(P):
    o=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for s in range(8):
            u=s/8;o.append(tuple(.5*(2*p1[k]+(p2[k]-p0[k])*u+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*u*u+(3*p1[k]-p0[k]-3*p2[k]+p3[k])*u**3) for k in(0,1)))
    return o+[P[-1]]
def axes(x,y,w,h,q=0):return f'<path d="M{x} {y-h}V{y}H{x+w}" fill="none" stroke="{INK}" stroke-width="2.500"/>'
def three15(q=0):
    b=bg(400,212,'#fdfdfb')
    for i,(n,m,c,r) in enumerate((('빛의 세기','lx','#d08a00','평평하다'),('이산화 탄소의','%','#5d6675','평평하다'),('온도','℃',OR,'꺾인다'))):
        x=20+i*130;b+=axes(x,142,106,92)
        P=sat(x,142,102,72) if i<2 else [(x+a*2.04,142-v*72) for a,v in smooth(T)]
        b+=pl(P,c if not q else '#3d4a6b')+t(x-6,40,'광합성량',14)
        if q:b+=t(x+53,20,'ABC'[i],19,INK,'middle')+t(x+106,162,f'({m})',14.500,INK,'end')
        else:b+=t(x+53,164,n,16,INK,'middle')+(t(x+53,183,'농도',16,INK,'middle') if i==1 else '')+t(x+53,204,r,16.500,c,'middle')
    if q:b=b.replace('width="400" height="212"','width="400" height="176"')
    return svg(400,176 if q else 212,b,'광합성량 그래프 셋. 빛의 세기와 이산화 탄소의 농도는 늘다가 평평해지고 온도는 늘다가 급격히 내려간다' if not q else '광합성량 그래프 셋. A의 단위는 lx, B는 퍼센트, C는 도. A와 B는 늘다가 평평하고 C는 늘다가 급격히 내려간다')+('<p class="cap">lx(럭스)는 빛의 세기를 나타내는 단위예요.</p>' if q else '')
def tempg():
    b=bg(400,226,'#fff8f3')+axes(52,176,320,140);X=lambda a:52+a*6.2
    b+=f'<rect x="{X(31)}" y="42" width="{X(39)-X(31)}" height="134" fill="#ffe0b8"/>'+axes(52,176,320,140)+pl([(X(a),176-v*118) for a,v in smooth(T)],OR)
    for a in(0,10,20,30,40,50):b+=t(X(a),196,a,15,INK,'middle')
    b+=t(12,26,'광합성량',15.500)+t(388,218,'온도(℃)',15.500,INK,'end')+t(X(35),34,'알맞은 온도',16.500,'#a55a00','middle')+t(X(14),104,'점점 늘다가',16,INK,'middle')+t(X(44.5),90,'뚝!',19,OR)
    return svg(400,226,b,'온도가 오르면 광합성량이 늘다가 35도 안팎을 넘으면 급격히 줄어드는 그래프')+'<p class="cap">모양을 익히려고 그린 그래프예요. 알맞은 온도는 식물마다 다릅니다.</p>'
def lamp():
    b=bg(400,222,'#eef4fb')
    for y,d,n,l in((62,40,3,'멀다: 빛이 약하다'),(162,10,9,'가깝다: 빛이 세다')):
        X=60 if d==40 else 196
        b+=f'<path d="M{X-12} {y+8}h24l6 -22a18 18 0 1 0 -36 0Z" fill="#ffd34d" stroke="#a57a00" stroke-width="2"/><rect x="{X-9}" y="{y+8}" width="18" height="12" fill="#7c8698"/>'
        b+=f'<path d="M270 {y-40}V{y+34}a6 6 0 0 0 6 6H320a6 6 0 0 0 6-6V{y-40}" fill="#cfe9f8" stroke="#7c93a8" stroke-width="3"/><path d="M298 {y+36}Q303 {y+10} 296 {y-14}" stroke="{DG}" stroke-width="3" fill="none"/>'+''.join(f'<path d="M299 {k}l-12 -6M299 {k}l12 -6" stroke="{DG}" stroke-width="4" stroke-linecap="round"/>' for k in range(y-4,y+34,12))
        b+=''.join(f'<circle cx="{[284,306,295,314,280,300,311,290,318][i]}" cy="{y+[-20,-27,-34,-16,-33,-18,-36,-26,-27][i]}" r="3" fill="#fff" stroke="{BL}" stroke-width="1.200"/>' for i in range(n))
        b+=f'<path d="M{X+24} {y+28}H262" stroke="{INK}" stroke-width="1.800"/><path d="M{X+24} {y+22}v12M262 {y+22}v12" stroke="{INK}" stroke-width="1.800"/>'+t((X+286)/2,y+20,f'{d} cm',15.500,INK,'middle')
        b+=t(166 if d==40 else 20,y-26 if d==40 else y-22,l if d==40 else '가깝다:',15.500,INK,'middle' if d==40 else 'start')+('' if d==40 else t(20,y-2,'빛이 세다',15.500))+t(338,y-6,'기포',15)+t(338,y+16,'적다' if d==40 else '많다',18,OR)
    return svg(400,222,b,'전등이 40 cm 떨어지면 기포가 적고 10 cm로 가까우면 기포가 많다')
def green():
    b=bg(400,222,'#dff0fb')+'<path d="M40 208V104L200 30L360 104V208Z" fill="#f6fcff" stroke="#8fa9bd" stroke-width="4"/><path d="M40 104H360" stroke="#8fa9bd" stroke-width="2"/>'
    for x in range(72,350,43):
        b+=f'<path d="M{x} 206V186" stroke="{DG}" stroke-width="3.500"/>'+''.join(f'<ellipse cx="{x+dx}" cy="{y}" rx="9" ry="6.500" fill="{DG}" transform="rotate({a} {x+dx} {y})"/>' for dx,y,a in((-9,184,25),(9,184,-25),(0,178,90)))
        b+=f'<path d="M{x+3} 188q10 0 11 7" stroke="{DG}" stroke-width="2" fill="none"/><path d="M{x+7} 194h14q0 9 -7 13q-7 -4 -7 -13Z" fill="#e23c3c"/>'
    for x,a,c,k in((100,'전등','빛을 세게','#a57a00'),(200,'난로','알맞은 온도',OR),(300,'이산화 탄소','재료를 넉넉히','#47516a')):b+=f'<rect x="{x-46}" y="112" width="92" height="56" rx="10" fill="#fff" stroke="{k}" stroke-width="2"/>'+t(x,135,a,16,k,'middle')+t(x,157,c,13.500,INK,'middle')
    return svg(400,222,b,'온실 안의 딸기. 전등은 빛을, 난로는 알맞은 온도를, 이산화 탄소는 재료를 준다')
def limitq():
    b=bg(400,226,'#fdfdfb')+axes(52,184,320,150)+pl(sat(52,184,310,128,5),GR)+pl(sat(52,184,310,70,8),'#3d4a6b')
    b+=t(12,24,'광합성량',15.500)+t(388,212,'빛의 세기',15.500,INK,'end')+t(356,48,'이산화 탄소 0.1 %',15.500,GR,'end')+t(356,136,'이산화 탄소 0.03 %',15.500,'#3d4a6b','end')+f'<circle cx="270" cy="114.800" r="6" fill="{OR}"/>'+t(270,102,'P',19,OR,'middle')
    return svg(400,226,b,'이산화 탄소 농도가 0.1퍼센트인 곡선이 0.03퍼센트인 곡선보다 높은 곳에서 평평해진다. P는 낮은 곡선의 평평한 부분에 있다')
F.update(three15=three15(),three15q=three15(1),tempg=tempg(),lamp=lamp(),green=green(),limitq=limitq(),
 elodea=big('elodea','','개울 속에 무리 지어 자란 엘로데아와 물풀. 엘로데아는 검정말과 비슷하게 생겼어요.','개울 물속에 초록 물풀이 무리 지어 자란 모습'),
 lampt=table(['전등과의 거리','1분 동안의 기포 수'],[['40 cm','6개'],['30 cm','11개'],['20 cm','23개'],['10 cm','41개']])+'<p class="cap">물의 온도와 탄산수소 나트륨의 양은 똑같게 했다.</p>',
 tempt=table(['물의 온도','1분 동안의 기포 수'],[['5 ℃','4개'],['15 ℃','14개'],['25 ℃','27개'],['35 ℃','38개'],['45 ℃','9개']]))
