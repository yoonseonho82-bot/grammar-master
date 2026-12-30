# 과학 10단원 광물의 그림
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR,ph
from fig2 import bg
from fig7h import bx,dn
from fig7 import arr
DK='#4a4f5c'
def joam(q=0):
    b=bg(400,214,'#fbf8f2')
    for i,(n,v,c) in enumerate((('(가)' if q else '장석',51,'#e59a80'),('(나)' if q else '석영',12,'#a9c4dc'),('휘석',11,DK),('각섬석',5,DK),('흑운모 등 운모',5,DK),('나머지',16,'#c9c2b4'))):
        y=14+i*32;b+=t(118,y+17,n,16 if i>1 else 18,INK,'end')+f'<rect x="126" y="{y}" width="{v*4.300}" height="22" rx="5" fill="{c}"/>'+t(132+v*4.3,y+17,f'{v} %',15,INK)
    return svg(400,214,b,'지각을 이루는 광물의 비율 막대그래프. 장석 51, 석영 12, 휘석 11, 각섬석 5, 운모 5 퍼센트')+'<p class="cap">지각을 이루는 광물의 비율. 자료마다 조금씩 달라요.'+('' if q else ' 장석과 석영은 밝고, 진한 막대는 어두운 광물입니다.')+'</p>'
def lump(x,y,c,k=1,s='#3b3f4a'):return f'<path d="M{x-30*k} {y+14*k}L{x-24*k} {y-12*k}L{x-4*k} {y-24*k}L{x+22*k} {y-16*k}L{x+32*k} {y+8*k}L{x+12*k} {y+22*k}Z" fill="{c}" stroke="{s}" stroke-width="2"/><path d="M{x-24*k} {y-12*k}L{x} {y-2*k}L{x+22*k} {y-16*k}M{x} {y-2*k}L{x+12*k} {y+22*k}" fill="none" stroke="{s}" stroke-width="1.500" opacity=".5"/>'
def streak():
    b=bg(400,232,'#f4f6fa')
    for i,(n,c,s,sn) in enumerate((('금','#f0c132','#e2ac12','노란색'),('황동석','#d9a93a','#33483a','녹흑색'),('황철석','#d8bd6c','#1d1d22','검은색'),('적철석','#4d4a52','#b0392b','붉은색'))):
        x=52+i*99;b+=lump(x,44,c)+t(x,88,n,16.5,INK,'middle')+f'<rect x="{x-43}" y="104" width="86" height="76" rx="8" fill="#fff" stroke="#c3cad8" stroke-width="2"/><path d="M{x-28} 164Q{x-8} 134 {x+28} 122" stroke="{s}" stroke-width="13" stroke-linecap="round" fill="none"/>'+t(x,204,sn,17,s if i else '#a97c00','middle')
    b+=t(200,225,'위는 덩어리의 색, 아래 하얀 조흔판의 색은 가루의 색',14.5,'#47516a','middle')
    return svg(400,232,b,'금은 노란색, 황동석은 녹흑색, 황철석은 검은색, 적철석은 붉은색 조흔색을 보인다')
def scratch():
    b=bg(400,150,'#eef6f3')+'<g transform="translate(46 34)"><path d="M0 60L40 20H150L110 60Z" fill="#fff" stroke="#7d8896" stroke-width="2.500"/><path d="M0 60V88H110V60M110 88L150 48V20" fill="#eef1f5" stroke="#7d8896" stroke-width="2.500"/><path d="M34 52L104 30" stroke="#c22f2f" stroke-width="4"/></g>'
    b+='<path d="M150 64L170 20L196 12L206 32L172 66Z" fill="#cfe0ee" stroke="#5d7690" stroke-width="2.500"/>'+t(212,30,'석영 (단단하다)',16,'#2d6a93')+t(112,142,'방해석 (무르다)',16,INK,'middle')+t(222,80,'흠이 난 쪽이 무르다',16.5,'#c22f2f')+t(222,108,'굳기: 석영 &gt; 방해석',16.5,INK)
    return svg(400,150,b,'석영으로 방해석을 긁으니 방해석에 흠이 났다')
