# 과학 17단원 움직이는 대륙의 그림
from fig import F,svg,t,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig13 import go
from fig7h import bx,man
from fig8h import one
import pangea as G
import math
K=['EU','NA','GR','AN','AU','IN','MG','SA','AF'];SO=['AN','AU','IN','MG','SA','AF']
SEA='#cfe7f5'
def lab(x,y,s,z=15,c=INK,a='middle'):return t(round(x,1),round(y,1),s,z,c,a,'stroke="#fff" stroke-width="3.500" paint-order="stroke" stroke-linejoin="round"')
def clip(n,shape,b):return f'<clipPath id="{n}">{shape}</clipPath><g clip-path="url(#{n})">{b}</g>'
def fit():
    f=G.proj(-20,-8,80,98,106);g=G.proj(-8,-10,102,304,116)
    a=f'<rect width="196" height="232" fill="{SEA}"/>'+G.draw(['SA','AF','MG'],0,f);c=f'<rect x="204" width="196" height="232" fill="{SEA}"/>'+G.draw(['MG','SA','AF'],1,G.proj(5,-8,102,302,116))
    b=clip('ft1','<rect width="196" height="232" rx="14"/>',a)+clip('ft2','<rect x="204" width="196" height="232" rx="14"/>',c)
    b+=lab(48,108,'남아메리카',14)+lab(148,86,'아프리카',14)+lab(98,214,'오늘날',16)+lab(302,214,'붙여 보면',16,OR)
    return svg(400,232,b,'오늘날 떨어져 있는 남아메리카와 아프리카를 붙이면 해안선이 퍼즐처럼 맞는다')
