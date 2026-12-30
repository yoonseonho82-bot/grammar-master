# 역사 3단원 네 곳의 첫 문명의 그림
import json,os,math
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR,ph
from fig2 import bg
LAND=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/land.json'))
RIV={'nile':[[(30.4,31.4),(31.1,30.2)],[(31.8,31.5),(31.1,30.2),(30.8,28.5),(31.7,27),(32.7,26),(32.9,24.1),(31.3,21.8),(30.5,19.3),(31.8,18.5),(33.3,19.5),(34,17.7),(32.5,15.6),(32.6,13),(31.8,9.5)]],
'eup':[[(39,38.7),(38.2,37.2),(38.3,36),(40.2,35.3),(41.9,34.3),(43.5,33.4),(44.4,32.5),(46,31.1),(47.4,31),(48.5,30)]],'tig':[[(40.2,37.9),(42,37),(43.1,36.3),(43.7,34.6),(44.5,33.3),(46,32.5),(47.2,31.6),(47.4,31)]],
'ind':[[(78,32.5),(74.8,35.3),(72.6,34.6),(71.6,32.5),(70.8,30.5),(70,28.8),(68.4,27.4),(68.2,25.4),(67.6,24)]],'gan':[[(78.3,30),(79.5,27.7),(82,25.4),(85,25.6),(88,24.5),(90,23)]],
'hwang':[[(97,34.8),(101,33.8),(100.7,35.7),(103.7,36),(106,38),(107,40.6),(110.5,40.3),(110.6,37.5),(110.3,34.7),(113.5,34.9),(116.5,36.2),(118.8,37.7)]]}
class Map:
    """지도 한 장: 경도·위도 범위를 주면 육지를 그리고, 좌표를 바꾸어 준다. 뒤의 단원도 함께 쓴다"""
    def __init__(s,l0,l1,a0,a1,w=400,sea='#cfe7f5',land='#efe6d2'):
        s.w=w;s.k=w/(l1-l0);s.ky=s.k/math.cos(math.radians((a0+a1)/2));s.l0=l0;s.a1=a1;s.h=round((a1-a0)*s.ky)
        n=f'm{l0}{a0}'.replace('-','_').replace('.','_');d=''
        for r in LAND:
            if max(p[0] for p in r)<l0 or min(p[0] for p in r)>l1 or max(p[1] for p in r)<a0 or min(p[1] for p in r)>a1:continue
            q=[]
            for p in r:
                c=(round(min(max(s.X(p[0]),-20),w+20),1),round(min(max(s.Y(p[1]),-20),s.h+20),1))
                if not q or abs(c[0]-q[-1][0])+abs(c[1]-q[-1][1])>1.2:q.append(c)
            if len(q)>2:d+='M'+'L'.join(f'{a:g} {b:g}' for a,b in q)+'Z'
        s.n=n;s.d=d;s.b=f'<clipPath id="{n}"><rect width="{w}" height="{s.h}" rx="16"/></clipPath><g clip-path="url(#{n})"><rect width="{w}" height="{s.h}" fill="{sea}"/><path d="{d}" fill="{land}" fill-rule="evenodd" stroke="#c9b88f" stroke-width="1"/>'
    X=lambda s,l:(l-s.l0)*s.k
    Y=lambda s,a:(s.a1-a)*s.ky
    def line(s,P,c='#3f93cf',w=3,x=''):s.b+='<path d="M'+'L'.join(f'{s.X(a):.1f} {s.Y(b):.1f}' for a,b in P)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
    def river(s,n,w=3):
        for P in RIV[n]:s.line(P,w=w)
    def blob(s,l,a,rx,ry,c,o=.55,rot=0):s.b+=f'<ellipse cx="{s.X(l):.1f}" cy="{s.Y(a):.1f}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" transform="rotate({rot} {s.X(l):.1f} {s.Y(a):.1f})"/>'
    def area(s,P,c,o=.5):
        """나라의 넓이: 바다는 빼고 육지에만 칠한다"""
        s.b+=(f'<clipPath id="{s.n}L"><path d="{s.d}" clip-rule="evenodd"/></clipPath>' if s.n+'L"' not in s.b else '')+f'<path clip-path="url(#{s.n}L)" d="M'+'L'.join(f'{s.X(a):.1f} {s.Y(b):.1f}' for a,b in P)+f'Z" fill="{c}" opacity="{o}" stroke="{c}" stroke-width="5" stroke-linejoin="round"/>'
    def dot(s,l,a,n,z=15,dx=8,dy=5,c=INK,an='start'):s.b+=f'<circle cx="{s.X(l):.1f}" cy="{s.Y(a):.1f}" r="4.500" fill="{c}" stroke="#fff" stroke-width="1.500"/>'+s.lab(s.X(l)+dx,s.Y(a)+dy,n,z,c,an)
    def lab(s,x,y,n,z=15,c=INK,an='start'):return t(round(x,1),round(y,1),n,z,c,an,'stroke="#fff" stroke-width="3" paint-order="stroke" stroke-linejoin="round"')
    def tx(s,l,a,n,z=15,c=INK,an='middle'):s.b+=s.lab(s.X(l),s.Y(a),n,z,c,an)
    def arrow(s,P,c=OR,w=4):
        s.line(P,c,w);(a,b),(x,y)=[(s.X(p[0]),s.Y(p[1])) for p in P[-2:]];g=math.atan2(y-b,x-a);r=w*2.6
        s.b+='<path d="M'+'L'.join(f'{x+r*math.cos(g+k):.1f} {y+r*math.sin(g+k):.1f}' for k in(0,2.35,-2.35))+f'Z" fill="{c}"/>'
    def end(s,alt):return svg(s.w,s.h,s.b+'</g>',alt)