def cleave(q=0):
    b=bg(400,166,'#f7f5fa')
    for i in range(5):b+=f'<path d="M{22+i*3} {92-i*14}L{52+i*3} {78-i*14}H{116+i*1}L{92+i*1} {92-i*14}Z" fill="{"#3f3a3a" if i%2 else "#5a5252"}" stroke="#c9b9a8" stroke-width="1.200"/>'
    b+='<path d="M150 88L166 42H236L220 88Z" fill="#f3f7fb" stroke="#6d7d90" stroke-width="2.500"/><path d="M166 42L186 28H256L236 42M256 28L240 74L220 88" fill="#e2eaf3" stroke="#6d7d90" stroke-width="2.500"/>'
    b+='<path d="M286 84L298 46L316 58L326 26L346 40L362 30L372 62L386 74L364 94L340 82L318 96Z" fill="#dbe8f2" stroke="#5d7690" stroke-width="2.500"/><path d="M316 58L340 82M346 40L340 82M326 60L364 60" stroke="#5d7690" stroke-width="1.500" fill="none"/>'
    for x,a,c,d in((70,'(가)','흑운모','얇은 판'),(204,'(나)','방해석','비스듬한 상자'),(336,'(다)','석영','불규칙하게 깨짐')):b+=t(x,120,a if q else c,18,INK,'middle')+t(x,146,d,15.5,'#7a3fa0' if x<300 else '#b0392b','middle')
    return svg(400,166,b,'얇은 판으로 쪼개진 것, 비스듬한 상자로 쪼개진 것, 불규칙하게 깨진 것')
def special():
    b=bg(400,176,'#f3f8fc')+lump(100,112,'#f4f6f8',1.300,'#7d8896')
    b+='<path d="M84 14H112V34L104 48H92L84 34Z" fill="#cfe8f6" stroke="#5d7690" stroke-width="2"/><path d="M98 54Q90 68 98 72Q106 68 98 54Z" fill="#6bb4e0"/>'
    for x,y,r in((84,84,6),(98,78,8),(114,84,5),(106,68,4),(88,70,4),(122,74,4)):b+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#6bb4e0" stroke-width="2"/>'
    b+=t(100,164,'방해석 + 묽은 염산 → 거품',14.5,INK,'middle')+lump(300,96,'#3b3f4a',1.300,'#1d1d22')
    for x,y,a in((262,64,-30),(296,54,5),(334,66,35),(350,110,80)):b+=f'<g transform="translate({x} {y}) rotate({a})"><path d="M-5 10V-12a5 5 0 0 1 10 0V8a3 3 0 0 1-6 0V-8" fill="none" stroke="#c22f2f" stroke-width="2.200"/></g>'
    b+=t(300,164,'자철석에 클립이 붙는다',14.5,INK,'middle')
    return svg(400,176,b,'방해석은 묽은 염산에 거품이 나고 자철석에는 클립이 붙는다')
def find(q=0):
    b=bg(400,238,'#f8f8fb')+bx(110,8,180,34,INK,['석영, 방해석, 흑운모, 자철석'],'#fff',13)
    b+='<path d="M200 42V56M104 56H296M104 56V68M296 56V68M104 132V144M52 144H156M52 144V160M156 144V160M296 132V144M244 144H348M244 144V160M348 144V160" stroke="#6b7590" stroke-width="2.500" fill="none"/>'
    b+=bx(20,68,168,64,'#fff',['밝은색','묽은 염산 → 거품?'],INK,15.5)+bx(212,68,168,64,'#e3e5ee',['어두운색','클립이 붙나?'],INK,15.5)
    for x,y,n in((52,'예','방해석'),(156,'아니요','석영'),(244,'예','자철석'),(348,'아니요','흑운모')):b+=t(x+(8 if x not in(52,244) else -8),157,y,13.5,'#47516a','start' if x not in(52,244) else 'end')+bx(x-39,176,78,46,('#e59a80','#a9c4dc','#7a7f8e','#7a7f8e')[(52,156,244,348).index(x)],['(가)(나)(다)(라)'[(52,156,244,348).index(x)*3:][:3] if q else n],INK if x<200 else '#fff',17)
    return svg(400,238,b.replace('V160','V174'),'색으로 나눈 뒤 밝은 것은 염산, 어두운 것은 클립으로 구별하는 순서도')
F.update(chalco=big('chalco','','돌 속에서 금빛으로 반짝이는 알갱이. 정체는 이 단원에서 밝혀집니다.','희고 분홍빛인 돌에 금빛 알갱이가 박힌 확대 사진'),
 joam=joam(),joamq=joam(1),light2='<div class="pair">'+ph('feldspar','분홍빛 광물의 확대 사진','장석(분홍색)')+ph('quartz','희고 투명한 돌 두 개','석영(흰색)')+'</div>',
 amethyst=big('amethyst','','보랏빛 석영, 자수정. 섞인 물질이 색을 바꾸었어요.','보라색 결정이 빽빽한 돌'),
 streak=streak(),streakq=table(['광물','겉보기 색','조흔색'],[['금','노란색','(가)'],['황동석','노란색','(나)'],['황철석','노란색','(다)']]),
 scratch=scratch(),cleave=cleave(),cleaveq=cleave(1),special=special(),find=find(),findq=find(1),
 calq=big('calcite','','투명하고 비스듬한 상자 모양으로 쪼개진 광물','투명한 비스듬한 상자 모양의 광물'),
 obsq=table(['','(가)','(나)','(다)'],[['색','투명','투명','검은색'],['염산','변화 없음','거품','변화 없음'],['부서진 모양','불규칙','비스듬한 상자','얇은 판']]))
