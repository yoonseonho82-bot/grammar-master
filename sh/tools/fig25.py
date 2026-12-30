# 과학 25단원 소리의 그림
import math
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig13 import go
from fig17 import lab
from fig20 import dash
from fig24 import wave,both,BL,RE
s=math.sin
PI=lambda u:(s(u)+.45*s(2*u)+.12*s(3*u))/1.18
GI=lambda u:(s(u)+.15*s(2*u)+.55*s(3*u)+.2*s(5*u))/1.12
def norm(f):
    m=max(abs(f(i*.01)) for i in range(629));return lambda u:f(u)/m
PI=norm(PI);GI=norm(GI)
def cell(x,y,w,h,A,L,f=s,c=BL,fill='#f4f8fc'):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}"/>'+dash(x+10,y+h/2,x+w-10,y+h/2)+wave(x+12,x+w-12,y+h/2,A,L,0,c,3.6,f)
def piano(x,y):return f'<rect x="{x-44}" y="{y-24}" width="88" height="48" rx="6" fill="#2a2f3d"/>'+''.join(f'<rect x="{x-39+i*13.2:.1f}" y="{y-8}" width="12" height="28" fill="{"#ffd98a" if i==0 else "#fff"}"/>' for i in range(6))+''.join(f'<rect x="{x-31+i*13.2:.1f}" y="{y-8}" width="8" height="17" fill="#111"/>' for i in(0,1,3,4))
def guitar(x,y):return f'<g transform="translate({x} {y}) rotate(-18)"><path d="M-46 0C-46 -28 -16 -26 -10 -16C-2 -22 18 -20 18 0C18 20 -2 22 -10 16C-16 26 -46 28 -46 0Z" fill="#c8843f" stroke="#7a4a1f" stroke-width="2.5"/><rect x="14" y="-4.5" width="50" height="9" fill="#7a4a1f"/><rect x="62" y="-7" width="14" height="14" rx="3" fill="#4a2c12"/><circle cx="-4" cy="0" r="8" fill="#3a220e"/><path d="M-34 -2H70M-34 2H70" stroke="#fff" stroke-width="1"/></g>'
def inst():
    b=''
    for i,(d,n,f) in enumerate(((piano,'피아노의 ‘도’',PI),(guitar,'기타의 ‘도’',GI))):
        x=i*204;b+=f'<rect x="{x}" width="196" height="196" rx="14" fill="#f4f8fc"/>'+d(x+(98 if i==0 else 88),44)+dash(x+10,122,x+186,122)+wave(x+12,x+184,122,28,86,0,(BL,GR)[i],3.6,f)+t(x+98,182,n,16.5,INK,'middle')
    return svg(400,196,b,'피아노와 기타의 같은 음. 높이와 간격은 같고 물결의 모양이 다르다')+'<p class="cap">두 악기의 물결 모양이 다르다는 것을 보이려고 간단히 나타낸 그림이에요.</p>'
def air(x0,x1,y0,y1,L,p=0):
    b=''
    for r in range(int((y1-y0)/15)+1):
        for i in range(int((x1-x0)/9)+1):
            u=x0+i*9+(4.5 if r%2 else 0);b+=f'<circle cx="{u+10*s(2*math.pi*((u-x0)/L-p)):.1f}" cy="{y0+r*15}" r="2.4" fill="#5b86b8"/>'
    return b
