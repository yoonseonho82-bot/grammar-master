# 수학 단원(m01~)에만 쓰는 수식 표시와 그래프. 다른 과목 원고에는 쓰지 않는다.
# 원고에서 수식은 $...$ 안에 쓴다.
#   분수 [[2/3]], 거듭제곱 a^2 a^{m+n}, 순환마디 점 0.<r>12</r>, 부등호 <= >= !=, 곱하기 *, 빼기 -
#   문자(a~z)는 기울여 쓰고, 빼기는 수학 빼기표(−)로 바꾼다. 단위(cm, kg)는 $ 밖에 쓴다.
# 그래프(문제 줄 {G ...}, 교재 <graph>...</graph>) 차례 없이 띄어 쓴다.
#   r=-5,5,-5,5 (x 처음, x 끝, y 처음, y 끝)  l=2,-1 (y=2x-1, 기울기와 y절편, 분수 1/2 가능)
#   v=3 (x=3)  h=-2 (y=-2)  p=1,2 (점)  s=x1,y1,x2,y2 (선분)  뒤에 :이름 을 붙이면 이름을 단다
#   nonum (눈금 숫자 안 씀)  xl=시간(분) yl=거리(km) (축 이름, 밑줄은 빈칸)  step=1,1 (눈금 간격)  w=300
#   q (1사분면만: 실생활 그래프)
# 수직선(문제 줄 {N ...}, 교재 <nline>...</nline>): x>=2, x<-1, -1<x<=3, 뒤에 r=-3,5 (보일 범위)
import re
from fractions import Fraction as Fr
INK='#26304a';BL='#2a6fdb';OR='#c94a17';GR='#1c6a59';PU='#7b3fb5'
COL={'b':BL,'o':OR,'g':GR,'p':PU,'k':INK}
def _m(s):
    o='';i=0
    while i<len(s):
        c=s[i]
        if s.startswith('[[',i):
            d=1;j=i+2
            while d:
                if s.startswith('[[',j):d+=1;j+=2
                elif s.startswith(']]',j):d-=1;j+=2
                else:j+=1
            body=s[i+2:j-2];k=0;dd=0
            for k,ch in enumerate(body):
                if body.startswith('[[',k):dd+=1
                if body.startswith(']]',k):dd-=1
                if ch=='/' and dd==0:break
            o+=f'<span class="fr"><span>{_m(body[:k])}</span><span>{_m(body[k+1:])}</span></span>';i=j;continue
        if s.startswith('<r>',i):
            j=s.index('</r>',i);d=s[i+3:j]
            o+=(f'<span class="rd">{d}</span>' if len(d)==1 else f'<span class="rd">{d[0]}</span>{d[1:-1]}<span class="rd">{d[-1]}</span>');i=j+4;continue
        if c=='^':
            if s[i+1]=='{':
                d=1;j=i+2
                while d:
                    d+=(s[j]=='{')-(s[j]=='}');j+=1
                o+=f'<sup>{_m(s[i+2:j-1])}</sup>';i=j;continue
            m=re.match(r'\d+|.',s[i+1:]);o+=f'<sup>{_m(m[0])}</sup>';i+=1+len(m[0]);continue
        for a,b in(('<=','≤'),('>=','≥'),('!=','≠')):
            if s.startswith(a,i):o+=f'\u2009{b}\u2009';i+=2;break
        else:
            if c in '=<>':o+='\u2009'+{'<':'&lt;','>':'&gt;'}.get(c,c)+'\u2009';i+=1;continue
            if c in '+-*×÷':
                sym={'*':'×','-':'−'}.get(c,c);bin_=bool(re.search(r'([0-9A-Za-z)\]]|</var>|</sup>|</span>)$',o))
                o+=f'\u2009{sym}\u2009' if bin_ else sym;i+=1;continue
            o+=f'<var>{c}</var>' if re.match('[a-zA-Z]',c) else c;i+=1
    return o
def mt(s):
    """$...$ 안의 수식을 화면용 HTML로. $ 밖은 그대로 둔다"""
    if not isinstance(s,str) or '$' not in s:return s
    parts=s.split('$');assert len(parts)%2,f'$ 짝이 안 맞음: {s}'
    return ''.join(p if i%2==0 else f'<span class="mx">{_m(p)}</span>' for i,p in enumerate(parts))
def ans(a):
    """단답 정답(쳐서 낸 꼴, 2/3, x>=2, a^5)을 화면용으로"""
    a=re.sub(r'(-?\d+)/(\d+)',r'[[\1/\2]]',a);return mt('$'+a+'$')
