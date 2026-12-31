"""영어 교재(인쇄용): src/book 원고 → 화면 → PDF. 사용: python3 en/build.py 1-6 나갈폴더, 그다음 node en/pdf.js 폴더
글꼴 폴더는 ENFONT (en/README.md)"""
import sys,re,html,os,glob,random
sys.path[:0]=['tools','en']
import bparse
from pics import P,owl,SPOT as SP
from pics2 import CARD,TEXT
import pics3
r0,OUT=sys.argv[1:3]
V=int(r0[1:]) if r0[0]=='v' else 0   # v1~v4: 한 권 통째로 (표지, 차례, 시험, 부록까지)
BK=[];_n=0
for _l in open('src/curriculum.txt',encoding='utf8'):
    if _l[0]=='*':BK.append((*_l[1:].strip().split('|'),[]))
    elif re.match(r'\d+\|',_l):BK[-1][3].append(int(_l.split('|')[0]))
if V:NS=BK[V-1][3]
else:lo,hi=(r0.split('-')*2)[:2];NS=range(int(lo),int(hi)+1)
VX={1:([0],[1,2],['irregular']),2:([],[3],['irregular','phrasal']),3:([],[4],['irregular','prep']),4:([],[5],['confuse','phrasal','prep'])}
FT=os.environ['ENFONT'];ALL=bparse.book()
C1={'#1d43d8':'#26304a','#c9281a':'#26304a','#137a3f':'#26304a','#8a5a00':'#26304a','#6b6e78':'#5c6a70','#4f7bf5':'#5b9bf0'}
C2={'#dbe6ff':'#dbe8ff','#ffd9d4':'#ffd0c4','#d8f3e0':'#d3f2dd','#ffeec2':'#ffedb5','#c9281a':'#e2540f','#137a3f':'#07725a','#1d43d8':'#2a62c9','#17181c':'#26304a'}
UN=[0] # 지금 단원. 22단원부터 표 첫 칸이 짧으면 줄을 가르지 않는다(1권은 그대로)
TD=lambda i,x:' class="nw"' if UN[0]>21 and i==0 and len(x)<20 else ''
def art(k,alt):
    """지금 있는 그림을 새 교재 느낌으로: 테두리는 짙은 먹색, 글꼴은 교재 글꼴"""
    v=open(f'src/art/{k}.svg',encoding='utf8').read()
    v=re.sub(r'stroke="(#\w+)"',lambda m:f'stroke="{C1.get(m[1],m[1])}"',v);v=re.sub(r'fill="(#\w+)"',lambda m:f'fill="{C2.get(m[1],m[1])}"',v)
    v=re.sub(r' font-family="[^"]*"',' font-family="Poppins,Jua"',v,count=1)
    return f'<div class="art">{v}</div>'
ROW={}
for _p in glob.glob('src/book/*.txt'):
    _c=None
    for _l in open(_p,encoding='utf8').read().split('\n'):
        _m=re.match(r'%(\w+)\|(.+)\|(rows|pan|time)$',_l)
        if _m:_c=_m[1];ROW[_c]=(_m[3],[])
        elif _l[:3]=='%+ ' and _c:ROW[_c][1].append([x.strip() for x in _l[3:].split(' | ')])
