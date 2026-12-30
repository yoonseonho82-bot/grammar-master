# 과학 18단원 화산, 지진과 판의 그림
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig13 import go
from fig17 import lab,clip
from fig3h import Map
from fig7h import bx,man
import json,os,math
D=os.path.dirname(os.path.abspath(__file__));B=json.load(open(D+'/belt.json'));WD=json.load(open(D+'/world.json'))
EQ,VO,PL='#2467b3','#e4572e','#7a2fa0';H=176;SEA='#d8ebf7'
def base():
    d=''
    for r in WD:
        u=[tuple(r[0])]  # 날짜 변경선을 넘는 윤곽은 이어 편다
        for a,c in r[1:]:
            while a-u[-1][0]>180:a-=360
            while a-u[-1][0]<-180:a+=360
            u.append((a,c))
        r=u
        for s in(-360,0,360):
            x=[(p[0]+20+s)/.9 for p in r]
            if max(x)<0 or min(x)>400:continue
            q=[]
            for a,p in zip(x,r):
                c=(round(a,1),round((76-p[1])*1.32,1))
                if not q or abs(c[0]-q[-1][0])+abs(c[1]-q[-1][1])>1.4:q.append(c)
            if len(q)>2:d+='M'+'L'.join(f'{a:g} {b:g}' for a,b in q)+'Z'
    return f'<rect width="400" height="{H}" fill="{SEA}"/><path d="{d}" fill="#e9dfc8" stroke="#cdbf9c" stroke-width=".7"/>'
BASE=base()
dots=lambda P,c,w,o=1:'<path d="'+''.join(f'M{x:g} {y:g}h0' for x,y in P)+f'" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity="{o}"/>'
tri=lambda P,c,r=3.1:'<path d="'+''.join(f'M{x:g} {y-r:g}l{r} {1.8*r:g}h{-2*r}z' for x,y in P)+f'" fill="{c}" stroke="#fff" stroke-width=".4"/>'
line='<path d="'+''.join('M'+'L'.join(f'{a:g} {b:g}' for a,b in p) for p in B['P'])+f'" fill="none" stroke="{PL}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>'
def belt():
    a=clip('bl1',f'<rect width="400" height="{H}" rx="14"/>',BASE+dots(B['E'],EQ,2.3)+tri(B['V'],VO))
    c=clip('bl2',f'<rect width="400" height="{H}" rx="14"/>',BASE+dots(B['E'],EQ,1.9,.5)+tri(B['V'],VO,2.3)+line)
    key=lambda y,L:''.join(L)
    b=a+tri([(14,H+17)],VO,6)+t(26,H+24,'화산',15)+dots([(80,H+19)],EQ,8)+t(90,H+24,'큰 지진이 났던 곳',15)
    y=H+36;b+=f'<g transform="translate(0 {y})">{c}</g>'+f'<path d="M6 {y+H+19}H28" stroke="{PL}" stroke-width="4" stroke-linecap="round"/>'+t(36,y+H+24,'판의 경계를 겹쳐 보면',15)
    b+=f'<g transform="translate(0 {y})">'+lab(250,78,'태평양',17)+lab(250,98,'불의 고리',15,OR)+'</g>'+lab(250,88,'태평양',17)
    return svg(400,y+H+32,b,'세계 지도에 찍은 화산과 큰 지진의 점이 띠를 이루고, 판의 경계와 거의 겹친다')
def beltq():return svg(400,H,clip('bl3',f'<rect width="400" height="{H}" rx="14"/>',BASE+dots(B['E'],EQ,2.5))+lab(250,88,'태평양',17),'큰 지진이 났던 곳을 점으로 찍은 세계 지도')
def focus():
    b='<rect width="400" height="250" rx="16" fill="#e6f3fb"/><path d="M0 92H400V234a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#d9b98c"/><path d="M0 92H400V104H0Z" fill="#8fb866"/>'
    for y,c in((140,'#c79f6b'),(182,'#b68a58')):b+=f'<path d="M0 {y}H{222+(y-92)*.38:.0f}M{222+(y-92)*.38:.0f} {y+14}H400" stroke="{c}" stroke-width="7"/>'
    b+='<path d="M218 92L278 250" stroke="#6b4a2c" stroke-width="3" stroke-dasharray="9 5"/>'
    for r in(20,38,57,76):b+=f'<circle cx="248" cy="172" r="{r}" fill="none" stroke="{OR}" stroke-width="2.5" opacity="{1-r/110:.2f}"/>'
    b+=f'<path d="M248 172V96" stroke="{INK}" stroke-width="2.5" stroke-dasharray="5 4"/><circle cx="248" cy="172" r="9" fill="{VO}" stroke="#fff" stroke-width="2"/><circle cx="248" cy="92" r="8" fill="{EQ}" stroke="#fff" stroke-width="2"/>'
    for x in(52,96,330):b+=f'<path d="M{x-16} 92V68L{x} 54L{x+16} 68V92Z" fill="#fff" stroke="{INK}" stroke-width="2"/><rect x="{x-5}" y="76" width="10" height="16" fill="#c97b4a"/>'
    b+=lab(248,46,'진앙',18,EQ)+lab(248,68,'진원 바로 위 땅 겉',14)+lab(150,168,'진원',18,OR)+lab(120,190,'처음 끊어진 땅속의 곳',14)+lab(330,232,'암석이 끊어진 자리',14)
    return svg(400,250,b,'땅속에서 암석이 끊어진 곳이 진원, 그 바로 위 땅 겉이 진앙이다')
