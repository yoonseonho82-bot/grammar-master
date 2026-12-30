# 과학 7단원 용해도 차로 나누기의 그림
from fig import F,svg,t,table
from fig1 import INK,OR,GR
from fig2 import bg,W
from fig3 import glass,AX,BL,grid,ln,pt,da,K,N,dots
def box(x,y,w,h,c,s,k='',tc=INK):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{c}" stroke="{INK}" stroke-width="1.500"/>'+t(x+w/2,y+(h/2+6 if not k else h/2-3),s,17,tc,'middle')+(t(x+w/2,y+h/2+17,k,14,tc,'middle') if k else '')
arr=lambda x,y,X,Y:f'<path d="M{x} {y}L{X} {Y}" stroke="#6b7590" stroke-width="3"/>'+(f'<path d="M{X-7} {Y-2}H{X+7}L{X} {Y+9}Z" fill="#6b7590"/>' if x==X or Y>y else f'<path d="M{X-2} {Y-7}V{Y+7}L{X+9} {Y}Z" fill="#6b7590"/>')
def saltsand():
    b=bg(400,300,'#f8f6f1')
    b+=box(120,12,160,42,'#fff','소금 + 모래')+arr(200,54,200,82)+t(212,76,'물에 녹인다',15,BL)+box(100,94,200,42,'#d9effb','소금물 + 모래')+arr(200,136,200,164)+t(212,158,'거름종이로 거른다',15,BL)
    b+=box(20,178,160,50,'#ecdcb8','모래','종이에 걸린다')+box(220,178,160,50,'#d9effb','소금물','종이를 빠져나간다')+arr(300,228,300,252)+t(288,248,'물을 증발시킨다',15,BL,'end')+box(220,262,160,34,'#fff','깨끗한 소금',tc=OR)
    return svg(400,300,b,'소금과 모래를 물에 녹여 거르면 모래가 걸리고, 소금물을 증발시키면 소금이 남는다')
def fil(q=0):
    b=bg(400,262,'#f8fafc');tip=0 if q else 1;cx=190
    bx=cx+(9 if tip else -46)
    b+=f'<path d="M{bx-(112 if tip else 0)+0} 176V240a8 8 0 0 0 8 8H{bx-(112 if tip else 0)+104}a8 8 0 0 0 8-8V176" fill="none" stroke="{AX}" stroke-width="3.500"/><path d="M{bx-(112 if tip else 0)+2} 216H{bx-(112 if tip else 0)+110}V238a7 7 0 0 1-7 7H{bx-(112 if tip else 0)+9}a7 7 0 0 1-7-7Z" fill="{W}"/>'
    b+=f'<path d="M{cx-52} 62L{cx-8} 128V196L{cx+6} 184V128L{cx+52} 62" fill="#fff" fill-opacity=".4" stroke="{AX}" stroke-width="3"/><path d="M{cx-44} 70L{cx} 134L{cx+44} 70Z" fill="#fffdf2" stroke="#c9b88f" stroke-width="2"/><path d="M{cx-32} 87H{cx+32}L{cx} 132Z" fill="#a9d7ef"/><path d="M{cx-12} 116H{cx+12}L{cx} 132Z" fill="#b08d57"/>'
    b+=f'<path d="M{cx+16} 100L{cx+48} 14" stroke="#9fb6c9" stroke-width="6" stroke-linecap="round"/><path d="M{cx+32} 56L{cx+82} 20L{cx+120} 50L{cx+76} 74Z" fill="#d9effb" stroke="{AX}" stroke-width="3"/><path d="M{cx+34} 58Q{cx+24} 80 {cx+20} 92" stroke="#6bb6e0" stroke-width="4" fill="none"/>'
    if not q:
        for x,y,n,s,X,Y,a in((cx+40,16,'1','유리 막대',cx+36,24,0),):pass
        N=lambda x,y,n:f'<circle cx="{x}" cy="{y}" r="12" fill="{OR}"/>'+t(x,y+5.500,n,16,'#fff','middle')
        b+=N(208,18,'1')+t(192,24,'유리 막대를 타고',15.500,INK,'end')+N(222,190,'2')+t(240,196,'긴 끝을 벽에',15.500)+N(130,92,'3')+t(114,98,'종이보다 낮게',15.500,INK,'end')
    return svg(400,262,b,'거름 장치. 유리 막대를 타고 붓고 '+('깔때기 끝이 비커 가운데에 떠 있다' if q else '깔때기의 긴 끝을 비커 벽에 대고 액체는 거름종이보다 낮게 한다'))
