"""1권(1~21단원) 칸 그림과 개념 그림. 부품을 조합해 직접 그린 것."""
from pics import P,SPOT,O,D,s,kid,heart,bub,cat,dog,AP,wheel
def limb(d,c,w=9):return f'<path d="{d}" fill="none" stroke="{D}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def g(x,y,k,b,r=0):return f'<g transform="translate({x} {y}) rotate({r}) scale({k})">{b}</g>'
def tx(x,y,t,z=30,c=D,f='Poppins'):return f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="middle" font-family="{f},Jua" font-weight="{700 if f=="Poppins" else 400}" fill="{c}">{t}</text>'
def run(x,y,k=1,f=1,c='#5b9bf0'):
    return f'<g transform="translate({x} {y}) scale({k*f} {k})">'+limb('M42 66L58 82L50 104','#3f6fb5')+limb('M40 64L24 80L6 78','#3f6fb5')+limb('M48 42L64 52L78 44','#ffd9b8',7)+limb('M44 42L40 64',c,18)+limb('M42 42L24 46L18 60','#ffd9b8',7)+f'<circle cx="54" cy="18" r="15" fill="#ffd9b8" {O}/><path d="M39 18Q38 2 54 2Q68 2 69 12Q56 8 50 12Q46 14 46 22Z" fill="#4a3226" {O}/><circle cx="61" cy="19" r="2.500" fill="{D}"/><path d="M58 26Q62 28 65 25" fill="none" {O} stroke-width="2"/></g>'
