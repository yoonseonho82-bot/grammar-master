"""교재와 강의에 쓰는 그림을 src/art/*.svg로 만든다. python3 tools/art.py"""
C=dict(s=('#dbe6ff','#1d43d8'),v=('#ffd9d4','#c9281a'),o=('#d8f3e0','#137a3f'),m=('#f0f0f3','#6b6e78'),c=('#ffeec2','#8a5a00'))
def T(x,y,t,z,col='#17181c',w=700,a='middle'): return f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" fill="{col}" text-anchor="{a}">{t}</text>'
def wheels(xs,y=214): return ''.join(f'<circle cx="{x}" cy="{y}" r="17" fill="#3a3c45"/><circle cx="{x}" cy="{y}" r="6" fill="#fff"/>' for x in xs)
def car(x,w,k,word,sub,role,dash=0,z=34):
    f,l=C[k];d=' stroke-dasharray="9 7"' if dash else ''
    return f'<rect x="{x}" y="96" width="{w}" height="104" rx="14" fill="{f}" stroke="{l}" stroke-width="4"{d}/>'+T(x+w/2,143,word,z)+T(x+w/2,182,sub,27,'#44464f',400)+wheels((x+34,x+w-34))+T(x+w/2,270,role[0],31,l)+(T(x+w/2,304,role[1],25,'#44464f',400) if len(role)>1 else '')
hook=lambda x,w=20:f'<path d="M{x} 182h{w}" stroke="#3a3c45" stroke-width="7"/>'
def smoke(x):
    return f'<path d="M{x} 96V64h30v32z" fill="#c9281a"/><path d="M{x-6} 64h42v-10h-42z" fill="#8f1a10"/><g fill="#d6d8de"><circle cx="{x+22}" cy="38" r="11"/><circle cx="{x+44}" cy="25" r="14"/><circle cx="{x+72}" cy="17" r="12"/></g>'
def face(cx,cy,r=22,hat=1,skin='#ffdcb5'):
    h=f'<path d="M{cx-r} {cy-r*.35}a{r} {r} 0 0 1 {2*r} 0z" fill="#1d43d8"/><path d="M{cx-r-7} {cy-r*.35}h{2*r+14}" stroke="#12298a" stroke-width="6" stroke-linecap="round"/>' if hat else f'<path d="M{cx-r} {cy-2}a{r} {r} 0 0 1 {2*r} 0q-{r} -{r*.7} -{2*r} 0z" fill="#3a2a20"/>'
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{skin}" stroke="#3a2a20" stroke-width="2"/>{h}<circle cx="{cx-7}" cy="{cy+4}" r="2.600"/><circle cx="{cx+7}" cy="{cy+4}" r="2.600"/><path d="M{cx-6} {cy+11}q6 6 12 0" fill="none" stroke="#17181c" stroke-width="2.500" stroke-linecap="round"/>'
rail='<path d="M10 236H890" stroke="#8b8e98" stroke-width="5"/>'
def svg(w,h,b,t): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{t}" font-family="\'Gothic A1\',\'Malgun Gothic\',\'맑은 고딕\',sans-serif">{b}</svg>'
A={}
base=face(116,72)+car(14,210,'s','My brother','내 형은',('주어','누가?'))+hook(224)+smoke(280)+car(244,146,'v','plays','친다',('동사 (엔진)','한다'))
A['train']=svg(900,318,rail+base+hook(390)+car(410,206,'o','the guitar','기타를',('목적어, 보어','무엇을? 어떤데?'))+'<path d="M622 182h14M646 182h14" stroke="#6b6e78" stroke-width="7"/>'+car(672,214,'m','every day','매일',('수식어','떼어 내도 됨'),1),'문장 기차')
# 수식어 칸을 떼어도 달리는 기차 / 엔진 없는 기차
A['noengine']=svg(900,304,rail+car(60,330,'s','the cute dog','귀여운 개',('이름',))+hook(390)+'<rect x="410" y="96" width="150" height="104" rx="14" fill="#fff" stroke="#c9281a" stroke-width="4" stroke-dasharray="9 7"/>'+T(485,166,'?',56,'#c9281a')+T(485,270,'엔진이 없음',29,'#c9281a')+hook(560)+car(580,250,'m','in the park','공원에 있는',('덧붙인 말',),1),'엔진 칸이 비어 서 있는 기차').replace('0 0 900 304','0 84 900 200')
A['twoengine']=svg(900,304,rail+face(110,72)+car(40,140,'s','I','나는',('주어',))+hook(180)+smoke(230)+car(200,150,'v','am','~이다',('엔진',))+hook(350)+smoke(400)+car(370,150,'v','love','사랑한다',('또 엔진?',))+hook(520)+car(540,190,'o','pizza','피자를',('목적어',))+'<g stroke="#c9281a" stroke-width="11" stroke-linecap="round"><path d="M770 110l74 78M844 110l-74 78"/></g>','엔진이 두 개 달린 틀린 기차')
P=lambda x,y,t,k,w:f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="22" fill="#fff" stroke="{C[k][1]}" stroke-width="3"/>'+T(x+w/2,y+31,t,27,C[k][1])
def seat(x,w,k,role,ps,dash=0):
    f,l=C[k];d=' stroke-dasharray="9 7"' if dash else '';o=f'<rect x="{x}" y="96" width="{w}" height="150" rx="14" fill="{f}" stroke="{l}" stroke-width="4"{d}/>'
    for i,(t) in enumerate(ps): o+=P(x+6,(150 if len(ps)==1 else 124)+i*52,t,k,w-12)
    return o+wheels((x+32,x+w-32),260)+T(x+w/2,318,role,31,l)