C4=(('이집트','나일강',31.5,27.5,16,38,0,'#e9a13b',GR),('메소포타미아','티그리스강',43.7,33.6,30,17,30,'#e2574c',GR),('인도','인더스강',70.3,29.5,18,32,20,'#7bb661',GR),('중국','황허강',112.5,35.6,32,18,0,'#8f7ac2',GR))
def fourmap(q=0):
    m=Map(20,126,4,50)
    for i,(n,r,l,a,rx,ry,ro,c,_) in enumerate(C4):m.blob(l,a,rx,ry,c,.6,ro)
    for r in RIV:
        if r!='gan':m.river(r,2.6)
    if q:
        for (l,a,n) in((31.5,24,'(가)'),(46,37,'(나)'),(66,32,'(다)'),(113,41,'(라)')):m.tx(l,a,n,21)
    else:
        for l,a,n,r in((31,22,'이집트','나일강'),(46.5,41.5,'메소포타미아','티그리스강, 유프라테스강'),(77,22,'인도','인더스강'),(112,43.5,'중국','황허강')):m.tx(l,a,n,18);m.tx(l,a-4,r,13.5,'#1f6fa8')
    return m.end('네 문명의 위치 지도')+('' if q else '<p class="cap">색칠한 곳은 문명이 처음 자라난 곳을 대략 나타낸 것이에요. 바닷가와 강의 모습은 오늘날의 것입니다.</p>')
def openclosed():
    m=Map(23,53,22,41)
    m.blob(31.3,27.5,19,72,'#e9a13b',.5,0);m.blob(44.3,33.4,66,30,'#e2574c',.42,38)
    for r in('nile','eup','tig'):m.river(r,3.4)
    m.tx(26.6,27.3,'사막',17,'#94683a');m.tx(35.6,24.9,'사막',17,'#94683a');m.tx(41.5,29,'사막',17,'#94683a');m.tx(29,33.7,'지중해',17,'#1f6fa8');m.tx(37.6,22.8,'홍해',14,'#1f6fa8')
    for P in(((50.8,36.8),(47.8,34.6)),((45,40),(43.8,37.3)),((37.6,38.8),(40,36.7)),((52,32),(48.9,32))):m.arrow(P,'#c22f2f',5)
    m.dot(44.4,32.5,'바빌론',15,-8,17,INK,'end');m.dot(46.1,30.9,'우르',15,-8,17,INK,'end');m.dot(31.2,30,'멤피스',14,9,4)
    m.dot(35.4,33.7,'페니키아',14,-7,-6,GR,'end');m.dot(35.2,31.8,'헤브라이',14,8,5,GR)
    m.tx(33,39.4,'히타이트',15,'#47516a');m.tx(49.2,38.2,'침입이 잦다',16,'#c22f2f');m.tx(29,22.8,'막힌 땅',18,'#a3600a');m.tx(47.7,28.6,'트인 땅',18,'#c22f2f')
    return m.end('메소포타미아는 사방에서 침입하는 화살표가 있고 이집트는 사막과 바다로 둘러싸여 있다')