def globe(n,x,y,s,r=62):
    f=G.proj(*{1:(18,6),0:(10,0)}.get(s,(14,4)),35.5,x,y)
    return clip(n,f'<circle cx="{x}" cy="{y}" r="{r}"/>',f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="{SEA}"/>'+G.draw(K,s,f,w=.6))+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#7fa9c4" stroke-width="2"/>'
def pangea3(q=0):
    b=bg(400,196,'#fdfdfb')
    S=((1,'판게아','약 2억 년 전'),(.5,'갈라지는 중','그 뒤'),(0,'오늘날','지금')) if not q else ((0,'A',''),(1,'B',''),(.5,'C',''))
    for i,(s,a,c) in enumerate(S):
        x=68+i*132;b+=globe(f'gl{q}{i}',x,76,s)+t(x,164,a,20 if q else 17,INK if q else (OR,INK,GR)[i],'middle')+(t(x,184,c,14,INK,'middle') if c else '')
        if i<2 and not q:b+=f'<path d="M{x+64} 160L{x+76} 160" stroke="#6b7590" stroke-width="3"/><path d="M{x+75} 153V167L{x+84} 160Z" fill="#6b7590"/>'
    return svg(400,196,b,'하나로 붙은 판게아가 갈라져 오늘날의 대륙이 되는 세 장면' if not q else 'A 오늘날처럼 흩어진 대륙, B 하나로 붙은 대륙, C 갈라지는 중인 대륙')
ga=G.proj(42,-34,142,206,128)
NM=(('SA',(-60,-3),'남아메리카'),('AF',(20,8),'아프리카'),('AN',(110,-80),'남극'),('IN',(82,26),'인도'),('AU',(136,-14),'오스트레일리아'))
def gond(names=1,ex='',w=400,h=258,n='go',no=()):
    b=clip(n,f'<rect width="{w}" height="{h}" rx="16"/>',f'<rect width="{w}" height="{h}" fill="{SEA}"/>'+G.draw(SO,1,ga)+ex)
    if names:
        for k,p,s in NM:
            if k in no:continue
            x,y=ga(G.part(k,1)(p));b+=lab(min(max(x,44),w-52),y,s,14.5)
    return b
def blob(P,c,o=.6):
    q=[ga(p) for p in P];return '<path d="M'+' '.join(f'{(q[i-1][0]+q[i][0])/2:.1f} {(q[i-1][1]+q[i][1])/2:.1f}'+f'Q{q[i][0]:.1f} {q[i][1]:.1f}' for i in range(len(q)))+f' {(q[-1][0]+q[0][0])/2:.1f} {(q[-1][1]+q[0][1])/2:.1f}Z" fill="{c}" opacity="{o}"/>'
def tod(k,p):return G.part(k,1)(p)
def fossil17():
    m=blob([tod('SA',(-55,-20)),tod('SA',(-47,-22)),(18,-22),(24,-27),(22,-33),tod('SA',(-53,-32)),tod('SA',(-58,-28))],'#1f6fb8',.62)
    gl=''
    for k,L in(('SA',((-51,-24),(-65,-33))),('AF',((27,-25),(33,-15))),('IN',((80,17),)),('AU',((122,-29),(147,-25))),('AN',((50,-74),(150,-76)))):
        for p in L:x,y=ga(tod(k,p));gl+=f'<path d="M{x-4:.1f} {y+9:.1f}Q{x-11:.1f} {y-4:.1f} {x:.1f} {y-13:.1f}Q{x+11:.1f} {y-4:.1f} {x+4:.1f} {y+9:.1f}Z" fill="#2f7d3a" stroke="#fff" stroke-width="1.3"/><path d="M{x:.1f} {y+9:.1f}V{y-9:.1f}" stroke="#cfe8c4" stroke-width="1.3"/>'
    b=gond(1,m+gl,n='gf')+f'<rect y="258" width="400" height="34" fill="#fff"/><rect x="14" y="268" width="24" height="14" rx="7" fill="#1f6fb8" opacity=".62"/>'+t(44,281,'메소사우루스(파충류)',14)+f'<path d="M212 283Q205 272 214 264Q223 272 216 283Z" fill="#2f7d3a"/>'+t(228,281,'글로소프테리스(식물)',14)
    return svg(400,292,b,'붙여 놓은 남반구 대륙에 메소사우루스와 글로소프테리스 화석이 나온 곳이 이어진다')
CE=(40,-34)
AR=[('SA',(-52,-24)),('AF',(24,-20)),('IN',(80,20)),('AU',(136,-28)),('AF',(31,-24))][:4]
def ar(f,k,p,today=0):
    q=tod(k,p);a,b=G.V(CE),G.V(q)
    P=lambda s:G.P(G.nm(tuple(x*(1-s)+y*s for x,y in zip(a,b))))
    e=[P(s) for s in((.62,.8,1) if k!='AF' else (.55,.8,1.05))]
    if today:
        I=G.back(k);e=[I(z) for z in e]
    (x,y),_,(X,Y)=[f(z) for z in e]
    if today:  # 짧은 화살표가 잘 보이게 길이를 맞춘다
        d=math.hypot(X-x,Y-y);m=26/d;x,y=X-(X-x)*m,Y-(Y-y)*m
    g=math.atan2(Y-y,X-x);r=9
    return f'<path d="M{x:.1f} {y:.1f}L{X:.1f} {Y:.1f}" stroke="#1c5fa8" stroke-width="4.500"/><path d="M'+'L'.join(f'{X+r*math.cos(g+u):.1f} {Y+r*math.sin(g+u):.1f}' for u in(0,2.4,-2.4))+'Z" fill="#1c5fa8"/>'
def ice17(q=0):
    x,y=ga(CE);ic=f'<ellipse cx="{x+4:.1f}" cy="{y+8:.1f}" rx="66" ry="50" fill="#fff" opacity=".72"/>'+''.join(ar(ga,k,p) for k,p in AR)
    top=gond(1,ic,n=f'gi{q}',no=('AN',))+lab(x+10,y+22,'빙하의 중심' if not q else '빙하',15,'#1c5fa8')
    if q:return svg(400,258,top,'붙여 놓은 남반구 대륙에서 빙하가 한곳에서 여러 방향으로 퍼져 나간 화살표')
    X=lambda p:(200+p[0]*1.55-46*1.55,96-p[1]*1.55*1.02)
    f=lambda p:(206+(p[0]-40)*1.62,74-p[1]*1.62)
    m=f'<rect width="400" height="176" fill="{SEA}"/>'+''.join('<path d="M'+'L'.join(f'{f(p)[0]:.1f} {f(p)[1]:.1f}' for p in G.R[k])+f'Z" fill="{G.COL[k]}" stroke="#6d6a5c" stroke-width=".8"/>' for k in('EU','AF','MG','IN','AU','SA','NA'))+''.join(ar(f,k,p,1) for k,p in AR)
    b=f'<g>{clip("gi9","<rect width=\'400\' height=\'176\' rx=\'16\'/>",m)}</g>'+lab(200,166,'지금 자리: 화살표가 제각각',16)+f'<g transform="translate(0 186)">{top}'+lab(290,246,'붙이면: 한곳에서 퍼진다',16,OR)+'</g>'
    return svg(400,444,b,'빙하가 흐른 방향이 지금 자리에서는 제각각이지만 대륙을 붙이면 한곳에서 퍼져 나간다')
def why17(q=0):
    b=bg(400,190,'#f7f5fa')+man(60,96,'#3f79c4',1.6)+t(60,170,'베게너',16.5,'#3f79c4','middle')+''.join(man(x,100,c,1.35) for x,c in((302,'#8a5a9c'),(344,'#6b7590')))+t(323,170,'다른 과학자들',16,INK,'middle')
    b+=f'<path d="M120 26H232a10 10 0 0 1 10 10V92a10 10 0 0 1-10 10H126L98 112L110 92V36a10 10 0 0 1 10-10Z" fill="#fff" stroke="#3f79c4" stroke-width="2"/>'+t(174,48,'해안선, 화석,',14.5,INK,'middle')+t(174,68,'산맥, 빙하를 보면',14.5,INK,'middle')+t(174,88,'대륙은 움직였어요!',14.5,'#3f79c4','middle')
    b+=f'<path d="M258 14H384a8 8 0 0 1 8 8V62a8 8 0 0 1-8 8H336L324 86L316 70H258a8 8 0 0 1-8-8V22a8 8 0 0 1 8-8Z" fill="#fff" stroke="#c22f2f" stroke-width="2"/>'+(t(321,37,'그 무거운 대륙을',14.5,INK,'middle')+t(321,57,'무엇이 밀지요?',14.5,'#c22f2f','middle') if not q else t(321,49,'(가)',18,'#c22f2f','middle'))
    return svg(400,190,b,'베게너가 네 증거를 들어 대륙이 움직였다고 말하자 다른 과학자들이 무엇이 대륙을 미는지 묻는다' if not q else '베게너의 주장에 다른 과학자가 (가)라고 반박한다')
def plate(q=0):
    b=bg(400,238,'#fdf8f4')
    b+='<rect x="14" y="160" width="252" height="50" fill="#e98a5b"/><path d="M14 104H266V156H176L140 172H14Z" fill="#c9744a"/>'
    b+='<path d="M14 78Q40 60 62 74Q88 50 112 72Q126 80 136 88L146 92V104Q120 128 14 124Z" fill="#d9b98a"/><path d="M146 90H266V104H146Q142 100 136 94Z" fill="#5d6675"/><path d="M134 84H266V91H146Z" fill="#6db3e0"/>'
    b+='<path d="M14 172H140L176 156H266" fill="none" stroke="#7a3d1c" stroke-width="2.500" stroke-dasharray="7 5"/>'
    L=(('바다',200,79,'#1f6fb8',14),)
    b+=t(206,80,'바다',14,'#1f6fb8','middle')
    if not q:b+=t(66,104,'대륙 지각',15.5,INK,'middle')+t(206,122,'해양 지각',14.5,'#fff','middle')+t(140,150,'맨틀의 윗부분',15.5,'#fff','middle')+t(140,196,'그 아래의 맨틀 (천천히 움직인다)',14.5,INK,'middle')
    else:b+=t(66,106,'A',20,INK,'middle')+t(140,149,'B',20,'#fff','middle')+t(140,199,'C',20,INK,'middle')
    b+=f'<path d="M280 {76}H290V164H280" fill="none" stroke="{OR}" stroke-width="3"/>'+(t(298,112,'판',22,OR)+t(298,134,'약 100 km',15,OR) if not q else t(298,124,'약 100 km',15,OR))
    b+=t(66,42 if not q else 42,'대륙' if q else '대륙판',16,GR,'middle')+t(206,42,'바다 밑' if q else '해양판',16,GR,'middle')
    if not q:b+=t(200,230,'두께의 비율은 실제와 달라요',13,'#5d6675','middle')
    return svg(400,238,b,'지각과 맨틀의 윗부분을 합친 약 100 km가 판이다' if not q else '맨 위의 A, 그 아래 단단한 B, 더 아래의 C')
F.update(fit=fit(),pangea3=pangea3()+'<p class="cap">대륙의 자리는 이해하기 쉽게 대략 나타냈어요.</p>',pangeaq=pangea3(1),fossil17=fossil17()+'<p class="cap">대륙을 붙여 놓은 모습. 화석이 나온 곳이 끊기지 않고 이어져요. 자리는 대략 나타낸 것입니다.</p>',
 stria=big('striae','','빙하가 품은 돌이 바위를 긁고 간 자국. 나란한 줄이 빙하가 흐른 방향을 알려 줍니다. (미국 로키산맥 국립공원)','나란히 긁힌 줄이 가득한 푸른빛 바위'),
 ice17=ice17(),ice17q=ice17(1),why17=why17(),wegq=why17(1),plate=plate(),plateq=plate(1))