# ---------- 그래프 ----------
def F(x):return Fr(x)
def _lab(v):
    v=F(v);return ('−' if v<0 else '')+(str(abs(v)) if v.denominator==1 else f'{abs(v.numerator)}/{v.denominator}')
def graph(spec):
    T=spec.split();o=dict(r='-5,5,-5,5',w='300',step='1,1');L=[]
    for x in T:
        if '=' in x:
            k,v=x.split('=',1)
            if k in('l','v','h','p','s'):L.append((k,v))
            else:o[k]=v
        else:o[x]=1
    x0,x1,y0,y1=map(F,o['r'].split(','));sx,sy=map(F,o['step'].split(','))
    W=int(o['w']);pad=28;sc=Fr(W-2*pad,1)/(x1-x0);H=int((y1-y0)*sc)+2*pad
    X=lambda v:float(pad+(F(v)-x0)*sc);Y=lambda v:float(H-pad-(F(v)-y0)*sc)
    b=f'<rect width="{W}" height="{H}" fill="#fff"/>'
    v=x0
    while v<=x1:
        b+=f'<path d="M{X(v):.1f} {Y(y0):.1f}V{Y(y1):.1f}" stroke="#e3e7ee" stroke-width="1"/>';v+=sx
    v=y0
    while v<=y1:
        b+=f'<path d="M{X(x0):.1f} {Y(v):.1f}H{X(x1):.1f}" stroke="#e3e7ee" stroke-width="1"/>';v+=sy
    ox=min(max(F(0),x0),x1);oy=min(max(F(0),y0),y1)
    b+=f'<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{INK}"/></marker></defs>'
    b+=f'<path d="M{X(x0)-6:.1f} {Y(oy):.1f}H{X(x1)+14:.1f}" stroke="{INK}" stroke-width="1.6" marker-end="url(#ar)"/><path d="M{X(ox):.1f} {Y(y0)+6:.1f}V{Y(y1)-14:.1f}" stroke="{INK}" stroke-width="1.6" marker-end="url(#ar)"/>'
    b+=f'<text x="{X(x1)+12:.1f}" y="{Y(oy)+18:.1f}" font-size="15" font-style="italic" fill="{INK}" text-anchor="middle">{o.get("xl","x")}</text><text x="{X(ox)+10:.1f}" y="{Y(y1)-8:.1f}" font-size="15" font-style="italic" fill="{INK}">{o.get("yl","y")}</text>'
    b+=f'<text x="{X(ox)-5:.1f}" y="{Y(oy)+15:.1f}" font-size="13" fill="{INK}" text-anchor="end">O</text>'
    if 'nonum' not in o:
        v=x0
        while v<=x1:
            if v!=0:b+=f'<text x="{X(v):.1f}" y="{Y(oy)+15:.1f}" font-size="12" fill="#5a6478" text-anchor="middle">{_lab(v)}</text>'
            v+=sx
        v=y0
        while v<=y1:
            if v!=0:b+=f'<text x="{X(ox)-5:.1f}" y="{Y(v)+4:.1f}" font-size="12" fill="#5a6478" text-anchor="end">{_lab(v)}</text>'
            v+=sy
    alt=[];ci=0;cols=[BL,OR,GR,PU]
    for k,v in L:
        name='';c=None
        if ':' in v:v,name=v.split(':',1)
        if '#' in name:name,c=name.split('#');c=COL[c]
        if k in('l','v','h','s'):c=c or cols[ci%4];ci+=1
        if k=='l':
            a,bb=map(F,v.split(','));P=[]
            for xx in(x0,x1):
                yy=a*xx+bb
                if y0<=yy<=y1:P.append((xx,yy))
            if a:
                for yy in(y0,y1):
                    xx=(yy-bb)/a
                    if x0<=xx<=x1:P.append((xx,yy))
            P=sorted(set(P))
            if len(P)>=2:
                (ax,ay),(bx,by)=P[0],P[-1];b+=f'<path d="M{X(ax):.1f} {Y(ay):.1f}L{X(bx):.1f} {Y(by):.1f}" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/>'
                if name:
                    ex,ey=(bx,by);b+=f'<text x="{X(ex)+(-6 if ex==x1 else 6):.1f}" y="{Y(ey)+(16 if ey==y0 else -6 if ey==y1 else -8):.1f}" font-size="15" fill="{c}" text-anchor="{"end" if ex==x1 else "start"}" font-weight="700">{name}</text>'
            alt.append(f'직선 {name}')
        elif k=='v':
            a=F(v);b+=f'<path d="M{X(a):.1f} {Y(y0):.1f}V{Y(y1):.1f}" stroke="{c}" stroke-width="2.6"/>'+(f'<text x="{X(a)+6:.1f}" y="{Y(y1)+16:.1f}" font-size="15" fill="{c}" font-weight="700">{name}</text>' if name else '');alt.append(f'세로 직선 {name}')
        elif k=='h':
            a=F(v);b+=f'<path d="M{X(x0):.1f} {Y(a):.1f}H{X(x1):.1f}" stroke="{c}" stroke-width="2.6"/>'+(f'<text x="{X(x1)-4:.1f}" y="{Y(a)-7:.1f}" font-size="15" fill="{c}" text-anchor="end" font-weight="700">{name}</text>' if name else '');alt.append(f'가로 직선 {name}')
        elif k=='s':
            p=list(map(F,v.split(',')));b+=f'<path d="M{X(p[0]):.1f} {Y(p[1]):.1f}L{X(p[2]):.1f} {Y(p[3]):.1f}" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/>';alt.append(f'선분 {name}')
        elif k=='p':
            px,py=map(F,v.split(','));c=c or INK
            b+=f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="4.5" fill="{c}"/>'
            if name:b+=f'<text x="{X(px)+7:.1f}" y="{Y(py)-7:.1f}" font-size="15" fill="{c}" font-weight="700">{name}</text>'
            alt.append(f'점 {name}')
    return f'<svg class="fg mg" viewBox="0 0 {W} {H}" style="max-width:{W}px" role="img" aria-label="좌표평면. {", ".join(alt)}">{b}</svg>'
