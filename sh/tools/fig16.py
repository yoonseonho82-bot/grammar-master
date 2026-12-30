# 과학 16단원 풍화와 토양의 그림
from fig import F,svg,t,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig13 import go
from fig7h import bx
import random,math
RK='#9aa0a8';RD='#7f858e';BL='#3f93cf'
def rock(x,y,gap,ice,wat=0):
    """가운데 틈이 있는 바위. gap은 위쪽 틈의 너비"""
    g=gap/2;b=f'<path d="M{x-54} {y+70}L{x-56} {y+22}Q{x-46} {y-6} {x-g} {y-6}L{x} {y+44}L{x+g} {y-6}Q{x+48} {y-4} {x+56} {y+24}L{x+54} {y+70}Z" fill="{RK}" stroke="{RD}" stroke-width="2"/>'
    if wat or ice:b+=f'<path d="M{x-g*.8} {y+4}L{x} {y+42}L{x+g*.8} {y+4}Z" fill="{"#e6f6ff" if ice else BL}" stroke="{BL}" stroke-width="1.5"/>'
    return b
def frost(q=0):
    b=bg(400,176,'#f1f7fb')
    b+='<g transform="translate(6 22) scale(.84)">'+rock(68,44,12,0,1)+'</g><g transform="translate(24 22) scale(.84)">'+rock(200,44,26,1)+'</g><g transform="translate(54 22) scale(.84)">'
    for s,dx,r in((-1,-8,-9),(1,8,9)):b+=f'<g transform="translate({332+dx} 44) rotate({r} 0 70)"><path d="'+(f'M-54 70L-56 22Q-46 -6 -8 -6L0 44L-4 70Z' if s<0 else 'M54 70L56 24Q48 -4 8 -6L0 44L4 70Z')+f'" fill="{RK}" stroke="{RD}" stroke-width="2"/></g>'
    b+='</g>'+go(118,90,132,90)+go(248,90,262,90)
    b+=f'<path d="M180 46H162M204 46H222" stroke="{OR}" stroke-width="3"/><path d="M164 40L154 46L164 52ZM220 40L230 46L220 52Z" fill="{OR}"/>'
    L=('틈에 물이 스민다','얼면서 벌린다','되풀이되면 쪼개진다') if not q else ('(가) 틈에 물','(나) 얼음','(다) 쪼개진 바위')
    for x,s in zip((63,192,326),L):b+=t(x,148,s,15 if q else 14.5,INK,'middle')
    return svg(400,176,b,'바위틈에 스민 물이 얼면서 틈을 벌리고 마침내 바위가 쪼개지는 세 장면')
def chem():
    b=bg(400,176,'#f7f6f1')
    b+=f'<path d="M8 70H128V132H8Z" fill="#d9d2bf"/><path d="M34 132V104Q46 82 66 88Q92 80 104 108V132Z" fill="#5d6675"/><path d="M52 90L55 108L58 90ZM78 87L82 112L86 88Z" fill="#efe8d4"/>'+''.join(f'<path d="M{x} {y}q-4 7 0 10q4 -3 0 -10" fill="{BL}"/>' for x,y in((24,46),(48,40),(74,46),(100,40),(118,48)))
    b+=f'<path d="M142 132V88Q156 62 196 66Q240 62 256 92V132Z" fill="{RK}"/>'+''.join(f'<path d="M{x} {y}q{r*.2} {-r*.7} {r} {-r*.6}q{r*.9} {r*.1} {r*.8} {r*.7}q{-r*.2} {r*.7} {-r} {r*.6}q{-r*.8} {-r*.1} {-r*.8} {-r*.7}Z" fill="{c}"/>' for x,y,r,c in((150,98,15,'#b5532e'),(182,84,18,'#a8472a'),(222,92,17,'#b5532e'),(166,122,13,'#c2683f'),(204,118,16,'#a8472a'),(236,120,10,'#c2683f')))+'<path d="M154 60L160 74M178 54L181 68M222 54L219 68M246 60L240 74" stroke="#c2683f" stroke-width="3" stroke-linecap="round" stroke-dasharray="4 5"/>'+t(199,50,'산소',15,INK,'middle')
    b+=f'<path d="M272 132V92Q290 68 326 70Q372 66 388 96V132Z" fill="{RK}"/>'
    R=random.Random(3)
    b+='<path d="M272 96Q290 68 326 70Q372 66 388 100Q380 104 374 98Q366 110 356 98Q346 108 338 96Q326 110 316 97Q306 108 298 98Q288 108 282 98Q276 102 272 96Z" fill="#6fa04a"/>'
    for i in range(34):
        X=280+i*3.05;Y=88-13*math.sin((X-272)/116*3.14)+R.random()*12;b+=f'<path d="M{X:.1f} {Y:.1f}v-6" stroke="{["#4f7f34","#8fc268"][i%2]}" stroke-width="2.2" stroke-linecap="round"/>'
    for x,a,c in((68,'석회암이 녹는다','이산화 탄소 + 물'),(199,'붉게 녹슨다','산소'),(330,'이끼가 변하게 한다','산성 물질')):b+=t(x,154,a,14.5,INK,'middle')
    b+=t(68,28,'이산화 탄소가 녹은 물',13,INK,'middle')+t(330,50,'이끼',15,INK,'middle')
    return svg(400,176,b,'이산화 탄소가 녹은 물은 석회암을 녹이고, 산소는 암석을 붉게 녹슬게 하고, 이끼는 암석을 변하게 한다')
