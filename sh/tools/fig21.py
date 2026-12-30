# 과학 21단원 거울의 상의 그림. 빛의 길은 반사 법칙으로 셈했다
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig17 import lab
from fig19 import ray,eye,RAY,RE,MI
from fig20 import dash
import math
BL='#1f6fb8'
def vm(x,y,Y,s=1):return f'<rect x="{x if s>0 else x-9}" y="{y}" width="9" height="{Y-y}" fill="#bcd3e2"/><path d="M{x} {y}V{Y}" stroke="{MI}" stroke-width="4"/>'
def face(x,y,k=1,o=1,flip=0):return f'<g opacity="{o}" transform="translate({x} {y}) scale({k} {-k if flip else k})"><circle r="26" fill="#f6cfa6" stroke="{INK}" stroke-width="2.2"/><path d="M-26 -3Q-24 -30 2 -29Q26 -28 26 -3Q14 -16 -6 -15Q-18 -13 -26 -3Z" fill="#5a3a22"/><circle cx="-9" cy="2" r="3" fill="{INK}"/><circle cx="9" cy="2" r="3" fill="{INK}"/><path d="M-9 12Q0 20 9 12" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/></g>'
def candle(x,y,o=1):return f'<g opacity="{o}"><rect x="{x-8}" y="{y+20}" width="16" height="50" rx="2" fill="#fff" stroke="#8a94a6" stroke-width="2"/><path d="M{x} {y+20}v-6" stroke="{INK}" stroke-width="2"/><path d="M{x} {y-6}Q{x+10} {y+8} {x} {y+15}Q{x-10} {y+8} {x} {y-6}Z" fill="#ffb02e" stroke="{RAY}" stroke-width="1.5"/></g>'
def kid(x,y,h,c,o=1):
    k=h/100;return f'<g opacity="{o}" transform="translate({x} {y}) scale({k})"><path d="M-9 -40V0M9 -40V0" stroke="#4b5568" stroke-width="12" stroke-linecap="round"/><path d="M-18 -72Q0 -82 18 -72L15 -36H-15Z" fill="{c}"/><circle cy="-88" r="12" fill="#f6cfa6" stroke="{INK}" stroke-width="1.6"/><path d="M-12 -90Q-10 -102 2 -101Q12 -99 12 -90Q0 -96 -12 -90Z" fill="#5a3a22"/></g>'
def three():
    b=''
    for i,(n,m,s) in enumerate((('편의점 구석','볼록거울','작지만 넓게'),('집','평면거울','있는 그대로'),('치과','오목거울','가까운 것을 크게'))):
        x=i*136+64;b+=f'<rect x="{x-64}" width="128" height="206" rx="14" fill="#f4f8fc"/>'+t(x,28,n,17,INK,'middle');c=f'th{i}'
        if i==1:
            b+=f'<rect x="{x-38}" y="42" width="76" height="92" rx="6" fill="#e3f0f7" stroke="{MI}" stroke-width="5"/>'+face(x,90,1)
        else:
            b+=f'<clipPath id="{c}"><circle cx="{x}" cy="88" r="44"/></clipPath><g clip-path="url(#{c})"><circle cx="{x}" cy="88" r="44" fill="#e3f0f7"/>'
            if i==0:b+=f'<path d="M{x-44} 112Q{x} 98 {x+44} 112V134H{x-44}Z" fill="#dcd3c0"/>'+''.join(f'<path d="M{x+a} {70-abs(a)*.12:.0f}v34" stroke="{q}" stroke-width="13"/>' for a,q in((-33,'#8fb4e2'),(33,'#e9a13b')))+f'<path d="M{x-24} 66v26M{x+24} 66v26" stroke="#7bb661" stroke-width="7"/>'+face(x,92,.42)
            else:b+=f'<rect x="{x-44}" y="44" width="88" height="88" fill="#f3b8b0"/>'+''.join(f'<rect x="{x-48+j*33}" y="58" width="31" height="52" rx="11" fill="#fff" stroke="#c9ced8" stroke-width="2"/>' for j in range(3))
            b+=f'</g><circle cx="{x}" cy="88" r="44" fill="none" stroke="{MI}" stroke-width="5"/>'
        b+=t(x,162,m,18,OR,'middle')+t(x,188,s,15,INK,'middle')
    return svg(400,206,b,'편의점의 볼록거울은 작지만 넓게, 집의 평면거울은 있는 그대로, 치과의 오목거울은 가까운 것을 크게 보여 준다')