def aryan():
    m=Map(60,94,19.5,39.5)
    m.blob(69.6,28.6,26,62,'#7bb661',.5,24);m.blob(82,26.2,62,20,'#e9a13b',.45,8);m.river('ind',3.4);m.river('gan',3.4)
    m.arrow(((65.5,38.8),(69,36),(72,33.8)),OR,5);m.arrow(((74,31),(77,29.3),(80,28.4)),OR,5)
    m.dot(72.9,30.6,'하라파',15,-9,-4,INK,'end');m.dot(68.1,27.3,'모헨조다로',15,-9,5,INK,'end')
    m.tx(63.5,36.4,'아리아인',17,OR);m.tx(73.8,36.6,'① 기원전 1500년 무렵',14.5,OR,'start');m.tx(81,29.6,'② 갠지스강으로',14.5,OR,'start');m.tx(83.5,23.7,'갠지스강',15,'#1f6fa8');m.tx(65.6,24.3,'인더스강',15,'#1f6fa8')
    return m.end('아리아인이 북서쪽에서 인더스강으로 들어온 뒤 갠지스강으로 나아간 지도')
def river():
    L=(('큰 강가에 모여 농사를 짓는다','물과 기름진 흙'),('둑을 쌓고 물길을 낸다','많은 사람과 지도자가 필요하다'),('곡식이 남고 계급이 생긴다','청동 무기로 이웃을 정복한다'),('도시와 국가, 문자','문명이 시작된다'));b=bg(400,300,'#f1f8f5')
    for i,(a,c) in enumerate(L):
        y=14+i*72;o=i==3
        b+=f'<rect x="34" y="{y}" width="332" height="54" rx="14" fill="{("#fff","#ffe9d9")[o]}" stroke="{("#a9c9bb",OR)[o]}" stroke-width="2"/>'+t(200,y+24,a,18,INK,'middle')+t(200,y+45,c,15,OR if o else GR,'middle')
        if i<3:b+=f'<path d="M191 {y+57}H209L200 {y+69}Z" fill="#6b7590"/>'
    return svg(400,300,b,'큰 강가의 농사, 둑과 물길, 계급, 도시와 국가의 순서')
def hammu():
    b=bg(400,216,'#f3efe8')+t(200,28,'눈을 멀게 했을 때의 벌',18,INK,'middle')
    for i,(a,c,k) in enumerate((('귀족','그 사람의 눈도 멀게 한다','#c22f2f'),('평민','은을 낸다',OR),('노예','노예 값의 절반을 주인에게 낸다','#8a6a34'))):
        y=44+i*54;b+=f'<rect x="18" y="{y}" width="364" height="44" rx="10" fill="#fff" stroke="#d8cdb9" stroke-width="1.500"/><rect x="18" y="{y}" width="108" height="44" rx="10" fill="{k}"/>'+t(72,y+28,a+'의 눈',17,'#fff','middle')+t(140,y+28,c,16.500,INK)
    return svg(400,216,b,'귀족의 눈이면 눈, 평민의 눈이면 은, 노예의 눈이면 노예 값의 절반')+'<p class="cap">법전의 세 조항을 쉬운 말로 줄여 옮긴 것이에요.</p>'
def caste(q=0):
    L=(('브라만','제사','#c94a17'),('크샤트리아','정치와 군사','#d9822b'),('바이샤','농사, 장사, 손일','#2f8f6b'),('수드라','다른 신분을 섬기며 힘든 일','#5b6b8c'));b=bg(400,236,'#fdf8f0');A,B=112,106
    for i,(n,k,c) in enumerate(L):
        y=14+i*53;f=lambda v:B*(v-14)/212;y2=y+49
        b+=f'<path d="M{A-f(y):.1f} {y}L{A+f(y):.1f} {y}L{A+f(y2):.1f} {y2}L{A-f(y2):.1f} {y2}Z" fill="{c}"/>'
        if q:b+=t(A,y+(40 if i==0 else 33),'(가)(나)(다)(라)'[i*3:i*3+3],17,'#fff','middle')
        if not q and i>1:b+=t(A,y+33,n,19,'#fff','middle')
        if not q and i<2:b+=f'<path d="M{A+f(y+30)+3:.1f} {y+30}H218" stroke="{c}" stroke-width="2"/>'+t(224,y+27,n,19,c)+t(224,y+47,k,15)
        if q and i in(0,3):b+=t(236,y+33,('가장 높은 신분','','','가장 낮은 신분')[i],16,c)
        if not q and i>1:b+=t(224,y+33,k if i==2 else '남을 섬기며 힘든 일',15.500)
    return svg(400,236,b,'위에서부터 네 신분으로 나뉜 카스트제')
