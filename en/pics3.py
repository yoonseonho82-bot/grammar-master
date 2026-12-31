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
# 27~32단원
from pics2 import cal,cals,dots,no,sign as way
def cup(x,y,k,top='',c='#fff'):return g(x,y,k,pa('M76 42Q104 40 102 62Q100 84 72 80','none','stroke-width="9"')+pa('M10 34H82L76 88Q74 100 62 100H30Q18 100 16 88Z',c)+f'<ellipse cx="46" cy="34" rx="36" ry="9" fill="#8a5a34" {O}/>'+top)
steam=pa('M30 18Q22 10 30 2M46 18Q38 10 46 2M62 18Q54 10 62 2','none','stroke-width="5"').replace(D,'#e5352b')
leafy=lambda x,y,r=0,k=1,c='#f2994a':g(x,y,k,pa('M0 30Q2 4 30 -4Q38 26 12 34Q4 36 0 30ZM-8 40L20 8',c),r)
zzz=lambda x,y:tx(x,y,'z',22,D)+tx(x+14,y-14,'z',28,D)+tx(x+32,y-32,'Z',34,D)
screen=lambda b:rr(4,6,130,82,'#26304a',6)+rr(12,14,114,66,'#dff1fb',3)+b
broken=pa('M4 4H84V96H4Z','#c98a4e')+pa('M13 13H75V87H13Z','#dff1fb')+pa('M36 34L46 26L50 38L64 36L56 48L66 60L50 58L44 72L38 58L22 60L32 48L22 36Z','#26304a')+pa('M22 36L13 26M64 36L75 24M44 72L42 87M66 60L75 68','none')
P.update({
'itfor':tile([('It','w'),('to 동사','s')],27),'itthat':tile([('It','w'),('that ...','s')],27),'makeit':tile([('make','v'),('it','w'),('쉬운','c')],25),
'forof':way('for','of'),
'doll4':s(face('smile','#fff')+face('happy','#dbe8ff',96)+face('think','#ffedb5',192)+face('wink','#d3f2dd',288),400,112),
# 28 현재완료
'kl1':s(cal(2,8,.98,dots+pa('M56 62L74 82M74 62L56 82','none','stroke-width="6"').replace(D,'#e5352b'))+g(118,34,.6,inn('key')),206,112),
'kl2':s(door(120,10)+g(0,4,.96,face('sad','#c9d3df'))+g(192,32,.5,inn('key'))+pa('M196 32L256 88M256 32L196 88','none','stroke-width="8"').replace(D,'#e5352b'),266,116),
'bridge2':s(rr(2,14,72,42,'#c9d3df',9)+tx(38,44,'그때',25,D,'Jua')+rr(166,14,72,42,'#ffc53d',9)+tx(202,44,'지금',25,D,'Jua')+pa('M4 104V84Q4 66 22 66H218Q236 66 236 84V104H210Q210 82 184 82Q158 82 158 104H82Q82 82 56 82Q30 82 30 104Z','#c98a4e'),240,110),
'havepp':tile([('have','v'),('p.p.','v')],28),
'four':s(''.join(g(x,y,1,rr(0,0,56,48,c,10)+tx(28,34,t,28,D,'Jua')) for x,y,t,c in((4,4,'경','#dbe8ff'),(68,4,'계','#d3f2dd'),(4,60,'완','#ffedb5'),(68,60,'결','#ffd0c4'))),128,112),
'e1':s(inn('map')+ci(98,92,17,'#5fbf6a')+pa('M90 92L96 99L107 85','none','stroke-width="5"').replace(D,'#fff'),122,116),
'e2':s(inn('clock')+arrow(126,60,54),208,116),
'e3':s(g(8,4,1,ci(52,54,48,'#5fbf6a')+pa('M30 54L46 72L76 36','none','stroke-width="11"').replace(D,'#fff')),120,112),
'e4':s(g(4,8,1.6,pa('M30 54L6 30Q-6 10 12 5Q24 2 30 16Q36 2 48 5Q66 10 54 30Z','#ff6b6b')+pa('M30 16L24 26L35 34L27 44L30 54','none')),104,104),
'fsince':way('for','since'),
'beengone':s(kid(0,14,.86,'#5b9bf0')+pa('M92 44H134M134 78H92','none','stroke-width="6"')+pa('M128 32L148 44L128 56ZM98 66L78 78L98 90Z','#ff7a3d')+g(154,0,1,inn('rd3')[inn('rd3').index('<g transform="translate(124'):].split('>',1)[1][:-4]),272,118),
# 29
'dotline':s(pa('M6 52H214','none','stroke-width="5"')+ci(36,52,13,'#e5352b')+limb('M96 52H190','#5b9bf0',14)+tx(36,98,'점',28,D,'Jua')+tx(143,98,'줄',28,D,'Jua'),220,106),
'agosince':way('ago','since'),
'talk2':s(bub(4,4,112,46,'#d3f2dd','Have you?',21)+bub(92,58,112,42,'#ffedb5','I went...',21,0),208,120),
'raining':s(pa('M34 62Q8 62 10 40Q14 22 34 26Q42 2 68 8Q90 12 90 34Q114 34 114 50Q112 62 98 62Z','#c9d3df')+limb('M34 78L28 96M60 78L54 96M86 78L80 96','#56b7f0',4)+g(126,18,.72,inn('clock')),212,112),
# 30 수동태
'winbr':s(g(0,8,1,broken)+g(84,60,.42,inn('ball')),138,112),
'bepp':tile([('be','v'),('p.p.','v')],29),
'nobody':s(g(0,0,.94,f'<path d="M16 118Q16 82 50 82Q84 82 84 118Z" fill="#c9ced8" {O} stroke-dasharray="8 7"/><circle cx="50" cy="48" r="32" fill="#e9ecf2" {O} stroke-dasharray="8 7"/>'+tx(50,62,'?',42,'#ff7a3d'))+tag(92,36,82,'by ?','#f0f0f3',26,48,'stroke-dasharray="8 7"'),180,114),
'be5':s(rr(3,34,56,44,'#ffd0c4',10)+tx(31,64,'be',25)+pa('M62 56H80','none','stroke-width="5"')+''.join(rr(84+i%2*76,4+i//2*38,70,31,'#fff',9)+tx(119+i%2*76,26+i//2*38,t,19) for i,t in enumerate(('is','was','will be','being','been','can be'))),236,114),
'noobj':s(g(6,4,1,pa('M10 100V50Q10 6 50 6Q90 6 90 50V100L77 88L63 100L50 88L37 100L23 88Z','#eef2fb')+f'<circle cx="37" cy="46" r="5" fill="{D}"/><circle cx="64" cy="46" r="5" fill="{D}"/>'+pa('M42 62Q50 72 59 62'))+tag(112,34,92,'be p.p.','#ffd0c4',21,46)+pa('M112 30L204 84M204 30L112 84','none','stroke-width="7"').replace(D,'#e5352b'),210,112),
# 31 분사
'lf1':s(g(8,0,1,pa('M4 8Q60 0 128 14','none','stroke-width="8"').replace(D,'#8a5a34')+leafy(26,40,12)+leafy(72,58,-24,1,'#e5684a')+pa('M42 14V26M50 88V98M90 22V42M96 102V112','none','stroke-dasharray="3 8" stroke-width="4"')),140,116),
'lf2':s(pa('M4 104H176','none','stroke-width="6"')+leafy(18,72,8)+leafy(64,76,30,1,'#e5684a')+leafy(108,70,4,1,'#d9a03f')+leafy(146,80,40,.9),182,112),
'didyou':s(leafy(24,34,0,1.3)+tag(82,8,86,'-ing','#dbe8ff',26,44)+tag(82,62,86,'p.p.','#ffedb5',26,44),172,112),
'frontback':s(dog(66,8,.8,'#f1d3a8')+pa('M58 34H12M12 34L24 24M12 34L24 44','none','stroke-width="6"')+pa('M154 34H200M200 34L188 24M200 34L188 44','none','stroke-width="6"')+tx(34,78,'짧게',23,D,'Jua')+tx(180,78,'길게',23,D,'Jua'),214,92),
'fl1':s(screen(tx(44,68,'z',22)+tx(64,58,'z',28)+tx(90,48,'Z',34))+pa('M52 88H86V104H52Z','#c9d3df')+pa('M36 106H102','none','stroke-width="6"'),140,112),
'fl2':s(face('relax','#c9d3df')+pa('M41 71Q55 60 69 71Q71 92 55 92Q39 92 41 71Z','#c94a3a')+zzz(114,62),172,112),
'giveget':s(g(0,14,.62,screen(pa('M56 28L88 47L56 66Z','#ff7a3d')))+arrow(94,44,30)+face('happy',x=150,y=0,k=.86),250,104),
# 32
'tc1':s(cup(6,14,1,steam)+face('no','#ffb3a6',122,4,.92),226,118),'tc2':s(cup(6,14,1)+face('smile','#ffd27a',122,4,.92),226,118),
'sothat':tile([('so','c'),('형용사','c'),('that','c')],25),
'tooover':s(pa('M22 40H86L78 108H30Z','#dff1fb')+'<path d="M20 34Q54 18 88 34L79 106H29Z" fill="#56b7f0"/>'+pa('M20 34Q54 18 88 34L79 106H29ZM20 34Q8 44 12 66M88 34Q102 46 97 72','none')+f'<path d="M12 74q8 11 0 15q-8 -4 0 -15ZM97 80q8 11 0 15q-8 -4 0 -15Z" fill="#56b7f0" {O}/>'+tag(112,44,74,'too','#ffd0c4',27,48),190,114),
'enoughcup':s(pa('M20 20H88L79 106H29Z','#dff1fb')+'<path d="M22.500 42H85.500L79 106H29Z" fill="#56b7f0"/>'+pa('M22.500 42H85.500M20 20H88L79 106H29Z')+g(98,30,1,ci(24,30,24,'#5fbf6a')+pa('M13 30L21 39L36 21','none','stroke-width="7"').replace(D,'#fff')),150,112),
'swap':s(rr(4,8,84,44,'#ffedb5',10)+tx(46,38,'too',26)+rr(134,60,90,44,'#ffd0c4',10)+tx(179,90,"can't",25)+pa('M98 26Q150 14 166 46M124 88Q72 98 58 66','none','stroke-width="6"')+pa('M154 40L170 54L178 36ZM46 72L56 54L70 70Z','#ff7a3d'),230,110),
'whodoes':s(kid(2,6,.9,'#ff9d5c','long')+tag(102,32,102,'for, of','#ffedb5',25,50),210,114),
'before2':s(g(0,8,.86,inn('photo'))+pa('M152 58H112','none','stroke-width="7"')+pa('M120 42L98 58L120 74Z','#ff7a3d')+g(160,4,.86,face('think')),258,112),
'front':s(rr(4,30,88,44,'#ffedb5',10,'')+tx(48,60,'to ...',26)+pa('M100 52H122','none','stroke-width="5" stroke-dasharray="3 9"')+rr(128,30,84,44,'#dbe8ff',10)+tx(170,60,'문장',25,D,'Jua'),216,100),
})
CARD.update({'key2':['kl1','kl2'],'perf4':['e1','e2','e3','e4'],'leaf':['lf1','lf2'],'feel2':['fl1','fl2'],'tooeno':['tc1','tc2']})
SPOT.update({27:{'가주어 It ~ to':'itfor','누가 하는지':'forof','가주어 It ~ that':'itthat','가목적어':'makeit','it의':'doll4'},
28:{'과거와':'bridge2','만드는':'havepp','네 가지':'four','for와':'fsince','been':'beengone'},
29:{'때를':'dotline','ago':'agosince','현재완료로':'talk2','have been':'raining','마음과':'noheart'},
30:{'만드는':'bepp','by ~':'nobody','때는':'be5','부정문과':'quest','수동태로':'noobj','능동인지':'winbr'},
31:{'두 가지':'didyou','짧으면':'frontback','감정을':'giveget','설명하는':'chair'},
32:{'so ~ that':'sothat','too ~ to':'tooover','enough to':'enoughcup','서로':'swap','의미상':'whodoes','더 앞선':'before2','문장 앞':'front'}})
# 33~38단원
lock=lambda x,y,k=1:g(x,y,k,pa('M14 34V22Q14 4 32 4Q50 4 50 22V34','none','stroke-width="8"')+rr(4,34,56,46,'#ffc53d',8)+ci(32,53,6,D)+pa('M32 56V66','none','stroke-width="6"'))
pin=lambda x,y,k,b,on=1:g(x,y,k,(f'<circle cx="34" cy="34" r="38" fill="#ffe08a" stroke="#ff7a3d" stroke-width="5"/>' if on else '')+f'<g opacity="{1 if on else .35}">{b}</g>')
candy=pa('M12 34L-2 22V46ZM56 34L70 22V46Z','#ff8f8f')+ci(34,34,22,'#ff6b6b')+pa('M22 24Q34 34 22 46M36 13Q48 34 36 55','none','stroke-width="4"').replace(D,'#fff')
lolly=pa('M34 48V76','none','stroke-width="8"')+ci(34,28,24,'#9bd4f5')+pa('M34 28Q34 20 42 22Q50 28 42 38Q30 46 20 34Q14 18 30 10','none','stroke-width="4"').replace(D,'#fff')
choc=rr(10,6,48,56,'#8a5a34',6)+pa('M34 6V62M10 25H58M10 44H58','none','stroke-width="4"')
wag=lambda x,y,c,k=1:g(x,y,k,rr(0,0,66,40,c,8)+ci(16,44,9,'#fff')+ci(50,44,9,'#fff'))
bldg=lambda x,y,h:g(x,y,1,rr(0,0,58,h,'#9bb8e8',4)+''.join(rr(a,b,12,12,'#ffe08a',2) for a in(11,35) for b in range(12,h-24,23)))
house1=lambda x,y:g(x,y,1,pa('M2 28L36 2L70 28Z','#ff7a5c')+rr(10,28,52,30,'#ffedb5',2)+rr(29,38,15,20,'#c98a4e',2))
giraffe=lambda x,y,k=1:g(x,y,k,limb('M20 84V112M62 84V112','#f5c65a',8)+pa('M12 62Q12 54 22 54H52L58 14Q60 2 74 4L92 12Q96 20 88 22L74 24L72 80Q72 88 64 88H20Q12 88 12 78Z','#ffd966')+pa('M66 4V-6M76 5V-5','none','stroke-width="5"')+''.join(f'<circle cx="{a}" cy="{b}" r="{c}" fill="#c98a4e"/>' for a,b,c in((26,66,6),(44,74,7),(63,42,5),(60,62,6)))+f'<circle cx="76" cy="13" r="3.500" fill="{D}"/>')
road=lambda c,b,x=0,y=0,k=1:g(x,y,k,rr(49,62,10,48,'#c9d3df',2)+rr(8,2,92,70,c,14)+b)
W_=lambda d,c='#fff',w=9:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
uturn=W_('M72 58V34Q72 16 54 16Q36 16 36 34V48')+'<path d="M20 42L36 62L52 42Z" fill="#fff"/>'
goon=W_('M24 38H70')+'<path d="M64 20L90 38L64 56Z" fill="#fff"/>'
plusr=W_('M54 16V58M33 37H75')
magr='<circle cx="48" cy="32" r="16" fill="none" stroke="#fff" stroke-width="8"/>'+W_('M62 46L76 60')
xx=lambda x,y,k=1:g(x,y,k,W_('M0 0L40 40M40 0L0 40','#e5352b',8))
aim=ci(56,56,50,'#fff')+ci(56,56,34,'#ff8f8f')+ci(56,56,17,'#fff')+f'<circle cx="56" cy="56" r="7" fill="#e5352b"/>'+pa('M60 52L120 14','none','stroke-width="6"')+pa('M112 6L134 4L126 24Z','#ffc53d')
P.update({
'whto':tile([('what','w'),('to do','o')],27),'whsv':tile([('의문사','w'),('주어','s'),('동사','v')],23),
'whodid':tile([('who','s'),('동사','v')],27),'ifwh':tile([('if','w'),('whether','w')],25),
'thinkwho':s(face('think',x=0,y=6,k=.94)+bub(108,10,112,52,'#ffedb5','Who ...?',24),226,112),
'ingto':tile([('-ing','o'),('to ~','o')],28),
'backfwd':s(rr(4,30,84,46,'#dbe8ff',10)+tx(46,62,'한 일',25,D,'Jua')+rr(150,30,84,46,'#ffedb5',10)+tx(192,62,'할 일',25,D,'Jua')+pa('M112 53H98M126 53H140','none','stroke-width="6"')+pa('M104 40L88 53L104 66ZM134 40L150 53L134 66Z','#ff7a3d')+ci(119,53,6,D),238,104),
'preping':tile([('전치사','w'),('-ing','o')],25),
'carwash':s(g(4,40,1,pa('M4 34Q4 24 16 24H26L42 4H84L102 24Q124 24 126 40V54H4Z','#5b9bf0')+pa('M36 24L46 11H62V24ZM69 11H81L92 24H69Z','#dff1fb')+ci(32,56,12,'#fff')+ci(98,56,12,'#fff'))+''.join(ci(a,b,c,'#dff1fb') for a,b,c in((18,38,10),(38,18,7),(100,20,12),(128,44,8))),144,112),
'eqkids':s(kid(0,10,.86,'#5b9bf0')+pa('M94 50H122M94 66H122','none','stroke-width="7"')+kid(126,10,.86,'#ff9d5c','long'),216,114),
'times':tile([('× 2','c'),('× 3','c')],27),
'stairs':s(''.join(rr(6+i*36,82-i*22,32,26+i*22,c,4) for i,c in enumerate(('#dbe8ff','#b9d2fb','#8fb6f7','#5b9bf0')))+pa('M12 58L100 10','none','stroke-width="6"')+pa('M92 -2L118 -2L106 20Z','#ff7a3d',),154,114),
'peak':s(pa('M4 106L62 26L88 62L104 44L146 106Z','#8fb39a')+pa('M44 51L62 26L80 51L70 46L62 55L54 46Z','#fff')+pa('M62 26V2','none','stroke-width="5"')+pa('M62 2H88L80 11L88 20H62Z','#ff6b6b'),150,112),
'asap':s(run(0,16,.92)+arrow(86,62,20)+g(126,4,.9,inn('clock')),232,114),
'thatth':tile([('that','w'),('those','w')],26),
'as1':s(kid(0,8,.88,'#5b9bf0')+kid(100,8,.88,'#7fd0b8')+pa('M6 6H182','none','stroke-dasharray="3 9" stroke-width="4"'),190,116),
'as2':s(kid(0,40,.62,'#5b9bf0')+giraffe(74,8,.94),170,118),
'as3':s(house1(0,54)+bldg(92,2,110),156,116),
'oneit':tile([('one','o'),('it','o')],28),
'pick3':s(pin(4,20,.86,candy,0)+pin(76,20,.86,choc,0)+pin(150,20,.86,lolly,1),218,104),
'otherbk':s(tag(2,34,92,'other','#ffedb5',26,48)+g(108,4,.62,inn('book'))+g(134,44,.62,inn('book')),216,112),
'eachoth':s(kid(0,14,.84,'#5b9bf0')+pa('M94 46H130M130 72H94','none','stroke-width="6"')+pa('M124 34L142 46L124 58ZM100 60L82 72L100 84Z','#ff7a3d')+kid(138,14,.84,'#ff9d5c','long'),226,116),
'selfr':s(kid(0,10,.86,'#5b9bf0')+pa('M84 26Q130 14 130 54Q130 84 102 80','none','stroke-width="6"')+pa('M102 68L84 80L104 94Z','#ff7a3d')+tag(146,34,76,'self','#d3f2dd',26,48),226,114),
'pk1':s(pin(8,18,.96,candy,1)+pin(96,18,.96,lolly,0),172,104),'pk2':s(pin(8,18,.96,candy,0)+pin(96,18,.96,lolly,1),172,104),
't31':s(pin(6,24,.76,candy,1)+pin(74,24,.76,choc,0)+pin(140,24,.76,lolly,0),200,100),'t32':s(pin(6,24,.76,candy,0)+pin(74,24,.76,choc,1)+pin(140,24,.76,lolly,0),200,100),'t33':s(pin(6,24,.76,candy,0)+pin(74,24,.76,choc,0)+pin(140,24,.76,lolly,1),200,100),
'sf1':s(kid(0,10,.88,'#5b9bf0')+arrow(94,58,24)+kid(136,10,.88,'#7fd0b8',hair='#c98a4e'),228,116),
'sf2':s(kid(0,10,.88,'#5b9bf0')+arrow(94,58,20)+g(138,2,1,f'<ellipse cx="42" cy="48" rx="40" ry="46" fill="#dff1fb" stroke="#c98a4e" stroke-width="8"/><ellipse cx="42" cy="48" rx="44" ry="50" fill="none" {O}/><clipPath id="mir"><ellipse cx="42" cy="48" rx="36" ry="42"/></clipPath><g clip-path="url(#mir)">{kid(2,10,.8,"#5b9bf0")}</g>'+pa('M42 98V112M22 112H62','none','stroke-width="7"')),228,118),
'yetgo':s(g(0,0,.92,pa('M34 62Q8 62 10 40Q14 22 34 26Q42 2 68 8Q90 12 90 34Q114 34 114 50Q112 62 98 62Z','#c9d3df')+limb('M34 78L28 96M60 78L54 96M86 78L80 96','#56b7f0',4))+face('happy',x=112,y=2,k=.94),222,112),
'while2':s(rr(4,30,86,46,'#dbe8ff',10)+tx(47,62,'동안',26,D,'Jua')+rr(132,30,100,46,'#ffedb5',10)+tx(182,62,'반면에',26,D,'Jua')+tx(111,64,'?',34,'#ff7a3d'),238,104),
'sinceas':tile([('since','w'),('as','w')],27),'sorn':tile([('주어+동사','s'),('명사','o')],24),
'aim':s(aim,140,112),
'bothand':tile([('both','w'),('and','w')],27),'andor3':tile([('and','w'),('or','w')],28),
'st1':s(kid(0,14,.86,'#5b9bf0')+bub(84,6,104,50,'#eef1f6','bla bla',22)+xx(116,12,1.05),196,116),
'st2':s(run(0,16,.92)+pa('M96 30H124L142 48V72L124 90H96L78 72V48Z','#e5352b')+tx(110,68,'STOP',20,'#fff')+kid(150,14,.86,'#ff9d5c','long')+bub(218,4,62,42,'#ffedb5','Hi!',22),286,116),
'rm1':s(cal(2,8,.94,cals)+pa('M146 56H122','none','stroke-width="7"')+pa('M128 40L106 56L128 72Z','#ff7a3d')+lock(154,16,1.02),222,114),
'rm2':s(kid(0,12,.86,'#ff9d5c','long')+arrow(92,60,28)+lock(148,16,1.02),216,114),
'so1':s(g(0,14,.86,inn('book'))+arrow(98,60,18)+g(134,2,.94,aim),266,112),
'so2':s(face('relax','#ffd27a')+zzz(112,64),172,112),
'cj1':s(wag(4,36,'#dbe8ff')+wag(112,36,'#ffd0c4')+limb('M72 60H110','#ffc53d',7)+ci(91,60,9,'#ffc53d'),182,104),
'cj2':s(wag(4,36,'#dbe8ff',.92)+road('#5b9bf0',goon,68,6,.84)+wag(162,36,'#ffd0c4',.92),228,104),
'way4':s(rr(56,0,9,112,'#c98a4e',2)+pa('M16 6H98L112 21L98 36H16Z','#7fd0b8')+pa('M106 42H24L10 57L24 72H106Z','#ffc53d')+pa('M16 78H92L104 90L92 102H16Z','#9bd4f5'),122,114),
'sgv':s(road('#e5684a',uturn),108,114),'sgs':s(road('#2a7ad1',goon),108,114),'sgo':s(road('#3f9e58',plusr),108,114),'sgc':s(road('#d9942a',magr),108,114),
'cover3':s(rr(4,36,66,44,'#dbe8ff',9)+tx(37,67,'앞',27,D,'Jua')+rr(84,30,72,56,'#fff',9,'stroke-dasharray="8 7"')+tx(120,70,'?',36,'#ff7a3d')+rr(170,36,66,44,'#ffd0c4',9)+tx(203,67,'뒤',27,D,'Jua'),240,110),
})
CARD.update({'stop2':['st1','st2'],'remember':['rm1','rm2'],'asas':['as1','as2','as3'],'two2':['pk1','pk2'],'three3':['t31','t32','t33'],'selfie':['sf1','sf2'],'sothat':['so1','so2'],'sign':['cj1','cj2'],'signs5':['sgv','sgs','sgo','sgc']})
SPOT.update({33:{'의문사 + to':'whto','간접의문문: 의문사가 있을':'whsv','의문사가 주어':'whodid','간접의문문: 의문사가 없을':'ifwh','do you':'thinkwho'},
34:{'동사가':'ingto','둘 다':'backfwd','자리로':'preping','need':'carwash'},
35:{'as ~ as':'eqkids','몇 배':'times','the 비교급':'stairs','최상급':'peak','그 밖의':'asap','짝 맞추기':'thatth'},
36:{'one과':'oneit','another':'pick3','명사와':'otherbk','각각':'eachoth','재귀':'selfr'},
37:{'비록':'yetgo','while':'while2','since와':'sinceas','접속사와':'sorn','so that':'aim','짝으로':'bothand','명령문과':'andor3'},
38:{'접속사와':'cj2','방향':'way4','반대로':'sgv','결과로':'sgs','하나 더':'sgo','빈칸에':'cover3'}})
# 39~44단원
def shut(k):
    import re
    t=re.sub(r'<circle cx="(40|60)" cy="54"[^>]*/>',lambda m:f'<path d="M{int(m[1])-6} 53Q{m[1]} 60 {int(m[1])+6} 53" fill="none" stroke="{D}" stroke-width="4" stroke-linecap="round"/>',k);assert t!=k;return t
doc=lambda x,y,k:g(x,y,k,kid(0,0,1,'#fff')+pa('M50 92V108M42 100H58','none','stroke-width="6"').replace(D,'#e5352b'))
dash='stroke-dasharray="8 7"'
tick=lambda x,y,k=1:g(x,y,k,W_('M0 14L12 26L34 0','#0c8f6f',8))
def wt(noun,full):
    return s((rr(4,34,58,46,'#ffedb5')+tx(33,65,'명사',22,D,'Jua') if noun else rr(4,34,58,46,'#fff',8,dash)+xx(20,44,.65))+pa('M62 58H80','none','stroke-width="6"')+rr(80,34,40,46,'#d3f2dd')+pa('M120 58H138','none','stroke-width="6"')+(rr(138,34,76,46,'#ffd0c4')+tick(160,45) if full else rr(138,34,40,46,'#ffd0c4')+rr(182,34,34,46,'#fff',8,dash)+tx(199,67,'?',28,'#ff7a3d')),220,96)
crown=lambda x,y,k=1:g(x,y,k,pa('M0 26L-3 4L12 14L24 -2L36 14L51 4L48 26Z','#ffc53d'))
eggs=''.join(f'<ellipse cx="{22+i%3*40}" cy="{26+i//3*50}" rx="15" ry="19" fill="{"#ffb84d" if i in(1,5) else "#fff"}" {O}/>' for i in range(6))
new3={
'jjd':s(tag(0,24,58,'접','#fff',30,52)+W_('M6 82L52 18','#e5352b',7)+tag(68,24,58,'주','#dbe8ff',30,52)+W_('M74 82L120 18','#e5352b',7)+arrow(136,50,16)+tag(178,24,86,'-ing','#ffd0c4',30,52),268,100),
'findc':s(g(0,2,.92,inn('magn'))+bub(108,14,116,50,'#ffedb5','왜? 언제?',22),228,112),
'noting':tile([('not','w'),('-ing','v')],28),'whileing':tile([('while','w'),('-ing','v')],27),
'owner':s(kid(0,20,.8,'#5b9bf0')+crown(17,6,.95)+pa('M118 62H96','none','stroke-width="7"')+pa('M102 46L82 62L102 78Z','#ff7a3d')+tag(124,38,82,'-ing','#ffd0c4',28,50),210,116),
'ingcomma':tile([('-ing','v'),(',','c'),('주어','s')],26),
'seenby':s(eyes(6,34,.8)+arrow(124,58,18)+g(158,22,1,pa('M6 62Q14 24 40 26Q50 10 66 28Q88 28 94 62Z','#7fcf8a')+limb('M48 36V8','#c98a4e',5)+pa('M48 10Q28 -4 20 12Q36 8 48 12Q62 -2 76 12Q62 8 48 12Z','#4dae52')+pa('M-4 66Q12 58 26 66T56 66T86 66T104 66','none','stroke-width="5"').replace(D,'#2a7ad1')),266,104),
'earlier':s(tag(0,26,84,'먼저','#ffedb5',28,52)+arrow(96,52,26)+tag(144,26,84,'나중','#dbe8ff',28,52),232,96),
'itwe':tile([('It','s'),('≠','w'),('we','s')],28),
'franks':s(face('wink',x=0,y=6,k=.94)+bub(108,8,120,52,'#ffedb5','솔직히…',24),232,112),
'bgphoto':P['photo'],
'wp1':s(shut(kid(10,4,.94,'#5b9bf0')),114,116),'wp2':s(kid(0,4,.94,'#ff9d5c','long')+dog(104,36,.76,'#d9a066'),184,116),
'whatis':tile([('what','o'),('~것','o')],28),
'twoask':s(tag(0,28,74,'앞?','#ffedb5',28,52)+rr(86,34,44,40,'#d3f2dd',9)+tag(142,28,74,'뒤?','#ffd0c4',28,52),220,100),
'socall':s(kid(0,8,.88,'#7fd0b8')+bub(88,8,108,50,'#ffedb5','이른바…',23),200,114),
'only1':s(g(0,8,.86,inn('trophy'))+tag(108,34,92,'only','#ffedb5',27,50),204,112),
'commaw':tile([(',','c'),('which','o')],28),
'four4':s(cal(0,12,.8,dots)+house1(88,30)+g(172,20,1,ci(34,38,34,'#ffedb5')+tx(34,54,'왜?',28,D,'Jua')),246,102),
'fight':s(tag(0,28,116,'the way','#fff',25,50)+xx(124,34,.95)+tag(172,28,72,'how','#fff',25,50),248,100),
'eqin':tile([('where','w'),('=','c'),('in which','w')],23),
'whwh2':tile([('which','o'),('where','w')],27),
'drop1':s(rr(0,28,128,50,'#fff',11,dash)+tx(64,62,'the place',22,'#9aa5b8')+tag(140,28,96,'where','#fff',25,50),240,100),
'commwh':tile([(',','c'),('where','w')],28),
'unseen':s(face('think',x=0,y=6,k=.94)+rr(112,24,104,58,'#ffedb5',12,dash)+tx(164,63,'상황',28,D,'Jua'),220,112),
'commrel':tile([(',','c'),('who','s')],29),
'mvprep':s(tag(20,48,100,'which','#d3f2dd',26,48)+tag(150,48,56,'in','#fff',26,48)+pa('M178 42Q168 8 92 14Q30 16 18 34','none','stroke-width="6"')+pa('M4 26L14 48L34 36Z','#ff7a3d'),210,104),
'gapfull':s(tag(0,28,60,'앞','#ffd0c4',25,48)+rr(64,28,42,48,'#fff',10,dash)+tx(85,63,'?',28,'#ff7a3d')+pa('M124 20V88','none','stroke-width="4" stroke-dasharray="3 9"')+tag(140,28,100,'','#ffd0c4',25,48)+tick(172,39),244,100),
'retn':s(tag(0,50,82,'명사','#ffedb5',26,46)+tag(100,50,56,'in','#fff',26,46)+rr(162,50,58,46,'#fff',11,dash)+pa('M40 44Q50 10 116 12Q184 12 190 30','none','stroke-width="6"')+pa('M176 26L192 48L206 24Z','#ff7a3d'),224,102),
'someof':s(eggs,126,104),
'cm1':s(doc(0,0,.86)+doc(76,0,.86)+kid(158,30,.6,'#ffb84d'),222,106),'cm2':s(doc(0,0,.86)+doc(80,0,.86),168,106),
'ev1':s(kid(4,4,.92,'#5b9bf0'),100,114),'ev2':s(door(0,8)+kid(60,30,.72,'#5b9bf0')+kid(118,30,.72,'#ff9d5c','long')+kid(176,30,.72,'#7fd0b8',hair='#c98a4e'),252,118),
'even2':tile([('~든지','o'),('~더라도','w')],24),
'whoev':tile([('who','s'),('ever','c')],29),
'ownc':tile([('to','w'),('whoever','s'),('동사','v')],23),
'anyw':s(g(0,2,.94,inn('map'))+g(118,10,.9,ci(44,44,42,'#fff')+pa('M44 6V14M44 74V82M6 44H14M74 44H82','none','stroke-width="5"')+pa('M56 32L36 38L32 56L52 50Z','#ff7a3d')),204,112),
'howhard':tile([('however','w'),('hard','c')],25),
}
for _k in new3:assert _k not in P,_k
P.update(new3)
P.update({'wt1':wt(0,0),'wt2':wt(1,0),'wt3':wt(0,1)})
CARD.update({'withp':['wp1','wp2'],'whatthat':['wt1','wt2','wt3'],'comma':['cm1','cm2'],'ever':['ev1','ev2']})
SPOT.update({39:{'만드는':'jjd','뜻은':'findc',"'~하지":'noting','접속사를':'whileing','큰 줄기':'owner','-ing로':'ingcomma'},
40:{'당하는':'seenby','더 앞선':'earlier','주어가':'itwe','통째로':'franks','with +':'bgphoto'},
41:{'what =':'whatis','두 가지':'twoask','what을':'socall','that을':'only1','쉼표가':'commaw'},
42:{'관계부사 네':'four4','the way':'fight','관계부사 =':'eqin','where와':'whwh2','하나를':'drop1','쉼표':'commwh','눈에':'unseen'},
43:{'쉼표':'commrel','전치사는':'mvprep','뒤 문장':'gapfull','어떤':'retn','그중':'someof'},
44:{'두 가지':'even2','whoever,':'whoev','앞의':'ownc','whenever,':'anyw','however의':'howhard','뒤 문장':'gapfull'}})
# 45~50단원
gray='#eef1f6'
cloudy=lambda x,y,b,k=1,c='#fff3cf':g(x,y,k,pa('M30 88Q2 86 6 60Q-2 36 24 30Q34 4 66 10Q98 -4 116 22Q144 24 140 52Q146 84 112 86Z',c)+b)+g(x,y,k,ci(18,100,7,c)+ci(6,114,4,c))
rainy=lambda x,y,k=1:g(x,y,k,pa('M34 62Q8 62 10 40Q14 22 34 26Q42 2 68 8Q90 12 90 34Q114 34 114 50Q112 62 98 62Z','#c9d3df')+limb('M34 78L28 96M60 78L54 96M86 78L80 96','#56b7f0',4))
rew=lambda x,y,k=1:g(x,y,k,pa('M30 0L4 20L30 40ZM58 0L32 20L58 40Z','#ff7a3d'))
puddle=lambda x,y,k=1:g(x,y,k,f'<ellipse cx="60" cy="24" rx="58" ry="20" fill="#8fd0f5" {O}/>'+pa('M26 22Q36 14 46 22M66 30Q76 22 88 30','none','stroke-width="4"').replace(D,'#fff'))
seat=lambda x,y,k=1:g(x,y,k,pa('M8 0H22V60H8Z','#c98a4e')+pa('M8 56H76V70H8Z','#ffb84d')+pa('M12 70V108M72 70V108','none','stroke-width="8"'))
wings=pa('M34 74Q-6 66 0 24Q14 34 24 36Q22 44 38 56ZM86 74Q126 66 120 24Q106 34 96 36Q98 44 82 56Z','#fff')
paper0=g(0,0,1,rr(0,0,64,80,'#fff',5)+tx(32,48,'20',34,'#e5352b')+pa('M12 58H52M12 68H42','none','stroke-width="4"').replace(D,'#b9c3d3'))
tv=pa('M34 0L48 16L62 0','none','stroke-width="5"')+rr(0,16,98,68,'#7f8aa3',9)+rr(9,25,80,50,'#dff1fb',5)+pa('M40 36L62 50L40 64Z','#ff7a3d')+pa('M22 84V94M76 84V94','none','stroke-width="7"')
flip=lambda x,y:pa(f'M{x} {y}H{x+34}M{x+34} {y+22}H{x}','none','stroke-width="6"')+pa(f'M{x+28} {y-12}L{x+46} {y}L{x+28} {y+12}ZM{x+6} {y+10}L{x-12} {y+22}L{x+6} {y+34}Z','#ff7a3d')
two=lambda a,b,wa,wb,ca,cb,m,za=26,zb=26:s(tag(0,28,wa,a,ca,za,52)+m+tag(wa+62,28,wb,b,cb,zb,52),wa+wb+64,106)
new4={
# 45
'hooks':tile([('that','w'),('whether','w'),('who','w')],24),
'seat3':tile([('주어','s'),('목적어','o'),('보어','c')],25),
'factis':s(tag(0,28,94,'the fact','#fff',22,48)+pa('M100 44H122M100 58H122','none','stroke-width="6"')+tag(130,28,112,'that ~','#fff',26,48,dash),246,100),
'ifpick':s(tag(0,28,56,'if','#fff',27,50)+xx(42,12,.6)+tag(76,28,130,'whether','#fff',26,50)+tick(196,14,.9),232,100),
'cloak':s(tag(0,28,102,'should','#f4f5f8',24,50,dash).replace('stroke="#26304a"','stroke="#9aa5b8"')+arrow(112,53,12)+tag(152,28,84,'원형','#ffd0c4',27,50),240,100),
# 46
'hadpp':tile([('had','v'),('p.p.','v')],29),
'ord12':s(ci(34,54,30,'#ffd0c4')+tx(34,65,'1',32)+arrow(76,54,26)+ci(156,54,30,'#dbe8ff')+tx(156,65,'2',32),192,104),
'upto':s(pa('M8 62H196','none','stroke-width="6"')+limb('M30 62H126','#ff9d5c',9)+ci(126,62,11,'#e5352b')+tx(126,38,'그때',25,D,'Jua')+tx(188,38,'지금',25,'#8b979b','Jua')+ci(188,62,8,'#fff'),216,100),
'befaft':tile([('before','w'),('after','w')],25),
'hadbeen':tile([('had been','v'),('-ing','v')],25),
'willhave':tile([('will have','v'),('p.p.','v')],25),
'od1':s(kid(0,14,.84,'#5b9bf0')+bub(74,0,58,42,'#ffedb5','Hi!',22)+run(136,16,.92),232,114),
'od2':s(kid(0,14,.84,'#5b9bf0')+tx(100,36,'?',36,'#ff7a3d')+seat(122,6,.94)+pa('M206 56h22M212 74h26M206 92h18','none','stroke-dasharray="1 0" stroke-width="5"').replace(D,'#9aa5b8'),242,114),
# 47
'twoheroes':s(kid(0,24,.78,'#5b9bf0')+crown(16,10,.95)+g(108,30,.72,inn('book'))+crown(132,8,.95),206,112),
'staysc':tile([('be p.p.','v'),('보어','c')],26),
'toout':s(tag(0,40,86,'made','#ffd0c4',25,48)+tag(148,40,86,'clean','#ffedb5',25,48)+g(92,2,1,rr(0,0,50,46,'#ffc53d',11)+tx(25,32,'to',27))+pa('M117 52V84','none','stroke-width="6"')+pa('M103 74L117 94L131 74Z','#ff7a3d'),238,104),
'chunk':tile([('take care of','v')],26),
'notby':s(tag(0,28,58,'by','#fff',26,50)+xx(42,12,.6)+tag(78,28,58,'in','#fff',26,50)+tag(146,28,84,'with','#fff',26,50),234,100),
'say2':s(kid(0,20,.8,'#7fd0b8')+kid(76,20,.8,'#ff9d5c','long')+bub(150,6,96,48,'#ffedb5','~래!',25),248,114),
# 48
'ib1':s(rainy(10,0,.96)+g(120,6,.92,inn('umbrella')),232,112),
'ib2':s(g(8,0,.96,wings+kid(12,6,.96,'#5b9bf0'))+heart(136,16,.5)+tx(154,86,'♪',34,'#ff7a3d'),176,114),
'realim':two('진짜','상상',82,82,'#dbe8ff','#ffedb5',pa('M113 20V88','none','stroke-dasharray="3 9" stroke-width="4"')),
'pastwould':tile([('과거형','v'),('would','v')],25),
'flipr':two('상상','사실',82,82,'#ffedb5','#dbe8ff',flip(96,42)),
'wereto':tile([('were to','v'),('should','v')],24),
'backone':s(cal(100,4,.92,dots)+rew(20,38,1.05),204,104),
# 49
'tn1':s(cloudy(0,2,g(36,10,.72,inn('clock'))),150,122),
'tn2':s(rew(0,40,1)+cloudy(68,2,g(36,10,.72,inn('clock')),1,gray),218,122),
'havehave':tile([('had p.p.','v'),('have p.p.','v')],23),
'mixt':two('그때','지금',82,82,'#eef1f6','#ffedb5',arrow(92,54,22)),
'wishs':s(face('sad',x=0,y=6,k=.94)+cloudy(108,2,g(40,12,.6,inn('star')),.94),244,118),
'af1':s(kid(0,14,.9,'#5b9bf0')+crown(112,44,1.15)+xx(118,34,1.0),184,116),
'af2':s(kid(0,14,.9,'#5b9bf0')+cloudy(96,4,kid(38,20,.62,'#5b9bf0')+crown(51,8,.72),1),244,122),
'asifs':tile([('as if','w'),('과거형','v')],26),
'without':s(tag(0,28,128,'Without','#fff',25,50)+rr(140,26,64,54,'#fff',11,dash)+tx(172,66,'?',32,'#ff7a3d'),208,100),
'swapif':s(tag(0,46,54,'if','#f4f5f8',25,48,dash)+tag(66,46,54,'I','#dbe8ff',26,48)+tag(132,46,86,'were','#ffd0c4',25,48)+pa('M176 40Q150 6 60 14Q34 18 30 26','none','stroke-width="6"')+pa('M14 22L30 44L46 22Z','#ff7a3d'),222,102),
'hurry':s(g(0,2,.94,inn('clock'))+run(108,14,.94),212,112),
# 50
'wt_1':s(puddle(0,74,1.1)+eyes(4,8,.86),142,122),
'wt_2':s(face('think',x=0,y=14,k=.9)+cloudy(100,2,g(26,12,.76,inn('raining')) if 0 else rainy(28,12,.72),1),244,122),
'gaugem':s(tag(0,28,94,'must','#ffd0c4',26,50)+tag(104,28,104,'have p.p.','#ffd0c4',19,50),212,100),
'regret':s(face('sad',x=0,y=6,k=.94)+bub(108,8,112,52,'#ffedb5','~할걸…',24),224,112),
'threeh':tile([('had to','v'),('should','v'),('must','v')],21),
'rather':tile([('would rather','v'),('than','w')],23),
'sh1':s(g(0,14,1,tv)+face('happy',x=110,y=8,k=.92),212,112),
'sh2':s(face('sad',x=0,y=8,k=.94)+g(122,20,1,paper0,8),202,116),
}
for _k in new4:assert _k not in P,_k
P.update(new4)
CARD.update({'order2':['od1','od2'],'ifbird':['ib1','ib2'],'tense2':['tn1','tn2'],'asif':['af1','af2'],'wet':['wt_1','wt_2'],'shouldhave':['sh1','sh2']})
SPOT.update({45:{'고리 네':'hooks','that 덩어리가':'seat3','명사를 풀어':'factis','if와':'ifpick','의문사 덩어리':'whsv','주장하고':'cloak'},
46:{'먼저 일어난':'hadpp','차례가':'ord12','과거의 어느':'upto','before':'befaft','계속':'hadbeen','앞으로의':'willhave'},
47:{'목적어가 둘':'twoheroes','목적어를 설명':'staysc','make와':'toout','동사구는':'chunk','by가':'notby','사람들이':'say2'},
48:{'있을 수':'realim','만드는':'pastwould','상상 뒤에':'flipr','만약 정말':'wereto','다음 단원':'backone'},
49:{'그때와':'havehave','섞인':'mixt','I wish':'wishs','as if':'asifs','Without':'without','if가':'swapif',"It's time":'hurry'},
50:{'지난 일을':'gaugem','하지 않아서':'regret','셋을':'threeh','조동사가':'rather'}})
# 51~55단원
rain0=lambda x,y,k=1:g(x,y,k,pa('M34 62Q8 62 10 40Q14 22 34 26Q42 2 68 8Q90 12 90 34Q114 34 114 50Q112 62 98 62Z','#c9d3df')+limb('M34 78L28 96M60 78L54 96M86 78L80 96','#56b7f0',4))
globe=lambda x,y,k=1:g(x,y,k,ci(48,48,44,'#8fd0f5')+pa('M22 22Q40 14 46 28Q42 42 30 44Q20 50 12 40Q12 30 22 22ZM56 46Q74 40 84 52Q82 74 64 80Q52 70 56 46Z','#5fbf6a'))
carr=lambda x,y,k,c:g(x,y,k,pa('M4 34Q4 24 16 24H26L42 4H84L102 24Q124 24 126 40V54H4Z',c)+pa('M36 24L46 11H62V24ZM69 11H81L92 24H69Z','#dff1fb')+ci(32,56,12,'#fff')+ci(98,56,12,'#fff'))
new5={
# 51
'downst':s(''.join(rr(8+i*48,30+i*24,46,78-i*24,c,4) for i,c in enumerate(('#8fb6f7','#b9d2fb','#dbe8ff')))+pa('M34 14H92Q128 16 134 52','none','stroke-width="6"')+pa('M116 46L137 70L152 42Z','#ff7a3d'),162,112),
'stayg':s(globe(0,8,1.0)+tag(108,30,86,'is','#ffd0c4',30,54),200,112),
'saytell':two('say','tell',72,72,'#ffd0c4','#ffd0c4',arrow(82,54,22)),
'askif':tile([('ask','v'),('if','w'),('where','w')],24),
'toldto':tile([('told','v'),('사람','o'),('to ~','c')],24),
'sp1':s(kid(0,14,.86,'#5b9bf0')+bub(84,8,96,52,'#ffedb5','I am',27),184,114),
'sp2':s(kid(0,14,.86,'#ff9d5c','long')+bub(82,4,108,52,'#ffedb5','he was',25)+g(196,16,.82,kid(0,0,1,'#7fd0b8',hair='#c98a4e')),282,114),
# 52
'fortag':tile([('for him','w'),('to ~','o')],25),
'tohave':tile([('to have','v'),('p.p.','v')],26),
'beingpp':tile([('being','v'),('p.p.','v')],27),
'notto':tile([('not','w'),('to ~','o')],28),
'toonly':s(tag(0,28,58,'to','#d3f2dd',28,52)+rr(68,28,92,52,'#fff',11,dash)+tx(114,64,'…',30,'#9aa5b8'),164,100),
'keepfrom':tile([('keep','v'),('from','w'),('-ing','o')],23),
'nf1':s(kid(4,6,.92,'#5b9bf0')+tx(116,66,'?',54,'#ff7a3d'),140,114),
'nf2':s(rew(0,40,.95)+g(66,2,.92,inn('clock')),178,114),
'nf3':s(aim,140,112),
# 53
'doors2':s(door(4,8)+tick(16,2,.9).replace('#0c8f6f','#0c8f6f')+g(100,8,1,rr(0,0,58,96,'#c99b6a',3)+rr(7,7,44,89,'#ff9d5c',2)+f'<circle cx="42" cy="54" r="4" fill="{D}"/>')+xx(134,0,.7),172,116),
'nowill':s(tag(0,28,82,'will','#fff',27,50)+xx(68,12,.62)+arrow(104,53,14)+tag(148,28,92,'현재형','#ffd0c4',24,50),244,100),
'moment':s(g(0,0,.94,inn('clock'))+tag(116,34,66,'!','#ffedb5',34,54),188,112),
'nowthat':tile([('now that','w'),('in that','w')],23),
'ic1':s(rain0(0,4,.9)+arrow(110,56,16)+g(150,4,.88,inn('umbrella')),256,112),
'ic2':s(g(0,4,.88,inn('umbrella'))+arrow(108,56,16)+g(148,0,1,f'<g opacity=".55">{rain0(0,4,.9)}</g>'+tx(54,48,'?',36,'#ff7a3d')),256,112),
# 54
'paren':s(tag(0,28,56,'주어','#dbe8ff',22,50)+tx(76,66,'(',42,'#ff7a3d')+rr(88,30,58,46,'#fff',10,dash)+tx(158,66,')',42,'#ff7a3d')+tag(176,28,56,'동사','#ffd0c4',22,50),236,100),
'one1':s(kid(4,8,.88,'#5b9bf0')+tag(108,34,92,'is','#ffd0c4',30,52),206,112),
'many3':s(kid(0,30,.66,'#5b9bf0')+kid(56,30,.66,'#ff9d5c','long')+kid(112,30,.66,'#7fd0b8',hair='#c98a4e')+tag(186,40,72,'are','#ffd0c4',27,50),262,112),
'ofback':s(tag(0,40,84,'most','#fff',26,48)+tag(92,40,52,'of','#fff',26,48)+tag(152,40,78,'명사','#dbe8ff',25,48)+pa('M46 32Q90 -4 176 14','none','stroke-width="6"')+pa('M166 0L196 24L160 28Z','#ff7a3d'),234,96),
'nearb':tile([('A','w'),('or','w'),('B','s'),('동사','v')],25),
'invsv':tile([('장소','w'),('동사','v'),('주어','s')],25),
'whoverb2':s(tag(0,40,82,'명사들','#dbe8ff',23,48)+tag(90,40,62,'who','#fff',24,48)+tag(160,40,70,'동사','#ffd0c4',24,48)+pa('M194 32Q120 -6 56 22','none','stroke-width="6"')+pa('M62 6L36 32L70 34Z','#ff7a3d'),234,96),
'nu1':s(rr(6,18,128,84,'#fff',12)+tx(70,76,'128',46,'#e2540f'),140,112),
'nu2':s(carr(0,54,.66,'#5b9bf0')+carr(66,4,.66,'#ff8f8f')+carr(128,54,.66,'#ffc53d'),216,104),
# 55
'spotl':s(pa('M22 6L58 20L46 48L10 34Z','#7f8aa3')+'<path d="M58 22L190 30V112H96L46 48Z" fill="#fff0b8"/>'+kid(104,14,.88,'#5b9bf0'),200,116),
'dothe':tile([('do','v'),('the very','w')],26),
'negf':tile([('Never','w'),('have','v'),('I','s')],25),
'dropsb':s(tag(0,28,88,'When','#fff',25,50)+rr(96,28,82,50,'#fff',11,dash)+tx(137,62,'I was',23,'#9aa5b8')+tag(186,28,92,'young','#ffedb5',24,50),282,100),
'appo':s(tag(0,28,84,'Seoul','#fff',24,50)+pa('M90 46H112M90 60H112','none','stroke-width="6"')+tag(118,28,110,'수도','#fff',24,50,dash),232,100),
}
for _k in new5:assert _k not in P,_k
P.update(new5)
CARD.update({'speech':['sp1','sp2'],'nonf':['nf1','nf2','nf3'],'incase':['ic1','ic2'],'numof':['nu1','nu2']})
SPOT.update({51:{'시제 일치':'downst','따라 내려가지':'stayg','말 옮기기 1':'saytell','말 옮기기 2':'askif','말 옮기기 3':'toldto'},
52:{'누가 하는지':'fortag','더 앞선':'tohave','당하는':'beingpp','부정은':'notto','to만':'toonly','준동사가 든':'keepfrom'},
53:{'조건을 나타내는':'doors2','조건과 때':'nowill','목적':'aim','때를 나타내는':'moment','양보':'yetgo','까닭':'nowthat'},
54:{'괄호로':'paren','하나로':'one1','여럿으로':'many3','of 뒤를':'ofback','짝 접속사':'nearb','자리가':'invsv','관계대명사 뒤':'whoverb2'},
55:{'힘주기 1':'spotl','힘주는 문장과':'puzzle','힘주기 2':'dothe','뒤집기 1':'negf','뒤집기 2':'invsv','빼기':'dropsb','끼어든':'appo'}})
# 56~61단원
loco=lambda x,y,k=1,e='':g(x,y,k,rr(2,22,42,46,'#ff8f8f' if not e else '#fff',5,e)+rr(44,36,44,32,'#ff8f8f' if not e else '#fff',5,e)+rr(62,18,14,18,'#c9d3df',2,e)+rr(12,30,22,16,'#dff1fb',2)+ci(20,74,10,'#fff')+ci(66,74,10,'#fff'))
link=lambda x,y:g(x,y,1,f'<rect x="0" y="0" width="28" height="16" rx="8" fill="none" stroke="#ff7a3d" stroke-width="6"/><rect x="18" y="0" width="28" height="16" rx="8" fill="none" stroke="{D}" stroke-width="6"/>')
hop=lambda a,b,y=26:pa(f'M{a} {y}Q{(a+b)/2} {y-34} {b} {y-10}','none','stroke-width="6"')+(pa(f'M{b-2} {y-24}L{b+18} {y+2}L{b-14} {y}Z','#ff7a3d') if b>a else pa(f'M{b+2} {y-24}L{b-18} {y+2}L{b+14} {y}Z','#ff7a3d'))
new6={
# 56
'fakeeng':s(loco(0,20,.95)+tick(66,2,.8)+loco(112,20,.95,dash)+xx(178,2,.6),212,108),
'eqplus':tile([('엔진','v'),('=','w'),('고리+1','w')],24),
'slash':s(tag(0,28,70,'I met','#ffd0c4',23,50)+limb('M86 88L100 18','#ff7a3d',7)+tag(114,28,96,'in the …','#fff',23,50,dash),214,104),
'eyefwd':s(eyes(0,26,.86)+arrow(130,52,42),198,104),
'five':s(''.join(g(i*40,0,1,rr(2,84-i*15,38,28+i*15,c,4)+tx(21,76-i*15,str(i+1),21,'#e2540f')) for i,c in enumerate(('#dbe8ff','#b9d2fb','#8fb6f7','#b9d2fb','#dbe8ff'))),204,116),
'fm1':s(loco(4,14),98,102),'fm2':s(loco(4,14)+link(94,58)+loco(142,14),236,102),'fm3':s(loco(4,14)+link(94,58)+loco(142,14)+link(232,58)+loco(280,14),374,102),
# 57
'two57':s(tag(0,6,70,'명사','#dbe8ff',24,44)+tag(76,6,84,'…','#fff',26,44,dash)+tag(0,60,160,'What ~','#dbe8ff',25,44),164,110),
'nounmod':s(tag(0,40,74,'명사','#dbe8ff',25,50)+tag(84,40,104,'꾸미는 말','#fff',22,50,dash)+hop(136,56,34),192,96),
'lump1':s(tag(0,30,118,'What ~','#dbe8ff',27,52)+limb('M132 92L146 16','#ff7a3d',7)+tag(160,30,58,'is','#ffd0c4',27,52),222,106),
'ingfork':way('~ is','~ ,'),
'ap1':s(pa('M50 104Q14 62 14 40A36 36 0 0 1 86 40Q86 62 50 104Z','#ff8f8f')+ci(50,40,14,'#fff'),100,110),
'ap2':s(tag(0,30,64,'to','#ffedb5',29,54)+arrow(78,57,40),150,112),
'ap3':s(run(4,8,1),112,112),
# 58
'preview':s(tag(0,28,82,'asked','#ffd0c4',24,50)+arrow(96,53,16)+tag(140,28,58,'?','#d3f2dd',30,50,dash),202,104),
'hidthat':s(tag(0,40,92,'think','#ffd0c4',26,50)+tag(102,40,76,'that','#fff',26,50,dash).replace(f'fill="{D}">that','fill="#9aa5b8">that')+g(142,0,.62,inn('lens')),214,108),
'telld':tile([('told','v'),('사람','o'),('why ~','o')],24),
'eqthat':tile([('주어','s'),('=','w'),('that ~','c')],24),
'nest':s(rr(4,8,204,98,'#d3f2dd',12)+tx(36,66,'that',25)+tag(66,32,58,'주어','#dbe8ff',20,50)+tag(132,32,64,'동사','#ffd0c4',20,50),212,114),
# 59
'nextdoor':s(tag(0,40,66,'명사','#dbe8ff',23,48)+tag(74,40,66,'명사','#dbe8ff',23,48)+tag(148,40,66,'who','#fff',25,48,dash)+hop(178,120,34),218,94),
'bothside':s(tag(0,40,52,'…','#fff',26,48,dash)+tag(78,40,72,'명사','#dbe8ff',25,48)+tag(176,40,52,'…','#fff',26,48,dash)+hop(26,88,34)+hop(202,140,34),232,94),
'tail2':s(tag(0,40,46,'A','#dbe8ff',26,48)+tag(52,40,62,'who','#fff',23,48,dash)+tag(120,40,46,'B','#dbe8ff',26,48)+tag(172,40,82,'which','#fff',23,48,dash)+hop(80,42,34)+hop(210,162,34),258,94),
'ithinkp':s(tag(0,28,66,'who','#fff',25,50)+tx(82,66,'(',42,'#ff7a3d')+tag(92,28,88,'I think','#fff',23,50,dash)+tx(190,66,')',42,'#ff7a3d')+tag(202,28,46,'is','#ffd0c4',25,50),252,100),
'askq':tile([('언제','w'),('어디','w'),('왜','w')],25),
'onionp':s(pa('M60 14Q58 2 48 0M60 14Q64 2 74 2','none','stroke-width="6"')+pa('M60 12Q74 26 92 38Q112 54 106 78Q98 106 60 106Q22 106 14 78Q8 54 28 38Q46 26 60 12Z','#ffc98f')+pa('M60 28Q88 50 84 74Q80 96 60 96Q40 96 36 74Q32 50 60 28Z','#fff0dc')+pa('M60 50Q72 62 70 74Q68 84 60 84Q52 84 50 74Q48 62 60 50Z','#fff'),120,112),
# 60
'handle':s(tx(14,82,',',64,'#ff7a3d')+tag(32,30,120,'끼어든 말','#fff',23,50,dash)+tx(170,82,',',64,'#ff7a3d'),184,104),
'comma3':s(tag(0,28,62,', ,','#ffedb5',34,52)+tag(72,28,82,'A, B','#fff',26,52)+tag(164,28,64,'~ ,','#fff',28,52),232,106),
'dashcol':tile([('—','w'),(':','w'),(';','w')],32),
'howfront':s(tag(0,44,62,'…','#fff',26,48,dash)+tag(72,44,112,'however','#fff',24,48)+hop(128,42,38),188,98),
'liftagr':s(tag(0,56,86,'My sis.','#dbe8ff',22,46).replace('My sis.','주어')+tag(150,56,64,'is','#ffd0c4',26,46)+tag(54,2,128,'with friends','#fff',19,38,dash)+pa('M94 80H142','none','stroke-dasharray="3 10" stroke-width="5"'),218,108),
# 61
'balance':s(pa('M100 20V92M70 98H130M34 30H166','none','stroke-width="7"')+ci(100,18,8,'#ff7a3d')+pa('M34 30L14 62M34 30L54 62M166 30L146 62M166 30L186 62','none','stroke-width="4"')+pa('M6 62H62Q56 82 34 82Q12 82 6 62ZM138 62H194Q188 82 166 82Q144 82 138 62Z','#ffd873')+tx(34,56,'A',21)+tx(166,56,'A',21),200,106),
'toab':s(tag(0,30,58,'to','#d3f2dd',28,52)+tag(104,2,82,'quit','#d3f2dd',25,44)+tag(104,62,82,'travel','#d3f2dd',24,44)+pa('M62 50L98 26M62 62L98 84','none','stroke-width="6"'),190,110),
'backand':s(tag(0,40,70,'-ing','#d3f2dd',25,48)+tag(80,40,66,'and','#fff',24,48)+tag(156,40,70,'-ing','#d3f2dd',25,48)+hop(190,52,34),230,94),
'abc3':s(tag(0,28,46,'A','#d3f2dd',26,50)+tx(54,74,',',36)+tag(64,28,46,'B','#d3f2dd',26,50)+tx(118,74,',',36)+tag(128,28,62,'and','#fff',24,50)+tag(198,28,46,'C','#d3f2dd',26,50),248,100),
'athanb':tile([('A','s'),('than','w'),('B','s')],27),
}
for _k in new6:assert _k not in P,_k
P.update(new6)
CARD.update({'formula':['fm1','fm2','fm3'],'after4':['ap1','ap2','ap3','gwho']})
SPOT.update({56:{'엔진과 가짜':'fakeeng','공식':'eqplus','끊는 자리':'slash','앞에서부터':'eyefwd','다섯 걸음':'five'},
57:{'주어가 길어지는':'two57','명사 + 꾸미는':'nounmod','덩어리 자체가':'lump1','가주어 it':'itfor','-ing로 시작하는':'ingfork'},
58:{'동사를 보면':'preview','숨은 that':'hidthat','사람 + 문장':'telld','목적어를 설명하는':'oeqc','it을 앞세운':'makeit','보어가 긴':'eqthat','칸 안의':'nest'},
59:{'무엇을 꾸미는지':'nextdoor','앞에서도':'bothside','겹친 관계사':'tail2','I think가':'ithinkp','문장을 꾸미는':'askq','한 겹씩':'onionp'},
60:{'끼어드는 말':'handle','모든 쉼표가':'comma3','동격':'appo','줄표와':'dashcol','문장 가운데':'howfront','끼어든 말과 수':'liftagr'},
61:{'나란히 놓을':'balance','to는 한':'toab','짝을 찾는':'backand','셋 이상':'abc3','짝 접속사의':'bothand','비교에도':'athanb'}})
# 62~67단원
eleph=lambda x,y,k=1,e='':g(x,y,k,pa('M112 40Q134 40 134 70Q134 92 122 92Q116 92 118 84Q124 84 122 70Q120 60 108 62Z','#b9c4d3' if not e else '#fff',e)+pa('M8 58Q8 22 52 20H84Q118 22 118 50Q118 70 100 72V98H82V78H40V98H20V76Q8 70 8 58Z','#b9c4d3' if not e else '#fff',e)+pa('M66 28Q58 62 80 62Q98 60 94 32Q82 20 66 28Z','#d5dde8' if not e else '#fff',e)+f'<circle cx="104" cy="42" r="3.500" fill="{D}"/>')
hole=lambda x,y,k=1:g(x,y,k,rr(2,22,42,46,'#ff8f8f',5)+rr(44,36,44,32,'#ff8f8f',5)+rr(12,30,22,16,'#dff1fb',2)+f'<circle cx="66" cy="50" r="15" fill="#fff" stroke="{D}" stroke-width="4" stroke-dasharray="6 6"/>'+tx(66,58,'?',22,'#ff7a3d')+ci(20,74,10,'#fff')+ci(66,78,8,'#fff'))
mirror=lambda x,y,k=1:g(x,y,k,f'<ellipse cx="40" cy="44" rx="34" ry="40" fill="#dff1fb" {O}/>'+pa('M22 40L40 20M28 58L56 28','none').replace(D,'#fff')+pa('M40 84V104M22 106H58','none','stroke-width="7"'))
new7={
# 62
'firstbox':s(tag(0,30,84,'?','#fff',30,52,dash)+pa('M90 56H102','none')+tag(106,30,58,'동사','#ffd0c4',22,52)+pa('M168 56H178','none')+tag(182,30,58,'주어','#dbe8ff',22,52)+xx(66,8,.62),244,106),
'compfront':tile([('보어','c'),('be','v'),('주어','s')],25),
'objfront':tile([('목적어','o'),('주어','s'),('동사','v')],25),
'objback':s(tag(0,40,58,'동사','#ffd0c4',22,48)+tag(66,40,46,'…','#fff',24,48,dash)+tag(120,40,98,'긴 목적어','#d3f2dd',21,48)+hop(90,196,34),222,94),
'overlay':s(tag(0,6,70,'Tom','#dbe8ff',23,42)+tag(76,6,74,'likes','#ffd0c4',23,42)+tag(0,60,70,'Jane','#dbe8ff',23,42)+tag(76,60,74,'likes','#fff',23,42,dash).replace(f'fill="{D}">likes','fill="#9aa5b8">likes')+pa('M160 28Q184 54 162 80','none','stroke-width="6"')+pa('M172 72L152 86L174 94Z','#ff7a3d'),190,108),
'glueback':s(inn('glue')[:inn('glue').rindex('<text')]+tag(82,46,96,'which','#fff',26,52,dash).replace(f'fill="{D}">which','fill="#9aa5b8">which'),182,118),
# 63
'findown':s(tag(0,40,86,'Bees','#dbe8ff',25,48)+tag(112,40,80,'They','#dbe8ff',25,48)+hop(152,52,34),196,94),
'sumup':s(''.join(limb(f'M8 {y}H{w}','#c9d3df',7) for y,w in ((18,92),(42,84),(66,92),(90,60)))+arrow(104,56,18)+tag(150,30,84,'This ~','#ffedb5',23,52),238,110),
'signs6':s(limb('M56 6V110','#c98a4e',8)+pa('M10 12H88L104 26L88 40H10Z','#ffd0c4')+pa('M102 48H26L10 62L26 76H102Z','#d3f2dd')+tx(52,34,'but',20)+tx(60,70,'also',20),112,114),
'vs2':s(tag(0,6,150,'on the other hand','#fff',16,42)+tag(0,58,150,'on the contrary','#ffedb5',17,42),154,106),
'hidlink':s(loco(4,14)+tag(98,44,62,'왜?','#fff',22,44,dash)+loco(168,14),262,104),
'ordertag':s(tag(0,30,56,'a','#dbe8ff',27,52)+arrow(66,56,14)+tag(108,30,64,'the','#dbe8ff',26,52)+arrow(182,56,14)+tag(224,30,52,'it','#dbe8ff',27,52),280,106),
'rl1':s(eleph(0,2),138,106),'rl2':s(tag(0,28,58,'It','#dbe8ff',28,50)+pa('M64 54H80M64 66H80','none','stroke-width="6"').replace('54H','48H').replace('66H','60H')+eleph(86,4,.92),214,104),
'rl3':s(tag(0,28,72,'But','#ffedb5',27,50)+pa('M88 80H128Q154 78 154 54Q154 32 128 30H104','none','stroke-width="8"')+pa('M110 12L84 30L110 48Z','#ff7a3d'),162,104),
# 64
'trueverb':s(loco(0,16,.95)+tag(94,36,62,'to ~','#fff',22,46,dash)+tag(162,36,64,'-ing','#fff',22,46,dash),230,104),
'four4s':s(''.join(g(i*50,0,1,rr(2,78-i*18,48,30+i*18,c,4)+tx(26,70-i*18,str(i+1),22,'#e2540f')) for i,c in enumerate(('#dbe8ff','#b9d2fb','#8fb6f7','#5b9bf0'))),204,112),
'twoface':s(tag(46,2,76,'-ed','#fff',26,42)+pa('M66 48L44 64M102 48L124 64','none','stroke-width="6"')+tag(0,66,80,'~했다','#ffd0c4',21,40)+tag(90,66,80,'~된','#fff',21,40,dash),174,110),
'pickv3':tile([('-ing','w'),('p.p.','w'),('to','w')],27),
'engchk':tile([('수','v'),('때','v'),('태','v')],28),
'headv':s(tag(0,30,72,'Eat','#ffd0c4',26,52)+tag(80,30,88,'Eating','#dbe8ff',24,52)+tag(176,30,88,'To eat','#fff',24,52,dash),268,106),
'commano':s(loco(0,14)+tx(110,92,',',66,'#ff7a3d')+loco(136,14)+xx(98,0,.7),232,104),
# 65
'bh1':s(loco(4,14)+tick(82,0,.85),122,102),'bh2':s(g(0,0,1,rr(6,30,92,70,'#e8b87a',5)+rr(0,18,104,20,'#d9a066',4)+rr(44,18,16,82,'#f3dcb8',1)),108,106),'bh3':s(hole(4,14),98,102),
'pairs2':s(tag(0,6,88,'while','#fff',23,42)+loco(96,-10,.72)+tag(0,58,88,'during','#fff',22,42)+tag(98,58,64,'명사','#dbe8ff',22,42),168,106),
'that4':s(face('think','#fff')+face('happy','#dbe8ff',96)+face('smile','#d3f2dd',192)+face('wink','#ffedb5',288),400,112),
'twice':s(tag(0,28,60,'명사?','#dbe8ff',20,50)+tag(76,28,62,'what','#fff',22,50)+tag(154,28,62,'빠짐?','#d3f2dd',20,50,dash)+pa('M66 53H70M144 53H148','none'),220,104),
'holechk':s(hole(0,10,.95)+g(96,8,.86,inn('lens')),196,108),
'inwhich2':s(tag(0,40,46,'in','#fff',25,48)+tag(52,40,84,'which','#d3f2dd',24,48)+tag(164,40,46,'in','#fff',25,48,dash)+hop(188,30,34),214,94),
'whetherq':tile([('whether','w'),('?','w')],27),
'howno':s(loco(0,14)+tag(98,40,104,'however','#fff',22,44)+loco(210,14)+xx(166,4,.62),306,104),
# 66
'aj1':s(tag(0,30,78,'quick','#fff',23,50)+arrow(86,55,12)+tag(124,30,92,'answer','#dbe8ff',23,50),220,106),
'aj2':tile([('answer','s'),('=','w'),('quick','c')],25),
'aj3':s(run(4,8,.98)+pa('M112 40H146M118 58H146M112 76H146','none','stroke-width="6"').replace(D,'#9bb4d8'),152,112),
'ask3':tile([('명사?','s'),('보어?','c'),('나머지','w')],24),
'lookc':tile([('look','v'),('형용사','c')],26),
'advpp':tile([('newly','w'),('built','w'),('명사','s')],24),
'hardly2':s(tag(0,30,78,'hard','#fff',25,50)+pa('M86 48H104M86 62H104','none','stroke-width="6"')+limb('M88 76L102 34','#e5352b',5)+tag(112,30,92,'hardly','#ffedb5',24,50),208,106),
'mostall':tile([('most','w'),('almost all','w')],24),
'pronum':tile([('it','o'),('them','o'),('-self','o')],25),
'rest3':s(ci(24,56,20,'#5b9bf0')+ci(72,56,20,'#fff')+pa('M94 56H106','none')+ci(132,56,20,'#5b9bf0')+ci(178,56,20,'#fff')+ci(224,56,20,'#fff'),248,106),
'mirrorself':s(kid(0,14,.86,'#5b9bf0')+mirror(100,2,.98)+g(118,22,.44,kid(0,0,1,'#5b9bf0')),182,114),
'doam':tile([('runs','v'),('do','v'),('is','v'),('am','v')],23),
# 67
'tk4':s(tag(0,40,86,'fruits','#d3f2dd',23,48)+tag(112,40,82,'them','#d3f2dd',24,48)+hop(152,48,34),198,94),
'tk3':s(tag(0,30,84,'what','#fff',25,50)+hole(90,8,.95),182,104),
'checkl':s(rr(6,4,96,106,'#fff',6)+rr(34,-2,40,16,'#c9d3df',4)+''.join(rr(18,y,14,14,'#dbe8ff',2)+limb(f'M44 {y+7}H88','#c9d3df',5) for y in (26,52,78))+tick(16,16,.6)+tick(16,42,.6),110,114),
'abcbox':tile([('A','v'),('B','o'),('C','c')],29),
'abcbox2':tile([('A','o'),('B','c'),('C','v')],29),
'trap':s(tag(0,30,86,'number','#dbe8ff',20,50)+tag(92,30,84,'people','#fff',20,50,dash)+tag(182,30,58,'is','#ffd0c4',25,50)+xx(118,6,.6),244,104),
'timer90':s(g(0,2,.92,inn('clock'))+tag(108,30,92,'1분 30초','#ffedb5',19,50),204,108),
'againcal':s(cal(2,8,.98,dots)+pa('M118 74Q146 78 148 54Q148 32 124 32','none','stroke-width="7"')+pa('M130 16L106 32L130 48Z','#ff7a3d'),156,112),
}
for _k in new7:assert _k not in P,_k
P.update(new7)
CARD.update({'relay':['rl1','rl2','rl3'],'behind':['bh1','bh2','bh3'],'adjadv':['aj1','aj2','aj3'],'ticket':['fm1','ap3','tk3','tk4']})
SPOT.update({62:{'문장의 첫 칸이':'firstbox','형용사나 분사가':'compfront','목적어가 앞에':'objfront','긴 목적어가':'objback','빠진 말 채우기 1':'overlay','빠진 말 채우기 2':'dropsb','빠진 말 채우기 3':'glueback'},
63:{'대신하는 말의':'findown','this + 명사':'sumup','연결어 여섯':'signs6','헷갈리는 짝':'vs2','연결어가 없는데':'hidlink','글의 순서':'ordertag'},
64:{'진짜 동사와':'trueverb','푸는 순서':'four4s','-ed의':'twoface','준동사로 정했다면':'pickv3','엔진으로 정했다면':'engchk','문장 맨 앞':'headv','쉼표만으로는':'commano'},
65:{'접속사와 전치사':'pairs2','that의 네':'that4','결정표':'twice','뒤가 빠졌는지':'holechk','전치사 + 관계':'inwhich2','의문사, ':'whetherq','연결 부사는':'howno'},
66:{'세 번만':'ask3','보어를 부르는':'lookc','분사와 명사':'advpp','-ly가':'hardly2','조심할 모양':'mostall','대명사':'pronum','하나, 나머지':'rest3','-self가':'mirrorself','대동사':'doam'},
67:{'밑줄 모양별':'checkl','다섯 걸음':'five','섞어 풀기 연습 1':'abcbox','섞어 풀기 연습 2':'abcbox2','함정':'trap','시간 관리':'timer90','틀린 문제':'againcal'}})
# 68~72단원
pill=lambda x,y,k=1:g(x,y,k,f'<g transform="rotate(-32 60 50)">'+rr(8,30,104,42,'#fff',21)+pa('M60 30H29A21 21 0 0 0 29 72H60Z','#ff8f8f')+'</g>')
note=lambda x,y,k=1,n=4:g(x,y,k,rr(4,4,78,96,'#fff',5)+''.join(limb(f'M16 {22+i*20}H{70 if i<n-1 else 48}','#9bb4d8',5) for i in range(n)))
lock=lambda x,y,k=1,op=0:g(x,y,k,pa('M22 50V32Q22 8 44 8Q66 8 66 '+('22' if op else '32V50'),'none','stroke-width="9"')+rr(8,48,72,52,'#ffc53d',9)+f'<circle cx="44" cy="70" r="8" fill="{D}"/>'+limb('M44 70V86',D,6))
keyp=lambda x,y,k=1,c='#ffc53d':g(x,y,k,f'<circle cx="26" cy="28" r="20" fill="{c}" {O}/>'+ci(26,28,7,'#fff')+pa('M44 22H104V48H92V36H82V46H70V34H44Z',c))
shirt=lambda x,y,c,k=1:g(x,y,k,pa('M30 8L4 26L16 48L28 42V96H84V42L96 48L108 26L82 8Q56 30 30 8Z',c))
new8={
# 68
'dc1':s(tag(0,46,96,'likes','#ffd0c4',25,48)+g(62,0,.8,inn('lens')),162,102),
'dc2':s(pill(0,2,.98),122,104),'dc3':s(note(0,2)+g(66,10,.8,inn('pencil')),160,106),
'rs1':s(tag(0,28,80,'One','#dbe8ff',27,52)+pa('M10 92H70','none','stroke-width="6"').replace(D,'#ff7a3d'),86,102),
'rs2':tile([('단수','w'),('동사','w')],27),
'rs3':s(tag(0,40,58,'is','#ffd0c4',27,52)+tick(42,6,.9),104,102),
'scan5':tile([('주','s'),('때','v'),('뒤','o'),('고','w'),('작','w')],27),
'least':s(tag(0,30,78,'have','#fff',24,50,dash)+arrow(86,55,14)+tag(126,30,70,'has','#ffd0c4',26,50),200,106),
'becausef':s(note(0,2,1,3)+tag(94,30,96,'~이므로','#ffedb5',22,52),194,106),
'rename':s(tag(0,30,72,'엔진','#ffd0c4',24,50)+arrow(80,55,14)+tag(120,30,72,'동사','#ffd0c4',24,50),196,106),
'swapfix':s(tag(0,30,70,'are','#fff',26,50)+xx(20,4,.62)+arrow(78,55,14)+tag(118,30,56,'is','#ffd0c4',27,50),178,106),
'allok':s(note(0,2)+tick(54,24,1.05),124,106),
# 69
'bundle':s(tag(0,4,48,'a','#fff',24,42)+tag(52,4,64,'very','#fff',21,42)+tag(0,58,56,'old','#fff',22,42)+tag(60,58,76,'house','#fff',21,42)+arrow(142,54,14)+rr(182,18,114,76,'#dbe8ff',10)+tx(239,50,'a very',23)+tx(239,80,'old house',23),298,108),
'frame3':tile([('It is','w'),('형용사','c'),('to ~','w')],23),
'leftover':s(tag(0,30,64,'what','#d3f2dd',22,50)+tag(70,30,62,'that','#fff',23,50,dash)+xx(80,4,.62),136,104),
'counts':s(tag(0,28,44,'A','#fff',27,52)+pa('M54 80H138','none','stroke-width="6"').replace(D,'#9bb4d8')+tag(142,28,40,'.','#fff',34,52)+tick(66,14,.95),186,104),
# 70
'rc1':s(pa('M14 46H106L98 96H22Z','#ff8f8f')+pa('M4 46H116','none','stroke-width="8"')+pa('M40 34Q34 24 42 14M60 34Q54 24 62 14M80 34Q74 24 82 14','none','stroke-width="5"').replace(D,'#9bb4d8'),122,104),
'rc2':s(rr(4,4,78,96,'#fff',5)+''.join(tx(18,30+i*27,str(i+1),20,'#e2540f')+limb(f'M34 {24+i*27}H70','#9bb4d8',5) for i in range(3)),88,106),
'rc3':s(rr(4,4,78,96,'#fff',5)+''.join(tick(10,6+i*27,.42)+limb(f'M42 {24+i*27}H70','#9bb4d8',5) for i in range(3)),88,106),
'hintb':s(tag(0,30,92,'가주어','#fff',23,50)+arrow(100,55,14)+tag(140,30,116,'It is ~ to','#ffedb5',22,50),260,106),
'step6':s(''.join(g(i*36,0,1,rr(2,82-i*12,34,26+i*12,c,4)+tx(19,76-i*12,str(i+1),18,'#e2540f')) for i,c in enumerate(('#eaf1ff','#dbe8ff','#b9d2fb','#8fb6f7','#74a6f4','#5b9bf0'))),222,112),
'trapko':s(tag(0,30,120,'marry with','#fff',21,50)+xx(72,4,.62)+arrow(128,55,12)+tag(166,30,82,'marry','#ffd0c4',23,50),252,106),
'endv':s(tag(0,30,84,'~되다','#ffd0c4',24,50)+arrow(92,55,14)+tag(132,30,96,'be p.p.','#ffd0c4',22,50),232,106),
'twodress':s(tag(0,6,112,'so ~ that','#ffedb5',22,42)+tag(0,58,112,'too ~ to','#d3f2dd',22,42),116,106),
'fitcount':s(tag(0,30,56,'do','#fff',24,50)+tag(62,30,56,'not','#fff',24,50)+pa('M124 48H144M124 62H144','none','stroke-width="6"')+tag(150,30,82,"don't",'#fff',23,50),236,106),
# 71
'cl1':s(shirt(0,6,'#5b9bf0'),114,108),'cl2':s(shirt(0,6,'#fff')+pa('M56 24L48 38L56 82L64 38Z','#1f9d6b'),114,108),
'lineup':s(tag(0,6,64,'so','#ffedb5',23,42)+tag(70,6,72,'Tom','#fff',22,42)+tag(0,62,64,'too','#ffedb5',23,42)+tag(70,62,72,'Tom','#fff',22,42)+limb('M106 48V62','#ff7a3d',6),148,110),
'pr1':tile([('too','w'),('=','w'),('so ~ that','w')],23),
'pr2':s(tag(0,34,38,'A','#dbe8ff',26,60)+tag(44,58,38,'B','#fff',24,36)+arrow(92,64,14)+tag(134,58,38,'B','#dbe8ff',24,36)+tag(178,34,38,'A','#fff',26,60),220,106),
'pr3':tile([('or','w'),('=','w'),('Unless','w')],25),
'pr4':tile([('As','w'),('↔','w'),('If','w')],27),
'pr5':tile([('can','v'),('=','w'),('be able to','v')],23),
'noteq':s(tag(0,28,72,'been','#ffd0c4',24,52)+pa('M82 48H102M82 62H102','none','stroke-width="6"')+limb('M84 78L100 32','#e5352b',5)+tag(112,28,74,'gone','#ffd0c4',24,52),190,104),
# 72
'ky1':s(keyp(4,22,1.05)+tx(66,104,'모양',20),122,110),'ky2':s(keyp(4,22,1.05,'#7ed0a8')+tx(66,104,'뜻',20),122,110),'ky3':s(lock(10,2,1,1)+tick(78,26,.75),136,106),
'gapside':s(tag(0,30,42,'a','#fff',27,50)+tag(48,30,72,'?','#fff',27,50,dash)+arrow(128,55,14)+tag(168,30,68,'명사','#dbe8ff',24,50),240,106),
'tails':tile([('-tion','s'),('-ful','c'),('-ly','w')],25),
'clue':s(note(0,2)+limb('M16 42H70','#ffc53d',13)+g(58,14,.78,inn('lens')),156,108),
'press':s(note(0,2)+arrow(94,54,18)+tag(142,34,74,'한 줄','#ffedb5',22,42),220,106),
'updown':s(pa('M26 96V46H8L36 10L64 46H46V96Z','#d3f2dd')+pa('M96 10V60H78L106 96L134 60H116V10Z','#ffd0c4'),140,104),
'endko':s(note(0,2,1,3)+tag(92,34,122,'~하기 때문에','#ffedb5',19,46),218,106),
'borrowq':s(tag(0,6,106,'did find?','#fff',21,42)+tag(0,62,106,'found','#ffd0c4',23,42)+limb('M53 50V60','#ff7a3d',6),110,110),
}
for _k in new8:assert _k not in P,_k
P.update(new8)
CARD.update({'doctor':['dc1','dc2','dc3'],'reason':['rs1','rs2','rs3'],'recipe':['rc1','rc2','rc3'],'clothes':['cl1','cl2'],'keys':['ky1','ky2','ky3']})
SPOT.update({68:{'찾는 순서':'scan5','고칠 때':'least','까닭 쓰는':'becausef','까닭에 쓰는':'rename','자주 나오는 잘못':'swapfix','틀린 곳이 없는':'allok'},
69:{'다섯 걸음':'five','붙어 다니는':'bundle','자주 나오는 문장':'frame3','낱말이 남거나':'leftover','다 쓴 뒤':'counts'},
70:{'조건 읽는':'hintb','여섯 걸음':'step6','우리말에 속기':'trapko','우리말 끝을':'endv','조건별로':'twodress','낱말 수가':'fitcount'},
71:{'바꾸는 순서':'lineup','꼭 나오는 짝 1':'pr1','꼭 나오는 짝 2':'pr2','꼭 나오는 짝 3':'pr3','꼭 나오는 짝 4':'pr4','꼭 나오는 짝 5':'pr5','비슷하지만':'noteq'},
72:{'모양 열쇠':'gapside','품사 바꾸기':'tails','뜻 열쇠':'clue','한 문장으로':'press','요약문 빈칸':'updown','우리말로 답하는':'endko','영어로 답하는':'borrowq'}})