def plane():
    m=204;ox,oy=104,56;E=(76,196);I=2*m-ox;y=oy+(I-m)/(I-E[0])*(E[1]-oy);b=bg(400,236,'#fdf8ea')+vm(m,20,214)
    b+=candle(ox,oy)+candle(I,oy,.4)+ray(ox+8,oy+5,m,y,RAY,3.5)+ray(m,y,E[0]+14,E[1]-6,RE,3.5)+dash(m,y,I-8,oy+5)+eye(*E,1,1)
    b+=f'<path d="M{ox} 142H{m}M{m} 142H{I}" stroke="{BL}" stroke-width="2.2"/>'+''.join(f'<path d="M{x} 135v14" stroke="{BL}" stroke-width="2.2"/>' for x in(ox,m,I))+lab((m+I)/2,164,'같은 거리',16,BL)+t(ox-16,60,'물체',17,INK,'end')+t(I+16,60,'상',17,'#5d6675')+lab(m+16,206,'거울 뒤',15,'#5d6675','start')+lab(E[0],228,'눈',16)
    return svg(400,236,b,'촛불에서 나온 빛이 거울에서 반사되어 눈에 들어온다. 거울 뒤 같은 거리에 촛불이 있는 것처럼 보인다')
def draw():
    b=''
    for i in range(4):
        x0,y0=(i%2)*204,(i//2)*142;b+=f'<rect x="{x0}" y="{y0}" width="196" height="134" rx="14" fill="#fdfdfb" stroke="#d6dde6" stroke-width="1.5"/>'
        m=x0+100;O=(x0+46,y0+46);I=(x0+154,y0+46);E=(x0+30,y0+112);y=O[1]+(I[0]-m)/(I[0]-E[0])*(E[1]-O[1])
        b+=vm(m,y0+14,y0+124)
        if i==0:b+=f'<path d="M{O[0]} {O[1]}H{m}" stroke="{BL}" stroke-width="3"/><path d="M{m-11} {O[1]}v11h11" fill="none" stroke="{INK}" stroke-width="1.6"/>'
        else:b+=dash(O[0],O[1],I[0],I[1],BL if i==1 else '#c3cbd6')
        if i==2:b+=f'<path d="M{I[0]} {I[1]}L{E[0]} {E[1]}" stroke="{RE}" stroke-width="3"/>'
        if i==3:b+=ray(*O,m,y,RAY,3.5)+ray(m,y,*E,RE,3.5)+dash(m,y,*I)
        b+=f'<circle cx="{O[0]}" cy="{O[1]}" r="7" fill="{OR}"/><circle cx="{E[0]}" cy="{E[1]}" r="6" fill="{INK}"/>'
        if i:b+=f'<circle cx="{I[0]}" cy="{I[1]}" r="7" fill="#fff" stroke="{OR}" stroke-width="3" stroke-dasharray="4 3"/>'
        if i==1:b+=''.join(f'<path d="M{x} {O[1]-6}v12" stroke="{BL}" stroke-width="3"/>' for x in(x0+76,x0+130))
        b+=f'<circle cx="{x0+16}" cy="{y0+18}" r="12" fill="{INK}"/>'+t(x0+16,y0+24,str(i+1),16,'#fff','middle')
        if i==0:b+=t(O[0],y0+30,'물체',14.5,INK,'middle')+t(x0+42,y0+117,'눈',14.5)
        if i==1:b+=t(I[0],y0+30,'상',14.5,INK,'middle')
    return svg(400,276,b,'평면거울의 상을 그리는 네 단계: 수직선, 같은 거리에 상, 상과 눈을 잇기, 빛의 길')
def walk():
    b=''
    for i,(d,n) in enumerate(((3,'처음'),(2,'1 m 다가간 뒤'))):
        y0=i*122;g=d*48;b+=f'<rect y="{y0}" width="400" height="114" rx="14" fill="#f4f8fc"/>'+vm(200,y0+30,y0+84)+kid(200-g,y0+84,54,OR)+kid(200+g,y0+84,54,OR,.4)
        b+=f'<path d="M{200-g} {y0+92}H{200+g}" stroke="{BL}" stroke-width="2.4"/><path d="M{200-g} {y0+86}v12M200 {y0+86}v12M{200+g} {y0+86}v12" stroke="{BL}" stroke-width="2.4"/>'+lab(200-g/2,y0+109,f'{d} m',15,BL)+lab(200+g/2,y0+109,f'{d} m',15,BL)+t(200,y0+20,f'{n}: 나와 상 사이 {2*d} m',16.5,RE if i else INK,'middle')
    return svg(400,236,b,'거울 앞 3미터에서는 상까지 6미터, 1미터 다가가면 상까지 4미터')
def curve(V,cy,conv,H=48,R=112,hs=(-34,0,34),L=94):
    cx=V+R if conv else V-R;sg=-1 if conv else 1;X=lambda h:cx+sg*math.sqrt(R*R-h*h)
    p='M'+'L'.join(f'{X(h):.1f} {cy+h}' for h in range(-H,H+1,4));b=f'<path d="{p}" transform="translate(5 0)" stroke="#bcd3e2" stroke-width="9" fill="none"/><path d="{p}" stroke="{MI}" stroke-width="4" fill="none"/>'
    for h in hs:
        x,y=X(h),cy+h;n=((x-cx)/R,h/R);dx,dy=1-2*n[0]*n[0],-2*n[0]*n[1];b+=ray(x-L,y-(4 if h==0 else 0),x,y-(4 if h==0 else 0),RAY,3,.45)
        k=(x-(V-L))/-dx if not conv else 60;b+=ray(x,y,x+dx*k,y+dy*k,RE,3,.72) if h else ray(x,y+4,x-L*.8,y+4,RE,3,.8)
    return b
def rays(q=0):
    b=''
    for i in(0,1):
        x0=i*204;b+=f'<rect x="{x0}" width="196" height="212" rx="14" fill="#f4f8fc"/>'+curve(x0+150,84,i==0)
        b+=t(x0+98,190 if q else 176,('(가)','(나)')[i] if q else('볼록거울','오목거울')[i],18,INK,'middle')
        if not q:b+=t(x0+98,200,('퍼뜨린다','한 점에 모은다')[i],16,RE,'middle')
    return svg(400,212,b,'볼록한 면에 나란히 들어온 빛은 퍼지고 오목한 면에 나란히 들어온 빛은 한 점에 모인다')
def near():
    b=''
    for i in(0,1):
        x=i*204+98;b+=f'<rect x="{x-98}" width="196" height="216" rx="14" fill="#fdf8ea"/><path d="M{x-7} 146L{x-5} 172h10l2 -26Z" fill="#aab6c4"/><ellipse cx="{x}" cy="92" rx="54" ry="64" fill="#dfe8ef" stroke="{MI}" stroke-width="5"/>'
        b+=face(x,92,1.45) if i==0 else face(x,92,.6,1,1)
        b+=t(x,196,('가까이: 크고 바로','멀리: 거꾸로')[i],17,INK,'middle')
    return svg(400,216,b,'숟가락의 오목한 쪽에 가까이 대면 얼굴이 크고 바로, 멀리하면 거꾸로 보인다')
def where():
    b=bg(400,226,'#fdfdfb');g=44;m=180;y=100
    b+=''.join(f'<path d="M{m+i*g} 12V214" stroke="#e1e6ec" stroke-width="1.5"/>' for i in range(-3,5))+''.join(f'<path d="M20 {y+j*g}H384" stroke="#e1e6ec" stroke-width="1.5"/>' for j in(-2,-1,0,1,2))+vm(m,14,212)
    b+=f'<circle cx="{m-2*g}" cy="{y}" r="8" fill="{OR}"/>'+lab(m-2*g,y-14,'물체',16)+lab(m-8,30,'거울',15,INK,'end')
    for n,i,j in(('A',0,0),('B',1,0),('C',2,0),('D',3,0),('E',2,2)):b+=f'<circle cx="{m+i*g}" cy="{y+j*g}" r="6" fill="{INK}"/>'+lab(m+i*g+(14 if i==0 else 0),y+j*g-12,n,19)
    return svg(400,226,b,'거울 앞 두 칸에 물체가 있고, 거울 면에 A, 거울 뒤로 한 칸 B, 두 칸 C, 세 칸 D, 두 칸 옆에서 두 칸 아래 E가 있다')
def clock():
    b=bg(400,176,'#f4f8fc')+f'<rect x="128" y="10" width="144" height="156" rx="8" fill="#e3f0f7" stroke="{MI}" stroke-width="5"/><circle cx="200" cy="88" r="58" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    for i in range(12):
        a=math.radians(i*30);r=46 if i%3==0 else 50;b+=f'<path d="M{200+54*math.sin(a):.1f} {88-54*math.cos(a):.1f}L{200+r*math.sin(a):.1f} {88-r*math.cos(a):.1f}" stroke="{INK}" stroke-width="{4 if i%3==0 else 2}"/>'
    b+=f'<path d="M200 88V46" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M200 88H227" stroke="{RE}" stroke-width="7" stroke-linecap="round"/><circle cx="200" cy="88" r="5" fill="{INK}"/>'+t(58,92,'거울에',16,INK,'middle')+t(58,114,'비친 모습',16,INK,'middle')
    return svg(400,176,b,'거울에 비친 시계. 긴바늘은 위, 짧은바늘은 오른쪽을 가리킨다')
def half():
    m=200;b=bg(400,236,'#f4f8fc');top,bot=36,212;h=bot-top;ex,ey=70,52;I=2*m-ex;a,c=(top+ey)/2,(bot+ey)/2
    b+=f'<path d="M20 {bot}H380" stroke="#b9a27d" stroke-width="3"/>'+vm(m,a,c)+kid(ex,bot-6,(h-6)/1.02,OR)+kid(I,bot-6,(h-6)/1.02,OR,.35)
    b+=ray(ex+16,top+4,m,a,RAY,2.6)+ray(m,a,ex+16,ey,RE,2.6,.35)+ray(ex+14,bot-6,m,c,RAY,2.6)+ray(m,c,ex+16,ey,RE,2.6,.6)+dash(m,a,I-14,top+4)+dash(m,c,I-14,bot-6)
    b+=lab(m+16,(a+c)/2+6,'거울 ?',17,BL,'start')+lab(28,150,'160',16)+lab(28,170,'cm',15)
    return svg(400,236,b,'머리끝과 발끝에서 나온 빛이 거울에서 반사되어 눈에 들어오는 길')
F.update(three21=three(),plane21=plane(),draw21=draw(),walk21=walk(),rays21=rays(),raysq=rays(1),near21=near(),whereq=where(),clockq=clock(),halfq=half(),
 tabq21=table(['거울','가까이 놓았을 때','멀리 놓았을 때'],[['A','작고 바로','더 작고 바로'],['B','크기 같고 바로','크기 같고 바로'],['C','크고 바로','거꾸로']]))