def pic(k,alt):
    """원고의 그림 하나: 칸 그림은 새 그림, 문장 칸은 바퀴 달린 기차, 나머지는 있는 그림"""
    kind,R=ROW.get(k,('',[]))
    if k in CARD:
        L=TEXT.get(k) or [(a[0],a[2],a[3]) for a in R]
        W=[1.35 if 'viewBox="0 0 2' in P[p] and len(L)==3 else 1 for p in CARD[k]]
        if k=='formula':W=[.72,1.35,1.95]
        return f'<div class="cards n{len(L)}" style="grid-template-columns:{" ".join(f"{w}fr" for w in W)}">'+''.join(f'<div class="cd k-{c}">{P[p]}<b>{f(x)}</b><span>{f(d)}</span></div>' for (c,x,d),p in zip(L,CARD[k]))+'</div>'
    if kind=='rows':
        o='';lab=any(len(a)>1 for a in R)
        for a in R:
            o+='<div class="rw">'+(f'<em>{f(a[0])}</em>' if lab else '')+'<div class="rc">'+''.join('<div class="tc t-{1}"><b>{0}</b></div>'.format(f(x.rsplit(':',1)[0].replace('_',' ')),x.rsplit(':',1)[1]) for x in a[-1].split())+'</div></div>'
        return f'<div class="rows">{o}</div>'
    return art(k,alt)
def f(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s);s=re.sub(r'\*(.+?)\*',r'<b>\1</b>',s)
    s=re.sub(r"((?:<b>)?[A-Za-z](?:[A-Za-z0-9'’ ,-]|</?b>|\.(?! ))*[.?]?)\(X\)",r'<s>\1</s><i class="x">✕</i>',s)
    s=re.sub(r'(\(?)___([.?!,)]+)',r'<span class="nw">\1___\2</span>',s)
    return s.replace('(O)','<i class="o">○</i>').replace('___','<u class="bl"></u>')
ht=lambda x:re.sub(r'([가-힣]+·[가-힣]+,?)',r'<span class="nw">\1</span>',nw(x)) if UN[0]>55 else nw(x)   # 4권부터 가운뎃점으로 묶인 말은 제목에서 한 줄에
nw=lambda x:re.sub(r'(~[가-힣]+(?: 위해)?|-ing)',r'<span class="nw">\1</span>',x)   # 물결표나 -ing가 줄 끝에서 갈라지지 않게
hd=lambda x:re.sub(r'(had been <span class="nw">-ing</span>|w(?:ill|ould) have p\.p\.|were to, should)',r'<span class="nw">\1</span>',x) if UN[0]>38 and re.search(r'had been <|have p\.p\.|were to, should',x) else nw(x)   # 제목의 영어 덩어리는 한 줄에
_f=f
f=lambda x:nw(_f(x)) if UN[0]>38 else _f(x)   # 3권부터는 본문에서도
def ck(L):
    global CN
    o=''
    for b in L:
        CN+=1;q=f(b[1]);A.append((CN,b[2],b[3]))
        m=re.search(r'\(([^()]* / [^()]*)\)',q)
        if m:q=q.replace(m[0],'<span class="ch">'+'<i>/</i>'.join(f'<em>{x.strip()}</em>' for x in m[1].split(' / '))+'</span>');ln=''
        else:ln='' if '___' in b[1] else '<span class="ln"></span>'
        o+=f'<li><span class="n">{CN}</span><span>{q}</span>{ln}</li>'
    return f'<div class="ck"><h4>바로 확인</h4><ol>{o}</ol></div>'
def tb(R,c=''):
    H,*B=R;w=len(H)
    return f'<table class="t{w} {c}"><tr>'+''.join(f'<th>{f(x)}</th>' for x in H)+'</tr>'+''.join('<tr>'+''.join(f'<td{TD(i,x)}>{f(x)}</td>' for i,x in enumerate(r))+'</tr>' for r in B)+'</table>'
