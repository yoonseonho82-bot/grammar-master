# 역사 22단원 르네상스의 그림
import math
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig3h import Map
from fig7h import man,bx
from fig8h import one,two
from fig13 import go
from fig13h import pair2
from fig17 import lab
BL='#1f6fb8';RE='#c22f2f';PU='#8a5a9c'
def shift():
    b=''
    for i,(n,s,c) in enumerate((('중세','신이 중심',PU),('르네상스','인간이 중심',OR))):
        x=i*212+94;b+=f'<rect x="{x-94}" width="188" height="176" rx="14" fill="#fdf8f1"/>'
        if i==0:b+=''.join(f'<path d="M{x+34*math.cos(a):.1f} {62+34*math.sin(a):.1f}L{x+46*math.cos(a):.1f} {62+46*math.sin(a):.1f}" stroke="#e7b52c" stroke-width="4" stroke-linecap="round"/>' for a in [k*math.pi/6 for k in range(12)])+f'<circle cx="{x}" cy="62" r="27" fill="#ffe9a8"/><path d="M{x} 44V80M{x-11} 56H{x+11}" stroke="{PU}" stroke-width="5" stroke-linecap="round"/>'+man(x-62,94,'#8a94a6',.6)+man(x+62,94,'#8a94a6',.6)
        else:b+=f'<circle cx="{x}" cy="64" r="50" fill="#ffe9d3"/>'+man(x,22,OR,1.9)
        b+=t(x,140,n,18,c,'middle')+t(x,163,s,17,INK,'middle')
    return svg(400,176,b+go(190,64,210,64),'중세 문화는 신이 중심, 르네상스 문화는 인간이 중심')
def why():
    b=bg(400,250,'#f7f8fc')
    for x,c,L in((68,'#8a5a2b',('옛 로마의','유산')),(200,GR,('무역으로 번','돈과 후원')),(332,PU,('비잔티움의','학자와 책'))):
        b+=f'<rect x="{x-60}" y="12" width="120" height="124" rx="14" fill="#fff" stroke="{c}" stroke-width="2.5"/>'+t(x,104,L[0],15.5,INK,'middle')+t(x,125,L[1],15.5,INK,'middle')+go(x,138,200+(x-200)*.45,180,c)
    b+='<path d="M34 74V54Q34 28 68 28Q102 28 102 54V74H90V56Q90 40 68 40Q46 40 46 56V74Z" fill="#c9a46a" stroke="#8a5a2b" stroke-width="2"/><rect x="28" y="74" width="80" height="8" fill="#8a5a2b"/>'
    b+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="19" ry="7" fill="#f2c53d" stroke="#9a6e0c" stroke-width="2"/>' for x,y in((184,74),(184,64),(184,54),(217,74),(217,64)))
    b+=f'<path d="M332 40Q312 26 294 34V78Q312 70 332 82Q352 70 370 78V34Q352 26 332 40Z" fill="#fff8e6" stroke="{PU}" stroke-width="2.5"/><path d="M332 40V82M302 46q12 -4 22 2M302 58q12 -4 22 2M340 48q12 -6 22 -2M340 60q12 -6 22 -2" stroke="{PU}" stroke-width="2" fill="none"/>'
    b+=bx(70,186,260,46,OR,['이탈리아의 르네상스'],'#fff',20)
    return svg(400,250,b,'옛 로마의 유산, 무역으로 번 돈과 후원, 비잔티움의 학자와 책이 모여 이탈리아의 르네상스가 되었다')
def mp():
    m=Map(-11,21,35.6,56);A=[(6.6,44.2),(7,45.6),(8.6,46.4),(10.6,46.8),(12.8,47),(15,46.8)]
    for l,a in A:x,y=m.X(l),m.Y(a);m.b+=f'<path d="M{x-11:.1f} {y+8:.1f}L{x:.1f} {y-11:.1f}L{x+11:.1f} {y+8:.1f}Z" fill="#8a94a6"/><path d="M{x-4:.1f} {y-4:.1f}L{x:.1f} {y-11:.1f}L{x+4:.1f} {y-4:.1f}Z" fill="#fff"/>'
    m.tx(16.8,48,'알프스산맥',15.5,'#5d6675')
    for l,a,n,dx,dy,an,c in((-.1,51.5,'토머스 모어',-6,-10,'middle',BL),(4.5,51.9,'에라스뮈스',8,-6,'start',BL),(4.4,50.8,'브뤼헐',-4,20,'middle',BL),(-3.7,40.4,'세르반테스',0,-10,'middle',BL),(8.3,50,'구텐베르크',8,6,'start',GR),(11.25,43.8,'피렌체',8,2,'start',RE),(12.5,41.9,'로마',8,6,'start',RE)):m.dot(l,a,n,15,dx,dy,c,an)
    m.tx(-5.4,54.6,'북쪽은 꾸지람',17,BL);m.tx(9.6,37.2,'남쪽은 그림',17,RE)
    return m.end('알프스 남쪽 이탈리아의 피렌체와 로마, 북쪽의 모어, 에라스뮈스, 브뤼헐, 구텐베르크, 에스파냐의 세르반테스')
