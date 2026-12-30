# 과학 4단원 끓는점과 녹는점의 그림
from fig import F,svg,t,table
from fig1 import INK,OR,GR
from fig2 import bg,W
BL='#2a6fdb';RD='#c94a17'
def ax(H,lo,hi,ticks,xt='가열 시간(분)',xs=None,w=316):
    x0,y0,y1=62,H-44,34;Y=lambda v:y0-(v-lo)/(hi-lo)*(y0-y1);b=bg(400,H,'#fdfdfb')
    for v in ticks:b+=f'<path d="M{x0} {Y(v):.1f}H{x0+w}" stroke="#e1e5ec"/>'+t(x0-7,round(Y(v)+5,1),str(v).replace('-','−'),15,INK,'end')
    for x,s in xs or []:b+=t(x,y0+18,s,14.500,INK,'middle')
    return b+f'<path d="M{x0} 24V{y0}H{x0+w+6}" fill="none" stroke="{INK}" stroke-width="2.500"/>'+t(12,18,'온도(℃)',15)+t(x0+w+8,H-8,xt,15,INK,'end'),Y
pl=lambda P,c,x='':f'<path d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in P)+f'" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def heatcurve():
    b,Y=ax(280,-30,130,(-20,0,50,100));X=[62,96,160,228,322,366]
    b+=f'<rect x="96" y="36" width="64" height="200" fill="#8fd0f5" opacity=".28"/><rect x="228" y="36" width="94" height="200" fill="#ffb48f" opacity=".32"/>'
    b+=pl(list(zip(X,map(Y,(-20,0,0,100,100,124)))),RD)
    b+=t(76,Y(-10)-22,'얼음',15,INK,'middle')+t(128,Y(0)-28,'얼음+물',14.500,BL,'middle')+t(128,Y(0)-10,'녹는점',16,RD,'middle')+t(181,Y(62),'물',16,INK,'middle')+t(275,Y(100)-12,'끓는점',16,RD,'middle')+t(275,Y(100)+22,'물+수증기',14.500,BL,'middle')+t(352,Y(100)+14,'수증기',15,INK,'middle')
    return svg(400,280,b,'얼음을 가열하면 0도와 100도에서 온도가 평평하다')+'<p class="cap">1기압에서의 모습을 간단히 그린 것이에요. 평평한 곳의 길이는 실제와 다릅니다.</p>'
def palm():
    b,Y=ax(270,20,90,(20,40,63,80),'시간(분)')
    b+=f'<path d="M62 {Y(63):.1f}H378" stroke="{OR}" stroke-width="1.800" stroke-dasharray="6 5"/><path d="M216 30V226" stroke="#aebccb" stroke-width="2" stroke-dasharray="4 5"/>'
    b+=pl([(62,Y(25)),(104,Y(63)),(168,Y(63)),(210,Y(84))],RD)+pl([(222,Y(84)),(258,Y(63)),(326,Y(63)),(372,Y(28))],BL)
    b+=t(136,Y(63)+24,'녹는다',16,RD,'middle')+t(292,Y(63)+24,'언다',16,BL,'middle')+t(136,46,'데울 때',17,RD,'middle')+t(306,46,'식힐 때',17,BL,'middle')+t(136,Y(63)-10,'녹는점 63 ℃',15,INK,'middle')+t(296,Y(63)-10,'어는점 63 ℃',15,INK,'middle')
    return svg(400,270,b,'데울 때 63도에서 녹고 식힐 때 63도에서 언다')
def amount():
    b,Y=ax(270,10,95,(20,40,60,78),xs=[(62,'0'),(132,'5'),(202,'10'),(272,'15'),(342,'20')])
    b+=f'<path d="M62 {Y(78):.1f}H378" stroke="{OR}" stroke-width="1.800" stroke-dasharray="6 5"/>'
    b+=pl([(62,Y(20)),(132,Y(78)),(204,Y(78))],RD)+pl([(62,Y(20)),(202,Y(78)),(374,Y(78))],BL)+f'<circle cx="132" cy="{Y(78):.1f}" r="6" fill="{RD}"/><circle cx="202" cy="{Y(78):.1f}" r="6" fill="{BL}"/>'
    b+=t(128,Y(78)-13,'적은 양',16,RD,'middle')+t(188,Y(56),'두 배의 양',16,BL)+t(290,Y(78)-11,'끓는점은 똑같이 78 ℃',16,OR,'middle')
    return svg(400,270,b,'적은 에탄올은 5분, 두 배의 에탄올은 10분에 끓지만 끓는점은 78도로 같다')
def stateline():
    b=bg(400,196,'#f4f8fc')
    for x,w,c,n,m in((24,106,'#cfe3f5','고체','−150 ℃'),(130,150,'#8fd0f5','액체','25 ℃'),(280,96,'#ffd3bb','기체','200 ℃')):b+=f'<rect x="{x}" y="70" width="{w}" height="46" fill="{c}"/>'+t(x+w/2,100,n,20,INK,'middle')
    b+=f'<path d="M130 58V128M280 58V128" stroke="{RD}" stroke-width="4"/>'+t(130,48,'녹는점 −114 ℃',16,RD,'middle')+t(280,48,'끓는점 78 ℃',16,RD,'middle')
    b+='<path d="M24 142H368" stroke="#6b7590" stroke-width="3"/><path d="M366 135L379 142L366 149Z" fill="#6b7590"/>'+t(24,166,'낮은 온도',15,'#47516a')+t(376,166,'높은 온도',15,'#47516a','end')
    b+=t(200,22,'에탄올',18,INK,'middle')+t(200,184,'25 ℃는 두 점 사이 → 액체',16,GR,'middle')
    return svg(400,196,b,'에탄올은 영하 114도보다 낮으면 고체, 78도까지 액체, 그보다 높으면 기체')