ROLE={int(l.split('|')[0]):l.split('|')[1].split() for l in open('en/role.txt') if l[0].isdigit()}
def train(b,C):
    # 칸 색의 /는 기차를 두 대로 나누는 자리(주로 큰 줄기의 엔진 앞)
    E,K,S=b[1:4];cut=C.find('/');C=C.replace('/','');assert len(C)==len(E),(C,E)
    # 두 문장이면 기차도 두 대 (22단원부터)
    o=''.join(f'<div class="car c-{c}"><b>{f(e)}</b><span>{f(k)}</span></div>'+('</div><div class="cars">' if UN[0]>21 and e.endswith('.') and i<len(E)-1 or i+1==cut else '') for i,(e,k,c) in enumerate(zip(E,K,C)))
    return f'<div class="train"><div class="cars">{o}</div><p>{f(S)}</p></div>'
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
        if k=='i':o+=pic(b[1],b[2])
        if k=='b':
            j=i
            while j<len(L) and L[j][0]=='b':j+=1
            o+='<ul class="bu">'+''.join(f'<li>{f(x[1])}</li>' for x in L[i:j])+'</ul>';i=j;continue
        if k=='t':o+=tb(b[1])
        if k=='m':
            tip=f'<div class="tip">{owl("talk")}<div><h4>이렇게 외워요</h4><p>{f(b[1])}</p></div></div>';o+=tip
        if k=='n':o+=f'<div class="no"><i>!</i><p>{f(b[1])}</p></div>'
        if k=='r':o+=train(b,RO.pop(0))
        if k=='s':o+=f'<p class="last">{owl("ok")}<span>{f(b[1])}</span></p>'
        i+=1
    return o
def mix(o,k):
    # 수와 기호 묶음 보기는 차례대로, 나머지는 섞는다
    if all(re.match(r'\d+(개|명|번)?$|[①-⑤ⓐ-ⓩ㉠-㉭](, ?[①-⑤ⓐ-ⓩ㉠-㉭])*$',x) for x in o):return sorted(o,key=lambda x:(int(re.match(r'\d+',x)[0]) if x[0] in '0123456789' else len(x),x))
    o=o[:];random.Random(k).shuffle(o);return o
def seed(n):
    # 정답 자리가 고르고 같은 자리가 셋 이상 이어지지 않는 섞기를 고른다 (1권은 이미 나눠 준 책과 정답 번호가 같도록 옛 계산 그대로)
    Q=[(i,q['o'],q['o'][q['a'] if n>21 and isinstance(q.get('a'),int) else 0]) for i,q in enumerate(ALL[n]['qs'],1) if q['t']=='c'];best=None
    for s in range(400):
        r=[]
        for i,o,a in Q:o_=mix(o,s*1000+i);r.append(o_.index(a))
        v=(sum(r[j]==r[j-1]==r[j-2] for j in range(2,len(r))),max(map(r.count,range(4)))-min(map(r.count,range(4))))
        if best is None or v<best[0]:best=(v,s)
    return best[1]
SD={n:seed(n) for n in NS}
NOTE=__import__('json').load(open(f'{OUT}/note.json')) if os.path.exists(f'{OUT}/note.json') else {}
ul=lambda y:f(re.sub(r'\[(.+?)\]',r'@@\1##',y)).replace('@@','<u>').replace('##','</u>')
CUT='<span class="ox">'
def why(q,op):
    """해설 뒤에 붙는 '다른 보기는 왜 아닌지'. 까닭이 같은 보기는 번호를 묶는다"""
    if not q.get('x'):return ''
    D={}
    for j,x in enumerate(op):
        r=q['x'][q['o'].index(x)]
        if r:D.setdefault(r,[]).append('①②③④⑤'[j])
    return ''.join(f'{CUT}<b>{"".join(n)}</b>{f(r)}</span>' for r,n in D.items())
def fe(x):
    a,*z=x.split(CUT,1);return f(a)+(CUT+z[0] if z else '')