quake=lambda x,y,s=1:f'<path d="M{x} {y-11*s:.1f}L{x+3.5*s:.1f} {y-4*s:.1f}L{x+11*s:.1f} {y-4*s:.1f}L{x+5*s:.1f} {y+2*s:.1f}L{x+8*s:.1f} {y+10*s:.1f}L{x} {y+5*s:.1f}L{x-8*s:.1f} {y+10*s:.1f}L{x-5*s:.1f} {y+2*s:.1f}L{x-11*s:.1f} {y-4*s:.1f}L{x-3.5*s:.1f} {y-4*s:.1f}Z" fill="#ffd23f" stroke="#8a5a00" stroke-width="1.3"/>'
MAN='#f08a5b';PA,PB='#c9a06d','#9db0bf'
def one3(i,y,q):
    b=f'<g transform="translate(0 {y})"><rect x="0" y="0" width="236" height="112" rx="14" fill="{MAN}" opacity=".55"/>'
    if i==0:
        b+=f'<path d="M236 46H150L60 112H100L166 66H236Z" fill="{PB}"/><path d="M0 40H66L92 14L112 40H140L156 46L112 78Q80 72 0 74Z" fill="{PA}"/><path d="M96 82Q88 60 91 18" stroke="{VO}" stroke-width="6" fill="none"/><path d="M84 19Q92 6 100 19Z" fill="{VO}"/>'+quake(146,60)+quake(118,86,.8)
        b+=go(222,26,186,26,INK)+go(14,26,46,26,INK)
    elif i==1:
        b+=f'<path d="M0 40H100L112 52L104 74H0Z" fill="{PB}"/><path d="M236 40H136L124 52L132 74H236Z" fill="{PB}"/><path d="M104 112Q118 86 112 50H124Q118 86 132 112Z" fill="{VO}"/><path d="M100 41Q118 24 136 41Q118 52 100 41Z" fill="{VO}"/>'+quake(84,54,.8)+quake(154,54,.8)+go(80,22,40,22,INK)+go(156,22,196,22,INK)
    else:
        b+=f'<path d="M10 34H190L226 14H64Z" fill="#a9c98a" stroke="#fff" stroke-width="0"/><path d="M10 62L118 62L172 14H64Z" fill="none"/>'
        b=b.replace(b[b.rfind('<path d="M10 34'):],'')
        b+=f'<path d="M12 60L62 14H140L92 60Z" fill="#b9d49a"/><path d="M12 60H92V96H12Z" fill="{PA}"/><path d="M100 60L148 14H226L178 60Z" fill="#b9d49a"/><path d="M100 60H178V96H100Z" fill="{PA}"/><path d="M178 60L226 14V50L178 96Z" fill="#a98453"/><path d="M96 60L144 14" stroke="{INK}" stroke-width="3"/><path d="M96 60V96" stroke="{INK}" stroke-width="3"/>'+quake(120,38)+go(60,48,84,25,INK)+go(178,25,154,48,INK)
    b+='</g>'
    n,s,e=(('부딪친다','한 판이 아래로 들어감',('화산 ○','지진 ○')),('벌어진다','마그마가 올라옴',('화산 ○','지진 ○')),('어긋난다','옆으로 스침',('화산 거의 ×','지진 ○')))[i]
    if q:return b+t(318,y+66,('(가)','(나)','(다)')[i],22,INK,'middle')
    return b+t(248,y+30,n,20,INK)+t(248,y+54,s,14)+t(248,y+80,e[0],15,OR if i<2 else GR)+t(248,y+102,e[1],15,EQ)
def three(q=0):return svg(400,362,''.join(one3(i,i*124,q) for i in range(3)),'판이 부딪치는 경계, 벌어지는 경계, 옆으로 어긋나는 경계' if not q else '판의 경계 세 가지 (가), (나), (다)')
def japan():
    b=f'<rect width="400" height="226" rx="16" fill="#e6f3fb"/><path d="M0 78H400V210a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="{MAN}" opacity=".6"/>'
    b+='<path d="M96 62H400V96H96Z" fill="#7dbce6"/>'
    b+=f'<path d="M400 96H300L150 226H214L318 126H400Z" fill="{PB}"/><path d="M0 58H84Q98 62 112 82H170Q186 62 204 56L222 30L240 56Q258 62 272 82L298 98L262 128Q120 122 0 122Z" fill="{PA}"/>'
    b+=f'<path d="M226 150Q216 100 222 34" stroke="{VO}" stroke-width="7" fill="none"/><path d="M213 35Q222 18 231 35Z" fill="{VO}"/>'+quake(286,110)+quake(252,140,.9)+quake(216,172,.8)+go(384,82,340,82,INK)
    b+=lab(44,46,'우리나라',17)+lab(264,40,'일본',17)+lab(346,52,'태평양',15,EQ)+lab(60,100,'판의 안쪽',16)+lab(352,152,'바다 쪽 판',15)+lab(352,171,'아래로 들어감',14)+lab(96,152,'지진이 드물다',14,GR)+lab(130,212,'지진이 잦다',15,OR)
    return svg(400,226,b,'태평양 쪽 판이 일본 아래로 밀려 들어가 지진과 화산이 많고, 우리나라는 판의 안쪽에 있다')+'<p class="cap">두 나라의 거리와 판의 두께는 실제와 다르게 그렸습니다.</p>'
