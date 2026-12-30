# 과학 6단원 밀도 차로 나누기의 그림
from fig import F,svg,t,table
from fig1 import INK,OR,GR
from fig2 import bg,W
from fig3 import glass,AX,BL
def seed(x,y,k):  # 볍씨. k=0 좋은 볍씨, 1 덜 여문 것
    c=('#d9962f','#efe0ae')[k];return f'<ellipse cx="{x}" cy="{y}" rx="10" ry="5.500" fill="{c}" stroke="#8d6a26" stroke-width="1.500"/><path d="M{x-6} {y}H{x+6}" stroke="#8d6a26" stroke-width="1"/>'
def rice(q=0):
    b=bg(400,214,'#f4f8fc')
    for x,s,c in((26,0,W),(226,1,'#7cb8dc')):
        b+=glass(x,40,148,118,56,c)
        for i,(dx,dy) in enumerate(((26,148),(50,149),(74,147),(98,149),(122,148))):b+=seed(x+dx,dy,0)
        for i,dx in enumerate((38,64,88,112)):b+=seed(x+dx,60 if s else 136,1)
    n=('(가) 물','(나) 소금물') if q else ('물','소금물')
    b+=t(100,28,n[0],18,INK,'middle')+t(300,28,n[1],18,INK,'middle')
    if not q:b+=t(100,186,'모두 가라앉는다',16,INK,'middle')+t(300,186,'덜 여문 것만 뜬다',16,OR,'middle')+t(300,206,'→ 가라앉은 것을 심는다',14.500,GR,'middle')+seed(36,203,0)+t(52,208,'좋은 것',14,INK)+seed(122,203,1)+t(138,208,'덜 여문 것',14,INK)
    return svg(400,214 if not q else 172,b,'물에서는 볍씨가 모두 가라앉고 소금물에서는 덜 여문 볍씨만 뜬다')
def between():
    b=bg(400,218,'#fdfdfb')
    for i,(n,v,r,o) in enumerate((('밀도가 둘보다 작은 액체','0.8',(0,0),0),('밀도가 둘의 사이인 액체','1.0',(1,0),1),('밀도가 둘보다 큰 액체','1.3',(1,1),0))):
        x=20+i*128;b+=glass(x,40,104,104,56,'#bfe3f8' if not o else W)
        for k,(c,m) in enumerate((('#f3a15f','0.9'),('#7b8fb5','1.1'))):
            y=48 if r[k] else 118;xx=x+16+k*40;b+=f'<rect x="{xx}" y="{y}" width="34" height="22" rx="5" fill="{c}" stroke="{INK}" stroke-width="1.500"/>'+t(xx+17,y+16,m,14,INK if k==0 else '#fff','middle')
        b+=t(x+52,28,v,18,OR if o else INK,'middle')+t(x+52,172,('둘 다 가라앉음','나뉜다!','둘 다 뜸')[i],16,OR if o else INK,'middle')
    b+=t(200,204,'위의 숫자는 액체, 네모 안의 숫자는 고체의 밀도 (g/cm³)',14.500,'#47516a','middle')
    return svg(400,218,b,'액체의 밀도가 두 고체의 사이일 때만 하나는 뜨고 하나는 가라앉아 나뉜다')
