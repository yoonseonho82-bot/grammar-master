"""영어 교재(인쇄용): src/book 원고 → 화면 → PDF. 사용: python3 en/build.py 1-6 나갈폴더, 그다음 node en/pdf.js 폴더
글꼴 폴더는 ENFONT (en/README.md)"""
import sys,re,html,os,glob,random
sys.path[:0]=['tools','en']
import bparse
from pics import P,owl,SPOT as SP
r0,OUT=sys.argv[1:3];lo,hi=(r0.split('-')*2)[:2];NS=range(int(lo),int(hi)+1)
FT=os.environ['ENFONT'];ALL=bparse.book()
EM={'🍎':'apple','🍎🍎🍎':'apples','💧':'drop'}
C1={'#1d43d8':'#26304a','#c9281a':'#26304a','#137a3f':'#26304a','#8a5a00':'#26304a','#6b6e78':'#5c6a70','#4f7bf5':'#5b9bf0'}
C2={'#dbe6ff':'#dbe8ff','#ffd9d4':'#ffd0c4','#d8f3e0':'#d3f2dd','#ffeec2':'#ffedb5','#c9281a':'#e2540f','#137a3f':'#07725a','#1d43d8':'#2a62c9','#17181c':'#26304a'}
def art(k,alt):
    """지금 있는 그림을 새 교재 느낌으로: 테두리는 짙은 먹색, 글꼴은 교재 글꼴"""
    v=open(f'src/art/{k}.svg',encoding='utf8').read()
    v=re.sub(r'stroke="(#\w+)"',lambda m:f'stroke="{C1.get(m[1],m[1])}"',v);v=re.sub(r'fill="(#\w+)"',lambda m:f'fill="{C2.get(m[1],m[1])}"',v)
    v=re.sub(r' font-family="[^"]*"',' font-family="Poppins,Jua"',v,count=1)
    return f'<div class="art">{v}</div>'
def f(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s);s=re.sub(r'\*(.+?)\*',r'<b>\1</b>',s)
    s=re.sub(r"((?:<b>)?[A-Za-z](?:[A-Za-z0-9'’ ,-]|</?b>|\.(?! ))*[.?]?)\(X\)",r'<s>\1</s><i class="x">✕</i>',s)
    return s.replace('(O)','<i class="o">○</i>').replace('___','<u class="bl"></u>')
def ck(L):
    global CN
    o=''
    for b in L:
        CN+=1;q=f(b[1]);A.append((CN,b[2],b[3]))
        m=re.search(r'\(([^()]* / [^()]*)\)',q)
        if m:q=q.replace(m[0],'<span class="ch">'+'<i>/</i>'.join(f'<em>{x.strip()}</em>' for x in m[1].split(' / '))+'</span>');ln=''
        else:ln='<span class="ln"></span>'
        o+=f'<li><span class="n">{CN}</span><span>{q}</span>{ln}</li>'
    return f'<div class="ck"><h4>바로 확인</h4><ol>{o}</ol></div>'
def tb(R,c=''):
    H,*B=R;w=len(H)
    return f'<table class="t{w} {c}"><tr>'+''.join(f'<th>{f(x)}</th>' for x in H)+'</tr>'+''.join('<tr>'+''.join(f'<td>{f(x)}</td>' for x in r)+'</tr>' for r in B)+'</table>'
BE=set("am are is was were isn't aren't wasn't weren't do does did don't doesn't didn't can could will would should must may might have has had".split())
PR=('in','on','at','to','with','for','from','by','every','when','because','if','after','before','of','under','about','during')
def role(E,K):
    # 주어 s, 동사 v, 목적어·보어 o, 꾸미는 말 m
    vk=lambda k:bool(re.search(r'(다|니\??|까\??|나요\??|자|라|세요)[.?!]?$',k.replace('~','')))
    w=[re.sub(r"[^a-z' ]",'',e.lower()).split() for e in E]
    V=[i for i,k in enumerate(K) if vk(k)] or [i for i,x in enumerate(w) if x and x[0] in BE]
    if not V:return ['m']*len(E)
    i=V[0];C=['m']*len(E)
    for j in V:C[j]='v'
    if i:C[next((j for j in range(i) if re.search('[은는이가도]$',K[j]) and w[j] and w[j][0] not in PR),0)]='s'
    elif len(E)>1 and w[0] and w[0][0] in BE:C[1]='s'
    for j in range(len(E)-1):
        if C[j]=='v' and C[j+1]=='m' and not (w[j+1] and w[j+1][0] in PR):C[j+1]='o'
    return C