def nline(spec):
    T=spec.split();o={};e=T[0]
    for x in T[1:]:
        k,v=x.split('=');o[k]=v
    m=re.fullmatch(r'(-?[\d/.]+)(<=?)x(<=?)(-?[\d/.]+)',e)
    if m:seg=[(F(m[1]),m[2]=='<='),(F(m[4]),m[3]=='<=')]
    else:
        m=re.fullmatch(r'x(<=?|>=?)(-?[\d/.]+)',e);a=F(m[2]);cl='=' in m[1]
        seg=[(a,cl),None] if m[1][0]=='>' else [None,(a,cl)]
    ends=[s[0] for s in seg if s]
    if 'r' in o:lo,hi=map(F,o['r'].split(','))
    else:lo,hi=min(ends)-3,max(ends)+3
    W=320;pad=24;sc=(W-2*pad)/float(hi-lo);X=lambda v:pad+float(F(v)-lo)*sc;Yb=46
    b=f'<rect width="{W}" height="70" fill="#fff"/><defs><marker id="na" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{INK}"/></marker><marker id="nb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{BL}"/></marker></defs>'
    b+=f'<path d="M{pad-14} {Yb}H{W-6}" stroke="{INK}" stroke-width="1.6" marker-end="url(#na)"/>'
    v=lo
    while v<=hi:
        b+=f'<path d="M{X(v):.1f} {Yb-5}V{Yb+5}" stroke="{INK}" stroke-width="1.4"/><text x="{X(v):.1f}" y="{Yb+21}" font-size="13" fill="#5a6478" text-anchor="middle">{_lab(v)}</text>';v+=1
    hy=Yb-16
    a=X(seg[0][0]) if seg[0] else pad-10;z=X(seg[1][0]) if seg[1] else W-14
    mk='' if seg[0] and seg[1] else ' marker-end="url(#nb)"' if seg[0] else ' marker-start="url(#nc)"'
    b+=f'<defs><marker id="nc" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M10 0L0 5L10 10Z" fill="{BL}"/></marker></defs>'
    for s in seg:
        if s:b+=f'<path d="M{X(s[0]):.1f} {Yb-5.5}V{hy}" stroke="{BL}" stroke-width="2.4"/>'
    b+=f'<path d="M{a:.1f} {hy}H{z:.1f}" stroke="{BL}" stroke-width="3"{mk}/>'
    for s in seg:
        if s:b+=f'<circle cx="{X(s[0]):.1f}" cy="{Yb}" r="5.5" fill="{BL if s[1] else "#fff"}" stroke="{BL}" stroke-width="2.4"/>'
    return f'<svg class="fg mg" viewBox="0 0 {W} 70" style="max-width:{W}px" role="img" aria-label="수직선에 나타낸 범위">{b}</svg>'