def qh(i,q,sd,lv):
    """문제 하나와 (정답, 해설)"""
    z=q['q'].split('\n');qq=f'<p class="qt">{ul(z[0])}</p>'+''.join(f'<p class="qe{" lg" if len(y)>170 else ""}">{ul(y)}</p>' for y in z[1:])
    if q['t']=='c':
        ok=q['o'][q['a'] if isinstance(q.get('a'),int) else 0];op=mix(q['o'],sd)
        sh=max(sum(1.75 if '가'<=y<='힣' else 1 for y in x) for x in op)<12.5
        if all(re.fullmatch('[①-⑤]',x) for x in op):qq+='<p class="num">'+'　'.join(op)+'</p>';an=ok
        else:qq+=f'<ol class="{"two" if sh else ""}">'+''.join(f'<li><i>{"①②③④⑤"[j]}</i>{ul(x)}</li>' for j,x in enumerate(op))+'</ol>';an='①②③④⑤'[op.index(ok)]
    else:
        if q['t']=='o':
            w=q['a'][0].rstrip('.?!').split();w=q.get('w') or q.get('o') or w;w=w[:];random.Random(i).shuffle(w);qq+='<div class="wd">'+''.join(f'<b>{f(x)}</b>' for x in w)+'</div>'
        qq+='<div class="wl"></div>'*(2 if q['t']=='w' and lv==4 else 1);an=' / '.join(q['a'])
    return f'<div class="q"><b class="qn">{i:02d}</b><div>{qq}</div></div>',(an,q['e']+(why(q,op) if q['t']=='c' else ''))
def unit(n):
    global CN,A,RO
    RO=ROLE[n][:];UN[0]=n
    CN=0;A=[];S=[];U=ALL[n];SPOT=SP.get(n,{})
    for b in U['body']:
        if b[0]=='h':S.append((b[1],[]))
        else:S[-1][1].append(b)
    G={h:L for h,L in S}
    warm='' if '되짚기' not in G else ck([b for b in G.get('되짚기',[]) if b[0]=='c']).replace('>바로 확인<','>앞 단원 되짚기<')
    first=[(h,L) for h,L in S if h.startswith('먼저 보기')][0]
    op=f'<section class="open"><div class="hero"><div class="no1"><small>UNIT</small>{n:02d}</div><div class="tt"><h1 style="--z:{44 if len(U["title"])<9 else 35 if len(U["title"])<15 else 30}pt">{ht(U["title"])}</h1><p>{f(U["goal"])}</p></div><div class="ow">{owl("ok")}</div></div><div class="in"><div class="see"><h2><small>먼저 보기</small>{f(first[0].split(": ",1)[-1])}</h2>{body(first[1])}</div>{warm and f"<div class=warm>{warm}</div>"}</div></section>'
    o='';pt=0
    for h,L in S:
        if h=='되짚기' or h.startswith('먼저 보기'):continue
        if h=='자주 틀리는 것':o+=f'<section class="sec bad"><h2><small>실수 잡기</small>{h}</h2>{body(L)}</section>'
        elif h.startswith('시험에는'):o+=f'<section class="sec exam"><h2><small>내신 대비</small>{h}</h2>{body(L)}</section>'
        elif h=='끊어 읽기':o+=f'<section class="sec read"><h2><small>문장은 기차</small>{h}</h2><p class="key"><i class="c-s"></i>주어 <i class="c-v"></i>동사(엔진) <i class="c-o"></i>목적어 <i class="c-c"></i>보어 <i class="c-m"></i>꾸미는 말</p>{body(L)}</section>'
        elif h=='한눈에 정리':o+=f'<section class="sec sum"><h2>{h}</h2>{body(L)}</section>'
        else:
            pt+=1;sp=next((P[v] for k,v in SPOT.items() if h.startswith(k)),'')
            o+=f'<section class="sec pt"><h2><small>POINT<b>{pt}</b></small><span>{hd(f(h))}</span>{sp}</h2>{body(L)}</section>'
    LV={1:('기본','STEP 1'),2:('응용','STEP 2'),3:('실전','STEP 3'),4:('서술형·도전','STEP 4')}
    N=NOTE.get(str(n),{});h=N.get('m',0)
    if h:
        two=h>=115;h1=h if not two else h-round(h*.42)-5
        o+=f'<div class="memo" style="height:{h1}mm"><h3>책을 덮고 배운 것을 내 말로 써 보기</h3></div>'
        if two:o+=f'<div class="memo mine" style="height:{h-h1-5}mm"><h3>나만의 예문 세 개 만들기</h3><p>1</p><p>2</p><p>3</p></div>'
    o+=f'<section class="qs">';lv=0;
    for i,q in enumerate(U['qs'],1):
        if q['l']!=lv:
            if lv:o+='</div>'
            lv=q['l'];o+=f'<h2 class="lv l{lv}"><small>{LV[lv][1]}</small>{LV[lv][0]} 문제<i>{"●"*lv}{"○"*(4-lv)}</i></h2><div class="col">'
        h,a=qh(i,q,SD[n]*1000+i,lv);o+=h;A.append((f'문제 {i}',*a))
    o+='</div>'
    o+='</section>'

    assert not RO,n
    if n>21:o=o.replace('class="bu"','class="bu kp"')
    return f'<article style="page:u{n:02d}"{(" class=\"v3 v4\"" if n>55 else " class=v3") if n>38 else ""}>{op.replace("<div class=\"hero\">",f"<div class=hero><i class=mk>@@u{n:02d}@@</i>",1)}{o}</article>',A,U