def cb(x,y,s,c='#c9a26b'):
    d=s*.42;return f'<path d="M{x} {y}L{x+d} {y-d}H{x+s+d}L{x+s} {y}Z" fill="#e3c795"/><path d="M{x+s} {y}L{x+s+d} {y-d}V{y+s-d}L{x+s} {y+s}Z" fill="#a07a45"/><rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{c}"/><path d="M{x} {y}L{x+d} {y-d}H{x+s+d}V{y+s-d}L{x+s} {y+s}H{x}ZM{x} {y}H{x+s}V{y+s}M{x+s} {y}L{x+s+d} {y-d}" fill="none" stroke="#7d5c30" stroke-width="1.3"/>'
def cube8():
    b=bg(400,196,'#fbf7f0')+cb(40,62,72)+go(168,92,206,92)
    for r in(0,1):
        for k in(1,0):
            for i in(0,1):b+=cb(236+i*58+k*22,44+r*62+(-k*20)+6,34)
    b+=t(92,164,'겉넓이 24 cm²',15.5,INK,'middle')+t(300,164,'겉넓이 48 cm²',15.5,OR,'middle')+t(92,184,'한 변 2 cm',13.5,'#5d6675','middle')+t(300,184,'한 변 1 cm, 여덟 개',13.5,'#5d6675','middle')
    return svg(400,196,b,'한 변 2 cm인 정육면체 하나를 여덟 조각으로 자르면 겉넓이가 24에서 48 제곱센티미터로 두 배가 된다')
SC=dict(표토='#5a4030',심토='#a8693a',모질물='#c9b18c',기반암='#8b9098')
def col(x,w,L,y0=40,y1=204,seed=1,grass=0):
    R=random.Random(seed);b='';y=y0;n=f's{x}{seed}'
    for k,h in L:
        b+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{SC[k]}"/>'
        if k=='모질물':
            for i in range(int(w*h/150)):
                X,Y=x+7+R.random()*(w-14),y+6+R.random()*(h-12);r=3+R.random()*4;b+=f'<path d="M{X-r:.1f} {Y:.1f}L{X-r*.3:.1f} {Y-r:.1f}L{X+r:.1f} {Y-r*.4:.1f}L{X+r*.6:.1f} {Y+r*.8:.1f}Z" fill="{["#8b9098","#a5a9b0","#767b84"][i%3]}"/>'
        if k=='기반암':b+=f'<path d="M{x+w*.2} {y}l5 16l-6 14M{x+w*.65} {y}l-4 12l7 12" stroke="#6b7078" stroke-width="2" fill="none"/>'
        if k=='표토':
            for i in range(int(w/9)):b+=f'<circle cx="{x+5+R.random()*(w-10):.1f}" cy="{y+5+R.random()*(h-9):.1f}" r="1.8" fill="#2d1f16"/>'
        y+=h
    if grass:b+=''.join(f'<path d="M{x+6+i*9} {y0}q-3 -8 -5 -11M{x+6+i*9} {y0}q1 -8 5 -12" stroke="#5fa844" stroke-width="2.2" fill="none"/>' for i in range(int((w-6)/9)))
    return b