def prt():
    b=''.join(f'<rect x="{x}" width="196" height="196" rx="14" fill="{c}"/>' for x,c in((0,'#fdf8ea'),(204,'#e8f3ea')))
    bk=lambda x,y:f'<path d="M{x} {y}h30v38h-30z" fill="#fff8e6" stroke="#8a5a2b" stroke-width="2"/><path d="M{x+6} {y+9}h18M{x+6} {y+17}h18M{x+6} {y+25}h18" stroke="#8a94a6" stroke-width="2"/>'
    b+=man(62,24,'#5d6675',1.5)+'<path d="M100 86L128 48L134 53L106 90Z" fill="#fff" stroke="#6b7590" stroke-width="2"/>'+bk(132,72)+t(98,140,'손으로 베끼기',16.5,INK,'middle')+t(98,164,'몇 달에 한 권',16,RE,'middle')
    b+='<rect x="216" y="30" width="76" height="76" rx="4" fill="#6b5a48"/>'
    for i,c in enumerate('ABCDEFGHI'):x,y=221+i%3*23,35+i//3*23;b+=f'<rect x="{x}" y="{y}" width="20" height="20" fill="#c9ced8" stroke="#4b5568" stroke-width="1.5"/><g transform="translate({2*x+20} 0) scale(-1 1)">'+t(x+10,y+16,c,14.5,INK,'middle')+'</g>'
    b+=go(296,68,314,68)+''.join(bk(320+k*12,34+k*13) for k in range(3))+t(302,140,'활자로 찍기',16.5,INK,'middle')+t(302,164,'짧은 시간에 여러 권',16,GR,'middle')
    return svg(400,196,b+t(302,184,'글자가 뒤집혀 있다',14.5,'#6b7590','middle'),'손으로 베끼면 몇 달에 한 권, 활자로 찍으면 짧은 시간에 여러 권을 만든다')
def sky(q=0):
    b=''
    for i,(n,s) in enumerate((('천동설','지구가 가운데'),('지동설','태양이 가운데'))):
        x,y=i*204+98,88;b+=f'<rect x="{x-98}" width="196" height="222" rx="14" fill="#1f2a44"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#7c8db3" stroke-width="1.6"/>' for r in(38,68))
        S=lambda a,b_,r:f'<circle cx="{a:.0f}" cy="{b_:.0f}" r="{r}" fill="#ffc933"/>';E=lambda a,b_,r:f'<circle cx="{a:.0f}" cy="{b_:.0f}" r="{r}" fill="#4aa3df"/><path d="M{a-r*.5:.1f} {b_-r*.3:.1f}q{r*.5:.1f} {-r*.5:.1f} {r*.9:.1f} 0q{-r*.2:.1f} {r*.7:.1f} {-r*.6:.1f} {r*.6:.1f}Z" fill="#6cbf6a"/>'
        P=lambda a,b_:f'<circle cx="{a:.0f}" cy="{b_:.0f}" r="6" fill="#d9a06a"/>'
        b+=(E(x,y,15)+S(x+59,y-34,13)+P(x-30,y+23) if i==0 else S(x,y,18)+E(x+59,y-34,11)+P(x-30,y+23))
        X,Y=(x+59,y-34);b+=t(x+59,y-54 if y-54>14 else 20,('태양','지구')[i],15,'#fff','middle')+t(x,y+(34 if i==0 else 36),('지구','태양')[i],15,'#fff','middle')
        b+=t(x,188,('(가)','(나)')[i] if q else n,19,'#ffd98a','middle')+('' if q else t(x,211,s,15.5,'#fff','middle'))
    return svg(400,222,b,'천동설은 지구가 가운데, 지동설은 태양이 가운데' if not q else '(가)는 지구가 가운데, (나)는 태양이 가운데인 우주 그림')
MD=('berlinghiero','botticelli')
F.update(madonna22=pair2(*MD,'중세(1230년대)','르네상스(15세기)')+'<p class="cap">왼쪽은 베를린기에로, 오른쪽은 보티첼리의 그림이에요. 둘 다 이탈리아 화가입니다.</p>',madonnaq=pair2(*MD,'(가) 13세기','(나) 15세기'),
 shift22=shift(),why22=why(),map22=mp(),print22=prt(),helio22=sky(),helioq=sky(1),
 sibyl22=big('libyan','','미켈란젤로가 천장화를 준비하며 그린 연습 그림(1510~1511년 무렵). 등과 팔의 근육을 하나하나 살폈습니다. 몸을 정확히 보려는 눈이 르네상스예요.','두 팔을 든 사람의 등 근육을 붉은 분필로 그린 그림'),
 erasmus22=big('erasmus','','홀바인이 그린 에라스뮈스(1532년 무렵). 왕도 성인도 아닌 학자의 얼굴을 주름까지 그렸습니다.','검은 모자와 털옷을 입고 옆을 보는 노학자'),
 harvest22=big('harvesters','','브뤼헐 「추수하는 사람들」(1565년). 밀을 베고, 밥을 먹고, 나무 밑에서 낮잠을 자는 농민들이에요.','누런 밀밭에서 일하고 나무 밑에서 쉬는 농민들'),
 utopia=one('16세기 영국 사람의 책에서(풀어 씀)','“그 나라 사람들은 누구나 하루 여섯 시간만 일한다. 물건은 함께 쓰고, 금은 하찮게 여긴다. 굶는 이도, 놀고먹는 이도 없다.”'),
 twosay22=two('(가) 어느 학자','“나는 어리석음의 신! 저 성직자들이 나를 가장 잘 섬기지.”','(나) 어느 소설가','“낡은 갑옷을 입은 기사가 풍차를 거인으로 알고 달려든다.”'))
