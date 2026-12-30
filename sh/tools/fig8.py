# 과학 8단원 끓는점과 녹는점 차로 나누기의 그림
from fig import F,svg,t,table
from fig1 import INK,OR,GR
from fig2 import bg,W
from fig3 import AX,BL
from fig4 import ax,pl,RD
from fig7 import box,arr
N=lambda x,y,n:f'<circle cx="{x}" cy="{y}" r="12" fill="{OR}"/>'+t(x,y+5.500,n,16,'#fff','middle')
def flame(x,y):return f'<path d="M{x} {y-26}Q{x+16} {y-8} {x+9} {y}Q{x} {y+7} {x-9} {y}Q{x-16} {y-8} {x} {y-26}Z" fill="#f28a2e"/><path d="M{x} {y-13}Q{x+7} {y-4} {x} {y+1}Q{x-7} {y-4} {x} {y-13}Z" fill="#ffd769"/><rect x="{x-12}" y="{y+3}" width="24" height="18" rx="4" fill="#5d6675"/>'
def distill(q=0):
    b=bg(400,262,'#f8fafc')
    # 플라스크
    b+=f'<path d="M62 58V104A46 46 0 1 0 96 104V58" fill="#fff"/><path d="M36 150A46 46 0 0 0 122 150Q118 192 79 193Q40 192 36 150Z" fill="{W}"/><path d="M62 58V104A46 46 0 1 0 96 104V58" fill="none" stroke="{AX}" stroke-width="3.500"/><rect x="58" y="48" width="42" height="12" rx="4" fill="#8a5a34"/>'
    b+=''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff" stroke="#5aaee0" stroke-width="1.200"/>' for x,y in((60,172),(74,164),(92,174),(104,162),(84,156)))+''.join(f'<path d="M{x} 188l5 -7l6 7Z" fill="#7b6f63"/>' for x in(66,78,90))
    # 관과 냉각기
    b+=f'<path d="M94 76L122 76L292 150" stroke="{AX}" stroke-width="12" fill="none" stroke-linejoin="round"/><path d="M94 76L122 76L292 150" stroke="#eef6fc" stroke-width="7" fill="none" stroke-linejoin="round"/>'
    b+=f'<g transform="translate(206 112.600) rotate(23.500)"><rect x="-58" y="-19" width="116" height="38" rx="9" fill="#a9d7ef" opacity=".75" stroke="{AX}" stroke-width="3"/><path d="M-58 0H58" stroke="#fff" stroke-width="7"/><path d="M-40 -19V-34M40 19V34" stroke="{AX}" stroke-width="6"/></g>'
    b+=''.join(f'<path d="M{x} {y}q6 -6 12 0t12 0" stroke="#9fb6c9" stroke-width="2.500" fill="none"/>' for x,y in((68,120),(66,106)))
    b+=f'<path d="M292 154q-5 8 0 11q5 -3 0 -11Z" fill="#4aa3dd"/><path d="M270 176V222a10 10 0 0 0 10 10H312a10 10 0 0 0 10 -10V176" fill="none" stroke="{AX}" stroke-width="3.500"/><path d="M272 206H320V221a9 9 0 0 1-9 9H281a9 9 0 0 1-9-9Z" fill="{W}"/>'
    b+=flame(79,228)
    if q:b+=f'<path d="M118 164H146M322 214H344" stroke="{INK}" stroke-width="2"/>'+t(152,170,'A',21,INK)+t(350,221,'B',21,INK)+t(262,76,'찬물',15,BL)
    else:
        b+=N(18,150,'1')+N(208,62,'2')+N(344,206,'3')+t(226,68,'찬물로 식힌다',16,INK)+t(136,172,'소금물',15.500,BL)+t(136,194,'끓임쪽',15,INK)+f'<path d="M132 188L98 186" stroke="{INK}" stroke-width="1.500"/>'+t(296,254,'순수한 물',16,GR,'middle')+t(136,226,'끓인다',16,OR)+t(262,186,'물방울',14,'#47516a','end')
    return svg(400,262,b,'플라스크의 소금물을 끓이고 나온 수증기를 찬물로 식혀 비커에 순수한 물을 모으는 장치')
