# 과학 14단원 광합성의 과정의 그림
from fig import F,svg,t,table
from fig1 import INK,OR,GR
from fig2 import bg
from fig13 import go
import random,math
BL='#1f6fb8';LF='#7cc05a';DG='#3f8a3a'
sun=lambda x,y,r=20:f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffc83d"/>'+''.join(f'<path d="M{x+(r+6)*math.cos(k*.785):.1f} {y+(r+6)*math.sin(k*.785):.1f}L{x+(r+13)*math.cos(k*.785):.1f} {y+(r+13)*math.sin(k*.785):.1f}" stroke="#ffc83d" stroke-width="4"/>' for k in range(8))
def tree(x,y,s):
    R=random.Random(4);b=f'<path d="M{x-5*s} {y}L{x-3*s} {y-44*s}L{x-20*s} {y-66*s}M{x} {y-30*s}L{x+20*s} {y-64*s}" stroke="#8a5a34" stroke-width="{5*s}" fill="none" stroke-linecap="round"/><path d="M{x-6*s} {y}L{x-3*s} {y-60*s}H{x+3*s}L{x+6*s} {y}Z" fill="#8a5a34"/>'
    for i in range(15):
        X=x+(i-7)*5.4*s;Y=y-(74-abs(i-7)*2.6)*s;L=R.uniform(26,40)*s
        b+=f'<path d="M{X:.1f} {Y:.1f}q{(i-7)*.5*s:.1f} {L/2:.1f} {(i-7)*.3*s:.1f} {L:.1f}" stroke="{[LF,"#5fa844","#93cf72"][i%3]}" stroke-width="{4.2*s:.1f}" fill="none" stroke-linecap="round"/>'
    return b+''.join(f'<ellipse cx="{x+dx*s:.1f}" cy="{y-dy*s:.1f}" rx="{17*s:.1f}" ry="{10*s:.1f}" fill="{c}"/>' for dx,dy,c in((-22,70,"#5fa844"),(22,70,"#5fa844"),(0,77,LF)))
def pot(x,y,w=84):return f'<path d="M{x-w/2} {y}H{x+w/2}L{x+w/2-10} {y+48}H{x-w/2+10}Z" fill="#c8794a"/><ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="8" fill="#6e4a2c"/>'
def willow():
    b=bg(400,232,'#eef8ee')+tree(84,140,.62)+pot(84,140)+tree(312,140,1.35)+pot(312,140)+go(148,130,234,130)+t(191,104,'물만 준 5년',17,BL,'middle')
    b+=t(84,212,'처음',17,INK,'middle')+t(290,212,'나무 74 kg 늘고, 흙 57 g 줄다',15.500,OR,'middle')
    return svg(400,232,b,'화분의 어린 버드나무가 물만 받고 5년 뒤 크게 자랐다. 나무는 74 kg 늘고 흙은 57 g 줄었다')
def leaf(x,y,w,h,c=LF):return f'<path d="M{x-w/2} {y}Q{x-w/6} {y-h*.75} {x+w/2} {y}Q{x-w/6} {y+h*.75} {x-w/2} {y}Z" fill="{c}" stroke="{DG}" stroke-width="2.500"/><path d="M{x-w/2-18} {y+8}Q{x-w/2} {y} {x+w/2-8} {y}" stroke="{DG}" stroke-width="3" fill="none"/>'
def photo(q=0):
    b=bg(400,236,'#f2faf0')+leaf(200,130,160,120)+sun(200,30,17)+go(200,58,200,88,'#e0a100')+t(232,36,'빛에너지',17,'#a55a00')
    b+=t(200,126,'엽록체',19,'#fff','middle')+('' if q else t(200,150,'(공장)',15,'#fff','middle'))
    A,B,D=('(가)','(나)','(다)') if q else ('이산화 탄소','포도당','산소')
    pb=lambda x,y,s,c:f'<rect x="{x-48}" y="{y-20}" width="96" height="40" rx="12" fill="#fff" stroke="{c}" stroke-width="2.500"/>'+t(x,y+6,s,16.500,c,'middle')
    b+=pb(58,96,'물',BL)+pb(58,170,A,'#5d6675')+pb(342,96,B,OR)+pb(342,170,D,GR)
    b+=go(108,102,136,116)+go(108,166,136,146)+go(264,116,292,102)+go(264,146,292,166)
    b+=t(58,222,'재료',17,INK,'middle')+t(342,222,'만들어지는 것',17,INK,'middle')
    return svg(400,236,b,'물과 이산화 탄소가 빛에너지를 받은 엽록체에서 포도당과 산소가 된다' if not q else '물과 (가)가 빛에너지를 받은 엽록체에서 (나)와 (다)가 된다')