def train(b):
    E,K,S=b[1:4];C=role(E,K)
    return '<div class="train"><div class="cars">'+''.join(f'<div class="car c-{c}"><b>{f(e)}</b><span>{f(k)}</span></div>' for e,k,c in zip(E,K,C))+f'</div><p>{f(S)}</p></div>'
def body(L):
    o='';i=0
    while i<len(L):
        b=L[i];k=b[0]
        if k=='c':
            j=i
            while j<len(L) and L[j][0]=='c':j+=1
            o+=ck(L[i:j]);i=j;continue
        if k=='x':
            j=i
            while j<len(L) and L[j][0]=='x':j+=1
            o+='<ul class="ex">'+''.join(f'<li><b>{f(x[1])}</b><span>{f(x[2])}</span></li>' for x in L[i:j])+'</ul>';i=j;continue
        if k=='p':o+=f'<p>{f(b[1])}</p>'
        if k=='i':o+=art(b[1],b[2])
        if k=='b':
            j=i
            while j<len(L) and L[j][0]=='b':j+=1
            o+='<ul class="bu">'+''.join(f'<li>{f(x[1])}</li>' for x in L[i:j])+'</ul>';i=j;continue
        if k=='t':o+=tb(b[1])
        if k=='m':
            tip=f'<div class="tip">{owl("talk")}<div><h4>이렇게 외워요</h4><p>{f(b[1])}</p></div></div>';o+=tip
        if k=='n':o+=f'<div class="no"><i>!</i><p>{f(b[1])}</p></div>'
        if k=='r':o+=train(b)
        if k=='s':o+=f'<p class="last">{owl("ok")}<span>{f(b[1])}</span></p>'
        i+=1
    return o
def mix(o,k):
    # 수와 기호 묶음 보기는 차례대로, 나머지는 섞는다
    if all(re.match(r'\d+(개|명|번)?$|[ⓐ-ⓩ㉠-㉭](, ?[ⓐ-ⓩ㉠-㉭])*$',x) for x in o):return sorted(o,key=lambda x:(int(re.match(r'\d+',x)[0]) if x[0].isdigit() else len(x),x))
    o=o[:];random.Random(k).shuffle(o);return o
def seed(n):
    # 정답 자리가 고르고 같은 자리가 셋 이상 이어지지 않는 섞기를 고른다
    Q=[(i,q['o']) for i,q in enumerate(ALL[n]['qs'],1) if q['t']=='c'];best=None
    for s in range(400):
        r=[]
        for i,o in Q:o_=mix(o,s*1000+i);r.append(o_.index(o[0]))
        v=(sum(r[j]==r[j-1]==r[j-2] for j in range(2,len(r))),max(map(r.count,range(4)))-min(map(r.count,range(4))))
        if best is None or v<best[0]:best=(v,s)
    return best[1]
