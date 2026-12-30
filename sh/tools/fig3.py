# 과학 3단원 용해도의 그림
from fig import F,svg,t,table
from fig1 import INK,OR,GR
from fig2 import bg,W
import random
AX='#7c93a8';BL='#2a6fdb'
def glass(x,y,w,h,lv,c=W):  # 컵. lv는 물 윗면의 y
    return f'<path d="M{x+2} {lv}H{x+w-2}V{y+h-8}a8 8 0 0 1-8 8H{x+10}a8 8 0 0 1-8-8Z" fill="{c}"/><path d="M{x} {y}V{y+h-8}a10 10 0 0 0 10 10H{x+w-10}a10 10 0 0 0 10-10V{y}" fill="none" stroke="{AX}" stroke-width="3.500"/>'
def dots(x,y,w,h,n,seed,r=3.2):
    R=random.Random(seed);k=int((n*w/h)**.5)+1;o='';m=0
    for j in range(-(-n//k)):
        for i in range(k):
            if m<n:o+=f'<circle cx="{x+(i+.5)*w/k+R.uniform(-4,4):.1f}" cy="{y+(j+.5)*h/-(-n//k)+R.uniform(-4,4):.1f}" r="{r}" fill="#fff" stroke="#3f8dbf" stroke-width="1.300"/>';m+=1
    return o
def pile(x,y,w,n):return ''.join(f'<rect x="{x-w/2+i*w/n+j*5:.1f}" y="{y-8-j*7}" width="7.500" height="7" rx="1.500" fill="#fff" stroke="#8fa3b8"/>' for j in range(3) for i in range(max(0,n-j*3)))
def dissolve():
    b=bg(400,214,'#f4f8fc')
    b+=pile(66,146,66,9)+'<path d="M28 146H104" stroke="#aebccb" stroke-width="4" stroke-linecap="round"/>'+glass(158,62,76,86,82)+glass(292,62,84,86,76)+dots(298,82,72,60,18,4)
    for x,s in((130,'+'),(263,'=')):b+=t(x,118,s,30,INK,'middle')
    for x,n,k,c in((66,'용질','설탕 20 g',OR),(196,'용매','물 100 g',BL),(334,'용액','설탕물 120 g',GR)):b+=t(x,36,n,22,c,'middle')+t(x,180,k,16,INK,'middle')
    b+=t(66,202,'녹는 것',15,'#47516a','middle')+t(196,202,'녹이는 것',15,'#47516a','middle')+t(334,202,'고르게 섞인 것',15,'#47516a','middle')
    return svg(400,214,b,'용질인 설탕 20 g과 용매인 물 100 g이 섞여 용액인 설탕물 120 g이 된다')+'<p class="cap">용액 속의 동그라미는 흩어진 설탕을 크게 나타낸 것이에요. 실제로는 눈에 보이지 않습니다.</p>'
def sat():
    b=bg(400,216,'#f4f8fc')
    for i,(x,n,k,m,c) in enumerate(((22,8,'불포화 용액','더 녹을 수 있다',GR),(148,20,'포화 용액','꽉 찼다',OR),(274,20,'포화 용액','남은 것은 가라앉는다',OR))):
        b+=glass(x+10,44,84,96,62)+dots(x+18,68,68,56,n,i and 7)+(pile(x+52,139,54,7) if i==2 else '')
        b+=t(x+52,28,['소금 조금','소금 가득','소금 더 넣음'][i],16,INK,'middle')+t(x+52,172,k,18,c,'middle')+t(x+52,196,m,13.500 if i==2 else 15,INK,'middle')
    return svg(400,216,b,'소금을 조금 녹인 불포화 용액, 가득 녹인 포화 용액, 더 넣어 바닥에 소금이 남은 포화 용액')
def soltable():return table(['온도(℃)','질산 칼륨','소금','붕산'],[['0','13','36','3'],['20','32','36','5'],['40','64','36','9'],['60','110','37','15'],['80','169','38','24']])+'<p class="cap">물 100 g에 최대로 녹는 g 수를 반올림한 값이에요. 자료에 따라 조금씩 다릅니다. 외우지 않아도 돼요.</p>'
def ratio():
    b=bg(400,184,'#fff4ec')
    for x,w,g,s,h in((78,50,'물 50 g','18 g',44),(200,78,'물 100 g','36 g',64),(328,104,'물 200 g','72 g',84)):
        b+=glass(x-w/2,120-h,w,h,120-h+10)+t(x,146,g,16,INK,'middle')+t(x,170,'소금 '+s,18,OR,'middle')
    b+=t(200,24,'20 ℃에서 최대로 녹는 소금',16,INK,'middle')
    b+='<path d="M154 88H118" stroke="#6b7590" stroke-width="3"/><path d="M120 81L108 88L120 95Z" fill="#6b7590"/><path d="M244 88H262" stroke="#6b7590" stroke-width="3"/><path d="M260 81L272 88L260 95Z" fill="#6b7590"/>'+t(134,76,'반',15,'#47516a','middle')+t(256,76,'두 배',14,'#47516a','middle')
    return svg(400,184,b,'20도에서 물 50 g에 소금 18 g, 물 100 g에 36 g, 물 200 g에 72 g이 최대로 녹는다')
K=[(0,13),(10,21),(20,32),(30,46),(40,64),(50,85.5),(60,110),(70,138),(80,169)];N=[(0,36),(20,36),(40,36.4),(60,37),(80,38)]
def path(P,X,Y):  # 부드럽게 잇기(캣멀롬)
    Q=[(X(a),Y(b)) for a,b in P];d=f'M{Q[0][0]:.1f} {Q[0][1]:.1f}'
    for i in range(len(Q)-1):
        p0=Q[max(i-1,0)];p1,p2=Q[i],Q[i+1];p3=Q[min(i+2,len(Q)-1)]
        d+=f'C{p1[0]+(p2[0]-p0[0])/6:.1f} {p1[1]+(p2[1]-p0[1])/6:.1f} {p2[0]-(p3[0]-p1[0])/6:.1f} {p2[1]-(p3[1]-p1[1])/6:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d
def grid(H,mx,st,tx=80):
    x0,y0=58,H-46;X=lambda v:x0+v*(300/tx);Y=lambda g:y0-g*((y0-38)/mx);b=bg(400,H,'#fdfdfb')
    for v in range(0,tx+1,20):b+=f'<path d="M{X(v)} {y0}V32" stroke="#e1e5ec"/>'+t(X(v),y0+20,str(v),15,INK,'middle')
    for g in range(0,mx+1,st):b+=f'<path d="M{x0} {Y(g):.1f}H{X(tx)}" stroke="#e1e5ec"/>'+t(x0-7,round(Y(g)+5,1),str(g),15,INK,'end')
    return b+f'<path d="M{x0} 26V{y0}H{X(tx)+12}" fill="none" stroke="{INK}" stroke-width="2.500"/>'+t(12,20,'용해도 (g/물 100 g)',15)+t(X(tx)+12,H-8,'온도(℃)',15,INK,'end'),X,Y
ln=lambda P,X,Y,c:f'<path d="{path(P,X,Y)}" fill="none" stroke="{c}" stroke-width="3.500" stroke-linecap="round"/>'
da=lambda d,c='#6b7590':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.200" stroke-dasharray="6 5"/>'
pt=lambda x,y,c,r=6:f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.500"/>'
num=lambda x,y,s:f'<circle cx="{x}" cy="{y}" r="11" fill="{OR}"/>'+t(x,y+5.5,s,15,'#fff','middle')
def solcurve():
    b,X,Y=grid(290,180,20)
    b+=ln(K,X,Y,'#c94a17')+ln(N,X,Y,BL)+da(f'M{X(60)} {Y(0)}V{Y(110):.1f}H{X(0)}',OR)+pt(X(60),Y(110),'#c94a17')
    b+=num(X(60)+17,round(Y(18),1),'1')+num(X(30),round(Y(110)-1,1),'2')+num(round(X(72)+20,1),round(Y(140),1),'3')
    b+=t(X(66)-8,Y(165),'질산 칼륨',17,'#c94a17','end')+t(X(80),Y(38)-9,'소금',17,BL,'end')
    return svg(400,290,b,'가로축 온도, 세로축 용해도. 질산 칼륨은 가파르게 올라 60도에서 110이고 소금은 거의 평평하다')
def solpoint():
    b,X,Y=grid(270,180,20)
    b+=f'<path d="{path(K,X,Y)}L{X(80)} {Y(0)}L{X(0)} {Y(0)}Z" fill="#e2574c" opacity=".08"/>'+ln(K,X,Y,'#c94a17')
    b+=da(f'M{X(60)} {Y(64)-8:.1f}V{Y(110)+16:.1f}',GR)+f'<path d="M{X(60)-6} {Y(110)+19:.1f}L{X(60)} {Y(110)+8:.1f}L{X(60)+6} {Y(110)+19:.1f}Z" fill="{GR}"/>'+da(f'M{X(60)-8} {Y(64):.1f}H{X(40)+16}',BL)+f'<path d="M{X(40)+19} {Y(64)-6:.1f}L{X(40)+8} {Y(64):.1f}L{X(40)+19} {Y(64)+6:.1f}Z" fill="{BL}"/>'
    b+=pt(X(60),Y(110),'#c94a17',7)+pt(X(60),Y(64),INK,7)
    b+=t(X(60)-12,Y(110)-4,'(가) 포화',17,'#c94a17','end')+t(X(60)+11,Y(64)+6,'(나) 불포화',16)+t(X(60)+9,Y(86)+5,'46 g 더 녹임',14,GR)+t(X(50),Y(64)+21,'식힘',15,BL,'middle')
    return svg(400,270,b,'60도에서 곡선 위의 점 (가)는 포화, 곡선 아래 64 g인 점 (나)는 불포화')
def solcool():
    b,X,Y=grid(290,180,20)
    b+=ln(K,X,Y,'#c94a17')+da(f'M{X(60)} {Y(110):.1f}H{X(20)+2}V{Y(32)-12:.1f}',BL)+f'<path d="M{X(20)-4} {Y(32)-15:.1f}L{X(20)+2} {Y(32)-5:.1f}L{X(20)+8} {Y(32)-15:.1f}Z" fill="{BL}"/>'+pt(X(60),Y(110),'#c94a17',7)+pt(X(20),Y(32),'#c94a17',7)
    b+=t(X(60)+11,Y(110)+7,'110 g',17,'#c94a17')+t(X(20)+13,Y(32)+13,'32 g',17,'#c94a17')+t(X(41),Y(110)-9,'식힌다',16,BL,'middle')
    b+=f'<path d="M{X(20)-7} {Y(110):.1f}H{X(20)-15}V{Y(32):.1f}H{X(20)-7}" fill="none" stroke="{OR}" stroke-width="3"/>'+t(X(20)+12,Y(80),'78 g 나옴',18,OR)
    return svg(400,290,b,'60도의 110 g에서 20도의 32 g으로 식히면 78 g이 나온다')
def tube(x,y,lv,hot,cap,n,lab,seed):
    R=random.Random(seed);c='#ffcfae' if hot else '#bfe3f8'
    b=f'<rect x="{x-34}" y="{y+46}" width="68" height="84" rx="8" fill="{c}" stroke="{AX}" stroke-width="2.500"/>'
    if not hot:b+=''.join(f'<rect x="{x+d}" y="{y+52+e}" width="13" height="11" rx="2.500" fill="#fff" opacity=".9"/>' for d,e in((-31,2),(18,8)))
    b+=f'<path d="M{x-13} {y+44}H{x+13}V{y+106}a13 13 0 0 1-26 0Z" fill="#d9b98c"/><path d="M{x-14} {y+6}V{y+106}a14 14 0 0 0 28 0V{y+6}" fill="#fff" fill-opacity=".25" stroke="#5f7488" stroke-width="2.500"/>'
    if cap:b+=f'<path d="M{x-16} {y-4}H{x+16}L{x+12} {y+18}H{x-12}Z" fill="#8a5a34"/>'
    for i in range(n):b+=f'<circle cx="{x+R.uniform(-9,9):.1f}" cy="{y+112-i*(66/max(n,1)):.1f}" r="{R.uniform(2.2,3.8):.1f}" fill="#fff" stroke="#9b7748"/>'
    return b+lab
def cola():
    b=bg(400,238,'#f7f5f1')
    for x,h,c,n,a,d,cc in((58,0,1,2,'얼음물','마개 닫음',GR),(152,0,0,6,'얼음물','마개 엶',INK),(248,1,1,6,'더운물','마개 닫음',INK),(342,1,0,16,'더운물','마개 엶',OR)):
        b+=tube(x,36,0,h,c,n,t(x,190,a,16,INK,'middle')+t(x,210,d,15,INK,'middle'),x)
    b+=t(58,24,'거품 가장 적음',14.500,GR,'middle')+t(334,24,'거품 가장 많음',14.500,OR,'middle')
    b+=t(58,231,'잘 녹아 있다',15,GR,'middle')+t(336,231,'많이 빠져나온다',15,OR,'middle')
    return svg(400,238,b,'얼음물에 마개를 닫은 시험관은 거품이 가장 적고, 더운물에 마개를 연 시험관은 거품이 가장 많다')
def fizz():
    b=bg(400,218,'#f7f5f1')
    for x,h,c,n in((58,0,1,'A'),(152,0,0,'B'),(248,1,1,'C'),(342,1,0,'D')):b+=tube(x,42,0,h,c,0,t(x,26,n,20,INK,'middle')+t(x,193,'더운물' if h else '얼음물',16,INK,'middle')+t(x,211,'마개 닫음' if c else '마개 엶',14.500,INK,'middle'),1)
    return svg(400,218,b,'A 얼음물에 마개 닫음, B 얼음물에 마개 엶, C 더운물에 마개 닫음, D 더운물에 마개 엶')
def fourcurve():
    b,X,Y=grid(276,160,20)
    for P,c,n,d in(([(0,60),(20,76),(40,94),(60,120),(80,150)],'#c94a17','A',0),([(0,13),(20,30),(40,58),(60,92),(80,130)],BL,'B',0),([(0,8),(20,18),(40,30),(60,46),(80,66)],'#7b4b94','C',0),([(0,38),(20,38),(40,38.5),(60,39),(80,40)],GR,'D',0)):b+=ln(P,X,Y,c)+t(X(80)+8,Y(P[-1][1])+6,n,19,c)
    return svg(400,276,b,'40도에서 용해도는 A 94, B 58, D 38, C 30쯤이다. D는 거의 평평하다')
def pcurve():
    b,X,Y=grid(260,120,20)
    b+=ln([(0,14),(20,28),(40,50),(60,80),(80,116)],X,Y,'#c94a17')+da(f'M{X(60)} {Y(0)}V{Y(80):.1f}H{X(0)}M{X(60)} {Y(40):.1f}H{X(0)}')+pt(X(60),Y(40),INK,7)+t(X(60)+12,Y(40)+6,'P',20)
    return svg(400,260,b,'60도에서 곡선은 80, 점 P는 40에 있다')
F.update(dissolve=dissolve(),sat=sat(),soltable=soltable(),ratio=ratio(),solcurve=solcurve(),solpoint=solpoint(),solcool=solcool(),cola=cola(),fizz=fizz(),fourcurve=fourcurve(),pcurve=pcurve(),
 solq=table(['물질','물의 양(g)','녹은 양(g)'],[['(가)','100','30'],['(나)','200','40'],['(다)','50','20'],['(라)','100','35'],['(마)','200','20']]),
 kno3=table(['온도(℃)','20','40','60','80'],[['용해도','32','64','110','169']]),
 twotable=table(['용해도','20 ℃','60 ℃'],[['질산 칼륨','32','110'],['소금','36','37']]))
