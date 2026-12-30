# 과학 23단원 물체의 색의 그림
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig17 import lab
from fig19 import ray
R,G,B='#e23b2e','#2fa84f','#2b6fe0';Y,C,M,K='#f7d417','#27bcc9','#d343b0','#2a2523'
def apple(x,y,c,k=1,d='#7a1c14',lf=GR):return f'<g transform="translate({x} {y}) scale({k})"><path d="M0 -18C-12 -32 -40 -24 -36 6C-33 32 -14 42 0 34C14 42 33 32 36 6C40 -24 12 -32 0 -18Z" fill="{c}" stroke="{d}" stroke-width="2.5"/><path d="M0 -18Q1 -32 7 -40" stroke="#5a3a22" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M6 -32Q18 -46 32 -36Q22 -24 6 -32Z" fill="{lf}"/></g>'
def bulb(x,y,c):return f'<path d="M{x-26} {y+22}L{x-9} {y}H{x+9}L{x+26} {y+22}Z" fill="#4b5568"/><ellipse cx="{x}" cy="{y+23}" rx="26" ry="6" fill="{c}" stroke="#4b5568" stroke-width="1.5"/>'
def two():
    b=''
    for i,(c,a,n,s,lf) in enumerate((('#fff6cf',R,'햇빛','빨갛게 보인다',GR),('#38c25f',K,'초록 불빛','검게 보인다','#38c25f'))):
        x=i*204+98;b+=f'<rect x="{x-98}" width="196" height="216" rx="14" fill="#2f3647"/><path d="M{x-24} 34L{x-84} 176H{x+84}L{x+24} 34Z" fill="{c}" opacity="{.9 if i==0 else .55}"/>'+bulb(x,10,c)+apple(x,124,a,1.05,'#7a1c14' if i==0 else '#0e0c0b',lf)+t(x,62,n,15.5,INK if i==0 else '#fff','middle')+t(x,202,s,18,'#fff','middle')
    return svg(400,216,b,'빨간 사과가 햇빛에서는 빨갛게, 초록 불빛에서는 검게 보인다')
def surf(x,y,c,on,n=''):
    """x를 가운데로: 세 빛이 들어와 on에 든 것만 되돌아간다"""
    b=f'<rect x="{x-50}" y="{y}" width="100" height="26" rx="5" fill="{c}" stroke="{INK}" stroke-width="1.8"/>'
    for i,k in enumerate((R,G,B)):
        X=x-18+i*17;b+=ray(X-28,y-74,X,y-2,k,3.6)
        if k in on:b+=ray(X,y-2,X+28,y-74,k,3.6,.62)
    return b
def refl():
    b=bg(400,196,'#fdfdfb')
    for i,(c,on,n,s) in enumerate(((R,(R,),'빨간 물체','빨강만 반사'),('#fff',(R,G,B),'흰 물체','모두 반사'),(K,(),'검은 물체','모두 흡수'))):
        x=68+i*132;b+=surf(x,104,c,on)+t(x,154,n,17,INK,'middle')+t(x,178,s,15.5,OR,'middle')
    return svg(400,196,b,'빨간 물체는 빨강 빛만, 흰 물체는 모든 빛을 반사하고, 검은 물체는 모두 흡수한다')
def lights():
    X=(112,186,260,334);b=bg(400,262,'#f7f8fc')
    for x,n,c in zip(X,('백색광','빨강','초록','파랑'),('#fff',R,G,B)):b+=f'<rect x="{x-32}" y="10" width="64" height="30" rx="15" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'+t(x,31,n,15,INK if c=='#fff' else '#fff','middle')
    for j,(n,cs) in enumerate((('빨간 사과',(R,R,K,K)),('초록 잎',(G,K,G,K)),('노란 바나나',(Y,R,G,K)),('흰 종이',('#fff',R,G,B)))):
        y=52+j*52
        L=n.split();b+=t(68,y+19,L[0],14.5,INK,'end')+t(68,y+37,L[1],14.5,INK,'end')
        for x,c in zip(X,cs):b+=f'<rect x="{x-32}" y="{y}" width="64" height="44" rx="9" fill="{c}" stroke="#9aa5b5" stroke-width="1.4"/>'+(t(x,y+28,'검정',14.5,'#fff','middle') if c==K else '')
    return svg(400,262,b,'빨간 사과, 초록 잎, 노란 바나나, 흰 종이가 백색광과 빨강, 초록, 파랑 불빛에서 보이는 색')+'<p class="cap">맨 위 줄은 비춘 불빛, 칸 속은 우리 눈에 보이는 색이에요.</p>'