def path():
    b=bg(400,190,'#fdfdfb')+f'<path d="M20 58V122Q46 134 72 122V58Z" fill="#c0503a"/><ellipse cx="46" cy="58" rx="26" ry="9" fill="#f3e3c3" stroke="#8a5a2b" stroke-width="2.5"/><path d="M36 40Q46 34 56 40M32 30Q46 22 60 30" stroke="{RE}" stroke-width="2.5" fill="none"/>'
    b+=air(92,300,52,122,70)+f'<path d="M336 52Q374 36 376 78Q376 98 358 106Q354 128 340 124Q328 118 334 100Q322 74 336 52Z" fill="#f0c9a0" stroke="#b9855a" stroke-width="2.5"/><path d="M344 66Q362 60 362 80Q360 92 348 92" fill="none" stroke="#b9855a" stroke-width="2.5"/>'
    b+=go(140,30,256,30,GR)+t(198,22,'소리의 진행 방향',15,GR,'middle')+both(178,138,214,138,RE)+t(196,160,'공기는 나란히 진동',15,RE,'middle')+t(46,160,'북이 떨린다',15.5,INK,'middle')+t(348,160,'고막이 떨린다',15.5,INK,'middle')
    return svg(400,190,b,'북 가죽이 떨리면 공기의 빽빽한 곳과 성긴 곳이 번갈아 퍼져 고막을 떨게 한다')
def jar(q=0):
    b='';import random
    for i,(n,m,c) in enumerate((('공기가 있을 때','소리가 들린다',GR),('공기를 빼면','거의 들리지 않는다',RE))):
        x=i*204+98;b+=f'<rect x="{x-98}" width="196" height="206" rx="14" fill="#f4f8fc"/><path d="M{x-52} 150V72Q{x-52} 24 {x} 24Q{x+52} 24 {x+52} 72V150Z" fill="#e3f1fa" stroke="#7d97ac" stroke-width="3"/><rect x="{x-66}" y="150" width="132" height="10" rx="3" fill="#6b7590"/>'
        r=random.Random(5)
        for _ in range(46 if i==0 else 4):
            X,Y=x+r.uniform(-44,44),r.uniform(48,144)
            if abs(X-x)>26 or not 62<Y<122:b+=f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="2.6" fill="#5b86b8"/>'
        b+=f'<path d="M{x} 26V68" stroke="#6b7590" stroke-width="2.5"/><path d="M{x-20} 108Q{x-15} 102 {x-14} 88Q{x-13} 68 {x} 68Q{x+13} 68 {x+14} 88Q{x+15} 102 {x+20} 108Z" fill="#e7b52c" stroke="#9a6e0c" stroke-width="2.2"/><circle cx="{x}" cy="112" r="5" fill="#9a6e0c"/>'
        if i==0:b+=''.join(f'<path d="M{x+60+k*9} {92-14-k*7}Q{x+68+k*11} 92 {x+60+k*9} {92+14+k*7}" stroke="{GR}" stroke-width="3" fill="none"/>' for k in range(3))
        b+=t(x,180,n,16,INK,'middle')+t(x,199,('?' if q and i else m),15.5,c,'middle')
    return svg(400,206,b,'공기가 있는 유리 그릇의 종은 소리가 들리고, 공기를 뺀 그릇의 종은 거의 들리지 않는다' if not q else '공기가 있는 유리 그릇의 종과 공기를 뺀 유리 그릇의 종')
def pair(A,L,n,alt,v=0):
    b=''
    for i in(0,1):x=i*204;b+=cell(x,0,196,116,A[i],L[i])+t(x+98,140,n[i],17,(INK,OR)[i],'middle')+(both(x+12+L[i]/4,58,x+12+L[i]/4,58-A[i],RE) if v else '')
    return svg(400,150,b,alt)
def string():
    b=bg(400,212,'#fdfdfb')
    for j,(n,u,v,A,W,x1) in enumerate((('길이','길다','짧다',9,3,1),('굵기','굵다','가늘다',9,3,0),('팽팽함','느슨하다','팽팽하다',9,3,0))):
        y=66+j*52;b+=t(14,y+6,n,16.5)
        for k in(0,1):
            x=84+k*160;X=x+(136 if not(j==0 and k) else 70);w=(8 if k==0 else 2.5) if j==1 else 4;h=14 if j==2 and k==0 else 5
            b+=f'<path d="M{x} {y-8}V{y+8}M{X} {y-8}V{y+8}" stroke="#6b7590" stroke-width="4" stroke-linecap="round"/><path d="M{x} {y}Q{(x+X)/2} {y+(h if j==2 and k==0 else 0)*1.6} {X} {y}" stroke="#a5672c" stroke-width="{w}" fill="none"/>'+lab((x+X)/2,y-11,(u,v)[k],15,(BL,RE)[k])
    b+=t(152,28,'낮은 소리',17,BL,'middle')+t(312,28,'높은 소리',17,RE,'middle')+t(200,204,'짧고, 가늘고, 팽팽할수록 빨리 떨린다',16,INK,'middle')
    return svg(400,212,b,'줄이 짧고 가늘고 팽팽할수록 높은 소리가 난다')