def gapgol():
    b=bg(400,178,'#fdf8f0')
    S={'해':('<circle cx="0" cy="0" r="17"/><path d="M-5 0H5"/>','日','날 일'),'달':('<path d="M12 -19C-6 -22 -17 -4 -9 20C-5 6 2 -3 14 -7Z"/><path d="M-3 -8L-4 0"/>','月','달 월'),'산':('<path d="M-24 18H24L14 -6L7 8L0 -20L-7 8L-14 -6Z"/>','山','산 산'),'물':('<path d="M2 -22Q-8 -10 2 0T0 22M-14 -14L-11 -6M-15 6L-12 14M13 -12L10 -4M14 6L11 14"/>','水','물 수')}
    for i,(k,(g,h,n)) in enumerate(S.items()):
        x=56+i*96;b+=f'<path d="M{x-36} 34Q{x} 18 {x+36} 34L{x+33} 84Q{x} 100 {x-33} 84Z" fill="#ecdcb8" stroke="#b99a62" stroke-width="2"/><g transform="translate({x} 59)" fill="none" stroke="#4a3520" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{g}</g><path d="M{x-6} 104H{x+6}L{x} 113Z" fill="#6b7590"/>'+f'<text x="{x}" y="146" font-size="30" fill="{INK}" text-anchor="middle" style="font-family:serif">{h}</text>'+t(x,168,n,15,'#47516a','middle')
    return svg(400,178,b,'해, 달, 산, 물을 본뜬 갑골문이 오늘날의 한자 日, 月, 山, 水로 이어진다')+'<p class="cap">갑골문의 모양을 본떠 간단히 그린 것이에요.</p>'
def bong():
    b=bg(400,232,'#f1f8f5')
    b+='<ellipse cx="200" cy="112" rx="186" ry="98" fill="#dcebd6"/>'
    for x,y,n,k in((76,74,'제후','왕의 아우'),(324,74,'제후','왕의 아들'),(82,164,'제후','사촌'),(318,164,'제후','공신')):b+=f'<path d="M200 112L{x} {y}" stroke="#8fae8a" stroke-width="2.500" stroke-dasharray="6 5"/><ellipse cx="{x}" cy="{y}" rx="50" ry="29" fill="#fff" stroke="{GR}" stroke-width="2.500"/>'+t(x,y-1,n,17,GR,'middle')+t(x,y+18,k,14.500,INK,'middle')
    b+=f'<circle cx="200" cy="112" r="42" fill="{OR}"/>'+t(200,110,'왕',21,'#fff','middle')+t(200,130,'수도 둘레',14.500,'#fff','middle')
    b+=t(200,34,'왕 → 제후: 땅을 준다',15,OR,'middle')+t(200,196,'제후 → 왕: 군대와 특산물',15,GR,'middle')
    return svg(400,232,b,'가운데 왕이 수도 둘레를 다스리고 둘레의 땅은 친척과 공신인 제후가 다스린다')
F.update(meso='<div class="pair">'+ph('zig','계단이 있는 커다란 벽돌 신전 사진','우르의 지구라트. 아래층은 뒤에 다시 쌓아 되살렸어요')+ph('sseogi','쐐기 모양 글자가 가득한 네모난 진흙 판 사진','쐐기 문자로 쓴 상인의 편지')+'</div>',
 sseogiq=big('sseogi','','','쐐기 모양 자국이 가득한 네모난 진흙 판 사진'),
 simjang=big('simjang','<span class="lb" style="left:17%;top:92%">죽은 사람</span><span class="lb" style="left:53%;top:9%">저울</span><span class="lb" style="left:86%;top:92%">오시리스</span>','『사자의 서』에 그린 저승의 재판. 자칼 머리를 한 신이 죽은 사람의 심장을 저울에 답니다.','저울에 심장을 다는 그림이 있는 파피루스 사진'),
 dojang=big('dojang','','인더스 문명의 도장. 위쪽에 줄지어 새긴 것이 아직 읽지 못한 글자예요.','소와 글자를 새긴 네모난 돌 도장 사진'),
 sang='<div class="pair">'+ph('gap','가는 선으로 글자를 새긴 뼛조각 사진','갑골문을 새긴 뼛조각 (상)')+ph('sot','다리가 셋인 청동 솥 사진','제사에 쓴 청동 솥 (상)')+'</div>')
F.update(fourmap=fourmap(),fourmapq=fourmap(1),openclosed=openclosed(),aryan=aryan(),river=river(),hammu=hammu(),caste=caste(),casteq=caste(1),gapgol=gapgol(),bong=bong())