AN='';BO=''
for n in NS:
    h,a,U=unit(n);BO+=h
    k=[x for x in a if isinstance(x[0],int)];q=[x for x in a if not isinstance(x[0],int)]
    r=''.join(re.findall('[①②③④]',''.join(x[1] for x in q)))
    print(n,U['title'],'확인',len(k),'문제',len(q),'정답 자리',[r.count(c) for c in '①②③④'],'이어진 같은 자리',max(len(m[0]) for m in re.finditer(r'(.)\1*',r)))
    li=lambda L:''.join(f'<li><b>{str(x[0]).replace("문제 ","")}</b><span><em{" class=cn" if x[1][0] in "①②③④⑤" else ""}>{f(x[1])}</em> {fe(x[2])}</span></li>' for x in L)
    AN+=f'<article style="page:u{n:02d}"><h1><small>{n:02d}</small>{U["title"]}</h1><h2>바로 확인</h2><ol>{li(k)}</ol><h2>문제</h2><ol>{li(q)}</ol></article>'
exec(open('en/front.py',encoding='utf8').read())
FC=''.join(f'@font-face{{font-family:Pretendard;font-weight:{w};src:url(file://{FT}/pretendard-1.3.9/package/dist/web/static/woff2/Pretendard-{k}.woff2)}}' for w,k in((400,'Regular'),(500,'Medium'),(600,'SemiBold'),(700,'Bold'),(800,'ExtraBold'),(900,'Black')))
for fam,d,ws in(('Poppins','fontsource-poppins-6.0.0',(500,600,700,800)),('Jua','fontsource-jua-6.0.1',(400,)),('Gaegu','fontsource-gaegu-6.0.1',(700,))):
    for w in ws:
        c=open(f'{FT}/{d}/package/{w}.css').read();FC+=re.sub(r'url\(\./',f'url(file://{FT}/{d}/package/',c)
css=open('en/base.css').read()+open('en/B.css').read()
css+=PCSS+''.join(f'@page u{n:02d}{{@top-right{{content:"{n:02d}  {ALL[n]["title"].replace(chr(34),"")}"}}}}' for n in NS)
if NS and NS[0]>38:css+='.an li{line-height:1.45;margin-bottom:4.5px}.an .ox{line-height:1.36;margin-top:0}'   # 3권부터 해설이 길어 두세 문제만 넘어가는 쪽을 줄인다
os.makedirs(OUT,exist_ok=True)
for nm,x,c in(('본책',BO,'B'),('정답과해설',AN,'B an')):open(f'{OUT}/{nm}.html','w').write(f'<!doctype html><html lang="ko"><meta charset="utf-8"><title>영어 문법 마스터 {nm} {BK[V-1][0] if V else r0}</title><style>{FC}{css}</style><body class="{c}">{x}</body></html>')
