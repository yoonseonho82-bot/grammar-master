"""2권(22~26단원) 칸 그림과 개념 그림. pics2의 부품을 조합해 직접 그린 것."""
from pics import P,SPOT,O,D,s,kid,heart,bub,cat,dog
from pics2 import CARD,limb,g,tx,run,arrow,rr,ci,pa,hand,face,tile,door,box
inn=lambda k:P[k][P[k].index('>')+1:-6]
tag=lambda x,y,w,t,c='#fff',z=26,h=46,e='':g(x,y,1,rr(0,0,w,h,c,11,e)+tx(w/2,h/2+z*.36,t,z))
def gluetag(t,w):return s(inn('glue')[:inn('glue').rindex('<text')]+tag(82,46,w,t,'#ffedb5',28,52),92+w,118)
def scis(x,y,k=1,r=0):return g(x,y,k,limb('M0 0L62 -26','#c9d3df',7)+limb('M0 -26L62 0','#e6ecf3',7)+ci(-11,5,12,'none','')+ci(-11,-31,12,'none','')+f'<circle cx="-11" cy="5" r="12" fill="#fff" stroke="#e5352b" stroke-width="7"/><circle cx="-11" cy="-31" r="12" fill="#fff" stroke="#e5352b" stroke-width="7"/>'+ci(26,-13,4,'#ffc53d'),r)
def cut(t,w):return s(scis(32,76)+tag(108,36,w,t,'#f0f0f3',26,52,'stroke-dasharray="8 7"'),118+w,112)
eyes=lambda x,y,k=1:g(x,y,k,''.join(pa(f'M{a} 30Q{a+30} -4 {a+60} 30Q{a+30} 64 {a} 30Z','#fff')+ci(a+36,30,13,'#7fb8f0')+f'<circle cx="{a+38}" cy="30" r="6" fill="{D}"/>' for a in(4,74)))
flag=lambda x,y:g(x,y,1,pa('M4 0V84','none','stroke-width="6"')+pa('M4 2H48L38 18L48 34H4Z','#5fbf6a'))
lib=g(0,0,1,pa('M4 40L58 8L112 40Z','#ff9d5c')+rr(12,40,92,66,'#fff',2)+''.join(rr(a,50,10,46,'#ffe08a',2) for a in(22,42,64,84))+rr(4,102,108,12,'#c98a4e',3))
P.update({
'gwho':gluetag('who',84),'gwhich':gluetag('which',108),
'whwh':s(kid(4,0,.74,'#5b9bf0')+dog(128,8,.72,'#f1d3a8')+tx(41,118,'who',25,'#e2540f')+tx(164,118,'which',25,'#e2540f'),214,126),
'whoverb':tile([('who','c'),('동사','v')],27),'wh3':tile([('who','c'),('whom','c'),('whose','c')],24),
'cutwho':cut('who is',112),'cutwhich':cut('which',104),
'helpme':s(kid(0,14,.86,'#5b9bf0')+pa('M92 50H128M128 78H92','none','stroke-width="6"')+pa('M122 38L140 50L122 62ZM98 66L80 78L98 90Z','#ff7a3d')+kid(136,14,.86,'#ff9d5c','long'),222,116),
'chairon':s(pa('M22 8H34V60H22Z','#c98a4e')+pa('M22 56H88V70H22Z','#ffb84d')+pa('M24 70V110M84 70V110','none','stroke-width="8"')+tag(44,8,58,'on','#ffedb5',26,42),108,116),
'goal':s(run(2,10,.98)+arrow(92,60,24)+g(132,0,1,inn('star')),252,118),
'glad':s(face('happy')+face('wow','#9bd4f5',100),212,112),
'drinkto':s(pa('M60 30L76 2L92 6','none','stroke-width="7"')+pa('M18 26H86L78 110H26Z','#dff1fb')+'<path d="M22.500 50H82L77 108H28Z" fill="#ff9d5c"/>'+rr(32,42,20,20,'#fff',4)+rr(54,50,18,18,'#fff',4)+pa('M18 26H86L78 110H26Z')+tag(102,38,122,'to drink','#ffedb5',25,50),230,116),
'penwith':s(inn('pencil')+tag(120,50,82,'with','#ffedb5',27,48),208,112),
'to3n':tile([('명사','o'),('형용사','c'),('부사','w')],25),
'news':s(rr(6,8,104,100,'#fff',6)+rr(16,18,84,18,D,3)+rr(16,46,38,32,'#9bd4f5',3)+pa('M64 50H98M64 62H98M64 74H98M18 90H98M18 100H80','none','stroke-width="4"').replace(D,'#8b979b'),118,116),
'oeqc':tile([('목적어','o'),('=','w'),('보어','c')],25),
'maxdog':s(dog(8,0,.98,'#f1d3a8')+pa('M96 74Q112 64 122 60','none','stroke-dasharray="3 9" stroke-width="5"')+tag(118,34,82,'Max','#ffc53d',27,48),206,106),
'manto':tile([('사람','o'),('to 동사','c')],27),'mhl':tile([('make','v'),('have','v'),('let','v')],25),
'carry':s(kid(0,8,.86,'#5b9bf0')+kid(142,8,.86,'#ff9d5c','long')+limb('M72 92L92 84','#ffd9b8',7)+limb('M158 92L138 84','#ffd9b8',7)+rr(84,56,62,52,'#d9a066',4)+pa('M108 56H122V74H108Z','#f3dcb8'),230,114),
'eyeear':s(eyes(0,14,.86)+g(136,0,1,pa('M20 52Q8 6 46 6Q80 8 78 44Q76 64 62 74Q56 106 38 102Q22 98 24 78Q24 66 20 52Z','#ffd9b8')+pa('M34 44Q34 22 48 22Q64 24 62 44Q60 56 48 60Q50 74 40 78')),222,112),
'haircut':s(kid(0,6,.96,'#7fd0b8','long')+scis(116,66,.95),180,120),
# 칸 그림
'rd1':s(face('think',x=0,y=8,k=.9)+pa('M100 74h.1M112 60h.1','none','stroke-width="8"')+g(116,0,.78,inn('book')),224,112),
'rd2':s(g(0,0,1,inn('book'))+pa('M94 14V52L104 43L114 52V12','#ff8f8f'),132,108),
'rd3':s(run(0,16,.92)+arrow(86,66,22)+g(124,0,1,lib),240,118),
'mk1':s(face('no','#ffb3a6')+hand(144,64,.9),194,112),
'mk2':s(kid(0,10,.86,'#5b9bf0')+bub(74,0,104,46,'#ffedb5','Please!',23)+kid(168,10,.86,'#ff9d5c','long'),256,114),
'mk3':s(run(0,20,.9)+arrow(80,64,22)+door(124,12)+g(176,-2,1,ci(18,20,17,'#5fbf6a')+pa('M10 20L16 27L27 13','none','stroke-width="5"').replace(D,'#fff')),214,124),
'se1':s(eyes(0,30,.78)+run(118,12,.92)+flag(208,14),262,114),
'se2':s(eyes(0,30,.78)+run(122,12,.92)+g(206,4,.52,inn('clock')),272,114),
})
CARD.update({'to3':['rd1','rd2','rd3'],'causative':['mk1','mk2','mk3'],'sense':['se1','se2']})
SPOT.update({22:{'두 문장을':'gwho','사람은 who':'whwh','바로 뒤에':'whoverb','뒤의 동사는':'sbud','whose와':'wh3','who is를':'cutwho'},
23:{'목적격 관계':'gwhich','주격과':'helpme','목적격은 빼도':'cutwhich','전치사가':'chairon'},
24:{'~하기 위해':'goal','감정의':'glad','~할,':'drinkto','전치사를':'penwith','세 가지':'to3n','be to':'news'},
25:{'목적어를':'oeqc','명사나':'maxdog','목적어 + to':'manto','다음 단원':'lens'},
26:{'make,':'mhl','help와':'carry','see,':'eyeear','목적어가':'haircut'}})