SD={n:seed(n) for n in NS}
NOTE=__import__('json').load(open(f'{OUT}/note.json')) if os.path.exists(f'{OUT}/note.json') else {}
def unit(n):
    global CN,A
    CN=0;A=[];S=[];U=ALL[n];SPOT=SP.get(n,{})
    raw=open(f'src/book/{n:02d}.txt',encoding='utf8').read()
    PAN=[[y.strip() for y in l[3:].split(' | ')] for l in raw.split('\n') if l.startswith('%+ ')]
    for b in U['body']:
        if b[0]=='h':S.append((b[1],[]))
        else:S[-1][1].append(b)
    G={h:L for h,L in S}
    warm='' if '되짚기' not in G else ck([b for b in G.get('되짚기',[]) if b[0]=='c']).replace('>바로 확인<','>앞 단원 되짚기<')
    first=[(h,L) for h,L in S if h.startswith('먼저 보기')][0]
    cards='<div class="cards">'+''.join(f'<div class="cd {c}">{P[EM[e]]}<b>{f(x)}</b><span>{f(d)}</span></div>' for c,e,x,d in PAN)+'</div>' if PAN and all(len(p)==4 and p[1] in EM for p in PAN) else ''
    op=f'<section class="open"><div class="hero"><div class="no1"><small>UNIT</small>{n:02d}</div><div class="tt"><h1 style="--z:{44 if len(U["title"])<9 else 35 if len(U["title"])<15 else 30}pt">{U["title"]}</h1><p>{f(U["goal"])}</p></div><div class="ow">{owl("ok")}</div></div><div class="in"><div class="see"><h2><small>먼저 보기</small>{f(first[0].split(": ",1)[-1])}</h2>{cards}{body([b for b in first[1] if b[0]!="i" or not cards])}</div>{warm and f"<div class=warm>{warm}</div>"}</div></section>'
    o='';pt=0
    for h,L in S:
        if h=='되짚기' or h.startswith('먼저 보기'):continue
        if h=='자주 틀리는 것':o+=f'<section class="sec bad"><h2><small>실수 잡기</small>{h}</h2>{body(L)}</section>'
        elif h.startswith('시험에는'):o+=f'<section class="sec exam"><h2><small>내신 대비</small>{h}</h2>{body(L)}</section>'
        elif h=='끊어 읽기':o+=f'<section class="sec read"><h2><small>문장은 기차</small>{h}</h2><p class="key"><i class="c-s"></i>주어 <i class="c-v"></i>동사(엔진) <i class="c-o"></i>목적어·보어 <i class="c-m"></i>꾸미는 말</p>{body(L)}</section>'
        elif h=='한눈에 정리':o+=f'<section class="sec sum"><h2>{h}</h2>{body(L)}</section>'
        else:
            pt+=1;sp=next((P[v] for k,v in SPOT.items() if h.startswith(k)),'')
            o+=f'<section class="sec pt"><h2><small>POINT<b>{pt}</b></small><span>{f(h)}</span>{sp}</h2>{body(L)}</section>'
    LV={1:('기본','STEP 1'),2:('응용','STEP 2'),3:('실전','STEP 3'),4:('서술형·도전','STEP 4')}
    N=NOTE.get(str(n),{});h=N.get('m',0)
    if h:
        two=h>=115;h1=h if not two else h-round(h*.42)-5
        o+=f'<div class="memo" style="height:{h1}mm"><h3>책을 덮고 배운 것을 내 말로 써 보기</h3></div>'
        if two:o+=f'<div class="memo mine" style="height:{h-h1-5}mm"><h3>나만의 예문 세 개 만들기</h3><p>1</p><p>2</p><p>3</p></div>'
    o+=f'<section class="qs {"ti" if N.get("t") else ""}">';lv=0;
    for i,q in enumerate(U['qs'],1):
        if q['l']!=lv:
            if lv:o+='</div>'
            lv=q['l'];o+=f'<h2 class="lv l{lv}"><small>{LV[lv][1]}</small>{LV[lv][0]} 문제<i>{"●"*lv}{"○"*(4-lv)}</i></h2><div class="col">'
        z=q['q'].split('\n');qq=f'<p class="qt">{f(z[0])}</p>'+''.join(f'<p class="qe">{f(re.sub(r"\[(.+?)\]",r"@@\1##",y)).replace("@@","<u>").replace("##","</u>")}</p>' for y in z[1:])
        if q['t']=='c':
            op_=q['o'];sh=max(sum(1.75 if '가'<=y<='힣' else 1 for y in x) for x in op_)<12.5
            op_=mix(op_,SD[n]*1000+i)
            qq+=f'<ol class="{"two" if sh else ""}">'+''.join(f'<li><i>{"①②③④⑤"[j]}</i>{f(re.sub(r"\[(.+?)\]",r"@@\1##",x)).replace("@@","<u>").replace("##","</u>")}</li>' for j,x in enumerate(op_))+'</ol>'
            A.append((f'문제 {i}',"①②③④⑤"[op_.index(q['o'][0])],q['e']))
        else:
            if q['t']=='o':
                w=q['a'][0].rstrip('.?!').split();w=q.get('w') or q.get('o') or w;w=w[:];random.Random(i).shuffle(w);qq+='<div class="wd">'+''.join(f'<b>{f(x)}</b>' for x in w)+'</div>'
            qq+='<div class="wl"></div>'*(2 if q['t']=='w' and lv==4 else 1);A.append((f'문제 {i}',' / '.join(q['a']),q['e']))
        o+=f'<div class="q"><b class="qn">{i:02d}</b><div>{qq}</div></div>'
    o+='</div>'
    if N.get('w'):o+='<table class="wr"><tr><th>틀린 문제</th><th>틀린 까닭</th><th>다시 풀기</th></tr>'+'<tr><td></td><td></td><td>□</td></tr>'*int((N['w']-12)//11)+'</table>'
    o+='</section>'

    return f'<article style="page:u{n:02d}">{op}{o}</article>',A,U
AN='';BO=''
for n in NS:
    h,a,U=unit(n);BO+=h
    k=[x for x in a if isinstance(x[0],int)];q=[x for x in a if not isinstance(x[0],int)]
    r=''.join(re.findall('[①②③④]',''.join(x[1] for x in q)))
    print(n,U['title'],'확인',len(k),'문제',len(q),'정답 자리',[r.count(c) for c in '①②③④'],'이어진 같은 자리',max(len(m[0]) for m in re.finditer(r'(.)\1*',r)))
    li=lambda L:''.join(f'<li><b>{str(x[0]).replace("문제 ","")}</b><span><em{" class=cn" if x[1][0] in "①②③④⑤" else ""}>{f(x[1])}</em> {f(x[2])}</span></li>' for x in L)
    AN+=f'<article style="page:u{n:02d}"><h1><small>{n:02d}</small>{U["title"]}</h1><h2>바로 확인</h2><ol>{li(k)}</ol><h2>문제</h2><ol>{li(q)}</ol></article>'
FC=''.join(f'@font-face{{font-family:Pretendard;font-weight:{w};src:url(file://{FT}/pretendard-1.3.9/package/dist/web/static/woff2/Pretendard-{k}.woff2)}}' for w,k in((400,'Regular'),(500,'Medium'),(600,'SemiBold'),(700,'Bold'),(800,'ExtraBold'),(900,'Black')))
for fam,d,ws in(('Poppins','fontsource-poppins-6.0.0',(500,600,700,800)),('Jua','fontsource-jua-6.0.1',(400,)),('Gaegu','fontsource-gaegu-6.0.1',(700,))):
    for w in ws:
        c=open(f'{FT}/{d}/package/{w}.css').read();FC+=re.sub(r'url\(\./',f'url(file://{FT}/{d}/package/',c)
css=open('en/base.css').read()+open('en/B.css').read()
css+=''.join(f'@page u{n:02d}{{@top-right{{content:"{n:02d}  {ALL[n]["title"].replace(chr(34),"")}"}}}}' for n in NS)
os.makedirs(OUT,exist_ok=True)
for nm,x,c in(('본책',BO,'B'),('정답과해설',AN,'B an')):open(f'{OUT}/{nm}.html','w').write(f'<!doctype html><html lang="ko"><meta charset="utf-8"><title>영어 문법 마스터 {nm} {r0}</title><style>{FC}{css}</style><body class="{c}">{x}</body></html>')