def venn(q=0):
    P=((200,84,R),(156,158,G),(244,158,B));r=68;b=bg(400,240,'#1f2430')
    cl=lambda n,i:f'<clipPath id="{n}"><circle cx="{P[i][0]}" cy="{P[i][1]}" r="{r}"/></clipPath>'
    k='vq' if q else 'vn';b+=''.join(cl(f'{k}{i}',i) for i in range(3))+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x,y,c in P)
    N='#8d96a6';ov=lambda i,j,c:f'<g clip-path="url(#{k}{i})"><circle cx="{P[j][0]}" cy="{P[j][1]}" r="{r}" fill="{N if q else c}" stroke="#1f2430" stroke-width="{1.5 if q else 0}"/></g>'
    b+=ov(0,1,Y)+ov(0,2,M)+ov(1,2,C)+f'<g clip-path="url(#{k}0)"><g clip-path="url(#{k}1)"><circle cx="{P[2][0]}" cy="{P[2][1]}" r="{r}" fill="{"#c5cbd6" if q else "#fff"}"/></g></g>'
    b+=t(200,54,'빨강',18,'#fff','middle')+t(122,190,'초록',18,'#fff','middle')+t(278,190,'파랑',18,'#fff','middle')
    if q:b+=t(155,118,'A',20,INK,'middle')+t(245,118,'B',20,INK,'middle')+t(200,193,'C',20,INK,'middle')+t(200,141,'D',20,INK,'middle')
    else:b+=t(156,118,'노랑',15.5,INK,'middle')+t(244,118,'자홍',15.5,INK,'middle')+t(200,194,'청록',15.5,INK,'middle')+t(200,140,'흰색',15.5,INK,'middle')
    return svg(400,240,b,'빨강, 초록, 파랑 빛이 겹친 곳: 노랑, 자홍, 청록, 가운데는 흰색' if not q else '빨강과 초록이 겹친 A, 빨강과 파랑이 겹친 B, 초록과 파랑이 겹친 C, 셋이 겹친 D')
def pixel():
    b=bg(400,206,'#f4f8fc')+'<rect x="18" y="30" width="128" height="96" rx="10" fill="#22262f"/><rect x="26" y="38" width="112" height="80" fill="#8fc8ee"/>'
    import math
    b+=f'<path d="M82 88V118" stroke="{GR}" stroke-width="5"/>'+''.join(f'<ellipse cx="82" cy="58" rx="7" ry="13" fill="{Y}" transform="rotate({a} 82 72)"/>' for a in range(0,360,45))+'<circle cx="82" cy="72" r="10" fill="#7a4a1f"/>'
    b+=f'<circle cx="82" cy="54" r="7" fill="none" stroke="{INK}" stroke-width="2.5"/><path d="M88 50L196 22M86 60L196 168" stroke="{INK}" stroke-width="1.8" stroke-dasharray="5 4"/>'
    b+=f'<rect x="198" y="18" width="184" height="152" rx="12" fill="#11141b"/>'
    for i in range(3):
        for j in range(3):
            X,y=212+i*56,28+j*46
            b+=''.join(f'<rect x="{X+k*16}" y="{y}" width="13" height="38" rx="5" fill="{c}"/>' for k,c in enumerate((R,G,'#23304a')))
    return svg(400,206,b+t(82,152,'화면의 노란 꽃잎',15.5,INK,'middle')+t(290,192,'빨강과 초록 점만 켜져 있다',15.5,INK,'middle'),'화면의 노란 꽃잎을 크게 보면 빨강과 초록 점은 켜지고 파랑 점은 꺼져 있다')
def refq():
    return svg(400,150,bg(400,150,'#fdfdfb')+surf(200,96,'#c9ced8',(B,))+lab(120,54,'백색광',16,INK,'end')+lab(288,54,'반사된 빛',16,INK,'start')+t(200,142,'어떤 물체',15.5,INK,'middle'),'빨강, 초록, 파랑 빛이 물체에 들어와 파랑 빛만 반사된다')
def shadow():
    b=bg(400,216,'#f4f4f1')+'<rect x="30" y="16" width="340" height="12" fill="#fff" stroke="#8a94a6" stroke-width="2"/>'
    L=((90,R,'빨강'),(200,G,'초록'),(310,B,'파랑'));ox,oy=200,92
    for x,c,n in L:
        X=x+(ox-x)*(170-28)/(170-oy)
        if c==B:b+=ray(x,170,ox+6,oy+4,c,3)+f'<path d="M{ox} {oy}L{X:.0f} 30" stroke="#8a94a6" stroke-width="2.5" stroke-dasharray="6 5"/>'+f'<rect x="{X-14:.0f}" y="16" width="28" height="12" fill="#c9ced8" stroke="{INK}" stroke-width="2"/>'+lab(X-32,56,'?',24,'#c22f2f')
        else:b+=ray(x,170,110,30,c,3,.75)
        b+=f'<circle cx="{x}" cy="180" r="13" fill="{c}"/>'+t(x,210,n+' 빛',15,INK,'middle')
    b+=f'<circle cx="{ox}" cy="{oy}" r="9" fill="#6b5a48"/>'+lab(ox+16,oy+6,'막대',16,INK,'start')+t(378,46,'흰 벽',15,INK,'end')
    return svg(400,216,b,'빨강, 초록, 파랑 빛이 흰 벽을 비추고, 막대가 파랑 빛을 가려 벽에 그림자 부분이 생긴다')
F.update(apple23=two(),reflect23=refl(),lights23=lights(),rgb23=venn(),rgbq=venn(1),pixel23=pixel(),refq23=refq(),shadowq=shadow(),
 lightq=table(['','물체','불빛','보이는 색'],[['(가)','빨간 토마토','빨강','빨강'],['(나)','흰 종이','파랑','파랑'],['(다)','초록 잎','빨강','노랑'],['(라)','검은 우산','초록','검정']]))
