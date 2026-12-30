# 2단원의 그림 (과학 밀도, 역사 선사 시대)
from fig import F,svg,t,table,big,IMG
from fig1 import INK,OR,GR,box,ph
W='#8fd0f5';WL='#4f9fd0'
def bg(w,h,c='#eef7fd'):return f'<rect width="{w}" height="{h}" rx="16" fill="{c}"/>'
def logs():
    b=bg(400,190,'#e3f3fc')+'<path d="M40 40H360V158a14 14 0 0 1-14 14H54a14 14 0 0 1-14-14Z" fill="#fff"/><path d="M40 84H360V158a14 14 0 0 1-14 14H54a14 14 0 0 1-14-14Z" fill="#8fd0f5"/><path d="M40 40V158a14 14 0 0 0 14 14H346a14 14 0 0 0 14-14V40" fill="none" stroke="#7c93a8" stroke-width="4"/>'
    b+='<rect x="76" y="58" width="150" height="46" rx="8" fill="#b98552"/><ellipse cx="226" cy="81" rx="12" ry="23" fill="#e6c596" stroke="#9a6b3c" stroke-width="2"/><ellipse cx="226" cy="81" rx="5" ry="11" fill="none" stroke="#9a6b3c" stroke-width="2"/><path d="M92 72H190M104 90H200" stroke="#9a6b3c" stroke-width="2.500" stroke-linecap="round"/>'
    b+='<path d="M286 160H322" stroke="#5d6675" stroke-width="5"/><path d="M286 152V168" stroke="#5d6675" stroke-width="4"/><path d="M322 157.500L332 160L322 162.500Z" fill="#5d6675"/>'
    b+=t(151,130,'통나무: 무거운데 뜬다',17,'#17324a','middle')+t(300,122,'쇠못: 가벼운데',15,'#17324a','middle')+t(300,142,'가라앉는다',15,'#17324a','middle')
    return svg(400,190,b,'무거운 통나무는 물에 떠 있고 가벼운 쇠못은 바닥에 가라앉은 그림')
def cubes():
    b=bg(400,206,'#fdf8f4')
    for x,n,c,d,g,k in((70,'나무','#dcb583','#b98552','약 0.5 g',2),(200,'물','#a9dbf7','#5aaee0','1 g',3),(330,'철','#aab2c0','#6d7686','약 7.9 g',6)):
        b+=f'<path d="M{x-36} 62L{x-20} 46H{x+52}L{x+36} 62Z" fill="{c}" opacity=".65"/><path d="M{x+36} 62L{x+52} 46V118L{x+36} 134Z" fill="{d}"/><rect x="{x-36}" y="62" width="72" height="72" fill="{c}"/>'
        s=72/k
        for i in range(k):
            for j in range(k):b+=f'<circle cx="{x-36+s*(i+.5):.1f}" cy="{62+s*(j+.5):.1f}" r="{4.500 if k<6 else 4.200}" fill="{d}" stroke="#fff" stroke-width=".8"/>'
        b+=t(x+6,34,n,19,INK,'middle')+t(x,162,'1 cm³',15,'#5b6479','middle')+t(x,188,g,20,OR,'middle')
    return svg(400,206,b,'1 cm³로 크기가 같은 나무는 약 0.5 g, 물은 1 g, 철은 약 7.9 g')+'<p class="cap">점의 수는 빽빽한 정도를 견주어 보라고 그린 것이에요. 실제 알갱이의 수나 크기는 아닙니다.</p>'
def formula():
    b=bg(400,120,'#fff4ec')+t(92,72,'밀도',30,OR,'middle')+t(146,72,'=',28,INK,'middle')+t(262,46,'질량 (g)',24,INK,'middle')+'<path d="M180 62H344" stroke="#26304a" stroke-width="3.500" stroke-linecap="round"/>'+t(262,98,'부피 (cm³)',24,INK,'middle')
    return svg(400,120,b,'밀도는 질량 나누기 부피')