def fun(x,y,top,mid,cap=1,openk=0,s=1.0,tilt=0,low=W):  # 분별 깔때기. top 위층 높이, mid 경계(0~1, 위가 0)
    p='M-9 0V14C-40 20 -44 62 -22 92L-6 116V128H6V116L22 92C44 62 40 20 9 14V0'
    Y=lambda v:14+v*102;i=f'c{int(x)}{int(y)}{int(mid*100)}'
    g=f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})"><clipPath id="{i}"><path d="{p}Z"/></clipPath><g clip-path="url(#{i})">'
    if top<1:g+=f'<rect x="-50" y="{Y(top):.0f}" width="100" height="{Y(mid)-Y(top):.0f}" fill="#f6cf62"/>'
    if mid<1:g+=f'<rect x="-50" y="{Y(mid):.0f}" width="100" height="{140-Y(mid):.0f}" fill="{low}"/>'
    g+=f'</g><path d="{p}" fill="none" stroke="{AX}" stroke-width="3"/><rect x="-14" y="126" width="28" height="9" rx="3" fill="#5d6675"/><rect x="{-3 if openk else 12}" y="{118 if openk else 127}" width="{6 if openk else 16}" height="{24 if openk else 7}" rx="3" fill="{OR if openk else "#33405e"}"/><path d="M-5 135V152L5 146V135" fill="none" stroke="{AX}" stroke-width="3"/>'
    if cap:g+='<rect x="-12" y="-12" width="24" height="13" rx="4" fill="#33405e"/>'
    return g+'</g>'
def cup(x,y,c,h=20):return f'<path d="M{x-20} {y}V{y+34}H{x+20}V{y}" fill="none" stroke="{AX}" stroke-width="3"/>'+(f'<rect x="{x-18}" y="{y+34-h}" width="36" height="{h-1}" fill="{c}"/>' if h else '')
def funnel():
    b=bg(400,286,'#f8fafc')
    S=((50,.12,.55,1,0),(142,.38,.8,0,1),(234,.5,.93,0,1))
    for i,(x,a,m,c,k) in enumerate(S):b+=fun(x,56,a,m,c,k)
    b+=cup(142,206,W,22)+cup(234,206,'#cfe08f',9)+'<path d="M142 208V218M234 206V222" stroke="#5aaee0" stroke-width="4"/>'
    b+='<path d="M315 153Q306 160 306 224" stroke="#e8bd45" stroke-width="5" fill="none"/>'+fun(316,150,0,.5,0,0,.52,-112,'#fff')+cup(306,206,'#f6cf62',16)
    for x,n,s in((50,'1','층이 나뉜다'),(142,'2','아래층은 꼭지로'),(234,'3','경계면은 따로'),(334,'4','위층은 위쪽으로')):
        b+=f'<circle cx="{x}" cy="18" r="12" fill="{OR}"/>'+t(x,23.500,n,16,'#fff','middle')+t(x,260,s,13.500,INK,'middle')
    b+=t(142,46,'마개를 연다',13.500,GR,'middle')+'<rect x="104" y="268" width="14" height="12" rx="3" fill="#f6cf62"/><rect x="212" y="268" width="14" height="12" rx="3" fill="#8fd0f5"/>'+t(124,279,'식용유',14)+t(232,279,'물',14)
    return svg(400,286,b,'층이 나뉘면 마개를 열고 아래층을 꼭지로, 경계면은 따로, 위층은 위쪽 입구로 따른다')
def funnelq():
    b=bg(400,196,'#f8fafc')+fun(200,26,.14,.55,1,0,1.05)
    b+=f'<path d="M238 66H280M236 104H280" stroke="{INK}" stroke-width="2"/>'+t(288,72,'A',20,INK)+t(288,110,'B',20,INK)+f'<path d="M216 18H262" stroke="{INK}" stroke-width="2"/>'+t(268,24,'마개',16,INK)+f'<path d="M230 163H262" stroke="{INK}" stroke-width="2"/>'+t(268,168,'꼭지',16,INK)
    return svg(400,196,b,'분별 깔때기에 A가 위층, B가 아래층으로 들어 있다')
def oil():
    b='<rect width="400" height="190" rx="16" fill="#dff1fb"/><path d="M0 92H400V174a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#5fa8d3"/><rect x="118" y="82" width="164" height="16" rx="5" fill="#3b3a36"/>'
    for x in(104,282):b+=f'<rect x="{x}" y="70" width="14" height="48" rx="6" fill="{OR}"/><path d="M{x+7} 118V146" stroke="#7a3f1c" stroke-width="4" stroke-dasharray="5 4"/>'
    b+='<path d="M298 84H388L376 108H310Z" fill="#fff" stroke="#47516a" stroke-width="2"/><rect x="330" y="62" width="32" height="22" fill="#e9eef5" stroke="#47516a" stroke-width="2"/><path d="M332 76Q300 40 268 80" stroke="#33405e" stroke-width="5" fill="none"/>'
    b+=t(200,70,'기름: 밀도가 작아 뜬다',16,INK,'middle')+t(200,140,'바닷물: 밀도가 크다',17,'#fff','middle')+t(96,62,'오일펜스',16,OR,'middle')+t(330,40,'기름을 빨아들인다',14.500,INK,'middle')
    return svg(400,190,b,'바닷물 위에 뜬 기름을 오일펜스로 가두고 배가 빨아들인다')
def tower():
    b=bg(400,206,'#fdfdfb')
    for y,h,c,n,v in((36,44,'#f6cf62','A','0.9'),(80,50,'#8fd0f5','B','1.0'),(130,50,'#c98f3c','C','1.4')):b+=f'<rect x="132" y="{y}" width="92" height="{h}" fill="{c}"/>'+t(178,y+h/2+7,n,20,INK,'middle')+t(244,y+h/2+6,f'{v} g/cm³',17,INK)
    return svg(400,206,b+f'<path d="M130 18V180H226V18" fill="none" stroke="{AX}" stroke-width="4"/>','위에서부터 밀도 0.9인 A, 1.0인 B, 1.4인 C의 층')
F.update(rice=rice(),riceq=rice(1),between=between(),funnel=funnel(),funnelq=funnelq(),oil=oil(),tower=tower(),
 liqtable=table(['고체','A','B'],[['밀도(g/cm³)','1.2','2.5']])+table(['액체','(가)','(나)','(다)','(라)','(마)'],[['밀도','0.8','1.0','1.1','1.8','2.9']]),
 plastic=table(['플라스틱','P','Q','R'],[['밀도(g/cm³)','0.9','1.1','1.4']]))
