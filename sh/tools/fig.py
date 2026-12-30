# 교재와 강의에 함께 쓰는 그림. k1, k2 … 는 강의에서 차례로 나타나는 부분이다
IMG='img/'
def svg(w,h,b,alt):return f'<svg class="fg" viewBox="0 0 {w} {h}" role="img" aria-label="{alt}">{b}</svg>'
def t(x,y,s,z=16,f='#26304a',a='start',c=''):return f'<text x="{x}" y="{y}" font-size="{z}" fill="{f}" text-anchor="{a}" {c}>{s}</text>'
def rk(n,x,y,s):return f'<clipPath id="c{n}{x}{y}"><rect x="{x}" y="{y}" width="{s}" height="{s}" rx="10"/></clipPath><image href="{IMG}{n}.webp" x="{x}" y="{y}" width="{s}" height="{s}" clip-path="url(#c{n}{x}{y})"/>'
def card(k,x,y,w,h,b):return f'<g class="k{k}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff" stroke="#26304a22"/>{b}</g>'
def land(ex=''):
    return f'''<rect width="400" height="350" rx="16" fill="#d9efff"/><path d="M0 150H22L84 62H122L186 150H400V334a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#c99b6a"/><path d="M0 226H400V334a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#a4754a"/>
<ellipse cx="103" cy="300" rx="90" ry="32" fill="#ff5a2b"/><path d="M90 276Q99 160 96 62H111Q107 160 118 276Z" fill="#ff5a2b"/><path d="M84 62Q103 74 122 62L132 74Q154 98 170 128L150 122Q132 88 112 73Q80 78 56 118L40 124Q62 82 84 62Z" fill="#ff5a2b"/><g fill="#9aa5b5" opacity=".7"><circle cx="104" cy="42" r="13"/><circle cx="122" cy="30" r="10"/><circle cx="98" cy="24" r="8"/></g>{ex}'''
def stones(cx,cy,n,r,seed,cols=('#f2f6fb','#dfe8f2','#cfdcea')):
    import random;R=random.Random(seed);o=''
    for _ in range(n):
        import math
        a=R.uniform(0,6.283);d=math.sqrt(R.random());x,y=cx+d*66*math.cos(a),cy+d*17*math.sin(a);q=[(x+r*R.uniform(.7,1.2)*math.cos(b),y+r*.55*R.uniform(.7,1.2)*math.sin(b)) for b in [i*6.283/6 for i in range(6)]]
        o+='<polygon points="%s" fill="%s" stroke="#7d93ab" stroke-width=".7"/>'%(' '.join('%.1f,%.1f'%p for p in q),R.choice(cols))
    return o
def exper():
    b='<rect width="400" height="250" rx="16" fill="#f4f8fc"/>'
    for i,(cx,wc,wd,nm,sp,cr) in enumerate([(102,'#8fd0f5','#5aaee0','얼음물','빨리 식음',(330,3.2)),(298,'#ffb48f','#f08657','더운물','천천히 식음',(26,17))]):
        g=f'<path d="M{cx-88} 78H{cx+88}L{cx+76} 168H{cx-76}Z" fill="{wc}"/><path d="M{cx-88} 78H{cx+88}" stroke="{wd}" stroke-width="4"/>'
        if i==0:g+=''.join(f'<rect x="{cx+dx}" y="{y}" width="26" height="22" rx="4" fill="#fff" opacity=".85" transform="rotate({r} {cx+dx} {y})"/>' for dx,y,r in((-66,112,8),(-22,122,-10),(28,110,12)))
        else:g+=''.join(f'<path d="M{cx+dx} 30q8 -10 0 -20" stroke="#f08657" stroke-width="3" fill="none"/>' for dx in(-40,0,40))
        g+=f'<ellipse cx="{cx}" cy="72" rx="78" ry="24" fill="#fff" stroke="#8a99ad" stroke-width="2.5"/>{stones(cx,71,*cr,seed=3)}'
        b+=g+t(cx,157,nm,17,'#17324a','middle')
        b+=f'<g class="k{i+1}">'+t(cx,198,sp,18,'#c94a17','middle')+t(cx,226,['결정이 작다','결정이 크다'][i],18,a='middle')+'</g>'
    return svg(400,250,b,'얼음물 위 접시의 결정은 작고 더운물 위 접시의 결정은 크다')