def cyl(x,y0,w,h,lo,hi,v,lab,step=10,obj='',z=15):
    # 눈금실린더. lo~hi mL를 높이 h에 그린다. v는 물 높이
    Y=lambda m:y0+h-(m-lo)/(hi-lo)*h
    b=f'<path d="M{x+2} {Y(v)-5}Q{x+w/2} {Y(v)+5} {x+w-2} {Y(v)-5}V{y0+h+14}H{x+2}Z" fill="{W}"/><path d="M{x+2} {Y(v)-5}Q{x+w/2} {Y(v)+5} {x+w-2} {Y(v)-5}" fill="none" stroke="{WL}" stroke-width="2"/>{obj}<path d="M{x} {y0-14}V{y0+h+14}H{x+w}V{y0-14}" fill="none" stroke="#7c93a8" stroke-width="3"/><rect x="{x-12}" y="{y0+h+14}" width="{w+24}" height="8" rx="3" fill="#aebccb"/>'
    m=lo
    while m<=hi+.01:
        L=m%step==0
        b+=f'<path d="M{x+w} {Y(m):.1f}H{x+w-(15 if L else 8)}" stroke="#47516a" stroke-width="{1.800 if L else 1.100}"/>'+(t(x+w+6,round(Y(m)+5,1),f'{m:g}',z,INK) if L else '')
        m+=1 if step==10 else step/5
    return b+t(x+w/2,y0+h+42,lab,16,INK,'middle')
def eye(x,y,c):return f'<path d="M{x-15} {y}Q{x} {y-13} {x+15} {y}Q{x} {y+13} {x-15} {y}Z" fill="#fff" stroke="{c}" stroke-width="2.500"/><circle cx="{x}" cy="{y}" r="5" fill="{c}"/>'
def read():
    b=bg(400,240)
    y=126
    b+=f'<path d="M92 {y-6}Q170 {y+8} 248 {y-6}V240H92Z" fill="{W}"/><path d="M92 {y-6}Q170 {y+8} 248 {y-6}" fill="none" stroke="{WL}" stroke-width="3"/><path d="M90 14V240M250 14V240" stroke="#7c93a8" stroke-width="4"/>'
    for i in range(11):
        yy=y+1+(5-i)*20;L=i in(0,5,10)
        b+=f'<path d="M248 {yy}H{212 if L else 228}" stroke="#47516a" stroke-width="{2.500 if L else 1.500}"/>'
        if i in(0,10):b+=t(206,yy+6,'20' if i==0 else '30',17,INK,'end')
    b+=t(206,y+7,'25',17,INK,'end')
    G='#137a4b';R='#c22f2f'
    b+=f'<path d="M214 {y+1}H318" stroke="{G}" stroke-width="2.500"/>'+eye(336,y+1,G)+t(336,y+30,'여기서!',16,G,'middle')
    b+=f'<path d="M214 {y+1}L318 44" stroke="{R}" stroke-width="1.800" stroke-dasharray="6 5"/>'+eye(334,38,R)+t(334,22,'위에서: 크게 읽음',14.500,R,'middle')
    b+=f'<path d="M214 {y+1}L318 208" stroke="{R}" stroke-width="1.800" stroke-dasharray="6 5"/>'+eye(334,212,R)+t(334,236,'아래: 작게 읽음',14.500,R,'middle')
    b+=t(46,y-22,'가장자리는',14.500,'#47516a','middle')+t(46,y-4,'조금 높다',14.500,'#47516a','middle')+f'<path d="M76 {y-8}H90" stroke="#47516a" stroke-width="2"/>'
    return svg(400,240,b,'눈높이를 물의 평평한 가운데 면에 맞추어 25 mL를 읽는 그림. 위에서 보면 크게, 아래에서 보면 작게 읽는다')