def mixcurve(q=0):
    b,Y=ax(280,10,115,(20,40,60,78,100));X=[62,122,218,272,366]
    b+=f'<rect x="122" y="34" width="96" height="202" fill="#ffe0a8" opacity=".5"/><rect x="272" y="34" width="94" height="202" fill="#8fd0f5" opacity=".35"/>'
    b+=f'<path d="M62 {Y(78):.1f}H378" stroke="{OR}" stroke-width="1.600" stroke-dasharray="5 5"/>'
    b+=pl([(62,Y(20)),(122,Y(79.5)),(170,Y(81.5)),(218,Y(85)),(272,Y(100)),(366,Y(100))],RD)
    for i,n in enumerate(('(가)','(나)','(다)','(라)')):b+=t((X[i]+X[i+1])/2,228,n,16.500,INK,'middle')
    if not q:b+=t(170,Y(100)+2,'주로 에탄올',16,OR,'middle')+t(319,Y(100)-12,'물',18,BL,'middle')+t(374,Y(78)+18,'에탄올의 끓는점',14,'#47516a','end')
    return svg(400,280,b,'(나)는 78도보다 조금 높은 곳에서 완만하게 오르고 (라)는 100도에서 평평한 가열 곡선')
def soju(q=0):
    b=bg(400,232,'#fbf6ee')
    b+='<path d="M118 150H222L212 206a10 10 0 0 1-10 8H138a10 10 0 0 1-10-8Z" fill="#4a4f5c"/><path d="M124 168H216L210 200H130Z" fill="#efe6cf"/>'
    b+='<path d="M124 150Q150 118 134 74H206Q190 118 216 150Z" fill="#b5733c" stroke="#7a4a22" stroke-width="3"/><path d="M122 74Q130 44 126 40H214Q210 44 218 74Z" fill="#c98a50" stroke="#7a4a22" stroke-width="3"/><path d="M130 46H210Q208 64 170 66Q132 64 130 46Z" fill="#8fd0f5"/>'
    b+='<path d="M196 104L252 140L250 148L194 114Z" fill="#b5733c" stroke="#7a4a22" stroke-width="2.500"/><path d="M252 150q-4 8 0 11q4 -3 0 -11Z" fill="#4aa3dd"/><path d="M234 172H270V204a8 8 0 0 1-8 8H242a8 8 0 0 1-8-8Z" fill="#fff" stroke="#8a93a6" stroke-width="3"/><path d="M236 192H268V203a7 7 0 0 1-7 7H243a7 7 0 0 1-7-7Z" fill="#cfe8f7"/>'
    for x in(156,170,184):b+=f'<path d="M{x} 138q5 -8 0 -16t0 -16" stroke="#fff" stroke-width="2.500" fill="none" opacity=".85"/>'
    if not q:b+=N(98,190,'1')+N(98,58,'2')+N(292,196,'3')+t(82,196,'끓인다',16,INK,'end')+t(82,64,'찬물',16,BL,'end')+t(310,202,'맑은 소주',16,GR)+t(258,124,'맺힌 방울이 흐른다',14.500,INK)
    else:b+=t(112,62,'찬물',16,BL,'end')+t(108,192,'탁한 술',16,INK,'end')+t(280,202,'맑은 술',16,INK)
    return svg(400,232,b,'솥의 탁한 술을 끓이면 김이 찬물 그릇에 닿아 맑은 소주로 모이는 소줏고리')
OIL=(('석유 가스','40 ℃ 아래','난방, 취사','#cfe8f7'),('휘발유','40~150 ℃','자동차 연료','#ffe9a8'),('등유','150~250 ℃','난로, 비행기','#ffd48a'),('경유','250~350 ℃','트럭 연료','#f3b26b'),('중유','350 ℃ 위','큰 배 연료','#b98552'),('아스팔트','끓지 않고 남음','도로 포장','#5b4636'))
def tower8():
    b=bg(400,312,'#f8fafc')+'<rect x="60" y="22" width="104" height="270" rx="26" fill="#e6ebf2" stroke="#7c93a8" stroke-width="3"/>'
    for i,(n,k,u,c) in enumerate(OIL):
        y=44+i*45;b+=(f'<path d="M66 {y+22}H158" stroke="#9aaabd" stroke-width="2" stroke-dasharray="12 6"/>' if i<5 else '')+f'<path d="M160 {y+4}H192" stroke="{c}" stroke-width="10"/><path d="M160 {y+4}H192" stroke="{INK}" stroke-width="1" opacity=".3"/>'+t(202,y+3,n,17,INK)+t(202,y+21,k,14,RD)+t(390,y+10,u,14.500,'#47516a','end')
    b+=f'<path d="M112 262V74" stroke="{OR}" stroke-width="5"/><path d="M101 80L112 58L123 80Z" fill="{OR}"/><path d="M14 268H58" stroke="#5b4636" stroke-width="9"/>'+t(30,254,'원유',16,INK,'middle')+t(30,48,'식는다',15,BL,'middle')+t(30,296,'뜨겁다',15,RD,'middle')+'<path d="M30 60V232" stroke="#9aaabd" stroke-width="2"/><path d="M24 64L30 54L36 64Z" fill="#9aaabd"/>'
    return svg(400,312,b,'증류탑의 위에서부터 석유 가스, 휘발유, 등유, 경유, 중유, 아스팔트가 나온다')+'<p class="cap">온도는 어림한 끓는점이에요. 숫자는 외우지 않고 차례만 기억합니다.</p>'