A['seats']=svg(900,326,rail.replace('236','282')+face(90,72)+smoke(212)+seat(14,152,'s','주어',['명사','대명사'])+hook(166,16).replace('182','226')+seat(182,140,'v','동사',['동사'])+hook(322,16).replace('182','226')+seat(338,152,'o','목적어',['명사','대명사'])+T(509,180,'/',30,'#44464f',400)+seat(528,152,'c','보어',['명사','형용사'])+hook(680,16).replace('182','226')+seat(696,190,'m','수식어',['부사','전치사+명사'],1),'칸마다 타는 품사')
body=lambda cx,col:f'<path d="M{cx-42} 196q0-58 42-58t42 58z" fill="{col}"/>'
def half(x,a,b,sign,col,txt,s2):
    return f'<rect x="{x}" y="8" width="430" height="286" rx="18" fill="{C[col][0]}" stroke="{C[col][1]}" stroke-width="4"/>'+a+b+T(x+215,150,sign,64,C[col][1])+T(x+215,234,txt,33)+T(x+215,276,s2,29,C[col][1])
def doc(cx,hair=1): return body(cx,'#ffffff')+f'<path d="M{cx-42} 196q0-58 42-58t42 58z" fill="none" stroke="#6b6e78" stroke-width="3"/><path d="M{cx-14} 142v26a14 14 0 0 0 28 0v-26" fill="none" stroke="#1d43d8" stroke-width="4"/>'+face(cx,108,28,0)
girl=lambda cx:f'<path d="M{cx-34} 146V104a34 34 0 0 1 68 0v42z" fill="#3a2a20"/>'+body(cx,'#ff9f8f')+face(cx,108,28,0)
gdoc=lambda cx:f'<path d="M{cx-34} 146V104a34 34 0 0 1 68 0v42z" fill="#3a2a20"/>'+doc(cx)
A['equal']=svg(900,302,half(8,girl(100),gdoc(346),'=','c','She is a doctor.','같은 사람 → 보어')+half(462,girl(554),doc(800),'≠','o','She knows a doctor.','다른 사람 → 목적어'),'등호가 되면 보어, 안 되면 목적어')
cup='<path d="M170 44h108l-12 118h-84z" fill="#fff" stroke="#6b6e78" stroke-width="5"/><path d="M175 84h98l-8 74h-82z" fill="#7db7ff"/><path d="M175 84q24-14 49 0t49 0" fill="none" stroke="#1d43d8" stroke-width="4"/>'
can='<path d="M540 78h92v78h-92z" fill="#ff9f8f" stroke="#c9281a" stroke-width="5"/><path d="M548 78q38-56 76 0" fill="none" stroke="#c9281a" stroke-width="7"/><path d="M632 130l66-54" stroke="#c9281a" stroke-width="12"/><path d="M686 60l26 30" stroke="#8f1a10" stroke-width="10"/><g fill="#4f97f5">'+''.join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x,y in((722,92),(738,104),(720,114),(744,126),(728,136)))+'</g><path d="M760 170v-40" stroke="#137a3f" stroke-width="6"/><path d="M760 156q-20-4-24-20q22 0 24 20q4-18 24-20q-2 18-24 20" fill="#137a3f"/><g fill="#ffb020">'+''.join(f'<circle cx="{760+a}" cy="{116+b}" r="10"/>' for a,b in((0,-13),(12,-4),(8,10),(-8,10),(-12,-4)))+'</g><circle cx="760" cy="116" r="8" fill="#8a5a00"/>'
A['water']=svg(900,302,f'<rect x="8" y="8" width="430" height="286" rx="18" fill="#f4faf6" stroke="#137a3f" stroke-width="4"/>{cup}'+T(223,216,'I drink <tspan fill="#137a3f">water</tspan>.',33)+T(223,264,'짐칸 → 명사 (물)',29,'#137a3f')+f'<rect x="462" y="8" width="430" height="286" rx="18" fill="#fff6f4" stroke="#c9281a" stroke-width="4"/>{can}'+T(677,216,'I <tspan fill="#c9281a">water</tspan> the flowers.',33)+T(677,264,'엔진 칸 → 동사 (물을 주다)',29,'#c9281a'),'같은 단어 water의 두 가지 일')
ppl=lambda xs,cols,r=26,y=92:''.join(body(x,c).replace('196',str(y+82)).replace('q0-58','q0-52')+face(x,y,r,0) for x,c in zip(xs,cols))
pan=lambda x,w,k,h=286:f'<rect x="{x}" y="8" width="{w}" height="{h}" rx="18" fill="{C[k][0]}" stroke="{C[k][1]}" stroke-width="4"/>'
eng=lambda x,y,t,w=130:f'<rect x="{x-w/2}" y="{y}" width="{w}" height="62" rx="12" fill="{C['v'][0]}" stroke="{C['v'][1]}" stroke-width="4"/>'+T(x,y+45,t,42,C['v'][1])
def cat(x,y): return f'<g transform="translate({x} {y})"><path d="M-46 -30l6-46 30 24h20l30-24 6 46z" fill="#ffb25c" stroke="#8a5a00" stroke-width="4" stroke-linejoin="round"/><ellipse cx="0" cy="-16" rx="50" ry="40" fill="#ffb25c" stroke="#8a5a00" stroke-width="4"/><circle cx="-18" cy="-22" r="5"/><circle cx="18" cy="-22" r="5"/><path d="M-5 -10h10l-5 6z" fill="#c9281a"/><path d="M-12 0q6 7 12 0q6 7 12 0" fill="none" stroke="#17181c" stroke-width="3" stroke-linecap="round"/><path d="M-30 -8l-30 -5M-30 -1l-30 5M30 -8l30 -5M30 -1l30 5" stroke="#8a5a00" stroke-width="3"/></g>'
A['be3']=svg(900,302,pan(8,250,'s')+pan(276,348,'o')+pan(642,250,'c')+ppl([133],['#7da2ff'])+ppl([370,450,530],['#6cc08b','#ffb25c','#ff9f8f'])+ppl([767],['#ffb25c'])
 +T(133,44,'나만',28,C['s'][1])+T(450,44,'너, 그리고 여럿',28,C['o'][1])+T(767,44,'나머지 하나',28,C['c'][1])+T(133,216,'I',33)+T(450,216,'you, we, they',33)+T(767,216,'he, she, it',33)+eng(133,226,'am')+eng(450,226,'are')+eng(767,226,'is'),'be동사의 세 모양')
