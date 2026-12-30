# 과학 9단원 지구계와 지권의 층의 그림
import math
from fig import F,svg,t,table
from fig1 import INK,OR,GR
from fig2 import bg,W
from fig3 import BL
from fig4 import RD
C=dict(지각='#8a5a34',맨틀='#e58a4a',외핵='#f7c948',내핵='#fff0b8')
def five():
    b='<rect width="400" height="286" rx="16" fill="#8f6b45"/><path d="M0 100V16A16 16 0 0 1 16 0H384A16 16 0 0 1 400 16V100Z" fill="#1d2b4f"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".8"/>' for x,y,r in((30,30,1.6),(92,18,1.2),(150,34,1.4),(262,20,1.6),(214,44,1),(376,64,1.4),(18,74,1.2)))
    b+='<circle cx="338" cy="38" r="20" fill="#ffd35c"/><path d="M0 84Q200 56 400 84V262H0Z" fill="#bfe3f8"/>'
    b+='<path d="M0 196Q60 150 104 158L150 96L190 150Q216 168 236 200V262H0Z" fill="#a9845a"/><path d="M0 204Q70 158 112 170Q180 172 236 206V222H0Z" fill="#8fbf6a"/><path d="M150 96L134 119L144 114L151 121L160 113L170 122Z" fill="#fff"/><path d="M226 204H400V252Q320 262 244 238Z" fill="#4a9ed6"/><path d="M0 222H238L244 238Q320 262 400 252V270a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#8f6b45"/>'
    b+='<rect x="54" y="160" width="7" height="22" fill="#7a5230"/><circle cx="57" cy="150" r="16" fill="#3f8f4f"/><path d="M368 218q10 -9 20 0q-10 9 -20 0ZM368 218l-8 -6v12Z" fill="#f2a24b"/><path d="M268 108q10 -14 24 -6q14 -10 24 4q14 2 8 14H262q-8 -6 6 -12Z" fill="#fff"/>'
    for x,y,n,k,c in((178,30,'외권','기권 밖의 우주','#fff'),(66,112,'기권','공기','#17324a'),(150,250,'지권','땅과 땅속','#fff'),(308,224,'수권','바다, 강, 빙하','#fff'),(112,194,'생물권','모든 생물','#17324a')):b+=t(x,y,n,20,c,'middle')+t(x,y+18,k,14.500,c,'middle')
    return svg(400,286,b,'우주는 외권, 공기는 기권, 땅은 지권, 바다는 수권, 나무와 물고기는 생물권')
def cir(x,y,n,c,r=36):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'+t(x,y+6,n,17.500,'#fff','middle')
def ar(x,y,X,Y,c=INK,w=3.500,off=39):
    d=math.hypot(X-x,Y-y);u,v=(X-x)/d,(Y-y)/d;x+=u*off;y+=v*off;X-=u*(off+9);Y-=v*(off+9)
    return f'<path d="M{x:.1f} {y:.1f}L{X:.1f} {Y:.1f}" stroke="{c}" stroke-width="{w}"/><path d="M{X+u*10:.1f} {Y+v*10:.1f}L{X-v*7:.1f} {Y+u*7:.1f}L{X+v*7:.1f} {Y-u*7:.1f}Z" fill="{c}"/>'
P=dict(기권=(200,48),지권=(64,150),수권=(336,150),생물권=(200,238));K=dict(기권='#5b8fd0',지권='#8a5a34',수권='#1f7fb8',생물권='#2f8f6b')
def inter(q=0):
    b=bg(400,284,'#f8fafc')
    L=(('지권','기권','화산재가 하늘을 가림',72,84),('기권','수권','바람이 파도를 만듦',330,84),('수권','지권','파도가 절벽을 깎음',200,143),('생물권','지권','뿌리가 바위를 쪼갬',72,216))
    for a,z,s,x,y in L:
        b+=ar(*P[a],*P[z],OR)
        if not q:b+=t(x,y,s,14,INK,'middle')
    if q:b+=t(110,92,'A',22,RD,'middle')+t(290,92,'B',22,RD,'middle')+t(200,140,'C',22,RD,'middle')+t(110,214,'D',22,RD,'middle')
    for n,(x,y) in P.items():b+=cir(x,y,n,K[n])
    return svg(400,284,b,'지권에서 기권, 기권에서 수권, 수권에서 지권, 생물권에서 지권으로 가는 화살표')