def recry():
    b,X,Y=grid(300,180,20)
    b+=ln(K,X,Y,'#c94a17')+ln(N,X,Y,BL)
    b+=da(f'M{X(60)} {Y(90):.1f}H{X(20)+2}V{Y(32)-12:.1f}','#c94a17')+f'<path d="M{X(20)-4} {Y(32)-15:.1f}L{X(20)+2} {Y(32)-5:.1f}L{X(20)+8} {Y(32)-15:.1f}Z" fill="#c94a17"/>'+da(f'M{X(60)} {Y(10):.1f}H{X(20)+12}',BL)+f'<path d="M{X(20)+15} {Y(10)-6:.1f}L{X(20)+4} {Y(10):.1f}L{X(20)+15} {Y(10)+6:.1f}Z" fill="{BL}"/>'
    b+=pt(X(60),Y(90),'#c94a17',7)+pt(X(60),Y(10),BL,7)+pt(X(20),Y(32),'#c94a17',6)
    b+=t(X(60)+11,Y(90)+9,'질산 칼륨 90 g',14.500,'#c94a17')+t(X(60)+11,Y(10)+5,'소금 10 g',14.500,BL)+t(X(40),Y(90)-9,'식힌다',15.500,INK,'middle')
    b+=f'<path d="M{X(20)-6} {Y(90):.1f}H{X(20)-14}V{Y(35):.1f}H{X(20)-6}" fill="none" stroke="{OR}" stroke-width="3"/>'+t(X(20)+8,Y(72),'58 g 나옴',15.500,OR)+t(X(40),Y(10)-7,'그대로 녹아 있다',14,BL,'middle')
    b+=t(X(68)-6,Y(165),'질산 칼륨의 용해도',14.500,'#c94a17','end')+t(X(80),Y(38)-8,'소금의 용해도',14.500,BL,'end')
    return svg(400,300,b,'60도에서 20도로 식히면 질산 칼륨은 90 g 가운데 58 g이 나오고 소금 10 g은 그대로 녹아 있다')
def twocurve():
    b,X,Y=grid(280,180,20);b+=ln(K,X,Y,'#c94a17')+ln(N,X,Y,BL)+pt(X(20),Y(32),'#c94a17',5)+pt(X(60),Y(110),'#c94a17',5)+t(X(20)-2,Y(32)+20,'32',15,'#c94a17','middle')+t(X(60)+10,Y(110)+8,'110',15,'#c94a17')+t(X(20),Y(36)-10,'36',15,BL,'middle')+t(X(66)-8,Y(165),'질산 칼륨',16,'#c94a17','end')+t(X(80),Y(38)-9,'소금',16,BL,'end')
    return svg(400,280,b,'질산 칼륨은 20도에서 32, 60도에서 110이고 소금은 20도에서 36이다')
def strip(x,P,h=150,lv=1):
    b=f'<rect x="{x-20}" y="30" width="40" height="{h}" fill="#fffef8" stroke="#b9b39c" stroke-width="2"/>'
    for y,c in P:b+=f'<ellipse cx="{x}" cy="{y}" rx="12" ry="7" fill="{c}" opacity=".9"/>'
    return b
