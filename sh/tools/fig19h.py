# 역사 19단원 봉건제와 교황의 그림
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig7h import man,bx
from fig8h import one
from fig13 import go
from fig17 import lab
RE='#c22f2f';BL='#1f6fb8';PU='#8a5a9c'
def canossa():
    b='<rect width="400" height="232" rx="16" fill="#cbd9ea"/><path d="M0 150L70 70L130 130L190 60L270 140L330 90L400 150V216a16 16 0 0 1 -16 16H16a16 16 0 0 1 -16 -16Z" fill="#e9f0f7"/><path d="M0 196Q120 176 230 190T400 184V216a16 16 0 0 1 -16 16H16a16 16 0 0 1 -16 -16Z" fill="#fff"/>'
    b+='<path d="M232 190V84h14v-12h12v12h12v-12h12v12h16V52h12v-12h12v12h12v-12h12v12h12V190Z" fill="#9a8f82" stroke="#6b6258" stroke-width="2"/><path d="M252 190v-34a17 17 0 0 1 34 0v34Z" fill="#4a3526"/><rect x="314" y="74" width="30" height="38" rx="14" fill="#f7e3a8" stroke="#6b6258" stroke-width="2"/>'
    b+=f'<circle cx="329" cy="92" r="7" fill="#f0c9a0"/><path d="M321 88L329 74L337 88Z" fill="#fff" stroke="{PU}" stroke-width="1.8"/><path d="M319 112Q329 94 339 112Z" fill="{PU}"/>'
    b+=f'<circle cx="150" cy="138" r="11" fill="#f0c9a0"/><path d="M134 196L141 154Q150 146 159 154L166 196Z" fill="#d8cdb8" stroke="#8a7f6c" stroke-width="2"/><path d="M144 196v10h-7M156 196v10h7" stroke="#e0b088" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M160 162L176 156" stroke="#f0c9a0" stroke-width="5" stroke-linecap="round"/>'
    import random;q=random.Random(3);b+=''.join(f'<circle cx="{q.uniform(8,392):.0f}" cy="{q.uniform(6,186):.0f}" r="{q.uniform(1.6,3):.1f}" fill="#fff"/>' for _ in range(60))
    return svg(400,232,b+lab(96,150,'하인리히 4세',16,INK,'middle')+lab(96,172,'맨발',15,RE)+lab(368,70,'교황',16,PU),'눈 덮인 카노사성 앞에 맨발로 선 하인리히 4세와 성안의 교황')+'<p class="cap">뒷날 전해지는 이야기를 바탕으로 그린 상상도예요.</p>'
def feud(q=0):
    b=bg(400,168,'#fdf8f1')
    b+=f'<g transform="translate(62 0)">{man(0,40,"#8a2f2f",1.7)}<path d="M-13 26V12l7 7l6 -10l6 10l7 -7V26Z" fill="#ffd23f" stroke="#a06a00" stroke-width="2"/></g>'+man(338,40,'#5d6675',1.7)+'<path d="M372 34V92M364 44h16" stroke="#8a94a6" stroke-width="5" stroke-linecap="round"/>'
    b+=t(62,118,'주군',19,INK,'middle')+t(338,118,'봉신',19,INK,'middle')+go(112,48,290,48,GR)+go(290,86,112,86,RE)
    b+=t(200,38,'(가)와 보호' if q else '봉토(땅)를 주고 지켜 준다',16,GR,'middle')+t(200,108,'(나)과 군사' if q else '충성하고 싸움터에 나간다',16,RE,'middle')+t(200,150,'서로 의무를 지는 계약' if not q else '한쪽이 어기면 깰 수 있다',16.5,OR,'middle')
    return svg(400,168,b,'주군은 봉토를 주고 지켜 주며 봉신은 충성하고 싸움터에 나간다' if not q else '주군이 주는 (가)와 봉신이 바치는 (나)')