def soil4():
    b=bg(400,262,'#eef7fb');X=(10,108,206,304);w=86
    b+=col(10,w,[('기반암',164)],seed=1)+col(108,w,[('모질물',56),('기반암',108)],seed=2)+col(206,w,[('표토',40),('모질물',44),('기반암',80)],seed=3,grass=1)+col(304,w,[('표토',38),('심토',42),('모질물',36),('기반암',48)],seed=4,grass=1)
    b+=''.join(go(x+88,122,x+96,122) for x in X[:3])
    lb=lambda x,y,s,c='#fff':t(x+w/2,y,s,16,c,'middle','stroke="#26304a" stroke-width="3" paint-order="stroke"')
    b+=lb(10,132,'기반암')+lb(108,74,'모질물')+lb(108,158,'기반암')+lb(206,66,'표토')+lb(206,108,'모질물')+lb(206,170,'기반암')+lb(304,65,'표토')+lb(304,105,'심토')+lb(304,144,'모질물')+lb(304,186,'기반암')
    b+=f'<path d="M322 72V82M372 72V82" stroke="{OR}" stroke-width="3"/><path d="M316 80H328L322 88ZM366 80H378L372 88Z" fill="{OR}"/>'
    for x,a,c in zip(X,('① 단단한 바위','② 부서진다','③ 식물이 자란다','④ 씻겨 내려가 쌓인다'),(INK,INK,INK,OR)):b+=t(x+w/2,228,a if x<300 else '④ 씻겨 내려가',13.5 if x>200 else 14.5,c,'middle')
    b+=t(347,246,'쌓인다',13.5,OR,'middle')+t(150,250,'기 → 모 → 표 → 심',17,'#8a4b1f','middle')
    return svg(400,262,b,'기반암이 모질물이 되고, 표토가 생긴 뒤, 표토에서 씻겨 내려온 것이 쌓여 심토가 만들어지는 네 장면')
def soilq():
    b=bg(400,216,'#eef7fb')+col(110,130,[('표토',36),('심토',46),('모질물',40),('기반암',46)],seed=6,grass=1,y0=30)
    for y,s,d in((54,'A','생물이 썩은 것이 많다'),(96,'B','진흙이 많다'),(138,'C','돌 조각과 모래'),(182,'D','단단한 바위')):b+=t(92,y,s,21,INK,'middle')+t(250,y-2,d,14)
    return svg(400,216,b,'위에서부터 A 생물이 썩은 것이 많은 층, B 진흙이 많은 층, C 돌 조각과 모래, D 단단한 바위')
def save():
    b=bg(400,176,'#f3f8f2')
    b+='<path d="M14 118L118 58V118Z" fill="#b98552"/><path d="M36 106L60 118M62 91L96 118M90 75L112 104" stroke="#7a4f2a" stroke-width="4" fill="none"/><path d="M14 118Q60 112 118 118V126H14Z" fill="#9a6b3c"/>'
    b+='<path d="M146 118L250 58V118Z" fill="#8a6a45"/>'+''.join(f'<path d="M{x} {y}V{y-16}" stroke="#6b4a2c" stroke-width="4"/><circle cx="{x}" cy="{y-24}" r="13" fill="{c}"/>' for x,y,c in((172,106,'#5fa844'),(200,90,'#7cc05a'),(230,72,'#5fa844')))
    b+='<path d="M278 118H384V62H352V80H326V98H302V110H278Z" fill="#8a6a45"/>'+''.join(f'<path d="M{x} {y}H{X}" stroke="#7cc05a" stroke-width="6"/>' for x,X,y in((278,302,108),(302,326,96),(326,352,78),(352,384,60)))
    for x,a,c,k in((66,'맨 비탈','빗물이 흙을 쓸어 간다','#c22f2f'),(198,'나무 심기','뿌리가 붙잡는다',GR),(330,'계단식 밭','물살이 느려진다',GR)):b+=t(x,144,a,16,k,'middle')+t(x,163,c,12.500 if x<100 else 13.5,INK,'middle')
    return svg(400,176,b,'맨 비탈은 빗물에 흙이 쓸려 가지만 나무를 심거나 계단식 밭을 만들면 흙을 지킬 수 있다')
pt=lambda x,y,s:f'<span class="lb k1" style="left:{x}%;top:{y}%">{s}</span>'
F.update(dome=big('dome16','','겉이 벗겨져 둥글어진 화강암과 그 아래에 쌓인 조각들. (미국 조슈아트리 국립공원)','사막 비탈에 솟은 둥근 화강암 바위와 부서진 돌 조각'),
 frost=frost(),frostq=frost(1),chem=chem(),cube8=cube8(),soil4=soil4(),soilq=soilq(),save=save(),
 soils=big('soils16','','숲의 흙을 깊이마다 떠서 늘어놓은 표본. 왼쪽의 영어 글자는 과학자들이 층에 붙이는 기호예요. (미국 뉴욕주)','위는 검고 아래로 갈수록 회갈색, 붉은색, 누런색인 흙 표본'))