heart='<path d="M330 128c-44-30-58-50-44-70c13-17 36-11 44 9c8-20 31-26 44-9c14 20 0 40-44 70z" fill="#ff9f8f" stroke="#c9281a" stroke-width="4"/>'
A['beplace']=svg(900,302,pan(8,430,'c')+cat(118,116)+T(222,118,'=',64,C['c'][1])+heart+T(223,216,'The cat <tspan fill="#c9281a">is</tspan> cute.',34)+T(223,264,'고양이 = 귀여운 → ~이다',28,C['c'][1])
 +pan(462,430,'o')+cat(677,112)+'<path d="M596 104h162l-14 68H610z" fill="#d9a066" stroke="#8a5a00" stroke-width="5" stroke-linejoin="round"/><path d="M596 104l-28 20M758 104l28 20" stroke="#8a5a00" stroke-width="6" stroke-linecap="round"/>'+T(677,216,'The cat <tspan fill="#c9281a">is</tspan> in the box.',34)+T(677,264,'상자 안은 장소 → ~에 있다',28,C['o'][1]),'be동사의 두 가지 뜻')
def box(x,y,w,t,k): f,l=C[k];return f'<rect x="{x}" y="{y}" width="{w}" height="66" rx="12" fill="{f}" stroke="{l}" stroke-width="4"/>'+T(x+w/2,y+46,t,35,l if k=='v' else '#17181c')
def lab(y,t,c='#44464f'): return T(24,y+44,t,29,c,700,'start')
A['beq']=svg(900,330,lab(12,'그녀는 내 동생이다.')+box(330,12,120,'She','s')+box(462,12,100,'is','v')+box(574,12,210,'my sister.','o')
 +lab(124,'아니다',C['v'][1])+box(330,124,120,'She','s')+box(462,124,100,'is','v')+box(574,124,92,'not','c')+box(678,124,210,'my sister.','o')
 +lab(250,'~이니?',C['v'][1])+box(330,250,100,'Is','v')+box(442,250,120,'she','s')+box(574,250,210,'my sister?','o')
 +'<path d="M512 200q-20 34-108 40" fill="none" stroke="#c9281a" stroke-width="6" stroke-dasharray="11 8"/><path d="M416 226l-18 15 21 10z" fill="#c9281a"/><path d="M620 84v26" stroke="#8a5a00" stroke-width="6"/><path d="M608 104h24l-12 16z" fill="#8a5a00"/>','be동사 문장 바꾸기')
