# 역사 5단원 그리스의 그림
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR,ph
from fig2 import bg
from fig3h import Map
SEA='#1f6fa8';AT='#2a6fdb';SP='#c22f2f'
def mt(m,l,a,k=1):x,y=m.X(l),m.Y(a);m.b+=f'<path d="M{x-9*k:.1f} {y+6*k:.1f}L{x:.1f} {y-8*k:.1f}L{x+9*k:.1f} {y+6*k:.1f}Z" fill="#b59b6a" stroke="#8d7648" stroke-width="1"/>'
ISL=((26.25,39.2,10,6),(26.05,38.4,4,8),(26.8,37.72,7,4),(25.5,37.05,5,6),(25.15,37.05,4,4),(24.85,37.85,4,7),(25.2,39.9,6,5),(24.95,37.45,3,3),(25.4,36.75,4,3),(24.45,36.7,4,3),(24.4,37.1,3,4),(25.95,36.85,5,3),(27.1,36.8,6,3),(28,36.25,6,9),(24.55,38.85,4,5),(24.65,40.68,6,5),(20.6,38.25,6,7),(20.75,37.78,5,4),(23,36.25,3,6),(24.95,37.62,3,3),(25.4,37.44,3,2))
def isl(m):
    for l,a,w,h in ISL:m.b+=f'<ellipse cx="{m.X(l):.1f}" cy="{m.Y(a):.1f}" rx="{w}" ry="{h}" fill="#efe6d2" stroke="#c9b88f"/>'
def greece():
    m=Map(19.6,28.6,35.9,41.4);isl(m)
    for l,a in((21.2,40.3),(21,39.6),(21.6,39),(21.9,38.6),(22.6,38.75),(22.3,37.95),(21.9,37.5),(22.4,40),(23.9,41),(22,37.95),(21.3,40.9)):mt(m,l,a)
    m.dot(23.72,37.98,'아테네',18,9,8,AT);m.dot(22.43,37.07,'스파르타',18,-6,24,SP);m.dot(21.63,37.64,'올림피아',15,-8,5,INK,'end')
    m.tx(25.1,39.2,'에게해',17,SEA);m.tx(22.6,40.75,'마케도니아',15.5,'#6b5312');m.tx(27.7,38.75,'페르시아',15.5,'#8a4d00');m.tx(20.4,36.4,'지중해',15,SEA)
    m.tx(20.4,41.1,'▲ 산',14,'#8d7648')
    return m.end('산이 많고 섬이 많은 그리스에 아테네, 스파르타, 올림피아가 있는 지도')+'<p class="cap">산과 섬이 많아 폴리스가 따로따로 자랐어요. 산의 자리는 대략 나타냈습니다.</p>'
def polis():
    b='<rect width="400" height="236" rx="16" fill="#e3f3fc"/><path d="M0 176Q200 150 400 176V220a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#d9e6b8"/><path d="M116 170L146 88H254L284 170Z" fill="#c9b489"/>'
    b+='<path d="M158 58L200 38L242 58Z" fill="#fdfaf2" stroke="#9c8c66" stroke-width="2"/>'+''.join(f'<rect x="{164+i*14}" y="60" width="7" height="24" fill="#fdfaf2" stroke="#9c8c66" stroke-width="1.500"/>' for i in range(6))+'<rect x="156" y="84" width="88" height="6" fill="#e9dfc6" stroke="#9c8c66" stroke-width="1.500"/>'
    b+='<ellipse cx="200" cy="186" rx="66" ry="14" fill="#f3e3bd" stroke="#b99a62" stroke-width="2"/>'
    for x,c in((164,'#c94a17'),(182,'#2f8f6b'),(202,'#2a6fdb'),(220,'#8f5a2b'),(238,'#7b5aa6')):b+=f'<circle cx="{x}" cy="174" r="5" fill="#f0c9a0"/><path d="M{x-6} 190Q{x} 174 {x+6} 190Z" fill="{c}"/>'
    for x in(30,60,322,352):b+=f'<rect x="{x-11}" y="166" width="24" height="18" fill="#fff" stroke="#9c8c66" stroke-width="1.500"/><path d="M{x-15} 167L{x+1} 154L{x+17} 167Z" fill="{OR}"/>'
    b+=f'<path d="M252 62H284" stroke="{INK}" stroke-width="2"/>'+t(290,58,'아크로폴리스',16.500,INK)+t(290,78,'신전, 피하는 곳',14.500,'#47516a')+t(200,222,'아고라: 시장, 모임',16.500,INK,'middle')+t(46,146,'집과 밭',14.500,'#47516a','middle')
    return svg(400,236,b,'높은 언덕 아크로폴리스에 신전이 있고 아래에 광장 아고라가 있다')