N={'hyun':'현무암','an':'안산암','yu':'유문암','ban':'반려암','seom':'섬록암','hwa':'화강암'}
im=lambda n:f'<img src="{IMG}{n}.webp" alt="{N.get(n,"")} 그림">'
hd='<div></div><b class="dk">어두운색</b><b class="md">중간색</b><b class="lt">밝은색</b>'
cell=lambda n:f'<figure>{im(n)}<figcaption><i>{N[n][0]}</i>{N[n][1:]}</figcaption></figure>'
def rocks():return f'<div class="grid4">{hd}<b class="rh k1">화산암<small>결정이 작다</small></b><div class="k1 r3">{"".join(map(cell,["hyun","an","yu"]))}</div><b class="rh k2">심성암<small>결정이 크다</small></b><div class="k2 r3">{"".join(map(cell,["ban","seom","hwa"]))}</div></div>'
def gap():
    c=lambda s:f'<span class="cel">{s}</span>'
    return f'<div class="grid4 gap">{hd}<b class="rh">결정이<br>작다</b><div class="r3">{c("현무암")}{c("안산암")}{c("(가)")}</div><b class="rh">결정이<br>크다</b><div class="r3">{c("(나)")}{c("섬록암")}{c("화강암")}</div></div>'
def mineral():
    ch=lambda n,c,f:f'<span style="background:{c};color:{f}">{n}</span>'
    A=''.join(ch(n,c,'#26304a') for n,c in(('석영','#eef1f4'),('장석','#f6d9cc')));B=''.join(ch(n,c,'#fff') for n,c in(('흑운모','#33302f'),('각섬석','#2f3d38'),('휘석','#3c4a3a'),('감람석','#5b6b2c')))
    bar=lambda a,l,s:f'<div class="mb"><b>{l}</b><span class="br"><i style="width:{a}%">{"어두운색" if a>30 else ""}</i><u>밝은색</u></span><small>{s}</small></div>'
    return f'<div class="min"><div class="k1 mg"><b>밝은색 광물</b>{A}</div><div class="k2 mg"><b>어두운색 광물</b>{B}</div><div class="k3">{bar(60,"어두운 돌","현무암, 반려암")}{bar(38,"중간 돌","안산암, 섬록암")}{bar(18,"밝은 돌","유문암, 화강암")}</div><p class="cap">막대는 많고 적음을 견주려고 대략 그린 것입니다.</p></div>'
def bars():
    bar=lambda a,l:f'<div class="mb"><b>{l}</b><span class="br"><i style="width:{a}%">{a}%</i><u>{100-a}%</u></span></div>'
    return f'<div class="min"><div class="lg"><i></i>어두운색 광물 <u></u>밝은색 광물</div>{bar(60,"A")}{bar(38,"B")}{bar(18,"C")}</div>'
def timeline(q=0):
    b='<path d="M6 46H380l14 17-14 17H6Z" fill="#d6dce6"/>'
    P=[(6,70,'#8796ad','주'),(76,130,'#4ba58f','춘추 시대'),(206,112,'#d96a4d','전국 시대')]
    for i,(x,w,c,n) in enumerate(P):
        if q and i:continue
        b+=f'<g class="k{[0,2,3][i]}"><rect x="{x}" y="46" width="{w}" height="34" fill="{c}"/>{t(x+w/2,69,n,17,"#fff","middle")}</g>'
    if q:b+=f'<rect x="76" y="46" width="242" height="34" fill="#4ba58f"/>{t(197,69,"(가)",18,"#fff","middle")}'
    b+=f'<g class="k4"><path d="M318 46H380l14 17-14 17H318Z" fill="#3d405b"/>{t(352,69,"진",17,"#fff","middle")}</g>'
    b+=f'<g class="k1"><path d="M76 34V88" stroke="#26304a" stroke-width="2.5"/>{t(76,26,"기원전 770년",16,a="middle")}{t(20,110,"주가 동쪽으로",15)}{t(20,130,"수도를 옮김",15)}</g>'
    b+=f'<g class="k4"><path d="M318 34V88" stroke="#26304a" stroke-width="2.5"/>{t(318,26,"기원전 221년",16,a="middle")}{t(382,110,"진이 중국을",15,a="end")}{t(382,130,"처음 통일",15,a="end")}</g>'
    return svg(400,140,b,'주, 춘추 시대, 전국 시대, 진의 차례를 나타낸 연표')