def disc(cx,cy,R):
    b=''
    for n,r in(('지각',1),('맨틀',.975),('외핵',.547),('내핵',.2)):b+=f'<circle cx="{cx}" cy="{cy}" r="{R*r:.1f}" fill="{C[n]}"/>'
    return b
def seis(q=0):
    b=bg(400,268,'#f4f7fb')
    cx,cy,R=136,134,116;b+=disc(cx,cy,R)
    ex,ey=cx,cy-R
    b+=f'<path d="M{ex} {ey}L{ex} {cy+R-4}" stroke="{BL}" stroke-width="4"/><path d="M{ex-7} {cy+R-12}H{ex+7}L{ex} {cy+R}Z" fill="{BL}"/>'
    b+=f'<path d="M{ex} {ey}Q{cx-76} {cy-74} {cx-66} {cy-R*.547*0-10}" stroke="{RD}" stroke-width="0" fill="none"/>'
    y1=cy-R*.547;b+=f'<path d="M{ex-20} {ey+3}V{y1-0:.1f}" stroke="{RD}" stroke-width="4" stroke-dasharray="7 5"/><path d="M{ex-29} {y1+2:.1f}L{ex-11} {y1-10:.1f}M{ex-29} {y1-10:.1f}L{ex-11} {y1+2:.1f}" stroke="{RD}" stroke-width="4"/>'
    b+=f'<path d="M{ex-9} {ey-4}l6 -10l5 6l6 -10l3 14Z" fill="{OR}"/>'
    if q:
        b+=t(272,70,'파랑 (가)',17,BL)+t(272,92,'끝까지 지나간다',15,INK)+t(272,136,'빨강 점선 (나)',17,RD)+t(272,158,'외핵에서 멈춘다',15,INK)
    else:
        b+=t(270,54,'P파 (파란 선)',17,BL)+t(270,76,'모두 지나간다',15,INK)+t(270,112,'S파 (빨간 점선)',17,RD)+t(270,134,'고체만 지난다',15,INK)+t(270,154,'→ 외핵에서 멈춤',15,INK)
        b+=t(270,204,'외핵은 액체!',19,OR)
    b+=t(cx+58,cy-66,'맨틀',15,INK,'middle')+t(cx+36,cy-20,'외핵',15,INK,'middle')+t(cx+26,cy+22,'내핵',14,INK,'middle')+t(cx+18,14,'지진',14.500,OR)
    return svg(400,268,b,'파란 P파는 지구를 끝까지 지나고 빨간 S파는 외핵에서 멈춘다')
def layers(q=0):
    b=bg(400,266,'#f4f7fb');cx,cy,R=26,240,218
    for n,r in(('지각',1),('맨틀',.955),('외핵',.547),('내핵',.2)):
        r*=R;b+=f'<path d="M{cx} {cy}V{cy-r:.1f}A{r:.1f} {r:.1f} 0 0 1 {cx+r:.1f} {cy}Z" fill="{C[n]}" stroke="#fff" stroke-width="1.500"/>'
    L=(('지각','A',.98,.62,'가장 얇다 · 고체'),('맨틀','B',.76,.5,'부피 80 % · 고체'),('외핵','C',.38,.36,'액체!'),('내핵','D',.11,.2,'고체 · 가장 뜨겁다'))
    for i,(n,a,r,g,s) in enumerate(L):
        y=40+i*52;gx=cx+R*r*math.cos(math.radians(62-i*13));gy=cy-R*r*math.sin(math.radians(62-i*13))
        b+=f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="4" fill="{INK}"/><path d="M{gx:.1f} {gy:.1f}L262 {y}" stroke="{INK}" stroke-width="1.500"/>'
        b+=t(268,y+7,a,21,INK) if q else t(268,y+2,n,19,RD if n=='외핵' else INK)+t(268,y+22,s,14.500,'#47516a')
    b+=''.join(t(x,258,s,13.500,INK,'middle') for x,s in((36,'중심'),(72,'5,100'),(145,'2,900'),(238,'0 km'))) if not q else ''
    return svg(400,266,b,'바깥에서부터 지각, 맨틀, 외핵, 내핵으로 된 지구의 단면')+('' if q else '<p class="cap">아래 숫자는 땅 표면에서 잰 깊이예요. 지각은 보이게 하려고 실제보다 두껍게 그렸습니다.</p>')