ROCK=lambda x,y:f'<path d="M{x-17} {y+6}L{x-12} {y-10}L{x+3} {y-14}L{x+17} {y-4}L{x+14} {y+11}L{x-6} {y+14}Z" fill="#8d8478" stroke="#5f574d" stroke-width="2"/>'
def stone(q=0):
    a,c=(35,50) if q else(20,30);lo,hi=(20,60) if q else(0,40)
    b=bg(400,252)+cyl(64,34,54,160,lo,hi,a,'넣기 전')+cyl(246,34,54,160,lo,hi,c,'돌을 넣은 뒤',obj=f'<path d="M273 10V166" stroke="#5f574d" stroke-width="1.600"/>'+ROCK(273,180))
    b+='<path d="M166 110H206" stroke="#6b7590" stroke-width="4"/><path d="M204 101L218 110L204 119Z" fill="#6b7590"/>'
    if not q:
        Y=lambda m:34+160-(m/40)*160
        b+=f'<path d="M340 {Y(30)}H352V{Y(20)}H340" fill="none" stroke="{OR}" stroke-width="3"/>'+t(358,Y(25)-2,'10 mL',15,OR)+t(358,Y(25)+16,'늘어남',13,OR)
    return svg(400,252,b,f'물 {a} mL에 돌을 넣자 {c} mL가 된 눈금실린더 그림')+'<p class="cap">눈금의 단위는 mL입니다.</p>'