def chroma():
    b=bg(400,236,'#f8fafc')
    for i,(x,P,s) in enumerate(((70,[(150,'#23232b')],'처음'),(200,[(126,'#2a6fdb'),(140,'#c2347c'),(150,'#d8a800')],'잠시 뒤'),(330,[(56,'#2a6fdb'),(90,'#c2347c'),(124,'#e0b400')],'더 뒤'))):
        b+=glass(x-42,120,84,82,166)+strip(x,P)+f'<path d="M{x-40} 166H{x+40}V194a8 8 0 0 1-8 8H{x-32}a8 8 0 0 1-8-8Z" fill="{W}" opacity=".55"/>'+t(x,224,s,16,INK,'middle')
        if i:b+=f'<path d="M{x+30} {110 if i==1 else 100}V{72 if i==1 else 46}" stroke="{BL}" stroke-width="3"/><path d="M{x+24} {74 if i==1 else 48}L{x+30} {62 if i==1 else 36}L{x+36} {74 if i==1 else 48}Z" fill="{BL}"/>'
    b+=t(70,112,'점은 물 위에',14.500,OR,'middle')+t(290,24,'빠른 색소일수록 높이',14.500,INK,'middle')
    return svg(400,236,b,'종이 끝을 물에 담그면 검은 점이 파랑, 빨강, 노랑으로 갈라져 올라간다')
def cread(q=0):
    b=bg(400,218,'#f8fafc')+'<rect x="60" y="14" width="280" height="176" fill="#fffef8" stroke="#b9b39c" stroke-width="2"/><path d="M60 170H340" stroke="#8a93a6" stroke-width="2" stroke-dasharray="6 5"/>'
    H={'A':(60,'#2a6fdb'),'B':(102,'#c2347c'),'C':(138,'#d8a800')};X=dict(A=100,B=166,C=232,X=300)
    for k,(y,c) in H.items():b+=f'<ellipse cx="{X[k]}" cy="{y}" rx="14" ry="9" fill="{c}"/>'
    for k in('AC' if q else 'AB'):y,c=H[k];b+=f'<ellipse cx="300" cy="{y}" rx="14" ry="9" fill="{c}"/>'+('' if q else f'<path d="M{X[k]+18} {y}H282" stroke="{c}" stroke-width="1.800" stroke-dasharray="4 4"/>')
    for k,x in X.items():b+=f'<circle cx="{x}" cy="170" r="4" fill="{INK}"/>'+t(x,210,k,19,INK,'middle')
    return svg(400,218,b+t(346,175,'출발선',13.500,'#47516a'),'A, B, C는 점이 하나씩, X는 점이 둘이고 '+('A와 C' if q else 'A와 B')+'의 높이와 같다')
def flowq():
    b=bg(400,262,'#f8f6f1')+box(100,12,200,40,'#fff','모래 + 소금 + 톱밥')+arr(200,52,200,78)+t(212,72,'물을 넣고 젓는다',15,BL)
    b+=box(20,90,150,46,'#ecdcb8','톱밥','(가) 떠서 걷음')+box(214,90,166,46,'#d9effb','소금물 + 모래')+arr(297,136,297,160)+t(285,156,'(나) 거른다',15.500,OR,'end')+box(120,174,130,44,'#ecdcb8','모래')+box(268,174,112,44,'#d9effb','소금물')
    return svg(400,234,b,'물을 넣어 뜬 톱밥을 걷고, 남은 것을 걸러 모래와 소금물로 나눈다')
F.update(saltsand=saltsand(),filter=fil(),filterq=fil(1),recry=recry(),twocurve=twocurve(),chroma=chroma(),chromaread=cread(),chromaq=cread(1),flowq=flowq(),
 abcsol=table(['용해도','20 ℃','80 ℃'],[['A','36','38'],['B','5','11'],['C','30','130']]),absol=table(['용해도','20 ℃','80 ℃'],[['A','20','90'],['B','40','70']]))