def three():
    b=''
    for j,(n,m,P,Q) in enumerate((('세기','진폭',(12,40,s,'작다'),(30,40,s,'크다')),('높낮이','진동수',(24,62,s,'낮다'),(24,24,s,'높다')),('음색','파형',(26,46,PI,'피아노'),(26,46,GI,'기타')))):
        y=j*92;b+=f'<rect y="{y}" width="400" height="86" rx="12" fill="#f4f8fc"/>'+t(14,y+38,n,19,INK)+t(14,y+64,m,17,RE)
        for k,(A,L,f,s_) in enumerate((P,Q)):x=88+k*156;b+=f'<rect x="{x}" y="{y+6}" width="148" height="74" rx="8" fill="#fff"/>'+wave(x+8,x+140,y+37,A*.8,L,0,(BL,GR)[k],3.2,f)+lab(x+140,y+76,s_,14.5,INK,'end')
    return svg(400,270,b,'세기는 진폭, 높낮이는 진동수, 음색은 파형으로 정해진다')
def four():
    b=''
    for i,(A,L) in enumerate(((16,58),(40,58),(24,24),(10,87))):x,y=i%2*204,i//2*134;b+=cell(x,y,196,104,A,L)+t(x+98,y+124,('(가)','(나)','(다)','(라)')[i],17,INK,'middle')
    return svg(400,266,b,'(가) 보통 높이와 보통 간격, (나) 키가 가장 큰 물결, (다) 가장 촘촘한 물결, (라) 키가 작고 넓은 물결')
def pq():
    b=''.join(cell(i*204,0,196,116,34,57,f)+t(i*204+98,140,'(가)' if i==0 else '(나)',17,INK,'middle') for i,f in enumerate((PI,GI)))
    return svg(400,150,b,'진폭과 진동수는 같고 모양이 다른 두 파형')
def bottle():
    b=bg(400,190,'#fdf8ea')
    for i,h in enumerate((20,54,88)):
        x=84+i*116;b+=f'<path d="M{x-28} {150-h}H{x+28}V142Q{x+28} 150 {x+20} 150H{x-20}Q{x-28} 150 {x-28} 142Z" fill="#7cc1ea"/><path d="M{x-10} 18V40Q{x-28} 48 {x-28} 62V142Q{x-28} 150 {x-20} 150H{x+20}Q{x+28} 150 {x+28} 142V62Q{x+28} 48 {x+10} 40V18Z" fill="none" stroke="#6f8a9c" stroke-width="3.5"/>'+t(x,176,'ABC'[i],19,INK,'middle')
    b+='<path d="M12 74L46 96" stroke="#8a5a2b" stroke-width="6" stroke-linecap="round"/><circle cx="48" cy="98" r="7" fill="#c0503a"/>'
    return svg(400,190,b,'A는 물이 적고 B는 절반, C는 물이 많은 유리병과 두드리는 막대')
F.update(inst25=inst(),path25=path(),jar25=jar(),jarq=jar(1),loud25=pair((14,42),(57,57),('살살 치면 작은 소리','세게 치면 큰 소리'),'진폭이 작으면 작은 소리, 크면 큰 소리',1),
 high25=pair((28,28),(86,28.7),('천천히 떨리면 낮은 소리','빨리 떨리면 높은 소리'),'진동수가 작으면 낮은 소리, 크면 높은 소리'),string25=string(),three25=three(),fourqz=four(),pairq25=pq(),bottleq=bottle())