def graph(q=0):
    x0,y0=62,214;X=lambda v:x0+v*(300/22);mx=50 if q else 100;Y=lambda g:y0-g*(180/(mx*1.08))
    b=bg(400,262,'#fdfdfb')
    for v in range(0,21,5):b+=f'<path d="M{X(v)} {y0}V30" stroke="#e1e5ec"/>'+t(X(v),y0+20,str(v),15,INK,'middle')
    for g in range(0,mx+1,mx//5):b+=f'<path d="M{x0} {Y(g)}H{X(21)}" stroke="#e1e5ec"/>'+t(x0-7,Y(g)+5,str(g),15,INK,'end')
    b+=f'<path d="M{x0} 24V{y0}H376" fill="none" stroke="{INK}" stroke-width="2.500"/>'+t(x0-44,18,'질량(g)',15)+t(384,y0+42,'부피(cm³)',15,INK,'end')
    a,c=(4,2) if q else(8,3);ea=min(20,mx/a)
    for d,e,col,n in((a,ea,'#c94a17','A'),(c,20,'#2a6fdb','B')):
        b+=f'<path d="M{x0} {y0}L{X(e)} {Y(d*e)}" stroke="{col}" stroke-width="3.500"/>'+t(X(e)+7,Y(d*e)+(4 if n=='A' else -4),n,20,col)
        for v in(5,10):b+=f'<circle cx="{X(v)}" cy="{Y(d*v)}" r="5" fill="{col}"/>'
    if not q:b+=f'<path d="M{X(10)} {y0}V{Y(80)}" stroke="#6b7590" stroke-width="1.800" stroke-dasharray="5 4"/>'+t(X(10)+9,Y(80)+16,'80 g',15,'#c94a17')+t(X(10)+9,Y(30)+17,'30 g',15,'#2a6fdb')
    return svg(400,262,b,'가로축은 부피, 세로축은 질량. A 직선이 B 직선보다 가파르다')
def layers():
    b=bg(400,262,'#f4f8fc')
    for y,h,c in((52,58,'#f7d774'),(110,62,'#a9dbf7')):b+=f'<rect x="52" y="{y}" width="146" height="{h}" fill="{c}"/>'
    b+='<path d="M50 172H200V226a14 14 0 0 1-14 14H64a14 14 0 0 1-14-14Z" fill="#d58a2c"/><path d="M50 26V226a14 14 0 0 0 14 14H186a14 14 0 0 0 14-14V26" fill="none" stroke="#7c93a8" stroke-width="4"/>'
    b+='<rect x="106" y="34" width="38" height="24" rx="5" fill="#c79a63" stroke="#94683a" stroke-width="2"/><circle cx="125" cy="168" r="14" fill="#7b4b94" stroke="#583069" stroke-width="2"/><circle cx="125" cy="224" r="13" fill="#7f8797" stroke="#535b69" stroke-width="2"/>'
    for y,n,d,c in((46,'코르크','약 0.2','#94683a'),(168,'포도알','약 1.1','#583069'),(224,'쇠구슬','약 7.9','#535b69')):
        b+=f'<path d="M{146 if n=="코르크" else 141} {y}H216" stroke="{c}" stroke-width="1.800"/>'+t(222,y+6,f'{n} {d}',16.500,c)
    for y,n,d in((88,'식용유','약 0.9'),(138,'물','1.0'),(200,'꿀','약 1.4')):b+=t(222,y+6,f'{n} {d}',19,INK)+f'<path d="M202 {y}H214" stroke="{INK}" stroke-width="3"/>'
    b+=t(372,60,'작다',15,GR,'middle')+f'<path d="M372 70V206" stroke="{GR}" stroke-width="3"/><path d="M365 204L372 218L379 204Z" fill="{GR}"/>'+t(372,238,'크다',15,GR,'middle')
    return svg(400,262,b,'위에서부터 식용유, 물, 꿀이 층을 이루고 코르크는 맨 위, 포도알은 물과 꿀 사이, 쇠구슬은 바닥에 있다')+'<p class="cap">숫자는 밀도(g/cm³)입니다. 외우지 않아도 돼요. 물이 1이라는 것만 기억하세요.</p>'
def layerq():
    b=bg(400,196,'#f4f8fc')
    for i,(c,n) in enumerate((('#f7d774','A'),('#cfe8d2','B'),('#a9dbf7','C'),('#d58a2c','D'))):b+=f'<rect x="132" y="{36+i*34}" width="136" height="34" fill="{c}"/>'+t(200,59+i*34,n,20,INK,'middle')
    b+='<path d="M130 18V172H270V18" fill="none" stroke="#7c93a8" stroke-width="4"/>'
    return svg(400,196,b,'위에서부터 액체 A, B, C, D가 층을 이룬 컵')
def egg():
    b=bg(400,186,'#f4f8fc')
    for x,c,y,n,m in((104,'#a9dbf7',126,'물','달걀이 가라앉는다'),(296,'#7fbfe6',74,'소금을 많이 녹인 물','달걀이 뜬다')):
        b+=f'<rect x="{x-60}" y="66" width="120" height="82" fill="{c}"/><path d="M{x-62} 40V150H{x+62}V40" fill="none" stroke="#7c93a8" stroke-width="4"/><ellipse cx="{x}" cy="{y}" rx="26" ry="19" fill="#f3d3b0" stroke="#c99b6a" stroke-width="2"/>'+t(x,28,n,17,INK,'middle')+t(x,174,m,16,OR,'middle')
    return svg(400,186,b,'달걀이 물에서는 바닥에 가라앉고 소금물에서는 위에 떠 있다')
def ice():
    b=bg(400,222,'#eef7fd')
    b+=f'<rect x="58" y="80" width="96" height="100" fill="{W}"/><path d="M56 40V182H156V40" fill="none" stroke="#7c93a8" stroke-width="4"/><rect x="248" y="71" width="96" height="109" fill="#e9f6ff" stroke="#b7d9ee" stroke-width="2"/><path d="M262 90L282 120M300 84L322 132M270 142L300 166" stroke="#b7d9ee" stroke-width="3"/><path d="M246 40V182H346V40" fill="none" stroke="#7c93a8" stroke-width="4"/>'
    b+=f'<path d="M156 80H246" stroke="{OR}" stroke-width="2" stroke-dasharray="6 5"/><path d="M180 126H214" stroke="#6b7590" stroke-width="4"/><path d="M212 117L226 126L212 135Z" fill="#6b7590"/>'+t(201,112,'언다',16,INK,'middle')+t(106,28,'물 100 g',18,INK,'middle')+t(296,28,'얼음 100 g',18,INK,'middle')+t(106,208,'100 cm³',17,INK,'middle')+t(296,208,'약 109 cm³',17,OR,'middle')
    return svg(400,222,b,'물 100 g은 100 세제곱센티미터이고 얼면 약 109 세제곱센티미터로 늘어난다')+table(['','질량','부피','밀도'],[['물','100 g','100 cm³','1.0 g/cm³'],['얼음','100 g','약 109 cm³','약 0.92 g/cm³']])
def gas():
    b='<defs><linearGradient id="sk2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe9fb"/><stop offset="1" stop-color="#f3fafe"/></linearGradient></defs><rect width="400" height="216" rx="16" fill="url(#sk2)"/><path d="M0 182H400V200a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#bcd9a8"/>'
    b+='<ellipse cx="82" cy="66" rx="32" ry="38" fill="#e2574c"/><path d="M82 104L77 112H87Z" fill="#b93d33"/><path d="M82 112Q74 140 84 178" fill="none" stroke="#6b7590" stroke-width="2"/>'+f'<path d="M126 84V44" stroke="{OR}" stroke-width="4"/><path d="M118 46L126 30L134 46Z" fill="{OR}"/>'
    b+='<ellipse cx="296" cy="146" rx="32" ry="38" fill="#4d8fd6"/><path d="M296 184L291 191H301Z" fill="#2f6bab"/>'+f'<path d="M340 86V126" stroke="{OR}" stroke-width="4"/><path d="M332 124L340 140L348 124Z" fill="{OR}"/>'
    b+=t(142,64,'헬륨 풍선',17)+t(142,86,'공기보다 밀도가 작다',15)
    b+=t(250,136,'이산화 탄소 풍선',17,INK,'end')+t(250,158,'공기보다 밀도가 크다',15,INK,'end')
    return svg(400,216,b,'헬륨 풍선은 떠오르고 이산화 탄소를 넣은 풍선은 가라앉는다')
def dtable():return table(['물질','질량(g)','부피(cm³)'],[['A','20','10'],['B','30','60'],['C','50','10'],['D','50','20'],['E','80','80']])
def flo():return table(['물질','밀도(g/cm³)'],[['(가)','0.24'],['(나)','2.7'],['(다)','1.3'],['(라)','0.92']])
def xyz():return table(['액체','질량(g)','부피(mL)'],[['X','40','50'],['Y','30','30'],['Z','28','20']])
F.update(logs=logs(),cubes=cubes(),formula=formula(),read=read(),stone=stone(),stoneq=stone(1),graph=graph(),graphq=graph(1),layers=layers(),layerq=layerq(),egg=egg(),ice=ice(),gas=gas(),dtable=dtable(),float=flo(),xyz=xyz())
# ── 역사 2단원 ──
def day():
    b=bg(400,176,'#f1f8f5')
    X=lambda h:30+h/24*340
    b+=f'<rect x="30" y="70" width="340" height="26" rx="13" fill="#d9c7a5"/>'+t(180,89,'사냥과 채집으로 산 때',16,'#5a4420','middle')+'<rect x="364" y="66" width="7" height="34" rx="2" fill="#c94a17"/>'
    for h in(0,6,12,18,24):b+=f'<path d="M{X(h)} 100V108" stroke="{INK}" stroke-width="2"/>'+t(X(h),126,f'{h}시',15,INK,'middle' if h else 'middle')
    b+=t(30,30,'두 발로 걷던',15,INK)+t(30,49,'먼 조상 (0시)',15,INK)+f'<path d="M36 54V68" stroke="{INK}" stroke-width="2"/>'
    b+=t(372,30,'농사 시작',17,'#c94a17','end')+t(372,50,'밤 11시 56분쯤',15,'#c94a17','end')+'<path d="M367 54V65" stroke="#c94a17" stroke-width="2"/>'
    b+=t(200,158,'약 390만 년을 하루로 줄인 그림',14.500,'#47516a','middle')
    return svg(400,176,b,'약 390만 년을 하루로 줄이면 농사는 밤 11시 56분쯤 시작된다')
def evo():
    b=bg(400,262,'#fdf8f0')+'<path d="M16 186H384" stroke="#c8b48c" stroke-width="3"/>'
    C='#8a6a48'
    # 자세와 키를 다르게 한 사람 모양
    def man(x,h,lean,ex=''):
        g=186;s=h/100
        P=lambda a,b:f'{x+a*s:.1f} {g-b*s:.1f}'
        o=f'<g stroke="{C}" stroke-linecap="round" stroke-linejoin="round" fill="none"><path d="M{P(-10,2)}L{P(-4-lean*.2,26)}L{P(-2,50)}L{P(6-lean*.1,26)}L{P(13,2)}" stroke-width="{11*s:.1f}"/><path d="M{P(-2,50)}L{P(lean*.8,76)}" stroke-width="{19*s:.1f}"/><path d="M{P(lean*.8,76)}L{P(lean*.8+14,58)}L{P(lean*.8+22,48)}" stroke-width="{8*s:.1f}"/><path d="M{P(lean*.8,76)}L{P(lean*.8-8,58)}L{P(lean*.8-4,44)}" stroke-width="{8*s:.1f}"/></g><circle cx="{x+lean*1.25*s:.1f}" cy="{g-93*s:.1f}" r="{11*s:.1f}" fill="{C}"/>'
        return o+ex
    fire='<path d="M178 180Q168 164 180 150Q182 160 188 154Q196 168 188 180Z" fill="#e8622a"/><path d="M181 180Q177 171 183 164Q189 172 186 180Z" fill="#ffd24a"/>'
    D=((54,76,14,'오스트랄로','피테쿠스','두 발로 걷기'),(150,112,4,'호모','에렉투스','불'),(248,108,5,'호모 네안데르','탈렌시스','죽은 사람을 묻음'),(346,120,0,'호모','사피엔스','동굴 벽화'))
    for i,(x,h,l,a,c,k) in enumerate(D):
        b+=man(x,h,l,fire if i==1 else '')+t(x,208,a,14.500,INK,'middle')+t(x,226,c,14.500,INK,'middle')+t(x,250,k,14 if i==2 else 16,OR,'middle')
        b+=f'<circle cx="{x}" cy="24" r="14" fill="{OR}"/>'+t(x,30,'오에네사'[i],16,'#fff','middle')
    for x in(102,199,297):b+=f'<path d="M{x-14} 24H{x+8}" stroke="#a98f63" stroke-width="3"/><path d="M{x+6} 17L{x+17} 24L{x+6} 31Z" fill="#a98f63"/>'
    return svg(400,262,b,'나타난 순서: 오스트랄로피테쿠스, 호모 에렉투스, 호모 네안데르탈렌시스, 호모 사피엔스')
def chain():
    L=(('날씨가 따뜻해졌다','빙하기가 끝나다'),('씨앗을 심고 짐승을 길렀다','농경과 목축'),('한곳에 머물렀다','가꾸고 거두고 보관하려고'),('마을이 생기고 사람이 늘었다','움집, 토기, 간석기'))
    b=bg(400,300,'#f1f8f5')
    for i,(a,c) in enumerate(L):
        y=14+i*72
        b+=f'<rect x="34" y="{y}" width="332" height="54" rx="14" fill="{("#fff","#ffe9d9")[i==1]}" stroke="{("#a9c9bb",OR)[i==1]}" stroke-width="2"/>'+t(200,y+24,a,18,INK,'middle')+t(200,y+45,c,15,OR if i==1 else GR,'middle')
        if i<3:b+=f'<path d="M191 {y+57}H209L200 {y+69}Z" fill="#6b7590"/>'
    return svg(400,300,b,'날씨가 따뜻해짐, 농경과 목축, 한곳에 머무름, 마을의 순서')
def movehouse():
    b=bg(400,196,'#eef6e6')+'<path d="M0 150H400V180a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#c9a877"/>'
    b+='<path d="M50 150L96 66L142 150" fill="#8fae6a" stroke="#6f5334" stroke-width="4" stroke-linejoin="round"/><path d="M68 150L104 62M124 150L88 62M84 150L98 66" stroke="#6f5334" stroke-width="3"/><path d="M84 150L96 116L110 150Z" fill="#4a3a26"/>'
    b+='<path d="M222 150H234V174H366V150H378L300 50Z" fill="#d8b36a" stroke="#8a6a34" stroke-width="3" stroke-linejoin="round"/><path d="M262 174V126L300 96L338 126V174Z" fill="#5b4630"/><path d="M262 174V126M338 174V126" stroke="#8a6a34" stroke-width="4"/><path d="M286 172H314" stroke="#8d8478" stroke-width="7" stroke-linecap="round"/><path d="M294 168Q288 154 299 144Q302 152 306 149Q312 160 306 168Z" fill="#f08a2a"/>'
    b+=t(96,30,'막집 (구석기)',18,INK,'middle')+t(96,50,'잠깐 머문다',15,GR,'middle')+t(300,26,'움집 (신석기)',18,INK,'middle')+t(300,44,'땅을 파고 화덕을 둔다',15,OR,'middle')
    return svg(400,196,b,'나뭇가지로 지은 막집과 땅을 파고 가운데 화덕을 둔 움집')
def handaxe(q=0):return big('biface','','' if q else '주먹도끼. 가장자리를 떼어 낸 자국이 울퉁불퉁하게 남아 있어요. 같은 도끼를 앞과 옆에서 찍은 사진입니다.','돌을 떼어 내어 만든 도구 사진')
F.update(day=day(),evo=evo(),chain=chain(),house=movehouse(),hand=handaxe(),handq=handaxe(1))
def quernsvg():
    b='<rect width="200" height="134" fill="#eee9e0"/><path d="M16 92Q30 70 60 74Q104 86 150 72Q178 68 186 90Q188 112 150 118Q70 124 28 114Q14 108 16 92Z" fill="#a79c8d" stroke="#7a7064" stroke-width="3"/><path d="M44 82Q104 96 160 80" fill="none" stroke="#d2c8b8" stroke-width="7" stroke-linecap="round"/><rect x="62" y="54" width="84" height="27" rx="13" fill="#8c8174" stroke="#5f574d" stroke-width="3" transform="rotate(-4 104 67)"/>'
    b+=t(104,40,'갈돌',18,INK,'middle')+t(150,108,'갈판',18,'#fff','middle')
    return f'<svg viewBox="0 0 200 134" role="img" aria-label="갈판 위에 갈돌을 올려 놓은 그림">{b}</svg>'
F.update(art='<div class="pair">'+ph('lascaux','소와 말과 사슴을 그린 동굴 벽화 사진','라스코 동굴 벽화 (프랑스)')+ph('venus','작은 여인 조각 사진','빌렌도르프의 비너스<br>(오스트리아, 높이 약 11 cm)',' style="object-fit:contain;background:#000"')+'</div>',
 neo='<div class="tri">'+ph('polax','겉이 매끈한 돌도끼 사진','갈아서 만든 돌도끼<br>(끝이 깨져 있음)')+f'<figure>{quernsvg()}<figcaption>갈돌과 갈판 (그림)</figcaption></figure>'+ph('togi','신석기 시대 토기 사진','신석기 토기 (부산)')+'</div>',
 potq=big('togi','','','겉에 무늬가 있는 토기 사진'))
