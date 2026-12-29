"""원고(src/book/NN.txt) 안에 적은 그림을 src/art/*.svg로 그린다.
%이름|설명|rows   %+ 라벨 | She:s is:v not:c my_sister.:o        칸 그림 (s 주어, v 동사, o 목적어·보어, m 꾸미는 말, c 특별한 말)
%이름|설명|pan    %+ 색 | 그림글자 | *강조* 문장 | 아래 설명       나란한 칸 2~4개
%이름|설명|time   %+ 점 | 위치0~100 | 말    %+ 줄 | 시작 | 끝 | 말   시간 줄 (지금 = 60)"""
import re,glob,sys,importlib.util
def base():
    s=open('tools/art.py',encoding='utf8').read();g={};exec(s[:s.index("A={}")],g);return g
G=base();C,T,svg=G['C'],G['T'],G['svg']
def em(t):return sum(1 if '가'<=c<='힣' else .34 if c in " .,'!il" else .92 if c in 'mwMW' else .7 if c.isupper() else .56 for c in t)
esc=lambda t:t.replace('&','&amp;').replace('<','&lt;')
def rich(t):return re.sub(r'\*(.+?)\*',r'<tspan fill="#c9281a">\1</tspan>',esc(t))
def fit(t,z,w):return min(z,int(w/max(em(t.replace('*','')),.1)))
cnt=lambda e:sum(.4 if c==' ' else 0 if c in '\ufe0f\u200d♂♀' else 1 for c in e)
def rows(L):
    R=[]
    for l in L:
        a,b=[x.strip() for x in l.split(' | ',1)] if ' | ' in l else ('',l.strip())
        R.append((a,[x.rsplit(':',1) for x in b.split()]))
    lw=max((em(a) for a,_ in R),default=0)*27;lw=lw+26 if lw else 0
    W=lambda t,z:em(t)*z+30
    z=34
    while z>18 and max(sum(W(t.replace('_',' '),z)+10 for t,_ in B) for _,B in R)+lw>872:z-=1
    o='';y=10
    for a,B in R:
        if a:o+=T(14,y+43,esc(a),27,'#44464f',700,'start')
        x=14+lw
        for t,k in B:
            t=t.replace('_',' ');w=W(t,z);f,l=C[k]
            o+=f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="62" rx="12" fill="{f}" stroke="{l}" stroke-width="4"'+(' stroke-dasharray="9 7"' if k=='m' else '')+'/>'+T(round(x+w/2),y+43,esc(t),z,l if k=='v' else '#17181c');x+=w+10
        assert x<=895,(L,x);y+=80
    return o,y-4
def pan(L):
    n=len(L);w=(884-16*(n-1))/n;o=''
    for i,l in enumerate(L):
        k,e,s,c=[x.strip() for x in l.split(' | ')];x=8+i*(w+16);f,q=C[k];m=x+w/2
        o+=f'<rect x="{x:.0f}" y="8" width="{w:.0f}" height="262" rx="18" fill="{f}" stroke="{q}" stroke-width="4"/>'
        o+=f'<text x="{m:.0f}" y="112" font-size="{min(84,int((w-24)/(1.3*max(1,cnt(e)))))}" text-anchor="middle">{e}</text>' if not re.search('[가-힣A-Za-z]',e) else T(round(m),108,esc(e),fit(e,56,w-30),q)
        o+=T(round(m),182,rich(s),fit(s,34,w-26))+T(round(m),236,esc(c),fit(c,28,w-26),q)
    return o,278
def time(L):
    X=lambda p:round(40+float(p)*8.2);o='<path d="M30 120H862" stroke="#6b6e78" stroke-width="6"/><path d="M856 106l26 14-26 14z" fill="#6b6e78"/>'
    o+=f'<path d="M{X(60)} 92v56" stroke="#17181c" stroke-width="5"/>'+T(X(60),182,'지금',28)
    for l in L:
        a=[x.strip() for x in l.split(' | ')]
        if a[0]=='점':
            x=X(a[1]);o+=f'<circle cx="{x}" cy="120" r="16" fill="#c9281a"/>'+T(x,(74 if abs(float(a[1])-60)>9 or 1 else 40),rich(a[2]),28,'#c9281a')
        else:
            x,y=X(a[1]),X(a[2]);o+=f'<path d="M{x} 120H{y}" stroke="#4f7bf5" stroke-width="20" stroke-linecap="round"/>'+T((x+y)//2,74 if len(a)<5 else 232,rich(a[3]),28,'#1d43d8')
    return o,250 if any(len(l.split(' | '))>4 for l in L) else 200
def run():
    n=0
    for f in sorted(glob.glob('src/book/*.txt')):
        cur=None
        for l in open(f,encoding='utf8').read().split('\n')+['']:
            if l[:3]=='%+ ':cur[2].append(l[3:]);continue
            if cur:
                o,h=dict(rows=rows,pan=pan,time=time)[cur[1]](cur[2]);open(f'src/art/{cur[0]}.svg','w',encoding='utf8').write(svg(900,h,o,cur[3].replace('"','')));n+=1;cur=None
            m=re.match(r'%(\w+)\|(.+)\|(rows|pan|time)$',l)
            if m:cur=(m[1],m[3],[],m[2])
    print('그림',n)
if __name__=='__main__':run()
