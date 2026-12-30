# 과학 13단원 암석의 순환의 그림
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig9 import ar
import math
C=dict(화성암='#c8553d',퇴적암='#a9803f',변성암='#6b4a9c',퇴적물='#7a8a5a',마그마='#e4572e')
def pill(x,y,n,c,w=92,h=42):return f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="21" fill="{c}"/>'+t(x,y+6.500,n,18,'#fff','middle')
def go(x,y,X,Y,c='#6b7590'):
    d=math.hypot(X-x,Y-y);u,v=(X-x)/d,(Y-y)/d;a,b=X-u*9,Y-v*9
    return f'<path d="M{x} {y}L{a:.1f} {b:.1f}" stroke="{c}" stroke-width="3.500"/><path d="M{X} {Y}L{a-v*7:.1f} {b+u*7:.1f}L{a+v*7:.1f} {b-u*7:.1f}Z" fill="{c}"/>'
def cycle(q=0):
    b=bg(400,350,'#f8f7f3')
    N=dict(퇴적물=(200,40),화성암=(66,140),퇴적암=(334,140),변성암=(334,300),마그마=(66,300))
    S={'화성암':'A','퇴적암':'B','변성암':'C'} if q else {}
    b+=go(98,114,156,62)+go(244,62,302,114)+go(334,166,334,274)+go(284,300,116,300)+go(66,274,66,166)+go(112,156,290,280)
    lab=lambda x,y,s,a='middle',c=INK:t(x,y,s,15.500,c,a)
    b+=lab(112,76,'풍화, 침식','end','#5a6a3a')+lab(290,66,'다져지고','start','#7a5a1f')+lab(290,85,'굳는다','start','#7a5a1f')
    b+=lab(344,212,'열과','start',C['변성암'])+lab(344,231,'압력','start',C['변성암'])
    b+=lab(200,324,'녹는다','middle','#c23a17')+lab(56,212,'식어서','end',C['화성암'])+lab(56,231,'굳는다','end',C['화성암'])
    b+=f'<rect x="150" y="197" width="92" height="27" rx="8" fill="#f8f7f3"/>'+lab(196,216,'열과 압력','middle',C['변성암'])
    for n,(x,y) in N.items():b+=pill(x,y,S.get(n,n),C[n] if n not in S else '#3d4a6b')
    return svg(400,350,b,'마그마가 식어 화성암, 풍화와 침식으로 퇴적물, 다져지고 굳어 퇴적암, 열과 압력으로 변성암, 녹아서 다시 마그마가 되는 순환' if not q else '순환 그림. 마그마가 식어 A, A가 깎여 퇴적물, 퇴적물이 굳어 B, B가 열과 압력을 받아 C')+('' if q else '<p class="cap">알아보기 쉽게 대표 길만 그렸어요. 더 많은 길은 아래에서 만납니다.</p>')
def ways():
    b=bg(400,238,'#f8f7f3')
    R=[('화성암','변성암','열과 압력'),('변성암','퇴적물','풍화, 침식'),('퇴적암','퇴적물','풍화, 침식'),('편암','편마암','더 큰 열과 압력')]
    for i,(a,c,w) in enumerate(R):
        y=36+i*56;b+=pill(66,y,a,C.get(a,C['변성암']))+go(118,y+6,280,y+6)+t(198,y-5,w,16,INK,'middle')+pill(334,y,c,C.get(c,C['변성암']))
    return svg(400,238,b,'화성암은 열과 압력으로 변성암, 변성암과 퇴적암은 풍화와 침식으로 퇴적물, 편암은 더 큰 열과 압력으로 편마암이 된다')
def engine():
    b=bg(400,236,'#dff0fb')+'<path d="M0 104H70L128 62L190 104H400V220a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#c9a77a"/><path d="M0 196H400V220a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#e4572e"/>'
    b+='<circle cx="362" cy="40" r="22" fill="#ffc83d"/>'+''.join(f'<path d="M{362+28*math.cos(k*.785):.1f} {40+28*math.sin(k*.785):.1f}L{362+35*math.cos(k*.785):.1f} {40+35*math.sin(k*.785):.1f}" stroke="#ffc83d" stroke-width="4"/>' for k in range(8))
    b+=''.join(f'<path d="M{x} {y}l-5 12" stroke="#3f8dbf" stroke-width="3" stroke-linecap="round"/>' for x,y in((96,28),(116,24),(136,30),(156,26),(106,46),(150,46)))
    b+=t(178,36,'태양 에너지',18,'#a55a00')+t(178,60,'비와 바람이 돌을 깎는다',15.500)
    b+=go(60,190,60,132,OR)+t(82,140,'땅을 밀어 올린다',15.500)+t(82,164,'열과 압력을 준다',15.500)+t(82,187,'암석을 녹인다',15.500)+t(200,222,'지구 내부의 열',18,'#fff','middle')
    return svg(400,236,b,'지구 겉에서는 태양 에너지가 비와 바람을 일으켜 돌을 깎고, 속에서는 지구 내부의 열이 땅을 밀어 올리고 열과 압력을 주고 녹인다')
def sortkey():
    b=bg(400,262,'#f7f8fb')
    for i,(q1,q2,n) in enumerate((('나란한 층이 있고','화석이나 자갈, 모래가 보인다','퇴적암'),('납작한 광물이 늘어선','줄무늬(엽리)가 보인다','변성암'),('줄무늬가 없고 광물이','맞물려 있거나 구멍이 있다','화성암'))):
        y=14+i*82;b+=f'<rect x="14" y="{y}" width="238" height="70" rx="12" fill="#fff" stroke="#c9cfdb" stroke-width="1.500"/>'+t(28,y+30,q1,16)+t(28,y+53,q2,16)+go(258,y+35,288,y+35)+pill(340,y+35,n,C[n])
    return svg(400,262,b,'층과 화석이 보이면 퇴적암, 엽리가 보이면 변성암, 줄무늬 없이 광물이 맞물리거나 구멍이 있으면 화성암')+'<p class="cap">예외도 있어요. 대리암과 규암은 변성암이지만 엽리가 뚜렷하지 않습니다.</p>'
L='용암이 식어 가는 모습. 붉은 속은 아직 녹아 있어요.(하와이, 2018년)'
F.update(canyon=big('canyon','','강물이 오랫동안 깎아 만든 그랜드캐니언','붉은 절벽이 층층이 깎인 거대한 골짜기'),cycle=cycle(),cycleq=cycle(1),ways=ways(),engine=engine(),sortkey=sortkey(),
 lavaroad=big('lavaroad','',L,'검게 굳은 용암 사이로 붉은 용암이 보이는 도로'),lavaq=big('lavaroad','','도로를 덮은 용암','검게 굳은 부분과 붉은 부분이 함께 있는 용암'),
 gcschist=big('gcschist','','그랜드캐니언 아래쪽의 편암(어두운 부분)과 화성암(분홍 부분)','어두운 암석 사이로 분홍색 암석이 줄처럼 들어간 절벽'),
 obs13=table(['암석','관찰한 특징'],[['(가)','나란한 층이 있고 조개 화석이 나왔다'],['(나)','납작한 광물이 한 방향으로 늘어서 있다'],['(다)','어둡고, 기체가 빠져나간 구멍이 많다']]))
