# 과학 12단원 퇴적암과 변성암의 그림
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR,ph
from fig2 import bg
from fig7h import bx,dn
from fig7 import arr
import random
def balls(x,y,w,h,r,c,gap,seed=1,fill=None):
    R=random.Random(seed);b=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill or "#dbeefa"}"/>';j=0;yy=y+r+1
    while yy<y+h-r+2:
        xx=x+r+2+(j%2)*(r+gap/2)
        while xx<x+w-r:
            b+=f'<ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="{r*R.uniform(.82,1.02):.1f}" ry="{r*R.uniform(.78,.98):.1f}" fill="{R.choice(c)}" stroke="#6e5a45" stroke-width=".8"/>';xx+=2*r+gap
        yy+=(2*r+gap)*.9;j+=1
    return b
SD=['#d9b27c','#c99a63','#e6c998','#b98b5b']
def sedi():
    b=bg(400,196,'#eef7fd')
    b+=balls(12,44,110,92,8,SD,7,2)+balls(145,56,110,80,9,SD,0,3)+balls(278,56,110,80,9,SD,0,3,'#8a6a4a')
    for x in(166,200,234):b+=f'<path d="M{x} 16V38" stroke="{OR}" stroke-width="4"/><path d="M{x-7} 37H{x+7}L{x} 50Z" fill="{OR}"/>'
    b+=arr(124,96,143,96)+arr(257,96,276,96)
    for x,a,c in((67,'① 쌓인다','사이에 물이 많다'),(200,'② 다져진다','무게에 눌린다'),(333,'③ 굳어진다','사이를 채워 붙인다')):b+=t(x,160,a,17,INK,'middle')+t(x,184,c,14,'#47516a','middle')
    return svg(400,196,b,'퇴적물이 쌓이고, 눌려 다져지고, 사이가 채워져 굳는 세 단계')
def grain():
    b=bg(400,170,'#fbf8f2')
    b+=balls(12,14,116,96,17,['#b9a083','#9f9a92','#cdbb9d','#8f8478'],3,4,'#c9b48e')+balls(142,14,116,96,6,SD,1,5,'#c9a56a')+balls(272,14,116,96,2.4,['#6f7680','#7f8791','#5f6670'],.6,6,'#5a616b')
    for x,a,c in((70,'자갈 (2 mm보다 큼)','역암'),(200,'모래','사암'),(330,'진흙 (가장 작다)','셰일')):b+=t(x,132,a,14,'#47516a','middle')+t(x,157,c,19,INK,'middle')
    return svg(400,170,b,'알갱이가 큰 역암, 중간인 사암, 아주 작은 셰일')
def depth(q=0):
    b=bg(400,216,'#eef7fd')+'<path d="M0 70H86L150 104Q230 146 400 160V200a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#c9a77a"/><path d="M86 70H400V160Q230 146 150 104Z" fill="#8fcdf0"/><path d="M0 52H60L86 70H0Z" fill="#8bbf6a"/>'
    b+='<path d="M10 52Q40 46 84 68" stroke="#4d9fd6" stroke-width="7" fill="none"/>'
    R=random.Random(3)
    for i in range(11):x=98+i*6.5;b+=f'<circle cx="{x}" cy="{70+(x-86)*.53:.0f}" r="5.500" fill="#9f9a92" stroke="#6e5a45"/>'
    for i in range(22):x=172+i*4.6;b+=f'<circle cx="{x:.0f}" cy="{113+(x-172)*.29:.0f}" r="2.800" fill="#e6c998" stroke="#a5814f" stroke-width=".6"/>'
    for i in range(60):x=278+i*2;b+=f'<circle cx="{x}" cy="{141+(x-278)*.13:.0f}" r="1.400" fill="#5a616b"/>'
    L=('A','B','C') if q else ('역암','사암','셰일')
    for x,y,s,d in((112,140,L[0],'자갈'),(216,170,L[1],'모래'),(338,186,L[2],'진흙')):b+=t(x,y,s,20,'#5a2d10','middle')+('' if q else t(x,y+20,d,14.5,INK,'middle'))
    b+=t(28,40,'강',16,'#2a6a99','middle')+t(116,32,'바닷가',15.5,INK,'middle')+arr(150,27,290,27)+t(342,32,'깊은 바다',15.5,INK,'middle')
    return svg(400,216,b,'바닷가에는 자갈, 그다음 모래, 먼 깊은 바다에는 진흙이 쌓인다')
def meta():
    b=bg(400,204,'#fdf4ee')+'<rect width="400" height="50" rx="16" fill="#a9d18e"/><rect y="34" width="400" height="16" fill="#a9d18e"/>'
    b+='<rect y="50" width="400" height="104" fill="#d9b48c"/><path d="M0 154H400V188a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#e4572e"/>'
    b+=t(200,32,'땅 위',16,'#2f5a1c','middle')+bx(18,78,96,50,'#fff',['원래 암석'],INK,16)+bx(286,78,96,50,'#6b4a9c',['변성암'],'#fff',17)+arr(118,103,282,103)
    b+=t(200,76,'높은 열과 압력',16.5,'#a32020','middle')+t(200,94,'녹지 않고 성질만 바뀐다',14.5,INK,'middle')+dn(66,130,164)+t(82,150,'녹으면',14.5,INK)+t(66,187,'마그마',17,'#fff','middle')+t(236,187,'→ 식으면 화성암',16,'#fff','middle')
    return svg(400,204,b,'암석이 열과 압력을 받으면 녹지 않고 변성암이 되고, 녹으면 마그마가 된다')