def stairs():
    b=bg(400,266,'#f7f8fc');P=(('솔론','재산에 따라','권리를 나눔','기원전 594'),('페이시스/트라토스','참주가','혼자 다스림','기원전 6세기 중반'),('클레이스/테네스','도편 추방제','참주를 막음','기원전 508'),('페리클레스','민주 정치의','전성기','기원전 5세기 중반'))
    H=(74,46,134,172);C=('#5b8fd0','#9aa3b2','#2f8f6b',OR)
    for i,((n,a,c,y),h) in enumerate(zip(P,H)):
        x=10+i*96;T=240-h;b+=f'<rect x="{x}" y="{T}" width="92" height="{h}" rx="8" fill="{C[i]}"/>'
        n,k=(n+'/').split('/')[:2];d=18 if k and h>60 else 0
        if k:b+=t(x+46,T+(38 if h<60 else 42),k,15,'#fff','middle')
        if h<60:b+=t(x+46,T+20,n,15,'#fff','middle')+t(x+46,T-26,a,14.500,INK,'middle')+t(x+46,T-8,c,14.500,INK,'middle')
        else:b+=t(x+46,T+24,n,16 if not k else 15,'#fff','middle')+t(x+46,T+46+d,a,14,'#fff','middle')+t(x+46,T+64+d,c,14,'#fff','middle')
        b+=t(x+46,257,'솔페클페'[i],16,C[i],'middle')
    b+=t(16,30,'민주 정치가 자란 정도',16,INK)+f'<path d="M20 44V96" stroke="{INK}" stroke-width="2.500"/><path d="M14 50L20 40L26 50Z" fill="{INK}"/>'
    return svg(400,266,b,'솔론, 페이시스트라토스, 클레이스테네스, 페리클레스의 차례. 참주 때 한 번 내려갔다가 다시 올라간다')
def shard(q=0):
    b=bg(400,190,'#f7f3ec')+'<path d="M96 36L196 22L286 40L308 92L270 146L176 160L104 132L84 84Z" fill="#c8733f" stroke="#7a3f1c" stroke-width="3"/><path d="M96 36L196 22L286 40L280 52L196 34L102 48Z" fill="#dd9562"/>'
    g='style="font-family:Arial,sans-serif;letter-spacing:3px"'
    b+=f'<text x="196" y="86" font-size="24" fill="#3a1c0a" text-anchor="middle" {g}>ΘΕΜΙΣΘΟ</text><text x="196" y="116" font-size="24" fill="#3a1c0a" text-anchor="middle" {g}>ΚΛΕΣ</text>'
    if not q:b+=t(196,182,'“테미스토클레스”라고 새긴 조각',16,INK,'middle')
    return svg(400,190,b,'사람 이름을 새긴 도자기 조각')+('' if q else '<p class="cap">실제로 나온 조각을 본떠 그렸어요. 살라미스 해전을 이끈 영웅도 뒤에 추방되었습니다. 6000표가 기준이었어요.</p>')