def chl(x,y,r=9,a=0):return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{r*.62:.1f}" fill="{DG}" transform="rotate({a} {x:.1f} {y:.1f})"/>'
def leafcell():
    R=random.Random(2);b=bg(400,214,'#f2faf0')+leaf(76,96,112,86)+f'<rect x="66" y="84" width="20" height="20" fill="none" stroke="{OR}" stroke-width="3"/><path d="M86 84L160 26M86 104L160 172" stroke="{OR}" stroke-width="1.500" stroke-dasharray="5 4"/>'
    b+=f'<rect x="160" y="26" width="128" height="146" rx="18" fill="#e3f4d6" stroke="#5f9c4a" stroke-width="5"/><circle cx="224" cy="98" r="19" fill="#b9a7d6"/>'+t(224,104,'핵',15.500,'#43306b','middle')
    for x,y in((186,50),(214,46),(244,50),(266,66),(182,80),(268,96),(180,112),(192,142),(222,150),(252,146),(268,124)):b+=chl(x,y,11,R.randint(-40,40))
    b+='<path d="M314 47L268 64" stroke="#26304a" stroke-width="1.500"/>'+t(318,52,'엽록체',18,DG)+t(318,74,'광합성을',14.500)+t(318,93,'하는 곳',14.500)+t(224,198,'잎의 세포 하나를 크게',15.500,INK,'middle')+t(76,172,'잎',17,INK,'middle')
    return svg(400,214,b,'잎의 세포를 확대하면 초록색 알갱이인 엽록체가 많이 들어 있다')
def leafcut():
    R=random.Random(5);b=bg(400,330,'#eef7fd');X0,X1=20,284
    b+=f'<rect x="{X0}" y="60" width="{X1-X0}" height="196" fill="#eaf6de"/>'
    for i in range(6):
        for y,h in((60,20),(236,20)):
            if y==236 and i==3:continue
            b+=f'<rect x="{X0+i*44}" y="{y}" width="44" height="{h}" fill="#fbfdf6" stroke="#8fb87a" stroke-width="2"/>'
    for i in range(11):
        x=X0+2+i*24
        b+=f'<rect x="{x}" y="82" width="21" height="62" rx="8" fill="#cfeab5" stroke="#6fa858" stroke-width="1.800"/>'+''.join(chl(x+6+(k%2)*9,92+k*10,5,30) for k in range(5))
    for cx,cy in((40,164),(74,172),(44,200),(80,210),(228,164),(262,176),(232,196),(266,214),(108,217)):
        b+=f'<circle cx="{cx}" cy="{cy}" r="15" fill="#cfeab5" stroke="#6fa858" stroke-width="1.800"/>'+chl(cx-6,cy-4,5,20)+chl(cx+6,cy+3,5,-30)+chl(cx-2,cy+9,5,0)
    b+='<ellipse cx="150" cy="182" rx="38" ry="27" fill="#fff" stroke="#7c93a8" stroke-width="2"/>'+''.join(f'<circle cx="{x}" cy="174" r="8" fill="#9fd3f2" stroke="{BL}" stroke-width="2"/>' for x in(130,150,170))+''.join(f'<circle cx="{x}" cy="194" r="5" fill="#f3c9a0" stroke="#b9783a" stroke-width="1.500"/>' for x in(132,144,156,168))
    b+=f'<path d="M152 236Q170 240 168 256Q150 258 152 236Z" fill="#a9d98a" stroke="{DG}" stroke-width="2.200"/><path d="M196 236Q178 240 180 256Q198 258 196 236Z" fill="#a9d98a" stroke="{DG}" stroke-width="2.200"/>'+chl(159,247,3.500)+chl(189,247,3.500)
    b+=go(174,300,174,262,'#5d6675')
    ln=lambda x,y,X,Y:f'<path d="M{x} {y}L{X} {Y}" stroke="{INK}" stroke-width="1.300"/>'
    b+=ln(276,112,302,108)+t(306,106,'엽록체가',15.500)+t(306,125,'많은 세포',15.500)+ln(178,172,302,176)+t(306,174,'물관',17,BL)+t(306,193,'물이 온다',14.500)
    b+=ln(196,246,302,250)+t(306,249,'공변세포',16.500,DG)+t(306,268,'여닫는다',14.500)+t(174,320,'기공: 이산화 탄소가 들어오고 산소가 나간다',15.500,INK,'middle')
    b+=sun(60,28,13)+go(92,32,92,56,'#e0a100')+t(108,36,'빛',16.500,'#a55a00')+t(306,75,'잎의 윗면',14.500,'#47516a')
    return svg(400,330,b,'잎의 단면. 위쪽에 엽록체가 많은 세포, 가운데에 물관, 아래쪽에 공변세포가 둘러싼 기공이 있다')