A['sfriend']=svg(900,302,pan(8,430,'c')+ppl([148],['#7da2ff'],y=100)+'<path d="M196 146L262 128" stroke="#ffdcb5" stroke-width="13" stroke-linecap="round"/><circle cx="290" cy="116" r="38" fill="#ffd9d4" stroke="#c9281a" stroke-width="5"/>'+T(290,122,'s',46,'#c9281a')+'<path d="M278 134q12 10 24 0" fill="none" stroke="#c9281a" stroke-width="4" stroke-linecap="round"/>'+T(223,48,'he, she, it: 혼자',28,C['c'][1])+T(223,232,'He like<tspan fill="#c9281a">s</tspan> pizza.',37)+T(223,274,'s 친구가 와요',28,C['c'][1])
 +pan(462,430,'o')+ppl([587,677,767],['#6cc08b','#ffb25c','#ff9f8f'],y=100)+T(677,48,'they: 벌써 여럿',28,C['o'][1])+T(677,232,'They like pizza.',37)+T(677,274,'s가 필요 없어요',28,C['o'][1]),'혼자이면 s가 붙는다')
ball=lambda x,y:f'<circle cx="{x}" cy="{y}" r="27" fill="#fff" stroke="#17181c" stroke-width="4"/><path d="M{x} {y-11}l11 8-4 13h-14l-4-13z" fill="#17181c"/><path d="M{x} {y-11}v-15M{x+11} {y-3}l14-5M{x+7} {y+10}l9 12M{x-7} {y+10}l-9 12M{x-11} {y-3}l-14-5" stroke="#17181c" stroke-width="3"/>'
A['habit']=svg(900,250,''.join(f'<rect x="{20+i*124}" y="8" width="116" height="136" rx="12" fill="#fff" stroke="#1d43d8" stroke-width="4"/><path d="M{22+i*124} 52v-32q0-10 10-10h92q10 0 10 10v32z" fill="#dbe6ff"/>'+T(78+i*124,41,d,28,'#1d43d8')+ball(78+i*124,98) for i,d in enumerate('월화수목금토일'))+T(450,194,'I <tspan fill="#c9281a">play</tspan> soccer every day.',36)+T(450,236,'날마다 하는 일 → 늘 그래요 → 현재형',28,'#1d43d8'),'늘 하는 일은 현재형')
import os;os.makedirs('src/art',exist_ok=True)
for k,v in A.items(): open(f'src/art/{k}.svg','w',encoding='utf8').write(v)