def pressure():
    b='<rect width="400" height="250" rx="16" fill="#e3f3fc"/><path d="M0 200L62 78L92 116L118 88L186 200Z" fill="#8a9a86"/><path d="M62 78L48 106L60 100L70 108L80 101Z" fill="#fff"/><path d="M0 200H400V234a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#cfe0b8"/>'
    def pot(x,y,k,c):
        o=f'<path d="M{x-24} {y}H{x+24}V{y+24}a6 6 0 0 1-6 6H{x-18}a6 6 0 0 1-6-6Z" fill="{c}"/><path d="M{x-30} {y+7}H{x-24}M{x+24} {y+7}H{x+30}" stroke="{c}" stroke-width="5"/>'
        if k==2:o+=f'<path d="M{x-26} {y-2}Q{x} {y-20} {x+26} {y-2}Z" fill="#5d6675"/><rect x="{x-4}" y="{y-20}" width="8" height="9" fill="#33405e"/>'
        else:o+=''.join(f'<path d="M{x+d} {y-5}q5 -7 0 -14" stroke="#8aa0b4" stroke-width="2.500" fill="none"/>' for d in(-12,0,12))
        return o
    b+=pot(108,58,0,'#6d7686')+pot(222,166,1,'#6d7686')+pot(334,166,2,'#8b94a3')
    b+=t(20,28,'높은 산 (3000 m쯤)',15)+t(150,56,'기압이 낮다',15,BL)+t(150,78,'약 90 ℃에서 끓는다',16.500,RD)
    b+=t(222,126,'바닷가 (1기압)',15,INK,'middle')+t(334,126,'압력솥',15,INK,'middle')+t(222,218,'100 ℃',18,RD,'middle')+t(334,218,'약 120 ℃',18,RD,'middle')+t(222,239,'보통 냄비',14.500,INK,'middle')+t(334,239,'압력이 높다',14.500,BL,'middle')
    return svg(400,250,b,'높은 산에서는 약 90도, 바닷가에서는 100도, 압력솥에서는 약 120도에서 물이 끓는다')
def segq():
    b,Y=ax(270,0,260,(20,80,160,220));X=[62,110,174,240,318,370]
    b+=''.join(f'<path d="M{x} 34V226" stroke="#cfd6df" stroke-dasharray="4 5"/>' for x in X[1:5])+pl(list(zip(X,map(Y,(20,80,80,220,220,250)))),RD)+''.join(t((X[i]+X[i+1])/2,220,n,16,INK,'middle') for i,n in enumerate(('(가)','(나)','(다)','(라)','(마)')))
    return svg(400,270,b,'(나)는 80도에서, (라)는 220도에서 평평한 가열 곡선')
def threeliq():
    b,Y=ax(260,10,120,(20,78,100))
    b+=pl([(62,Y(20)),(124,Y(78)),(366,Y(78))],RD)+pl([(62,Y(20)),(196,Y(78)),(366,Y(78))],BL,'')+pl([(62,Y(20)),(312,Y(100)),(366,Y(100))],GR)
    b+=t(104,Y(74),'A',20,RD,'end')+t(146,Y(64),'B',20,BL,'end')+t(252,Y(68),'C',20,GR)
    return svg(400,260,b,'A와 B는 78도에서 평평하고 A가 먼저 끓는다. C는 100도에서 평평하다')
def coolq():
    b,Y=ax(250,20,95,(40,63,80),'냉각 시간(분)');X=[62,142,258,366]
    b+=''.join(f'<path d="M{x} 34V206" stroke="#cfd6df" stroke-dasharray="4 5"/>' for x in X[1:3])+pl(list(zip(X,map(Y,(88,63,63,30)))),BL)+''.join(t((X[i]+X[i+1])/2,198 if i<2 else 60,n,16,INK,'middle') for i,n in enumerate(('(가)','(나)','(다)')))
    return svg(400,250,b,'(나) 구간에서 63도로 평평한 냉각 곡선')
F.update(heatcurve=heatcurve(),palm=palm(),amount=amount(),stateline=stateline(),pressure=pressure(),segq=segq(),threeliq=threeliq(),coolq=coolq(),
 mbtable=table(['물질','녹는점(℃)','끓는점(℃)'],[['물','0','100'],['에탄올','−114','78'],['팔미트산','63','351'],['산소','−218','−183'],['철','1538','2862']])+'<p class="cap">1기압에서 잰 값입니다. 물만 기억하면 돼요.</p>',
 watertable=table(['시간(분)','0','4','8','12','16'],[['온도(℃)','20','47','74','100','100']]),
 mbq=table(['물질','녹는점(℃)','끓는점(℃)'],[['(가)','−210','−196'],['(나)','−39','357'],['(다)','80','218'],['(라)','−95','56'],['(마)','660','2519']]),
 xyzboil=table(['액체','끓기 시작한 시간','끓는점'],[['X','4분','78 ℃'],['Y','8분','78 ℃'],['Z','10분','100 ℃']]))