def yeop(q=0):
    b=bg(400,212 if not q else 196,'#f7f5fa');R=random.Random(7)
    def rk(x):return f'<rect x="{x}" y="56" width="128" height="84" rx="8" fill="#e9e3da" stroke="#7d746a" stroke-width="2.500"/>'
    if q:
        b+=rk(136)
        for i in range(16):b+=f'<ellipse cx="{150+(i%6)*20}" cy="{72+(i//6)*26}" rx="8" ry="4.500" fill="#6a6470" transform="rotate({R.randint(0,170)} {150+(i%6)*20} {72+(i//6)*26})"/>'
        for x in(160,200,240):b+=f'<path d="M{x} 12V38" stroke="{OR}" stroke-width="5"/><path d="M{x-8} 36H{x+8}L{x} 52Z" fill="{OR}"/><path d="M{x} 184V160" stroke="{OR}" stroke-width="5"/><path d="M{x-8} 160H{x+8}L{x} 144Z" fill="{OR}"/>'
        b+=t(290,34,'압력',17,OR)+t(290,172,'압력',17,OR)
        return svg(400,196,b,'암석을 위와 아래에서 누르고 있다. 광물은 아직 여러 방향으로 놓여 있다')
    b+=rk(24)+f'<rect x="246" y="68" width="136" height="60" rx="8" fill="#e9e3da" stroke="#7d746a" stroke-width="2.500"/>'
    for i in range(18):b+=f'<ellipse cx="{38+(i%6)*20}" cy="{72+(i//6)*26}" rx="8" ry="4.500" fill="#6a6470" transform="rotate({R.randint(0,170)} {38+(i%6)*20} {72+(i//6)*26})"/>'
    for i in range(4):
        for j in range(4):b+=f'<ellipse cx="{266+j*32+(i%2)*6}" cy="{78+i*13.5}" rx="13" ry="2.800" fill="#6a6470"/>'
    for x in(280,314,348):b+=f'<path d="M{x} 22V48" stroke="{OR}" stroke-width="5"/><path d="M{x-8} 47H{x+8}L{x} 62Z" fill="{OR}"/><path d="M{x} 172V150" stroke="{OR}" stroke-width="5"/><path d="M{x-8} 150H{x+8}L{x} 134Z" fill="{OR}"/>'
    b+=arr(160,98,238,98)+t(88,164,'광물이 제멋대로',15.5,INK,'middle')+t(200,84,'압력',15.5,OR,'middle')+t(292,196,'누르는 방향에 수직으로 줄무늬',14.5,INK,'middle')
    return svg(400,212,b,'위아래로 누르면 광물이 옆으로 나란히 늘어서 엽리가 생긴다')
def change():
    b=bg(400,222,'#f8f8fb')+t(62,24,'원래 암석',15.5,'#47516a','middle')+t(276,24,'변성암',15.5,'#6b4a9c','middle')
    Y=(36,82,128,174)
    for y,a,c,f in zip(Y,('셰일','사암','석회암','화강암'),(['편암','편마암'],['규암'],['대리암'],['편마암']),('#7f8791','#d9b27c','#a7a294','#d98a7a')):
        b+=bx(14,y,96,38,f,[a],'#fff' if a!='사암' else INK,17)+arr(114,y+19,152,y+19)+bx(156,y,96,38,'#6b4a9c' if '편' in c[0] else '#2f8f6b',[c[0]],'#fff',17)
        if len(c)>1:b+=arr(256,y+19,288,y+19)+bx(292,y,96,38,'#6b4a9c',[c[1]],'#fff',17)
        else:b+=t(264,y+24,'엽리 뚜렷' if '편' in c[0] else '엽리 뚜렷하지 않음',14.5,'#6b4a9c' if '편' in c[0] else '#2f8f6b')
    return svg(400,222,b,'셰일은 편암과 편마암, 사암은 규암, 석회암은 대리암, 화강암은 편마암이 된다')
F.update(fossil=big('fossil','','조개껍데기가 가득 박힌 돌','부채 모양 조개 화석이 박힌 암석'),fossilq=big('fossil','','조개껍데기가 쌓여 굳은 암석','부채 모양 조개 화석이 박힌 암석'),
 sedi=sedi(),grain=grain(),conglo=big('conglo','','둥근 자갈이 박힌 역암. 옆의 나뭇잎과 크기를 비교해 보세요.','흰 자갈이 많이 박힌 암석과 나뭇잎'),depth=depth(),depthq=depth(1),
 strata=big('strata','','층층이 쌓인 흔적, 층리가 보이는 절벽(미국의 사암)','가로 줄무늬가 층층이 보이는 절벽'),
 meta=meta(),yeop=yeop(),yeopq=yeop(1),schistp=big('schistp','','엽리가 보이는 편암. 얇은 잎을 겹친 듯한 줄무늬가 있어요.','가는 줄무늬가 있는 어두운 암석'),
 change=change(),marblep=big('marblep','','대리암. 크게 자란 방해석 알갱이가 반짝입니다.','희고 반투명한 암석'),
 threerq=table(['','만들어지는 방법'],[['(가)','마그마가 식어서 굳는다'],['(나)','퇴적물이 쌓여 다져지고 굳는다'],['(다)','열과 압력을 받아 성질이 바뀐다']]),
 abq=table(['','A','B'],[['색','하얀색','하얀색'],['묽은 염산','거품이 난다','변화 없다']]))