def arrow(x,y,l,c='#ff7a3d',r=0):return g(x,y,1,limb(f'M0 0H{l}',c,7)+f'<path d="M{l-2} -15L{l+20} 0L{l-2} 15Z" fill="{c}" {O}/>',r)
def rr(x,y,w,h,c,r=8,e=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {O} {e}/>'
def ci(x,y,r,c,e=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O} {e}/>'
def pa(d,c='none',e=''):return f'<path d="{d}" fill="{c}" {O} {e}/>'
door=lambda x,y:g(x,y,1,rr(0,0,58,96,'#c99b6a',3)+pa('M7 7H51V96H7Z','#4b3b33')+pa('M7 7L34 18V108L7 96Z','#ff9d5c')+f'<circle cx="28" cy="62" r="3" fill="{D}"/>')
gift=lambda x,y,k=1,c='#ff8f8f':g(x,y,k,rr(4,28,64,48,c,5)+rr(0,18,72,18,c,5)+pa('M30 18H42V76H30Z','#ffe08a')+pa('M36 18Q14 16 18 4Q30 -2 36 18Q42 -2 54 4Q58 16 36 18Z','#ffe08a'))
hand=lambda x,y,k=1,r=0:g(x,y,k,rr(-34,-15,20,30,'#5b9bf0',4)+pa('M-14 -13H8Q14 -13 14 -8H40Q48 -8 48 -1Q48 5 40 5H14Q16 12 8 14H-14Z','#ffd9b8')+pa('M14 -8V5M2 4H14'),r)
def face(m,c='#ffd27a',x=0,y=0,k=1):
    E={'dot':f'<circle cx="38" cy="50" r="5" fill="{D}"/><circle cx="72" cy="50" r="5" fill="{D}"/>','up':pa('M29 52Q38 40 47 52M63 52Q72 40 81 52'),'big':f'<circle cx="38" cy="48" r="10" fill="#fff" {O}/><circle cx="72" cy="48" r="10" fill="#fff" {O}/><circle cx="38" cy="48" r="4" fill="{D}"/><circle cx="72" cy="48" r="4" fill="{D}"/>','x':pa('M30 42L46 52L30 60M80 42L64 52L80 60')}
    T={'smile':('dot',pa('M36 68Q55 86 74 68')),'happy':('up',pa('M34 66H76Q74 88 55 88Q36 88 34 66Z','#c94a3a')),'sad':('dot',pa('M38 82Q55 66 72 82')+pa('M34 60Q24 74 34 78Q44 74 34 60Z','#56b7f0')),'relax':('up',pa('M42 72Q55 82 68 72')),'cool':('dot',pa('M24 42H52V52Q50 62 40 62Q28 62 26 52ZM58 42H86V52Q84 62 72 62Q62 62 60 52Z',D)+pa('M52 45H58')+pa('M42 76Q58 84 70 72')),'think':('dot',pa('M44 78Q54 72 66 76')+pa('M62 36Q72 30 82 38')+pa('M30 98Q30 84 44 86L58 84Q64 90 54 94Q56 106 42 108Q32 106 30 98Z','#ffd9b8')),'no':('x',pa('M42 80Q55 70 68 80')),'shh':('dot',ci(55,76,6,'#c94a3a')+pa('M50 104V78Q50 70 55 70Q60 70 60 78V104Z','#ffd9b8')),'wow':('big',f'<ellipse cx="55" cy="78" rx="10" ry="13" fill="#c94a3a" {O}/>'),'wink':('',f'<circle cx="38" cy="50" r="5" fill="{D}"/>'+pa('M62 50H82M36 68Q55 86 74 68')),'scared':('big',pa('M34 82Q40 72 46 80Q52 72 58 80Q64 72 76 82')+pa('M96 28Q88 42 96 46Q104 42 96 28Z','#56b7f0'))}[m]
    return g(x,y,k,ci(55,60,46,c)+E.get(T[0],'')+T[1])
def F(m,c='#ffd27a'):return s(face(m,c),110,112)
def tile(L,z=30,h=54,gap=9,eq=None):
    # 낱말 카드. (글, 색)
    C=dict(s='#dbe8ff',v='#ffd0c4',o='#d3f2dd',c='#ffedb5',w='#fff');x=3;o=''
    for i,(t,c) in enumerate(L):
        w=sum(z*(.98 if '가'<=a<='힣' else .3 if a in " .'il+" else .9 if a in 'mwM' else .63) for a in t)+24
        o+=g(x,3+(5 if i%2 else 0),1,rr(0,0,round(w),h,C[c],11)+tx(w/2,h/2+z*.36,t,z));x+=w+gap
    return s(o,round(x-gap+3),h+12)
def glue(t):return P['glue'].replace('>-s<',f'>{t}<').replace('0 0 150','0 0 176').replace('x="112"','x="122"').replace('font-size="50"','font-size="44"')
def sign(a,b):
    z=lambda t:25 if len(t)<3 else 19 if len(t)<5 else 15
    return P['sign'].replace('font-size="25" text-anchor="middle" font-family="Poppins" font-weight="700" fill="#26304a">be<',f'font-size="{z(a)}" text-anchor="middle" font-family="Poppins" font-weight="700" fill="#26304a">{a}<').replace('font-size="25" text-anchor="middle" font-family="Poppins" font-weight="700" fill="#26304a">do<',f'font-size="{z(b)}" text-anchor="middle" font-family="Poppins" font-weight="700" fill="#26304a">{b}<')
def change(a,b):return s(rr(3,18,96,56,'#dbe8ff',12)+tx(51,56,a,28)+arrow(112,46,26)+rr(168,18,96,56,'#ffd0c4',12)+tx(216,56,b,28)+pa('M216 2l4 8 9 1-7 6 2 9-8-5-8 5 2-9-7-6 9-1z','#ffc53d'),270,82)
leaf=lambda x,y,k=1:g(x,y,k,pa('M0 0Q8 -26 34 -18Q28 4 0 0Z','#5fbf6a'))
def plant(h,n,crown=0):
    b=limb(f'M60 142V{142-h}','#4dae52',5)
    for i in range(n):
        y=140-h*(i+.8)/n;b+=leaf(61,y+6,.8)+f'<g transform="translate(119 {y}) scale(-1 1)">{leaf(0,0,.8)}</g>'.replace('translate(119','translate(59')
    if crown:b+=pa('M42 26L40 6L51 15L60 1L69 15L80 6L78 26Z','#ffc53d')
    return s(b+pa('M36 152H84L78 178H42Z','#e8804f')+pa('M30 142H90V154H30Z','#f39a6b'),120,182)
cam=lambda x,y,k=1:g(x,y,k,rr(4,22,72,48,'#7f8aa3',9)+pa('M76 38L98 26V66L76 54Z','#a9b3c7')+ci(26,12,12,'#a9b3c7')+ci(54,12,12,'#a9b3c7')+ci(40,46,13,'#dff1fb')+f'<circle cx="64" cy="32" r="4" fill="#e5352b"/>')
cal=lambda x,y,k,m:g(x,y,k,rr(4,12,100,90,'#fff',10)+pa('M4 22Q4 12 14 12H94Q104 12 104 22V38H4Z','#ff7a5c')+pa('M28 2V20M80 2V20','none','stroke-width="7"')+m)
cals=''.join(f'<path d="M{x-6} {y}L{x-1} {y+6}L{x+8} {y-6}" fill="none" stroke="#0c8f6f" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' for x in(27,54,81) for y in(57,82))
dots=''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#b9c3d3"/>' for x in(22,43,65,86) for y in(54,72,90))
phone=g(8,4,1,rr(14,0,60,106,'#26304a',11)+rr(20,12,48,78,'#dff1fb',4)+g(26,30,.62,pa('M8 4Q2 10 6 24Q14 46 36 54Q48 58 54 50L42 38L34 42Q22 36 18 24L22 16L14 2Z','#4dae52')))+pa('M92 26Q102 40 92 54M106 16Q122 40 106 64','none','stroke-width="5"')
no=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{D}" stroke-width="17"/><path d="M{x-r*.7} {y-r*.7}L{x+r*.7} {y+r*.7}" stroke="{D}" stroke-width="17"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#e5352b" stroke-width="11"/><path d="M{x-r*.7} {y-r*.7}L{x+r*.7} {y+r*.7}" stroke="#e5352b" stroke-width="11"/>'
medal=g(10,0,1,pa('M22 2H46L60 44H40Z','#5b9bf0')+pa('M78 2H54L40 44H60Z','#ff8f8f')+ci(50,74,34,'#ffc53d')+ci(50,74,24,'#ffe08a'))
swim=run(0,0,0)+ci(98,38,17,'#ffd9b8')+pa('M82 34Q84 18 100 20Q116 22 115 36Z','#e5352b')+f'<circle cx="104" cy="40" r="3" fill="{D}"/>'+limb('M84 60Q74 26 48 34L38 50','#ffd9b8',9)+limb('M80 62L40 70','#ffd9b8',14)+pa('M4 74Q18 62 32 74T60 74T88 74T116 74T146 74V108H4Z','#8fd0f5')+pa('M20 90Q30 82 40 90T60 90M86 94Q96 86 106 94T126 94','none','stroke="#fff"').replace('stroke="#26304a"','stroke="#fff"')
board=lambda t,x=0,y=0,w=130,h=78:g(x,y,1,rr(0,0,w,h,'#3f8f6f',6,)+tx(w/2,h/2+11,t,32,'#fff'))
case=g(4,18,1,pa('M34 20V8Q34 2 40 2H64Q70 2 70 8V20')+rr(2,20,100,66,'#c98a4e',9)+pa('M2 46Q52 64 102 46')+rr(44,48,16,14,'#ffc53d',3))
cross='<path d="M4 72H170L196 116H-22Z" fill="#6b7480" '+O+'/>'+''.join(f'<path d="M{x} 79H{x+18}L{x+22} 109H{x-3}Z" fill="#fff"/>' for x in(8,46,84,122))
frame=g(0,0,1,f'<path d="M4 4H136V112H4Z" fill="#f3e6d2" {O}/>'+pa('M4 98H136')+pa('M70 14L48 34M70 14L92 34')+rr(36,32,68,50,'#c98a4e',4)+rr(43,39,54,36,'#dff1fb',2)+pa('M43 75L62 52L74 66L82 58L97 75Z','#5fbf6a'))
def box(inn='',w=150):return inn+pa('M22 62H128V116H22Z','#d9a066')+pa('M22 62L4 80L12 86L26 72ZM128 62L146 80L138 86L124 72Z','#e8b67e')+pa('M64 62H86V78H64Z','#f3dcb8')
doc=lambda x,y,k,h:g(x,y,k,kid(0,0,1,'#fff',h)[len('<g transform="translate(0 0) scale(1)">'):-4]+pa('M38 84Q36 104 50 104Q64 104 62 84','none').replace(D,'#2a62c9'))
def bus(x,y,k=1):return g(x,y,k,rr(2,10,120,62,'#ffc53d',12)+''.join(rr(a,20,22,22,'#dff1fb',4) for a in(12,40,68))+rr(96,20,20,42,'#dff1fb',4)+wheel(30,74,10)+wheel(94,74,10))
P.update({
'into':s(run(0,22,.9)+arrow(82,62,24)+door(140,14),204,124),'outof':s(door(0,14)+run(68,22,.9)+arrow(150,62,24),200,124),
'across':s('<g transform="translate(24 0)">'+cross+run(40,-2,.86)+arrow(118,40,26)+'</g>',222,120),
'through':s(pa('M14 118V60Q14 10 84 10Q154 10 154 60V118Z','#8fc79a')+pa('M34 118V72Q34 32 84 32Q134 32 134 72V118Z','#3d4456')+run(44,42,.7)+arrow(106,76,46),182,124),
'pl1':plant(30,1),'pl2':plant(68,2),'pl3':plant(116,3,1),
'cute':s(cat(0,8,1.05,'#f2a65a')+pa('M124 50H150M124 66H150','none','stroke-width="6"')+heart(166,30,1),232,112),
'inbox':s(cat(38,-2,.95,'#f2a65a')+g(12,0,1,box()),172,120),
'this1':s(hand(18,32,.72,65)+gift(46,40,1),128,122),'this2':s(hand(18,32,.72,65)+gift(36,44,.92)+gift(108,44,.92,'#8fd0f5'),180,122),
'that1':s(hand(28,70,.9)+pa('M84 68H116','none','stroke-dasharray="2 10" stroke-width="5"')+gift(126,40,.62),176,122),'that2':s(hand(28,70,.9)+pa('M84 68H106','none','stroke-dasharray="2 10" stroke-width="5"')+gift(114,42,.6)+gift(164,42,.6,'#8fd0f5'),212,122),
'daily':s(cal(4,4,1.05,cals),124,118),'plan':s(cal(4,4,1.05,dots+f'<circle cx="65" cy="72" r="14" fill="none" stroke="#e5352b" stroke-width="5"/>')+g(96,60,.5,pa('M6 60L96 30Q112 26 114 36Q114 44 100 48L70 60L52 96L40 98L48 66L24 72L14 84L6 82Z','#5b9bf0')),162,118),
'now':s(cam(0,24)+run(108,8,1),196,118),'phone':s(phone,128,114),
'norun':s(run(20,8,.9)+no(58,58,48),116,116),'relax':F('relax','#b7e3c4'),'sure1':F('cool'),'sure2':F('think'),'sure3':F('no','#ffb3a6'),
'few3':s(face('happy')+face('smile','#b7e3c4',96)+face('smile','#9bd4f5',192),302,112),'few1':F('sad','#c9d3df'),
'atdoor':s(door(66,12)+g(0,0,1,kid(0,14,.82,'#5b9bf0'))+g(104,2,1,pa('M24 2Q46 2 46 24Q46 38 24 60Q2 38 2 24Q2 2 24 2Z','#e5352b')+ci(24,23,8,'#fff')),156,122),'onwall':s(frame,140,116),
'inball':s(g(35,4,.7,P['ball'][P['ball'].index('>')+1:-6])+box(),150,120),
'swim':s(swim,150,112),'smedal':s(medal+g(36,54,.33,swim),120,112),
'job':s(case+pa('M122 58H142M122 72H142','none','stroke-width="6"')+board('1+2',154,24,110,72),268,112),'teach':s(board('1+2',56,6)+g(0,10,.9,kid(0,0,1,'#ff9d5c','long'))+limb('M78 84L104 56','#ffd9b8',6),190,118),
'say':F('smile'),'shh':F('shh','#ffb3a6'),'wow':F('wow'),'wink':F('wink','#9bd4f5'),
'got':s(bus(70,30,.92)+face('happy',x=0,y=26,k=.72),186,112),'missed':s(bus(98,30,.92)+face('scared','#c9d3df',0,26,.72)+pa('M84 60H94M80 74H92','none','stroke-width="4"'),214,112),
'eqdoc':s(kid(0,4,.9,'#ff9d5c','long')+pa('M98 52H124M98 68H124','none','stroke-width="7"')+doc(130,4,.9,'long'),222,112),'nedoc':s(kid(0,4,.9,'#ff9d5c','long')+pa('M98 52H124M98 68H124M120 38L102 82','none','stroke-width="6"')+doc(130,4,.9,'short'),222,112),
'be1':s(kid(0,0,1,'#5b9bf0'),100,122),'be2':s(kid(0,8,.92,'#7fd0b8')+kid(134,8,.92,'#ff9d5c','long')+kid(66,2,.98,'#ffc53d'),230,122),'be3':s(kid(0,0,1,'#ff9d5c','long'),100,122),
'slike':P['sbud'],'they3':s(kid(0,8,.92,'#7fd0b8')+kid(134,8,.92,'#ff9d5c','long')+kid(66,2,.98,'#ffc53d'),230,122),
'cup':s(pa('M18 14H82L74 108H26Z','#bfe3f7')+'<path d="M22 42Q36 34 50 42T79 42L73 106H27Z" fill="#56b7f0"/>'+pa('M22 42Q36 34 50 42T79 42')+pa('M18 14H82L74 108H26Z'),100,116),
'can':s(pa('M22 40Q46 0 72 40','none','stroke-width="7"')+pa('M84 74L128 34L136 44L88 92Z','#ff8f8f')+pa('M124 24L144 48','none','stroke-width="9"')+rr(12,40,74,66,'#ff8f8f',8)+''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#56b7f0"/>' for x,y in((148,56),(158,46),(156,68),(166,60)))+pa('M176 108V84M176 98Q162 98 164 86Q176 86 176 98M176 98Q190 98 188 86Q176 86 176 98','#4dae52')+''.join(ci(176+13*a,70+13*b,8,'#ffc53d') for a,b in((0,-1),(.95,-.3),(.6,.8),(-.6,.8),(-.95,-.3)))+ci(176,70,7,'#e8804f'),202,116),
# 개념 그림
'chair':s(pa('M22 8H34V60H22Z','#c98a4e')+pa('M22 56H88V70H22Z','#ffb84d')+pa('M24 70V110M84 70V110','none','stroke-width="8"')+tx(64,40,'?',40,'#ff7a3d'),110,116),
'box1':s(g(50,14,.62,P['ball'][P['ball'].index('>')+1:-6])+box(),150,120),
'weather':s(g(0,-4,.9,P['sun'][P['sun'].index('>')+1:-6])+pa('M58 104Q36 104 38 84Q42 68 58 72Q64 50 86 54Q106 58 106 76Q126 76 126 92Q124 104 110 104Z','#fff'),132,110),
'glass2':s(pa('M20 8H90M20 110H90','none','stroke-width="9"')+pa('M28 12H82Q82 42 58 59Q82 76 82 106H28Q28 76 52 59Q28 42 28 12Z','#dff1fb')+pa('M38 34H72Q66 46 55 54Q44 46 38 34ZM34 104Q38 84 55 80Q72 84 76 104Z','#ffc53d'),110,118),
'stamp':s(pa('M44 8H72Q80 8 78 20L72 48H94V70H22V48H44L38 20Q36 8 44 8Z','#c98a4e')+rr(16,70,84,12,D,3)+tx(58,112,'한 번!',26,'#e5352b','Jua'),116,120),
'photo':s(g(12,10,1,rr(0,6,96,92,'#fff',4)+rr(8,14,80,58,'#ffe9c4',2)+kid(26,14,.48,'#5b9bf0')+tx(48,92,'그때',18,D,'Jua'),-5),122,118),
'camera':s(cam(6,18,1.1),120,100),'noheart':s(heart(24,24,1.1)+no(58,56,46),116,112),
'scale':s(pa('M60 14V104M34 106H86','none','stroke-width="7"')+pa('M16 26H104','none','stroke-width="6"')+pa('M16 26L4 62M16 26L30 62M104 26L90 62M104 26L116 62')+pa('M2 62H32Q30 78 17 78Q4 78 2 62Z','#5b9bf0')+pa('M88 62H118Q116 78 103 78Q90 78 88 62Z','#ff9d5c')+ci(60,14,6,'#ffc53d'),120,116),
'masks':s(face('happy',x=0,y=6,k=.88)+face('think','#9bd4f5',92,6,.88),190,108),
'rocket':s(g(20,8,1,pa('M40 2Q62 24 62 62L56 78H24L18 62Q18 24 40 2Z','#fff')+pa('M18 52L4 80L24 76ZM62 52L76 80L56 76Z','#ff7a5c')+ci(40,42,10,'#9bd4f5')+pa('M30 80Q32 98 40 106Q48 98 50 80Z','#ffc53d'),12),116,124),
'bike':s(ci(34,76,27,'none')+ci(122,76,27,'none')+pa('M34 76L58 40H104L78 76ZM58 40L78 76M104 40L122 76M104 40L98 22H112M58 40L54 28M44 28H64','none','stroke="#e5352b" stroke-width="6"').replace('stroke="#26304a" stroke-width="3"','stroke="#26304a"',1),156,110),
'bell':s(pa('M60 14Q92 16 92 56Q92 76 104 88H16Q28 76 28 56Q28 16 60 14Z','#ffc53d')+ci(60,98,10,'#e8804f')+pa('M60 14V6')+pa('M8 34Q2 46 8 58M112 34Q118 46 112 58','none','stroke-width="5"'),120,114),
'gauge':s(''.join(rr(10+i*30,84-i*20,22,24+i*20,c,5) for i,c in enumerate(('#c9ced8','#8fd0f5','#5fbf6a','#ffc53d'))),134,114),
'lens':P['magn'].replace('>V<','>?<'),
'shirts':s(''.join(g(x,8,.8,pa('M30 6Q44 18 58 6L84 22L74 44L66 40V100H22V40L14 44L4 22Z',c)) for x,c in((0,'#5b9bf0'),(76,'#ff8f8f'))),150,96),
'ruler':s(g(6,60,1,rr(0,0,140,36,'#ffe08a',5)+''.join(pa(f'M{12+i*13} 0V{16 if i%2 else 10}') for i in range(10)),-14),156,104),
'jars':s(''.join(g(x,6,1,rr(14,0,44,14,'#ff9d5c',4)+pa('M10 14H62Q70 24 70 38V96Q70 104 62 104H10Q2 104 2 96V38Q2 24 10 14Z','#eef8fd')+''.join(ci(a,b,9,c) for a,b,c in L)) for x,L in((2,[(16,92,'#ff8f8f'),(36,92,'#ffc53d'),(56,92,'#5fbf6a'),(26,74,'#56b7f0'),(46,74,'#ff8f8f'),(16,56,'#ffc53d'),(36,56,'#5fbf6a'),(56,56,'#ff8f8f')]),(88,[(36,92,'#ff8f8f')]))),166,116),
'cookie':s(ci(58,58,46,'#e3ac68')+''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#6b4326"/>' for x,y in((40,36),(66,44),(36,64),(60,72),(82,62),(50,90)))+f'<path d="M80 6Q74 20 88 24Q90 36 106 34L114 4Z" fill="#fff"/>'+pa('M80 18Q80 24 88 24Q90 36 103 36'),114,112),
'metoo':s(bub(4,4,96,56,'#d3f2dd','So do I',22)+bub(92,40,104,56,'#dbe8ff','Me, too',22,0),200,116),
'phoneho':P['phone'] if 'phone' in P else '',
'equal':tile([('S','s'),('=','w'),('C','c')]),'give':s(kid(0,6,.88,'#5b9bf0')+gift(88,48,.62)+arrow(136,70,12)+kid(166,6,.88,'#ff9d5c','long'),256,114),
'star':s(pa('M60 8L75 42L112 46L84 70L92 108L60 88L28 108L36 70L8 46L45 42Z','#ffc53d')+pa('M46 60v3M74 60v3M50 74Q60 82 70 74'),120,116),
'map':s(pa('M6 22L42 10L78 22L114 10V96L78 108L42 96L6 108Z','#d3f2dd')+pa('M42 10V96M78 22V108')+pa('M20 84Q34 60 54 68T96 40','none','stroke-dasharray="7 8" stroke-width="5"')+pa('M88 30L104 46M104 30L88 46','none','stroke-width="6"').replace(D,'#e5352b'),120,116),
'key':s(ci(34,56,26,'#ffc53d')+ci(34,56,10,'#fff')+pa('M60 48H132V80H118V64H106V76H92V64H60Z','#ffc53d'),138,104),
'taller':s(kid(0,34,.72,'#7fd0b8')+kid(76,4,.98,'#5b9bf0'),176,124),
'trophy':s(pa('M30 26H8Q8 58 36 60M90 26H112Q112 58 84 60','none','stroke-width="7"')+pa('M28 10H92Q92 74 60 78Q28 74 28 10Z','#ffc53d')+pa('M52 78H68V94H52Z','#ffc53d')+rr(34,94,52,16,'#c98a4e',4)+tx(60,48,'1',30),120,114),
'mega':s(pa('M14 46H40L92 14V98L40 66H14Q4 56 14 46Z','#ff7a5c')+pa('M24 66L32 98H48L42 68','#ffc53d')+pa('M106 40L122 32M108 56H128M106 72L122 80','none','stroke-width="6"'),134,110),
'lets':s(kid(0,20,.82,'#5b9bf0')+kid(164,20,.82,'#ff9d5c','long')+bub(72,2,100,48,'#ffedb5',"Let's",27),248,118),
'tagq':s(bub(4,6,150,66,'#dbe8ff',"isn't it?",28),160,98),
'mail':s(rr(6,24,116,78,'#fff',8)+pa('M6 32L64 70L122 32')+ci(108,26,19,'#ff7a3d')+tx(108,36,'?',28,'#fff'),132,108),
'runner':s(run(8,4,1.02),96,116),'letters':tile([('I','s'),('my','c'),('me','o'),('mine','v')]),
'was':tile([('was','v'),('were','v')]),'bing':tile([('be','v'),('+','w'),('-ing','v')]),'modal':tile([('can','c'),('may','c'),('must','c')],26),
'who':tile([('who','c'),('what','c'),('when','c')],25),'prepn':tile([('in','c'),('명사','o')]),'tofor':tile([('to','c'),('for','c'),('of','c')]),
'tov':tile([('to','c'),('동사원형','v')]),'itto':tile([('It','s'),('is','v'),('to ...','s')]),'andbut':tile([('and','c'),('but','c'),('so','c')]),'unless':tile([('if','c'),('not','v')]),
'ged':glue('-ed'),'ging':glue('-ing'),'gly':glue('-ly'),'ger2':glue('-er'),'went':change('go','went'),
'bedid':sign('be','did'),'byuntil':sign('by','until'),'willgo':sign('will','going to'),'andor2':sign('and','or'),
})
SPOT.update({7:{'I, my':'letters','자리로':'chair','this와':'this1','There is':'box1','뜻이 없는':'weather'},
8:{'be동사의':'was','일반동사':'ged','제멋대로':'went','과거를':'glass2'},9:{'부정문':'quest','과거 표시':'stamp','was':'bedid','used':'photo'},
10:{'만드는':'bing','-ing 붙':'ging','부정문':'quest','현재형':'camera','진행형으로':'noheart'},11:{'will':'phone','be going to +':'plan','무엇이':'scale','be going to의':'masks','미래':'rocket'},
12:{'조동사의':'modal','can':'bike','may':'umbrella','must':'bell','부정하면':'stop','얼마나':'gauge'},13:{'물어보는':'who','의문사 + 의':'quest','의문사가':'lens','의문사 + 명':'shirts','how':'ruler'},
14:{'형용사가':'brush','많다':'jars','some':'cookie','every':'they3','부사 만':'gly','얼마나':'gauge','too':'metoo'},15:{'시간':'clock','헷갈':'byuntil','장소':'inball','방향':'sign','전치사 뒤':'prepn'},
16:{'짐칸이':'runner','보어가':'equal','목적어가 하나':'ball','목적어가 둘':'give','물건을':'tofor'},17:{'만드는':'tov','목적어':'star','보어':'smedal','긴 주어':'itto','의문사':'map'},
18:{'동명사가':'chair','동명사를':'trophy','진행형':'camera','통째':'key','누가':'be1'},19:{'and':'andbut','짝으로':'puzzle','나도':'metoo','when':'car','때와':'umbrella','unless':'unless'},
20:{'만드는':'ger2','비교급':'taller','the':'trophy'},21:{'명령문:':'mega','명령문 뒤':'andor2','제안':'lets','감탄':'star','부가':'tagq','부정으로':'yesno','문장 속':'mail'}})
SPOT[15]['방향']='map'
# 칸 그림: 이름 → 칸마다 넣을 그림. 글은 원고에서 가져오고, 원고에 글이 없는 손그림은 여기에 적는다
CARD={'noun3':['apple','apples','drop'],'thisthat':['this1','this2','that1','that2'],'prog':['daily','now'],'willgoing':['phone','plan'],'mustnot':['norun','relax'],'sure':['sure1','sure2','sure3'],
'few':['few3','few1'],'prep3':['atdoor','onwall','inball'],'dir':['into','outof','across','through'],'ger':['swim','smedal'],'ingtwo':['job','teach'],'comp':['pl1','pl2','pl3'],'tone':['say','shh','wow','wink'],'andor':['got','missed'],
'equal':['eqdoc','nedoc'],'be3':['be1','be2','be3'],'beplace':['cute','inbox'],'sfriend':['slike','they3'],'water':['cup','can']}
TEXT={'equal':[('c','She *is* a doctor.','같은 사람 → 보어'),('o','She *knows* a doctor.','다른 사람 → 목적어')],
'be3':[('s','I *am*','나만'),('o','you, we, they *are*','너, 그리고 여럿'),('c','he, she, it *is*','나머지 하나')],
'beplace':[('c','The cat *is* cute.','고양이 = 귀여운 → ~이다'),('o','The cat *is* in the box.','상자 안은 장소 → ~에 있다')],
'sfriend':[('c','He like*s* pizza.','he, she, it: 혼자 → s 친구가 와요'),('o','They like pizza.','they: 벌써 여럿 → s가 필요 없어요')],
'water':[('o','I drink *water*.','짐칸 → 명사 (물)'),('v','I *water* the flowers.','엔진 칸 → 동사 (물을 주다)')]}
