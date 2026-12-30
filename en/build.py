"""영어 교재 새 디자인: src/book 원고 → 인쇄용 화면. 사용: python3 en/build.py 단원 A|B 나갈파일"""
import sys,re,html,os
sys.path[:0]=['tools','en']
import bparse
from pics import P,owl
n,TH,out=int(sys.argv[1]),sys.argv[2],sys.argv[3]
FT=os.environ['ENFONT']
U=bparse.book()[n]
raw=open(f'src/book/{n:02d}.txt',encoding='utf8').read()
PAN=[l[3:].split(' | ') for l in raw.split('\n') if l.startswith('%+ ')]
EM={'🍎':'apple','🍎🍎🍎':'apples','💧':'drop'}
SPOT={6:{'여럿이면 -s':'pets','제멋대로 바뀌는 명사':'feet','셀 수 없는 명사':'glass','관사 a와 an':'umbrella','관사 the':'sun','관사를 쓰지 않는 때':'ball','한 종류를':'lion'}}.get(n,{})
def f(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s);s=re.sub(r'\*(.+?)\*',r'<b>\1</b>',s)
    s=re.sub(r"((?:<b>)?[A-Za-z](?:[\w'’ ,-]|</?b>|\.(?! ))*[.?]?)\(X\)",r'<s>\1</s><i class="x">✕</i>',s)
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
    return f'<div class="ck"><h4>{"CHECK UP" if TH=="A" else "바로 확인"}</h4><ol>{o}</ol></div>'
def tb(R,c=''):
    H,*B=R;w=len(H)
    return f'<table class="t{w} {c}"><tr>'+''.join(f'<th>{f(x)}</th>' for x in H)+'</tr>'+''.join('<tr>'+''.join(f'<td>{f(x)}</td>' for x in r)+'</tr>' for r in B)+'</table>'
def train(b):
    E,K,S=b[1:4];C=['v' if re.match(r'(~이다|~하다|마신다|.*다$)',k) else 'c' for k in K]
    if 'v' in C:
        i=C.index('v')
        C=['s' if j==0 else c if c=='v' else ('m' if j<i else 'o' if j==i+1 else 'm') for j,c in enumerate(C)]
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
        if k=='t':o+=tb(b[1])
        if k=='m':
            tip=f'<div class="tip">{owl("talk")}<div><h4>{"외우는 방법" if TH=="A" else "이렇게 외워요"}</h4><p>{f(b[1])}</p></div></div>';o+=tip
        if k=='n':o+=f'<div class="no"><i>!</i><p>{f(b[1])}</p></div>'
        if k=='r':o+=train(b)
        if k=='s':o+=f'<p class="last">{owl("ok")}<span>{f(b[1])}</span></p>'
        i+=1
    return o
CN=0;A=[];S=[]
for b in U['body']:
    if b[0]=='h':S.append((b[1],[]))
    else:S[-1][1].append(b)
G={h:L for h,L in S}
warm=ck([b for b in G.get('되짚기',[]) if b[0]=='c']).replace('CHECK UP','WARM UP').replace('>바로 확인<','>앞 단원 되짚기<')
first=[(h,L) for h,L in S if h.startswith('먼저 보기')][0]
cards='<div class="cards">'+''.join(f'<div class="cd {c.strip()}">{P[EM[e.strip()]]}<b>{f(x)}</b><span>{f(d)}</span></div>' for c,e,x,d in PAN)+'</div>'
op=f'<section class="open"><div class="hero"><div class="no1"><small>UNIT</small>{n:02d}</div><div class="tt"><h1>{U["title"]}</h1><p>{f(U["goal"])}</p></div><div class="ow">{owl("ok")}</div></div><div class="in"><div class="see"><h2><small>먼저 보기</small>{f(first[0].split(": ",1)[-1])}</h2>{cards}{body([b for b in first[1] if b[0]!="i"])}</div><div class="warm">{warm}</div></div></section>'
o='';pt=0
for h,L in S:
    if h=='되짚기' or h.startswith('먼저 보기'):continue
    if h=='자주 틀리는 것':o+=f'<section class="sec bad"><h2><small>실수 잡기</small>{h}</h2>{body(L)}</section>'
    elif h.startswith('시험에는'):o+=f'<section class="sec exam"><h2><small>내신 대비</small>{h}</h2>{body(L)}</section>'
    elif h=='끊어 읽기':o+=f'<section class="sec read"><h2><small>문장은 기차</small>{h}</h2><p class="key"><i class="c-s"></i>주어 <i class="c-v"></i>동사(엔진) <i class="c-o"></i>목적어·보어 <i class="c-m"></i>꾸미는 말</p>{body(L)}</section>'
    elif h=='한눈에 정리':o+=f'<section class="sec sum"><h2>{h}</h2>{body(L)}</section>'
    else:
        pt+=1;sp=next((P[v] for k,v in SPOT.items() if h.startswith(k)),'')
        if TH=='A':L=[b for b in L if b[0]=='m']+[b for b in L if b[0]!='m']
        o+=f'<section class="sec pt{"" if any(b[0]=="m" for b in L) else " w"}"><h2><small>POINT<b>{pt}</b></small><span>{f(h)}</span>{sp}</h2>{body(L)}</section>'