def cmap(q=0):
    V={'진':('10,92 118,72 165,112 168,142 170,186 150,216 60,242 10,202','#e07a5f',84,155),'조':('118,72 200,32 250,62 262,102 215,122 165,112','#a9c7a0',192,86),'연':('200,32 330,12 385,46 330,82 262,102 250,62','#b9b6d8',312,54),'위':('165,112 215,122 262,102 280,156 230,151 168,142','#f0cf8a',236,138),'한':('168,142 230,151 225,190 170,186','#e9b7c0',198,174),'제':('262,102 330,82 380,112 350,162 280,156','#9fcbe0',322,128),'초':('150,216 170,186 225,190 230,151 280,156 350,162 372,232 330,300 180,312 90,282 60,242','#c9d99a',240,240)}
    b='<rect width="400" height="325" rx="16" fill="#cfe7f5"/><path d="M0 16A16 16 0 0 1 16 0H384A16 16 0 0 1 400 16V20Q380 30 390 60L382 110Q372 130 356 166Q380 200 376 236Q350 290 334 306Q250 325 180 325H16A16 16 0 0 1 0 309Z" fill="#efe8d8"/>'
    for n,(p,c,x,y) in V.items():
        s=n;z=20
        if q:s='(가)' if n=='진' else n
        b+=f'<polygon points="{p}" fill="{c}" stroke="#fff" stroke-width="2.5"/>'
    b+='<path d="M14 120Q60 60 100 58T160 108Q172 150 200 142T270 112Q300 96 338 84" fill="none" stroke="#4a90c2" stroke-width="4" opacity=".75"/><path d="M10 262Q80 268 130 250T250 268T372 226" fill="none" stroke="#4a90c2" stroke-width="4" opacity=".75"/>'
    for n,(p,c,x,y) in V.items():b+=t(x,y,'(가)' if q and n=='진' else n,22 if n=='진' else 19,'#fff' if n=='진' else '#26304a','middle')
    b+=t(22,52,'황허강',14,'#2a6a99')+t(84,288,'창장강',14,'#2a6a99')
    if not q:b+=f'<g class="k1"><polygon points="{V["진"][0]}" fill="none" stroke="#b2321a" stroke-width="5"/>{t(84,180,"통일하는 나라",15,"#fff","middle")}</g>'
    return svg(400,325,b,'전국 시대 일곱 나라의 자리를 대략 나타낸 지도')+'<p class="cap">나라의 자리와 모양을 대략 그린 지도입니다.</p>'
def iron():
    def bx(x,y,w,s,c,f='#26304a',h=40,z=17):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{c}"/>'+''.join(t(x+w/2,y+(26 if len(s)==1 else 22)+i*21,l,z,f,'middle') for i,l in enumerate(s))
    ar=lambda d:f'<path d="{d}" stroke="#6b7590" stroke-width="3" fill="none" marker-end="url(#ar)"/>'
    b='<defs><marker id="ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6b7590"/></marker></defs>'
    b+=bx(130,2,140,['철기가 퍼짐'],'#3d405b','#fff')
    b+='<g class="k1">'+ar('M160 44L108 66')+bx(6,70,186,['철제 농기구, 우경'],'#cfeade')+'</g><g class="k2">'+ar('M99 112V130')+bx(6,134,186,['곡식 생산 늘어남'],'#cfeade')+ar('M99 176V194')+bx(6,198,186,['상업, 수공업,','도시 발달'],'#cfeade',h=54)+'</g>'
    b+='<g class="k3">'+ar('M240 44L292 66')+bx(208,70,186,['철제 무기'],'#fadbd2')+ar('M301 112V130')+bx(208,134,186,['전쟁이 더 치열'],'#fadbd2')+'</g><g class="k4">'+ar('M301 176V194')+bx(208,198,186,['부국강병을 목표로'],'#fadbd2',h=54)+'</g><g class="k5">'+ar('M301 254V270')+bx(208,274,186,['인재 등용','→ 제자백가'],'#ffe08a',h=54)+'</g>'
    return svg(400,330,b,'철기 보급이 농업과 전쟁을 바꾸고 제자백가로 이어지는 원인과 결과')