def starch(q=0):
    b=bg(400,226,'#fdfaf3');Z='<rect x="{0}" y="{1}" width="26" height="{2}" fill="{3}"/>'
    def lf(x,c,band):
        i=f'l{x}{q}';return f'<clipPath id="{i}"><path d="M{x-44} 84Q{x-14} 34 {x+44} 84Q{x-14} 134 {x-44} 84Z"/></clipPath><g clip-path="url(#{i})"><rect x="{x-46}" y="40" width="92" height="90" fill="{c}"/><rect x="{x-14}" y="40" width="28" height="90" fill="{band}"/></g><path d="M{x-44} 84Q{x-14} 34 {x+44} 84Q{x-14} 134 {x-44} 84Z" fill="none" stroke="#5a6a4a" stroke-width="2"/>'
    b+=lf(56,LF,'#c3c9d2')
    b+='<rect x="144" y="62" width="104" height="84" rx="8" fill="#cfe9f8" stroke="#7c93a8" stroke-width="3"/><rect x="170" y="44" width="52" height="86" rx="8" fill="#d9efb9" stroke="#7c93a8" stroke-width="3"/><path d="M180 98Q190 76 212 98Q190 118 180 98Z" fill="#f4f1dc" stroke="#8a8a6a" stroke-width="1.500"/>'
    if q:b+=lf(342,'#f4f1dc','#f4f1dc')+t(342,92,'?',26,OR,'middle')
    else:b+=lf(342,'#2b3f86','#f4f1dc')
    b+=go(108,88,136,88)+go(256,88,290,88)
    for x,a,c,d in((56,'(가) 가리고','빛을 비춘다','회색: 포일'),(196,'(나) 에탄올에 넣고','물중탕한다','엽록소가 빠진다' if not q else ''),(342,'(다) 용액을','떨어뜨린다','받은 곳만 청람색' if not q else '')):
        b+=t(x,170,a,15.500,INK,'middle')+t(x,190,c,15.500,INK,'middle')+(t(x,213,d,14,OR,'middle') if d else '')
    return svg(400,226,b,'잎의 가운데를 포일로 가리고 빛을 비춘 뒤, 에탄올에 넣어 물중탕하고, 용액을 떨어뜨린다'+('' if q else '. 빛을 받은 곳만 청람색이 된다'))
def tube(x,c,weed=0,foil=0):
    b=f'<path d="M{x-24} 46V150a24 24 0 0 0 48 0V46" fill="{c}" stroke="#7c93a8" stroke-width="3"/><rect x="{x-24}" y="34" width="48" height="14" fill="#8a5a34"/>'
    if weed:
        b+=f'<path d="M{x} 158Q{x+5} 120 {x-2} 78" stroke="{DG}" stroke-width="3.500" fill="none"/>'+''.join(f'<path d="M{x+1} {y}l-13 -7M{x+1} {y}l13 -7" stroke="{DG}" stroke-width="4.500" stroke-linecap="round"/>' for y in range(90,156,13))
        if not foil:b+=''.join(f'<circle cx="{x+dx}" cy="{y}" r="2.800" fill="#fff" stroke="{BL}"/>' for dx,y in((-12,62),(9,68),(14,58),(-5,72)))
    if foil:b+=f'<path d="M{x-29} 56H{x+29}V150a29 29 0 0 1-58 0Z" fill="#c3c9d2" opacity=".72" stroke="#8a93a3" stroke-width="2"/><path d="M{x-20} 76L{x+16} 92M{x-18} 122L{x+20} 108M{x-10} 160L{x+14} 146" stroke="#fff" stroke-width="2.500"/>'
    return b
def btb(q=0):
    Y,B='#f6dc5a','#4a90e2';b=bg(400,262 if not q else 214,'#f8fafc')+sun(30,30,13)
    for x,n,w,f,k in((80,'A',0,0,'용액만'),(200,'B',1,0,'검정말'),(320,'C',1,1,'검정말 + 포일')):
        c=B if (n=='B' and not q) else Y;b+=tube(x,c,w,f)+t(x,26,n,19,INK,'middle')+t(x,200,k,16,INK,'middle')
        if not q:b+=t(x,226,'노란색 그대로' if n!='B' else '파란색이 된다',15.500,'#7d6200' if n!='B' else BL,'middle')+t(x,247,{'A':'비교용','B':'이산화 탄소 감소','C':'빛이 없다'}[n],14,'#47516a','middle')
    return svg(400,262 if not q else 214,b,'BTB 용액만 든 A, 검정말을 넣은 B, 검정말을 넣고 포일로 감싼 C'+('. B만 파란색이 된다' if not q else '. 처음 색은 모두 노란색이다'))+('<p class="cap">햇빛을 비춘 뒤의 모습이에요. 처음에는 셋 다 노란색이었습니다.</p>' if not q else '')
F.update(willow=willow(),photo=photo(),photoq=photo(1),leafcell=leafcell(),leafcut=leafcut(),starch=starch(),starchq=starch(1),btb=btb(),btbq=btb(1),
 variq=table(['','초록 부분','흰 부분'],[['엽록체','있다','없다'],['용액을 떨어뜨린 뒤','청람색','변화 없다']]))