def towerq():
    b=bg(400,232,'#f8fafc')+'<rect x="136" y="18" width="104" height="198" rx="26" fill="#e6ebf2" stroke="#7c93a8" stroke-width="3"/><path d="M84 190H134" stroke="#5b4636" stroke-width="9"/>'+t(78,196,'뜨거운 원유',16,INK,'end')
    for i,n in enumerate('ABCD'):y=44+i*46;b+=(f'<path d="M142 {y+22}H234" stroke="#9aaabd" stroke-width="2" stroke-dasharray="12 6"/>' if i<3 else '')+f'<path d="M238 {y+2}H276" stroke="#c98f3c" stroke-width="9"/>'+t(288,y+9,n,21,INK)
    return svg(400,232,b,'증류탑의 위에서부터 A, B, C, D가 나온다')
def guide():
    b=bg(400,350,'#f8f6f1')+box(120,10,160,34,INK,'무엇이 섞였나?',tc='#fff')
    b+=arr(150,44,96,66)+arr(250,44,304,66)
    b+=box(14,78,176,36,'#fff0e2','고체가 들어 있다')+box(210,78,176,36,'#e6f0fd','액체끼리 섞였다')
    b+=arr(102,114,102,138)+arr(298,114,298,138)
    b+=box(14,150,176,40,'#fff','하나만 녹나?')+box(210,150,176,40,'#fff','층이 생기나?')
    b+=t(62,212,'그렇다',14.500,GR)+t(158,212,'아니다',14.500,RD)+t(258,212,'그렇다',14.500,GR)+t(354,212,'아니다',14.500,RD)
    for x in(54,150,250,346):b+=arr(x,190 if x in(54,150) else 190,x,226)
    b+=box(10,238,88,54,'#dff0e6','거름','(용해도)')+box(106,238,92,54,'#dff0e6','재결정','(용해도)')+box(206,238,88,54,'#cfe3f8','분별','깔때기')+box(302,238,88,54,'#ffdcc4','증류','(끓는점)')
    b+=t(150,312,'또는 밀도 차',14,'#47516a','middle')+t(200,338,'적은 양의 색소나 약물은 크로마토그래피',15,INK,'middle')
    return svg(400,350,b,'고체가 있으면 하나만 녹는지 보고 거름이나 재결정, 액체끼리는 층이 생기면 분별 깔때기, 섞이면 증류')
def mixflow():
    b=bg(400,286,'#f8f6f1')+box(60,12,280,36,'#fff','모래 + 소금 + 물 + 식용유')+arr(200,48,200,72)+t(212,68,'(가)',17,OR)
    b+=box(20,84,120,38,'#ecdcb8','모래')+box(160,84,220,38,'#e6f0fd','소금물 + 식용유')+arr(270,122,270,146)+t(282,142,'(나)',17,OR)
    b+=box(40,158,120,38,'#ffe9a8','식용유')+box(180,158,180,38,'#d9effb','소금물')+arr(270,196,270,220)+t(282,216,'(다)',17,OR)
    b+=box(150,232,100,38,'#fff','소금')+box(268,232,110,38,'#d9effb','물')
    return svg(400,286,b,'(가)로 모래를, (나)로 식용유를 나누고 (다)로 소금과 물을 나눈다')
F.update(distill=distill(),distillq=distill(1),mixcurve=mixcurve(),mixq=mixcurve(1),soju=soju(),sojuq=soju(1),tower8=tower8(),towerq=towerq(),guide=guide(),mixflow=mixflow(),
 liq2=table(['액체','물과 섞이는가','밀도(g/cm³)','끓는점(℃)'],[['A','섞이지 않는다','0.92','120'],['B','섞인다','0.79','56'],['물','','1.00','100']]),
 airbp=table(['물질','질소','아르곤','산소'],[['끓는점(℃)','−196','−186','−183']]))