def money():
    b='<rect width="400" height="150" rx="16" fill="#f3efe4"/>'
    b+='<g transform="translate(62 12)"><path d="M8 0Q34 6 40 40L36 62H24L22 98A12 12 0 1 1 10 98L12 60Q18 30 8 0Z" fill="#8a7a52" stroke="#574b2d" stroke-width="2"/><circle cx="16" cy="106" r="5" fill="#f3efe4"/></g>'
    b+='<g transform="translate(262 14)"><path d="M22 0H46V24Q66 28 66 44V104L50 84H18L2 104V44Q2 28 22 24Z" fill="#8a7a52" stroke="#574b2d" stroke-width="2"/><path d="M34 34V72" stroke="#574b2d" stroke-width="2"/></g>'
    b+=t(132,62,'칼 모양 돈',17)+t(132,86,'(도전)',15)+t(342,62,'농기구',16)+t(342,84,'모양 돈',16)+t(342,106,'(포전)',15)
    return svg(412,150,b,'춘추 전국 시대에 쓰인 칼 모양 돈과 농기구 모양 돈')
IC={'유':'<path d="M8 34H40M12 34Q12 18 24 18T36 34M24 18V10" stroke="#2a6fdb" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="24" cy="8" r="3" fill="#2a6fdb"/>','묵':'<path d="M24 5Q38 24 38 31A14 14 0 0 1 10 31Q10 24 24 5Z" fill="#b8651b"/>','도':'<path d="M5 16q9 -9 19 0t19 0M5 27q9 -9 19 0t19 0M5 38q9 -9 19 0t19 0" stroke="#3f9142" stroke-width="4" fill="none" stroke-linecap="round"/>','법':'<path d="M24 6V40M12 42H36M8 14H40M8 14L3 28H13ZM40 14L35 28H45Z" stroke="#b23a48" stroke-width="3.5" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'}
SC=[('유','유가','선비 유','공자, 맹자','인과 예','어진 마음과 예절. 부모를 모시는 효에서 시작해 점점 넓혀 간다.','#2a6fdb'),('묵','묵가','먹 묵','묵자','겸애','차별 없는 사랑. 침략 전쟁에 반대하고 아껴 쓴다.','#b8651b'),('도','도가','길 도','노자, 장자','무위자연','억지로 하지 않고 자연스럽게 산다.','#3f9142'),('법','법가','법 법','상앙, 한비자','엄격한 법','법을 세우고 잘하면 상, 어기면 벌을 준다.','#b23a48')]
def four(a=0,z=4):return '<div class="four">'+''.join(f'<div class="k{i+1}" style="--k:{c}"><svg viewBox="0 0 48 48" aria-hidden="true">{IC[k]}</svg><b>{n}</b><small>{h} · {w}</small><strong>{m}</strong><p>{d}</p></div>' for i,(k,n,h,w,m,d,c) in enumerate(SC[a:z]))+'</div>'
def clean():return '<div class="four say">'+''.join(f'<div class="k{i+1}" style="--k:{SC[i][6]}"><b>{SC[i][1]}</b><p>“{s}”</p></div>' for i,s in enumerate(['내가 먼저 본을 보이고, 서로 예의를 지키자.','친하든 아니든 똑같이 아끼며 함께 돕자.','자꾸 규칙을 만들지 말고 스스로 하게 두자.','규칙을 정하고, 어기면 누구든 똑같이 벌을 주자.']))+'</div>'
def quotes():return '<div class="qt">'+''.join(f'<div style="--k:{SC[i][6]}"><p>“{s}”</p><b>{w}</b></div>' for i,s,w in[(0,'내가 <u>하기 싫은 일을 남에게 시키지</u> 마라.','남을 헤아리는 마음 = 인 → 유가(공자)'),(1,'<u>남의 나라도 내 나라처럼</u> 여기면 싸움이 사라진다.','가리지 않음 = 겸애 → 묵가(묵자)'),(2,'가장 좋은 것은 <u>물</u>과 같다. 다투지 않고 낮은 곳으로 <u>흐른다</u>.','자연스러움 = 무위자연 → 도가(노자)'),(3,'<u>법</u>은 신분이 귀한 사람이라고 봐주지 않는다.','누구에게나 같은 법 → 법가(한비자)')])+'<p class="cap">옛글의 뜻을 쉽게 풀어 쓴 것입니다.</p></div>'
def volcano(q=0):
    b=land()
    if q:b+='<g font-size="22" text-anchor="middle"><circle cx="158" cy="112" r="17" fill="#fff" stroke="#26304a" stroke-width="2"/><text x="158" y="120">A</text><circle cx="103" cy="300" r="17" fill="#fff" stroke="#26304a" stroke-width="2"/><text x="103" y="308">B</text></g>'+t(388,142,'지표',16,a='end')+t(388,250,'땅속 깊은 곳',16,'#fff','end')
    else:
        b+=t(103,306,'마그마',18,'#fff','middle')+t(14,142,'용암',16,'#8a2a0c')+t(14,250,'땅속 깊은 곳',15,'#fff')
        b+='<path class="k1" d="M158 110L198 74" stroke="#26304a" stroke-width="2.5" stroke-dasharray="5 4"/>'+card(1,198,14,194,112,rk('hyun',206,27,68)+t(284,46,'화산암',20,'#c94a17')+t(284,72,'지표 근처',15)+t(284,92,'빨리 식음',15)+t(284,112,'결정이 작다',15))
        b+='<path class="k2" d="M186 290L200 282" stroke="#fff" stroke-width="2.5" stroke-dasharray="5 4"/>'+card(2,198,230,194,112,rk('hwa',206,243,68)+t(284,262,'심성암',20,'#c94a17')+t(284,288,'깊은 곳',15)+t(284,308,'천천히 식음',15)+t(284,328,'결정이 크다',15))
    return svg(400,350,b,'화산 단면. 지표 근처와 땅속 깊은 곳에서 마그마가 식는 모습')