LV={1:('기본','STEP 1'),2:('응용','STEP 2'),3:('실전','STEP 3'),4:('서술형·도전','STEP 4')}
o+='<section class="qs">';lv=0;import collections
for i,q in enumerate(U['qs'],1):
    if q['l']!=lv:
        if lv:o+='</div>'
        lv=q['l'];o+=f'<h2 class="lv l{lv}"><small>{LV[lv][1]}</small>{LV[lv][0]} 문제<i>{"●"*lv}{"○"*(4-lv)}</i></h2><div class="col">'
    z=q['q'].split('\n');qq=f'<p class="qt">{f(z[0])}</p>'+''.join(f'<p class="qe">{f(re.sub(r"\[(.+?)\]",r"@@\1##",y)).replace("@@","<u>").replace("##","</u>")}</p>' for y in z[1:])
    if q['t']=='c':
        op_=q['o'];sh=max(len(x) for x in op_)<14
        R=__import__('random').Random(n*100+i);op_=op_[:];R.shuffle(op_)
        qq+=f'<ol class="{"two" if sh else ""}">'+''.join(f'<li><i>{"①②③④⑤"[j]}</i>{f(re.sub(r"\[(.+?)\]",r"@@\1##",x)).replace("@@","<u>").replace("##","</u>")}</li>' for j,x in enumerate(op_))+'</ol>'
        A.append((f'문제 {i}',"①②③④⑤"[op_.index(q['o'][0])],q['e']))
    else:
        if q['t']=='o':
            w=q['a'][0].rstrip('.?!').split();w=q.get('w') or q.get('o') or w;w=w[:];__import__('random').Random(i).shuffle(w);qq+='<div class="wd">'+''.join(f'<b>{f(x)}</b>' for x in w)+'</div>'
        qq+='<div class="wl"></div>'*(2 if q['t']=='w' and lv==4 else 1);A.append((f'문제 {i}',' / '.join(q['a']),q['e']))
    o+=f'<div class="q"><b class="qn">{i:02d}</b><div>{qq}</div></div>'
o+='</div></section>'
FC=''.join(f'@font-face{{font-family:Pretendard;font-weight:{w};src:url(file://{FT}/pretendard-1.3.9/package/dist/web/static/woff2/Pretendard-{k}.woff2)}}' for w,k in((400,'Regular'),(500,'Medium'),(600,'SemiBold'),(700,'Bold'),(800,'ExtraBold'),(900,'Black')))
import glob
for fam,d,ws in(('Poppins','fontsource-poppins-6.0.0',(500,600,700,800)),('Jua','fontsource-jua-6.0.1',(400,)),('Gaegu','fontsource-gaegu-6.0.1',(700,))):
    for w in ws:
        c=open(f'{FT}/{d}/package/{w}.css').read();FC+=re.sub(r'url\(\./',f'url(file://{FT}/{d}/package/',c)
css=open('en/base.css').read()+open(f'en/{TH}.css').read()
open(out,'w').write(f'<!doctype html><html lang="ko"><meta charset="utf-8"><title>{n} {U["title"]}</title><style>{FC}{css.replace("%N",f"{n:02d}").replace("%T",U["title"])}</style><body class="{TH}">{op}{o}</body></html>')