def manor(q=0):
    b=bg(400,262,'#dcebc6')
    for x,y,w,h,c,n,s in((12,12,120,92,'#c79a5a','쉬는 밭','올해는 비운다'),(140,12,120,92,'#8fbf5a','봄에 심는 밭','보리, 귀리'),(268,12,120,92,'#e3c04a','가을에 심는 밭','밀, 호밀')):
        b+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>'+''.join(f'<path d="M{x+6} {y+k}H{x+w-6}" stroke="#fff" stroke-opacity=".35" stroke-width="3"/>' for k in range(12,h,13))
        b+=lab(x+w/2,y+h/2+(0 if not q else 6),n if not q else('A','B','C')[(x-12)//128],16 if not q else 20)+('' if q else lab(x+w/2,y+h/2+22,s,14))
    b+='<path d="M0 238Q100 214 200 236T400 226V246a16 16 0 0 1 -16 16H16a16 16 0 0 1 -16 -16Z" fill="#8cc4e6"/>'
    b+='<path d="M40 190V142h8v-9h9v9h9v-9h9v9h9v-9h9v9h8V190Z" fill="#9a8f82" stroke="#6b6258" stroke-width="2"/><path d="M62 190v-18a9 9 0 0 1 18 0v18Z" fill="#4a3526"/>'
    b+=f'<path d="M160 190V156H200V190ZM172 156V136L180 116L188 136V156Z" fill="#fff" stroke="#8a7f6c" stroke-width="2"/><path d="M180 116v-13M175 108h10" stroke="{INK}" stroke-width="2.5"/>'
    for x,y in((232,166),(262,176),(240,196)):b+=f'<rect x="{x}" y="{y}" width="22" height="14" fill="#f3e3c3" stroke="#8a6a3c" stroke-width="1.5"/><path d="M{x-4} {y}L{x+11} {y-12}L{x+26} {y}Z" fill="#b0663a"/>'
    for x,y in((322,172),(346,160),(368,176),(338,192),(362,200)):b+=f'<path d="M{x} {y-24}L{x+13} {y}H{x-13}Z" fill="#3f7d4a"/><rect x="{x-2}" y="{y}" width="4" height="6" fill="#7a5a34"/>'
    for x,y,n in((71,211,'영주의 성'),(180,211,'교회'),(262,226,'마을'),(346,226,'숲')):b+=lab(x,y,n,15)
    return svg(400,262,b,'영주의 성, 교회, 마을, 숲과 세 구역으로 나뉜 밭이 있는 장원')
def serf():
    b=bg(400,196,'#f7f8fc');X=(178,262,346);b+=''.join(t(x,34,n,17,c,'middle') for x,n,c in zip(X,('노예','농노','자유 농민'),(INK,OR,INK)))+f'<rect x="222" y="10" width="80" height="176" rx="12" fill="{OR}" opacity=".1"/>'
    for j,(n,v) in enumerate((('결혼, 집과 재산',(0,1,1)),('옮겨 살 자유',(0,0,1)),('영주에게 바치는 일',(2,1,2)))):
        if j==2:break
        y=78+j*52;b+=f'<path d="M14 {y-28}H386" stroke="#d6dde6" stroke-width="1.5"/>'+t(18,y+6,n,16)+''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="none" stroke="{GR}" stroke-width="5"/>' if k else f'<path d="M{x-9} {y-9}l18 18m0 -18l-18 18" stroke="{RE}" stroke-width="5" stroke-linecap="round"/>' for x,k in zip(X,v))
    return svg(400,196,b+t(200,178,'농노는 두 신분의 중간이다',16.5,INK,'middle'),'노예는 재산도 옮겨 살 자유도 없고, 농노는 재산은 있으나 옮겨 살 자유가 없고, 자유 농민은 둘 다 있다')
def invest():
    b=bg(400,216,'#fdf8f1')+f'<g transform="translate(66 0)">{man(0,40,PU,1.6)}<path d="M-12 26L0 4L12 26Z" fill="#fff" stroke="{PU}" stroke-width="2.5"/></g><g transform="translate(334 0)">{man(0,40,BL,1.6)}<path d="M-13 26V12l7 7l6 -10l6 10l7 -7V26Z" fill="#ffd23f" stroke="#a06a00" stroke-width="2"/></g>'
    b+=t(66,114,'교황',18,PU,'middle')+t(334,114,'왕(황제)',18,BL,'middle')+man(200,96,'#5d6675',1.2)+t(200,156,'주교',17,INK,'middle')
    b+=go(108,72,176,96,PU)+go(292,72,224,96,BL)+lab(200,38,'누가 임명할까?',18,RE)
    b+=t(66,142,'“성직은 신의 일”',15,INK,'middle')+t(334,142,'“내 땅의 영주”',15,INK,'middle')+bx(22,170,356,34,OR,['1122년 보름스 협약: 임명은 교회가'],'#fff',16)
    return svg(400,216,b,'교황과 왕이 주교를 임명하는 권리를 두고 다투다가 1122년 보름스 협약으로 매듭지었다')
def arch(q=0):
    b=''.join(f'<rect x="{x}" width="196" height="240" rx="14" fill="#eef3fa"/>' for x in(0,204))
    W='#efe6d2';E='#8a7f6c'
    b+=f'<rect x="28" y="92" width="140" height="92" fill="{W}" stroke="{E}" stroke-width="2.5"/><path d="M22 92L98 58L174 92Z" fill="#c79a7a" stroke="{E}" stroke-width="2"/>'+''.join(f'<path d="M{x} 128v-14a9 9 0 0 1 18 0v14Z" fill="#6b7590"/>' for x in(44,72,106,134))+'<path d="M80 184v-26a18 18 0 0 1 36 0v26Z" fill="#4a3526"/>'+''.join(f'<path d="M{x} 184v-18a10 10 0 0 1 20 0v18Z" fill="none" stroke="{E}" stroke-width="2.5"/>' for x in(42,134))
    G='#e2e4ea';b+=''.join(f'<path d="M{x} 184V78L{x+18} 16L{x+36} 78V184Z" fill="{G}" stroke="#7d8597" stroke-width="2.5"/><path d="M{x+12} 128V104Q{x+12} 94 {x+18} 88Q{x+24} 94 {x+24} 104V128Z" fill="#5b7fd0"/>' for x in(232,336))+f'<path d="M268 184V92L302 52L336 92V184Z" fill="{G}" stroke="#7d8597" stroke-width="2.5"/><circle cx="302" cy="112" r="16" fill="#d3568a" stroke="#7d8597" stroke-width="2.5"/>'+''.join(f'<path d="M302 112L{302+16*u:.1f} {112+16*v:.1f}" stroke="#ffe27a" stroke-width="2.5"/>' for u,v in((1,0),(-1,0),(0,1),(0,-1),(.7,.7),(-.7,.7),(.7,-.7),(-.7,-.7)))+'<path d="M286 184V160Q288 146 302 138Q316 146 318 160V184Z" fill="#4a3526"/>'
    for x,a,s in((98,'(가)' if q else '로마네스크','' if q else '둥근 아치, 두꺼운 벽'),(302,'(나)' if q else '고딕','' if q else '뾰족한 탑, 색유리 창')):b+=t(x,210,a,18,INK,'middle')+(t(x,230,s,14.5,OR,'middle') if s else '')
    return svg(400,240,b,'둥근 아치와 두꺼운 벽의 성당과 뾰족한 탑과 색유리 창의 성당')
F.update(canossa19=canossa(),feud19=feud(),feudq=feud(1),manor19=manor(),manorq=manor(1),serf19=serf(),invest19=invest(),goth19=arch(),archq=arch(1),
 knight19=big('knightpot','','말 탄 기사 모양의 물병(독일, 1250년 무렵). 봉신은 이렇게 갑옷을 갖추고 주군을 위해 싸웠어요.','투구를 쓰고 말을 탄 기사 모양의 청동 물병'),
 chartres19=big('chartresdoor','','샤르트르 대성당의 문(1850~1852년 촬영). 기둥처럼 길게 늘인 성인의 조각이 하늘로 솟는 느낌을 줍니다.','성당 문 양쪽에 길쭉한 성인 조각이 늘어선 옛 사진'),
 popeq=one('교황이 독일 왕에게 보낸 편지(가상)','“신의 일을 맡을 사람을 칼을 쥔 왕이 정할 수는 없소. 그 뜻을 굽히지 않는다면 그대를 교회에서 내쫓겠소.”'),
 bishop=one('어느 왕의 말(가상)','“저 주교의 땅은 웬만한 제후의 땅보다 넓다. 저 자리에 누가 앉는지 내가 정하지 못하면 어찌 나라를 다스린단 말이냐.”'))
