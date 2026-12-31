# 표지, 보는 법, 차례, 시험, 부록. build.py 안에서 실행된다
import json
from pics2 import g as G_,limb,rr,ci,pa,tx,arrow
inner=lambda k:P[k][P[k].index('>')+1:-6]
mk=lambda k:f'<i class="mk">@@{k}@@</i>'
PG=json.load(open(f'{OUT}/pages.json')) if os.path.exists(f'{OUT}/pages.json') else {}
COL={1:('#0c8f6f','#e3f5ee','#07614b'),2:('#2f6fd0','#e4eefc','#1b4a94'),3:('#7a57c2','#eee8fb','#4f3590'),4:('#d9562b','#fdeae1','#93350f')}
def wagon(x,w,c,a,b,h=78):
    return rr(x,-h,w,h,c,12)+tx(x+w/2,-h/2+4,a,29)+tx(x+w/2,-h/2+29,b,17,'#5c6a70','Jua')+''.join(ci(z,4,14,'#fff','')+f'<circle cx="{z}" cy="4" r="4" fill="#26304a"/>' for z in(x+26,x+w-26))
def cover(v,kind):
    c,t,d=COL[v];nm,ag,ds,ns=BK[v-1];num,name=nm.split(' ',1)
    hill=f'<path d="M0 905Q180 800 380 868T794 830V1123H0Z" fill="{c}" opacity=".35"/><path d="M0 975Q220 890 460 950T794 925V1123H0Z" fill="{c}"/>'
    cloud=lambda x,y,k:G_(x,y,k,'<path d="M20 60Q0 60 2 42Q6 26 24 30Q30 6 54 10Q76 14 76 32Q98 30 98 48Q96 60 82 60Z" fill="#fff"/>')
    tr=G_(56,938,1,G_(500,-104,1.18,inner('engine'))+wagon(338,150,'#d3f2dd','무엇을','what')+wagon(180,142,'#ffd0c4','한다','do')+wagon(18,146,'#dbe8ff','누가','who')+pa('M164 -16H180M322 -16H338M488 -16H514','none','stroke-width="6"')+pa('M-60 22H760','none','stroke-width="6"')+''.join(pa(f'M{x} 22v13','none','stroke-width="6"') for x in range(-40,760,34)))
    sm=''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#fff" opacity=".9"/>' for x,y,q in((694,806,17),(722,780,23),(757,745,30)))
    return f'''<section class="cover"><svg viewBox="0 0 794 1123" preserveAspectRatio="none"><rect width="794" height="1123" fill="{t}"/><circle cx="660" cy="190" r="74" fill="#ffc53d"/>{cloud(560,215,1.6)}{cloud(60,60,1.2)}{cloud(610,520,1.1)}{hill}{sm}{tr}</svg>
<div class="cv"><p class="cv0">중·고등학생을 위한, 기초부터 수능 어법까지</p><h1 style="color:{d}">영어 문법<br>마스터</h1><p class="cv1"><b style="background:{c}">{num}</b><span style="color:{d}">{name}</span></p><p class="cv2">{ns[0]}~{ns[-1]}단원 · {ag}</p><p class="cv3">{kind}</p></div><div class="cow">{owl("talk")}</div></section>'''
def how(v):
    S=[('먼저 보기','그림 하나로 오늘 배울 것을 먼저 만납니다. <b>앞 단원 되짚기</b>로 지난 내용도 떠올립니다.'),('개념과 바로 확인','한 개념을 읽고 <b>바로 확인</b> 문제를 풉니다. 부엉이 말풍선에는 외우는 방법이 있습니다.'),('자주 틀리는 것, 시험에는 이렇게','실수하기 쉬운 곳과 시험에서 묻는 방식을 미리 봅니다.'),('한눈에 정리','표 하나와 한 줄로 단원을 묶습니다. 책을 덮고 내 말로 써 보면 오래 남습니다.'),('STEP 1~4 문제','기본, 응용, 실전, 서술형·도전 순서로 35문제를 풉니다. <b>28문제 이상</b> 맞히면 다음 단원으로 갑니다.'),('틀린 문제 다시 풀기','틀린 까닭을 적고, 사흘 뒤에 답을 가리고 한 번 더 풉니다.')]
    st={1:'처음 배운다면 1단원부터 차례로 갑니다. 배운 적이 있다면 <b>진단평가</b>부터 풀어 보세요. 해설 끝에 적힌 번호가 그 문제를 배우는 단원입니다.'}.get(v,f'앞 권을 마쳤다면 바로 시작합니다. 자신이 없으면 1권에 있는 <b>진단평가</b>를 먼저 풀어 보세요.')
    return f'<section class="front"><h2 class="ft">이 책은 이렇게 봐요</h2><div class="tip">{owl("talk")}<div><h4>어디서부터 시작할까요?</h4><p>{st}</p></div></div><ol class="how">'+''.join(f'<li><b>{i}</b><div><h3>{a}</h3><p>{b}</p></div></li>' for i,(a,b) in enumerate(S,1))+'</ol><h3 class="fs">문장은 기차, 색은 언제나 같아요</h3><div class="rows"><div class="rw"><div class="rc"><div class="tc t-s"><b>My brother</b></div><div class="tc t-v"><b>plays</b></div><div class="tc t-o"><b>the guitar</b></div><div class="tc t-m"><b>every day.</b></div></div></div></div><p class="key kk"><i class="c-s"></i>주어 (기관사) <i class="c-v"></i>동사 (엔진) <i class="c-o"></i>목적어 <i class="c-c"></i>보어 (짐칸) <i class="c-m"></i>꾸미는 말 (떼어 내도 되는 칸)</p></section>'
