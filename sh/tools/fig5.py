# 과학 5단원 순물질과 혼합물의 그림
import random
from fig import F,svg,t,table
from fig1 import INK,OR,GR
from fig2 import bg
from fig4 import ax,pl,BL,RD
def grains():
    b=bg(400,208,'#fdfdfb');r=random.Random(5)
    def box(x,n,s,P):
        o=f'<rect x="{x}" y="14" width="116" height="120" rx="12" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        for a,c,c2 in P:o+=f'<circle cx="{x+a[0]:.0f}" cy="{14+a[1]:.0f}" r="8.500" fill="{c}" stroke="{c2}" stroke-width="1.500"/>'
        return o+t(x+58,158,n,17,INK,'middle')+t(x+58,180,s,14.500,'#47516a','middle')
    G=[(16+i*21+(j%2)*0,17+j*21.5) for j in range(5) for i in range(5)];A,B=('#8fd0f5','#3f8fc0'),('#f3a15f',RD)
    sal={2,6,9,12,15,18,21,24};low=[k for k in range(25) if k>=15 and k not in(16,)]
    b+=box(10,'순물질','증류수',[(g,*A) for g in G])+box(142,'균일 혼합물','소금물',[(g,*(B if k in sal else A)) for k,g in enumerate(G)])+box(274,'불균일 혼합물','흙탕물',[(g,*(B if k in low else A)) for k,g in enumerate(G)])
    return svg(400,208,b+t(200,201,'파란 알갱이는 물, 주황 알갱이는 섞인 물질',14.500,INK,'middle'),'순물질은 한 종류의 알갱이, 균일 혼합물은 두 종류가 고르게, 불균일 혼합물은 아래쪽에 몰려 있다')+'<p class="cap">알갱이를 크게 키워 간단히 나타낸 그림이에요.</p>'
def branch(q=0):
    b=bg(400,300,'#f8f6f1')
    def n(x,y,w,s,c,k='',h=42):return f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="12" fill="{c}"/>'+t(x,y+(27 if not k else 21),s,18,'#fff','middle')+(t(x,y+39,k,14,'#fff','middle') if k else '')
    L=lambda a,b_,c,d:f'<path d="M{a} {b_}V{(b_+d)/2}H{c}V{d}" fill="none" stroke="#8a93a6" stroke-width="3"/>'
    b+=L(200,54,84,104)+L(200,54,288,104)+L(288,146,220,204)+L(288,146,338,204)
    b+=n(200,12,110,'물질',INK)+n(84,104,124,'순물질' if not q else '(가)',BL)+n(288,104,124,'혼합물',OR)+n(220,204,112,'균일' if not q else '(나)','#2f8f6b')+n(338,204,112,'불균일' if not q else '(다)','#8a6a34')
    b+=t(76,97,'한 가지',15,BL,'end')+t(296,97,'두 가지 이상',15,OR)+t(212,197,'고르게',15,'#2f8f6b','end')+t(330,197,'고르지 않게',15,'#8a6a34','end')
    if not q:b+=t(84,170,'금, 소금, 산소',15.500,INK,'middle')+t(84,190,'증류수, 설탕',15.500,INK,'middle')+t(220,268,'소금물, 공기',15.500,INK,'middle')+t(220,288,'식초, 합금',15.500,INK,'middle')+t(338,268,'우유, 흙탕물',15.500,INK,'middle')+t(338,288,'암석, 주스',15.500,INK,'middle')
    return svg(400,300 if not q else 262,b,'물질은 순물질과 혼합물로, 혼합물은 균일과 불균일로 나뉜다')
def boil(q=0):
    b,Y=ax(270,74,110,(80,90,100))
    b+=f'<path d="M62 {Y(100):.1f}H378" stroke="{BL}" stroke-width="1.500" stroke-dasharray="6 5"/>'
    b+=pl([(62,Y(78)),(190,Y(100)),(366,Y(100))],BL)+pl([(62,Y(78)),(206,Y(102)),(366,Y(107.5))],RD)
    if q:b+=t(330,Y(100)+22,'A',20,BL,'middle')+t(330,Y(107)-8,'B',20,RD,'middle')
    else:b+=t(296,Y(100)+22,'물: 100 ℃로 일정',16,BL,'middle')+t(222,Y(107.3),'소금물: 계속 오른다',16,RD,'middle')
    return svg(400,270,b,'물은 100도에서 평평하고 소금물은 100도보다 높은 온도에서 비스듬히 오른다')
def freeze(q=0):
    b,Y=ax(270,-13,11,(10,5,0,-5,-10),'냉각 시간(분)')
    b+=f'<path d="M62 {Y(0):.1f}H378" stroke="{BL}" stroke-width="1.500" stroke-dasharray="6 5"/>'
    b+=pl([(62,Y(9)),(136,Y(0)),(300,Y(0)),(366,Y(-7))],BL)+pl([(62,Y(9)),(172,Y(-4.4)),(366,Y(-11))],RD)
    if q:b+=t(250,Y(0)-10,'(가)',18,BL,'middle')+t(226,Y(-6.4)+24,'(나)',18,RD,'middle')
    else:b+=t(230,Y(0)-11,'물: 0 ℃로 일정',16,BL,'middle')+t(176,Y(-10.4),'소금물: 계속 내려간다',16,RD,'middle')
    return svg(400,270,b,'물은 0도에서 평평하고 소금물은 0도보다 낮은 온도에서 비스듬히 내려간다')
def solder():
    b=bg(400,186,'#fdfdfb');X=lambda v:104+v*.78
    for i,(n,v,c) in enumerate((('납',327,'#6d7686'),('주석',232,'#9aa7b8'),('땜납',183,OR))):b+=t(92,44+i*48,n,18,INK,'end')+f'<rect x="104" y="{22+i*48}" width="{v*.78:.0f}" height="32" rx="7" fill="{c}"/>'+t(X(v)-9,44+i*48,f'{v} ℃',17,'#fff','end')
    return svg(400,186,b+t(200,176,'섞으면 둘보다 낮은 온도에서 녹기 시작한다',15.500,OR,'middle'),'납 327도, 주석 232도, 땜납 183도')+'<p class="cap">납과 주석을 알맞은 비율로 섞은 땜납의 값이에요. 요즘은 건강을 위해 납을 뺀 땜납을 많이 씁니다.</p>'
F.update(grains=grains(),branch=branch(),branchq=branch(1),saltboil=boil(),boilq=boil(1),saltfreeze=freeze(),freezeq=freeze(1),solder=solder(),
 sortq=table(['순물질','균일 혼합물','불균일 혼합물'],[['산소, 설탕','공기, 우유','흙탕물']]),
 abcboil=table(['시간(분)','2','4','6','8','10'],[['A(℃)','60','100','100','100','100'],['B(℃)','45','70','95','100','100'],['C(℃)','60','101','102','104','106']]))