def scale():
    m=Map(125,131.2,34,38.6)
    for i,(r,o) in enumerate(((150,.18),(96,.22),(46,.3))):m.b+=f'<circle cx="{m.X(129.2):.1f}" cy="{m.Y(35.8):.1f}" r="{r}" fill="{VO}" opacity="{o}"/>'
    m.b+=quake(m.X(129.2),m.Y(35.8),1.3)
    for l,a,n,k,dx,an in((126.98,37.56,'서울','Ⅱ',10,'start'),(128.6,35.87,'대구','Ⅳ',-10,'end'),(129.05,35.17,'부산','Ⅲ',-10,'end')):
        m.dot(l,a,n+' 진도 '+k,15,dx,5,INK,an)
    m.b+=m.lab(m.X(129.2)+16,m.Y(35.8)-14,'경주 진도 Ⅴ',15,OR)
    m.b+=f'<rect x="222" y="20" width="164" height="58" rx="14" fill="#fff" stroke="{EQ}" stroke-width="2"/>'+t(304,44,'규모는 하나',15,INK,'middle')+t(304,67,'4.5',20,EQ,'middle')
    return m.end('2016년 9월 경주 여진. 규모는 4.5 하나이고 진도는 경주, 대구, 부산, 서울이 다르다')+'<p class="cap">2016년 9월 19일 경주 여진. 기상청이 추정한 진도입니다.</p>'
def safe():
    b=''
    for i,(n,m) in enumerate((('흔들릴 때','탁자 아래로'),('멈추면','불 끄고 문 열기'),('나갈 때','계단으로'))):
        x=i*136;b+=f'<rect x="{x}" width="128" height="172" rx="14" fill="{("#fff1dc","#e8f4e4","#e6f0fb")[i]}"/>'+t(x+64,28,n,17,OR if i==0 else INK,'middle')+t(x+64,158,m,15,INK,'middle')
    b+='<path d="M20 66H108V76H20ZM28 76V130M100 76V130" fill="#a8743f" stroke="#a8743f" stroke-width="6"/>'+man(64,96,'#4b7fbf',1.05)
    b+=f'<rect x="150" y="62" width="44" height="70" fill="#c98d56"/><path d="M194 62L222 74V142L194 132Z" fill="#e2b07d"/><circle cx="215" cy="108" r="3" fill="{INK}"/><path d="M240 120V96M228 120H252" stroke="#7c8aa0" stroke-width="5"/><path d="M232 90Q240 72 248 90Q240 98 232 90Z" fill="{VO}"/><path d="M228 72L252 100" stroke="{INK}" stroke-width="3.500"/>'
    b+='<path d="M286 60H306V78H326V96H346V114H366V134H286Z" fill="#9db0bf"/>'+man(336,62,'#4b7fbf',.95)
    b+=go(352,56,384,90,OR)
    return svg(400,172,b,'흔들릴 때는 탁자 아래로, 멈추면 불을 끄고 문을 열고, 나갈 때는 계단으로')
def news():
    b=bg(400,150,'#22304f')+t(20,34,'지진 소식',18,'#ffd23f')+'<rect x="16" y="48" width="368" height="88" rx="12" fill="#fff"/>'+t(32,78,'오늘 낮 12시, 바다 밑에서 (가) 5.0의 지진',17)+t(32,112,'A시 (나) Ⅳ',17,OR)+t(160,112,'B시 (나) Ⅲ',17,OR)+t(288,112,'C시 (나) Ⅱ',17,OR)
    return svg(400,150,b,'지진 하나의 (가)는 5.0이고, (나)는 A시 4, B시 3, C시 2이다')
F.update(helens=big('helens','','1980년에 폭발한 미국 세인트헬렌스산의 실제 사진','산꼭대기에서 재와 연기가 크게 솟아오르는 화산 사진'),focus18=focus(),belt18=belt(),beltq=beltq(),three18=three(),edgeq=three(1),japan18=japan(),scale18=scale(),safe18=safe(),newsq=news(),
cityq=table(['도시','규모','진도'],[['(가)','5.6','Ⅱ'],['(나)','5.6','Ⅵ'],['(다)','5.6','Ⅳ']]))