speech='<div class="kings one"><div class="k1"><b>페리클레스의 연설</b><p>“우리의 정치는 몇 사람이 아니라 <b>모든 시민</b>을 위한 것이므로 민주 정치라고 부릅니다. 나라에 도움이 될 재주가 있다면 <b>가난하다고 막히는 일이 없습니다.</b> 우리는 나랏일에 관심이 없는 사람을 쓸모없는 사람으로 여깁니다.”</p></div></div><p class="cap">투키디데스의 역사책에 전하는 내용을 쉬운 말로 줄여 옮긴 것이에요.</p>'
def citizen():
    b=bg(400,176,'#fdfaf4')
    P=[AT]*1+['#e39ab0']*4+['#b9a27d']*3+['#9aa3b2']*2
    P=[(AT,'시민')]+[('#d98ba4','가족')]*4+[('#a9905f','노예')]*4+[('#8f98a8','외국인')]
    for i,(c,n) in enumerate(P):
        x=30+i*38;b+=f'<circle cx="{x}" cy="44" r="11" fill="{c}"/><path d="M{x-15} 98V78Q{x} 50 {x+15} 78V98Z" fill="{c}"/>'
    b+=f'<rect x="10" y="22" width="40" height="86" rx="10" fill="none" stroke="{OR}" stroke-width="3"/>'
    b+=t(12,132,'성인 남자 시민',15,AT)+t(12,152,'→ 민회 참여',15,OR)+t(154,132,'시민의 아내와 아이',15,'#a8506c','middle') .replace('x="154"','x="170"')+t(277,152,'노예',15,'#7a6330','middle')+t(372,132,'외국인',15,'#5d6675','middle')
    return svg(400,176,b,'아테네에 사는 사람 열 명 가운데 한 명쯤만 성인 남자 시민이다')+'<p class="cap">열 명으로 줄여 어림한 것이에요. 학자마다 숫자가 조금씩 다릅니다.</p>'
def wars(q=0):
    m=Map(20,29,35.9,41.4);isl(m)
    for l,a,rx,ry,r in((26.2,38.9,86,38,62),(25.2,37.4,66,24,12),(24.6,40.3,56,17,0)):m.blob(l,a,rx,ry,AT,.26,r)
    m.blob(22.2,37.35,38,34,SP,.42,0)
    if q:m.dot(23.72,37.98,'아테네',16,8,-8,INK);m.dot(22.43,37.07,'스파르타',16,-4,24,INK);m.tx(26.2,39.4,'(가)',22,AT);m.tx(21.1,37.95,'(나)',22,SP)
    else:
        m.dot(23.72,37.98,'아테네',17,8,-8,AT);m.dot(22.43,37.07,'스파르타',17,-4,24,SP);m.dot(25.27,37.4,'델로스섬',14,8,6)
        m.tx(26,39.5,'델로스 동맹',19,AT);m.tx(26,38.95,'우두머리 아테네',14.5,AT);m.tx(21.9,38.75,'펠로폰네소스 동맹',16.5,SP);m.tx(21.9,38.3,'우두머리 스파르타',14.5,SP)
    m.tx(22.6,40.75,'마케도니아',15,'#6b5312')
    return m.end('에게해 둘레의 델로스 동맹과 펠로폰네소스반도의 펠로폰네소스 동맹')+('' if q else '<p class="cap">두 동맹의 중심이 되는 곳을 대략 나타냈어요.</p>')
F.update(greece=greece(),polis=polis(),stairs=stairs(),shard=shard(),shardq=shard(1),speech=speech,citizen=citizen(),twowars=wars(),twowarsq=wars(1),
 games=big('dalligi','','달리기 선수를 그린 항아리. 아테네 운동 경기의 상으로 주었어요.','힘껏 달리는 세 선수를 검게 그린 항아리 사진'),
 helmet=big('tugu','','스스로 갖추어야 했던 청동 투구 (코린토스식)','눈과 코만 드러나는 푸른빛 청동 투구 사진'),
 owl=big('olppaemi','','아테네의 은화. 앞면은 아테나 여신, 뒷면은 올빼미예요. 지중해 곳곳에서 쓰였습니다.','여신의 옆얼굴과 올빼미를 새긴 은화 사진'),
 culture='<div class="pair">'+ph('parth','언덕 위에 기둥이 늘어선 신전 그림','파르테논 신전. 1871년에 화가가 그린 모습')+ph('herodo','수염이 난 남자의 대리석 흉상 사진','헤로도토스. 로마 사람이 본떠 만든 흉상')+'</div>',
 spartaq=table(['','아테네','스파르타'],[['정치','(가)','군사 통치'],['강한 군대','해군','(나)'],['먹고사는 길','장사','농사']]),
 popq=table(['무리','사람 수(어림)'],[['성인 남자 시민','4만 명'],['시민의 아내와 아이','11만 명'],['외국인','4만 명'],['노예','11만 명']]))