AT=dict(irregular=('불규칙동사',['원형','과거형','과거분사','뜻'],2),phrasal=('구동사',['표현','뜻'],2),prep=('전치사 숙어',['표현','뜻'],2),confuse=('헷갈리는 단어',['단어','구별하기'],1))
def toc(v,ans=0):
    pre,post,ap=VX[v];pg=APG if ans else PG
    it=lambda k,a,t,c='':f'<li class="{c}"><b>{a}</b><span>{t}</span><i></i><em>{pg.get(k,"")}</em></li>'
    return f'<section class="front"><h2 class="ft">차례</h2><ol class="toc">'+''.join(it(f'x{e}','시험',X[e]['title'],'xt') for e in pre)+''.join(it(f'u{n:02d}',f'{n:02d}',ALL[n]['title']) for n in NS)+''.join(it(f'x{e}','시험',X[e]['title'],'xt') for e in post)+('' if ans else ''.join(it(f'a{k}','부록',AT[k][0]+' 표','xt') for k in ap))+'</ol></section>'
def exam(e):
    d=X[e];o='';L=[];N=len(d['qs'])
    C=[q for q in d['qs'] if q['t']=='c'];best=None
    K=max(len(q['o']) for q in C)
    for sd in range(300):
        z=[]
        for i,q in enumerate(d['qs'],1):
            if q['t']=='c':m=mix(q['o'],(e+100)*100000+sd*1000+i);z.append(m.index(q['o'][q['a'] if isinstance(q.get('a'),int) else 0]))
        w=(sum(z[j]==z[j-1]==z[j-2] for j in range(2,len(z))),max(map(z.count,range(K)))-min(map(z.count,range(K))))
        if best is None or w<best[0]:best=(w,sd)
    for i,q in enumerate(d['qs'],1):h,a=qh(i,q,(e+100)*100000+best[1]*1000+i,3);o+=h;L.append((i,a[0],a[1]+f' <span class="un">{q["u"]}단원</span>'))
    print(d['title'],N,'문항 정답 고르기',best[0])
    return f'<article style="page:x{e}"><section class="qs exq"><h2 class="lv xh">{mk(f"x{e}")}<span>{d["title"]}</span><em>{d["desc"]}<br>{N}문항 · {d["min"]}분 · 맞힌 개수 <u class="bl"></u> / {N}</em></h2><div class="col">{o}</div></section></article>',L
def appx(k):
    t,H,c=AT[k];R=AP_[k]
    if k=='irregular':R=[[x.replace('/',' / ') for x in a] for a in R]
    m=-(-len(R)//c)
    # 한 쪽에 들어가는 만큼 나눠 담는다
    per=dict(irregular=30,phrasal=30,prep=30,confuse=40)[k];o=''
    for a in range(0,len(R),per*c):
        ch=R[a:a+per*c];h=-(-len(ch)//c)
        o+=f'<section class="apx"><h2 class="ft">{mk("a"+k) if not a else ""}부록 · {t}{" (이어서)" if a else ""}</h2><div class="a{c} {k}">'+''.join(tb([H]+ch[j*h:(j+1)*h]) for j in range(c) if ch[j*h:(j+1)*h])+'</div></section>'
    return f'<article style="page:ap">{o}</article>'
PCSS='@page cover{margin:0;@bottom-center{content:none}@top-right{content:none}}@page fr{@top-right{content:""}}@page ap{@top-right{content:"부록"}}'
if V:
    sys.path.insert(0,'tools');import parse
    X=[parse.exam(p) for p in sorted(glob.glob('src/e*.txt'))];AP_=json.load(open('src/appendix.json'))
    APG=json.load(open(f'{OUT}/apages.json')) if os.path.exists(f'{OUT}/apages.json') else {}
    pre,post,ap=VX[V];F0=F1=G0=G1=''
    for e in pre+post:
        h,L=exam(e);x=f'<article style="page:x{e}"><h1>{mk(f"x{e}")}<small>시험</small>{X[e]["title"]}</h1><ol>'+''.join(f'<li><b>{i}</b><span><em{" class=cn" if a[0] in "①②③④⑤" else ""}>{f(a)}</em> {f(b).replace("&lt;","<").replace("&gt;",">")}</span></li>' for i,a,b in L)+'</ol></article>'
        if e in pre:F0+=h;G0+=x
        else:F1+=h;G1+=x
        PCSS+=f'@page x{e}{{@top-right{{content:"{X[e]["title"]}"}}}}'
    AN=re.sub(r'<h1><small>(\d\d)</small>',lambda m:f'<h1>{mk("u"+m[1])}<small>{m[1]}</small>',AN)
    BO=cover(V,'본책')+how(V)+toc(V)+F0+BO+F1+''.join(map(appx,ap))
    AN=cover(V,'정답과 해설')+toc(V,1)+G0+AN+G1