def crust(q=0):
    b='<rect width="400" height="220" rx="16" fill="#e58a4a"/><path d="M0 16A16 16 0 0 1 16 0H384A16 16 0 0 1 400 16V70H0Z" fill="#dff1fb"/>'
    b+='<path d="M0 52L40 34L70 46L104 24L140 48L186 58L216 86V112Q180 118 160 146Q120 176 70 168Q30 160 0 150Z" fill="#d8b98f"/><path d="M216 86H400V108H216Z" fill="#5d5f68"/><path d="M190 62H400V86H216Z" fill="#4a9ed6"/>'
    b+='<path d="M0 150Q30 160 70 168Q120 176 160 146Q180 118 216 108H400" fill="none" stroke="#c22f2f" stroke-width="3.500" stroke-dasharray="8 5"/>'
    b+=t(300,79,'바다',15,'#fff','middle')+t(300,190,'맨틀',19,INK,'middle')
    if q:b+=t(86,108,'A',22,INK,'middle')+t(300,103,'B',18,'#fff','middle')+t(238,136,'C',21,'#8f1d1d')
    else:b+=t(86,98,'대륙 지각',18,INK,'middle')+t(86,120,'약 35 km',15,INK,'middle')+t(300,102,'해양 지각 약 5 km',15,'#fff','middle')+t(228,134,'모호면 (지각과 맨틀의 경계)',14,'#5e0f0f')
    return svg(400,220,b,'대륙 지각은 두껍고 해양 지각은 얇다. 붉은 점선은 지각과 맨틀의 경계')
def speed():
    b=bg(400,268,'#fdfdfb');x0,y0,xe=52,210,372;X=lambda d:x0+d/6400*(xe-x0);Y=lambda v:y0-v/15*176
    for v in(0,5,10,15):b+=f'<path d="M{x0} {Y(v):.1f}H{xe}" stroke="#e1e5ec"/>'+t(x0-7,round(Y(v)+5,1),str(v),15,INK,'end')
    for d,s in((0,'0'),(2900,'2,900'),(5100,'5,100'),(6400,'6,400')):b+=t(X(d),y0+20,s,14,INK,'middle')+(f'<path d="M{X(d):.1f} 34V{y0}" stroke="#aebccb" stroke-dasharray="4 5"/>' if 0<d<6400 else '')
    q=lambda P,c:f'<path d="M'+'L'.join(f'{X(a):.1f} {Y(v):.1f}' for a,v in P)+f'" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
    b+=q([(0,6),(40,8),(400,9),(700,10.8),(1700,12.5),(2890,13.7),(2900,8.1),(4000,9.6),(5100,10.3),(5110,11),(6400,11.3)],BL)+q([(0,3.5),(40,4.5),(400,5),(700,6),(1700,6.8),(2890,7.2),(2900,0)],RD)
    b+=t(X(1500),Y(13.300),'(가)',18,BL,'middle')+t(X(1500),Y(7.600),'(나)',18,RD,'middle')+f'<path d="M{x0} 26V{y0}H{xe+8}" fill="none" stroke="{INK}" stroke-width="2.500"/>'+t(10,18,'빠르기(km/초)',15,INK)+t(392,258,'깊이(km)',15,INK,'end')
    return svg(400,268,b,'(가)는 중심까지 전해지고 (나)는 깊이 2900 km에서 빠르기가 0이 된다')
F.update(five=five(),inter=inter(),interq=inter(1),seis=seis(),seisq=seis(1),earth4=layers(),earth4q=layers(1),crust=crust(),crustq=crust(1),speed=speed())