def big(n,labels='',cap=''):return f'<div class="big">{im(n)}{labels}</div>'+(f'<p class="cap">{cap}</p>' if cap else '')
def granite2():
    from PIL import Image;import os,numpy as np
    a=np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../img/hwa.webp')).convert('RGB').resize((36,36),Image.BOX),float)
    def at(c,used):
        B=None
        for y in range(4,32):
            for x in range(4,32):
                e=np.abs(a[y-1:y+2,x-1:x+2]-c).mean()
                if all(abs(x-u)+abs(y-v)>11 for u,v in used) and(B is None or e<B[0]):B=(e,x,y)
        return B[1:]
    u=[];o=''
    for n,c in(('흑운모',(43,45,51)),('장석',(233,185,166)),('석영',(214,216,220))):
        p=at(np.array(c),u);u.append(p);o+=f'<span class="lb k1" style="left:{p[0]/36*100+1.4:.0f}%;top:{p[1]/36*100+1.4:.0f}%">{n}</span>'
    return big('hwa',o,'화강암을 크게 본 모습(그린 그림). 결정이 커서 광물이 눈에 보입니다.')
def table(H,B):return '<div class="scroll"><table class="cmp"><tr>'+''.join(f'<th>{x}</th>' for x in H)+'</tr>'+''.join('<tr>'+''.join(f'<{"th" if i==0 else "td"}>{x}</{"th" if i==0 else "td"}>' for i,x in enumerate(r))+'</tr>' for r in B)+'</table></div>'
pair=lambda a,b,x,y:f'<div class="pair"><figure class="k1">{im(a).replace(N[a]+" 그림","돌 "+x)}<figcaption>{x}</figcaption></figure><figure class="k2">{im(b).replace(N[b]+" 그림","돌 "+y)}<figcaption>{y}</figcaption></figure></div>'
F={'volcano':volcano(),'volcanoAB':volcano(1),'exper':exper(),'rocks':rocks(),'tablegap':gap(),'mineral':mineral(),'bars':bars(),'granite':granite2(),'basalt':big('hyun','<span class="lb k1" style="left:50%;top:86%">구멍 = 기체가 빠져나간 자리</span>'),'quiz':big('ban').replace('반려암 그림','이름표 없는 돌'),'hook':pair('hyun','hwa','제주도 돌하르방의 돌','북한산 바위의 돌'),'two':pair('hyun','hwa','(가)','(나)'),
'abcd':table(['암석','결정의 크기','어두운색 광물'],[['A','눈에 보일 만큼 크다','적다'],['B','눈에 안 보일 만큼 작다','적다'],['C','눈에 안 보일 만큼 작다','많다'],['D','눈에 보일 만큼 크다','많다']]),
'timeline':timeline(),'timelineq':timeline(1),'map':cmap(),'mapq':cmap(1),'iron':iron(),'money':money(),'four':four(),'four2a':four(0,2),'four2b':four(2,4),'clean':clean(),'quotes':quotes()}
