# 과학 20단원 빛의 굴절의 그림. 꺾이는 각은 물의 굴절률 1.33으로 셈했다
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig17 import lab
from fig19 import ray,arc,P,eye,RAY,RE
import math
WA,BL='#cfe9f7','#1f6fb8'
S=lambda d:math.sin(math.radians(d));T=lambda d:math.tan(math.radians(d))
inw=lambda a,n=1.33:math.degrees(math.asin(S(a)/n));out=lambda b,n=1.33:math.degrees(math.asin(S(b)*n))
def water(x,y,X,Y,c=WA):return f'<rect x="{x}" y="{y}" width="{X-x}" height="{Y-y}" fill="{c}"/><path d="M{x} {y}H{X}" stroke="#5fa3cf" stroke-width="3"/>'
def norm(x,y,Y):return f'<path d="M{x} {y}V{Y}" stroke="{INK}" stroke-width="2.2" stroke-dasharray="7 5"/>'
def dash(x,y,X,Y,c='#8a94a6'):return f'<path d="M{x:.1f} {y:.1f}L{X:.1f} {Y:.1f}" stroke="{c}" stroke-width="2.8" stroke-dasharray="6 5"/>'
def coin(x,y,o=1):return f'<g opacity="{o}"><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="13" ry="5" fill="#ffd23f" stroke="#a06a00" stroke-width="2"/></g>'
def fish(x,y,o=1):return f'<g opacity="{o}" transform="translate({x} {y})"><path d="M-22 0Q-4 -15 16 0Q-4 15 -22 0ZM14 0L30 -11V11Z" fill="#e8873a" stroke="#8a4a10" stroke-width="2" stroke-linejoin="round"/><circle cx="-12" cy="-3" r="2.4" fill="#222"/></g>'
def chop():
    b=bg(400,236,'#fdf8ea');x0,x1,y,Y=120,280,92,214
    b+=water(x0,y,x1,Y);sx,sy=214,y;tx,ty=140,206  # 물과 만나는 곳, 실제 끝
    k=.68;ax,ay=tx,y+(ty-y)*k;ux=sx+(sx-tx)*.72;uy=sy-(ty-sy)*.72
    b+=f'<path d="M{sx} {sy}L{tx} {ty}" stroke="#8a94a6" stroke-width="4" stroke-dasharray="7 6"/><path d="M{ux:.1f} {uy:.1f}L{sx} {sy}L{ax} {ay:.1f}" stroke="#a8622a" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M{x0} 60V{Y-8}Q{x0} {Y} {x0+8} {Y}H{x1-8}Q{x1} {Y} {x1} {Y-8}V60" fill="none" stroke="#7fa3ba" stroke-width="5"/>'
    b+=lab(108,166,'보이는 모습',16,'#8a4a10','end')+lab(108,206,'실제 모습',16,'#5d6675','end')+lab(292,96,'물과 만나는 곳',15,INK,'start')
    return svg(400,236,b,'물에 비스듬히 담근 젓가락이 물과 만나는 곳에서 꺾여 보인다. 실제 젓가락은 점선처럼 곧다')
def car():
    b=f'<rect width="400" height="240" rx="16" fill="#eef1f5"/><path d="M0 120H400V224a16 16 0 0 1 -16 16H16a16 16 0 0 1 -16 -16Z" fill="#cfe6b8"/><path d="M0 120H400" stroke="#7fa35a" stroke-width="3"/>'
    x,y,a=196,120,48;c=30
    p=P(x,y,150,-a);q=(x+130*S(c),y+130*math.cos(math.radians(c)))
    b+=f'<path d="M{p[0]:.1f} {p[1]:.1f}L{x} {y}L{q[0]:.1f} {q[1]:.1f}" stroke="{OR}" stroke-width="3" fill="none" stroke-dasharray="8 6"/>'+norm(x,28,214)
    def one(X,Y,g,s=1):
        w=lambda i,j,col:f'<rect x="{i-6}" y="{j-3}" width="12" height="6" rx="2" fill="{col}"/>'
        return f'<g transform="translate({X:.1f} {Y:.1f}) rotate({g})"><rect x="-20" y="-12" width="40" height="24" rx="7" fill="#e2574c" stroke="{INK}" stroke-width="2"/><rect x="2" y="-8" width="9" height="16" rx="2" fill="#d8eefa"/>'+w(-12,-14,'#333')+w(-12,14,'#333')+w(12,-14,'#333')+w(12,14,RE if s==2 else '#333')+'</g>'
    u=P(x,y,112,-a);v=(x+100*S(c),y+100*math.cos(math.radians(c)))
    b+=one(*u,90-a)+one(x-9,y-8,90-a,2)+one(*v,90-c)
    b+=t(388,30,'매끈한 바닥: 빠르다',16,INK,'end')+t(388,226,'잔디: 느리다',16,GR,'end')+lab(168,150,'이 바퀴가 먼저 느려진다',15,RE,'end')
    return svg(400,240,b,'장난감 자동차가 매끈한 바닥에서 잔디로 비스듬히 들어가면 먼저 닿은 바퀴가 느려져 방향이 돈다')
def inout():
    b=''
    for i in(0,1):
        x0=i*204;x,y=x0+98,112;n=f'io{i}'
        b+=f'<clipPath id="{n}"><rect x="{x0}" width="196" height="236" rx="14"/></clipPath><g clip-path="url(#{n})"><rect x="{x0}" width="196" height="236" fill="#fdf8ea"/>'+water(x0,y,x0+196,236)+'</g>'+norm(x,18,206)
        if i==0:
            a=50;c=inw(a);p=P(x,y,104,-a);q=(x+94*S(c),y+94*math.cos(math.radians(c)))
            b+=arc(x,y,40,-a,0,'#2467b3')+arc(x,y,46,180-c,180,'#2f7d3a')+ray(*p,x,y,RAY,4,.4)+ray(x,y,*q,RE,4,.65)+lab(x-32,58,'큼',17,'#2467b3')+lab(x+22,y+70,'작음',17,'#2f7d3a')+t(x,228,'움츠린다',18,RE,'middle')
        else:
            c=35;a=out(c);p=(x-94*S(c),y+94*math.cos(math.radians(c)));q=P(x,y,104,a)
            b+=arc(x,y,46,180,180+c,'#2467b3')+arc(x,y,40,0,a,'#2f7d3a')+ray(*p,x,y,RAY,4,.4)+ray(x,y,*q,RE,4,.65)+lab(x-22,y+70,'작음',17,'#2467b3')+lab(x+32,58,'큼',17,'#2f7d3a')+t(x,228,'편다',18,RE,'middle')
        b+=t(x0+186,y-8,'공기',14.5,INK,'end')+t(x0+186,y+20,'물',14.5,BL,'end')+t(x0+12,24,('공기 → 물','물 → 공기')[i],16.5,INK)
    return svg(400,236,b,'공기에서 물로 들어가면 굴절각이 입사각보다 작고, 물에서 공기로 나오면 굴절각이 입사각보다 크다')
def ang():
    x,y=140,110;b=f'<rect width="400" height="220" rx="16" fill="#fdf8ea"/><path d="M0 {y}H400V204a16 16 0 0 1 -16 16H16a16 16 0 0 1 -16 -16Z" fill="{WA}"/><path d="M0 {y}H400" stroke="#5fa3cf" stroke-width="3"/>'+norm(x,12,208)
    for a,c in((0,'#5d6675'),(30,'#2f7d3a'),(60,RE)):
        r=inw(a);p=P(x,y,98,-a);b+=ray(*p,x,y,c,3.5,.35)+ray(x,y,x+94*S(r),y+94*math.cos(math.radians(r)),c,3.5,.72)
    for i,(a,r,c) in enumerate(((0,0,'#5d6675'),(30,22,'#2f7d3a'),(60,41,RE))):
        X=246+i*52;b+=lab(X,66,f'{a}°',18,c)+lab(X,170,f'{r}°',18,c)
    b+=t(298,34,'입사각(공기)',16,INK,'middle')+t(298,142,'굴절각(물)',16,INK,'middle')
    return svg(400,220,b,'입사각이 0, 30, 60도로 커지면 굴절각도 0, 22, 41도로 커진다')+'<p class="cap">공기에서 물로 들어갈 때의 각을 어림한 값이에요. 0°는 수직으로 들어간 빛입니다.</p>'
def cup(x0,wet,q=0,W=196):
    n=f'cup{x0}{q}';b=f'<rect x="{x0}" width="{W}" height="236" rx="14" fill="#fdf8ea"/>'
    cx,cy=x0+50,190;s=110;h=cy-s;w=32;a=out(w);sx=cx+h*T(w);E=(x0+160,s-(x0+160-sx)/T(a));ap=s+h*T(w)/T(a)
    if wet:b+=water(x0+14,s,x0+116,198)
    b+=f'<path d="M{x0+14} 98V200H{x0+118}V98" fill="none" stroke="#a5703c" stroke-width="6"/>'
    if wet:
        b+=dash(sx,s,cx,ap)+coin(cx,ap,.55)+ray(cx,cy-3,sx,s,RAY,3.5)+ray(sx,s,*E,RE,3.5,.6)
    else:
        X=x0+115;Y=cy-(X-cx)*(cy-E[1])/(E[0]-cx);b+=ray(cx,cy-3,X,Y,RAY,3.5)+dash(X+6,Y-7,*E)
    b+=coin(cx,cy)+eye(E[0]+10,E[1]-8,-1,.8);return b,(cx,cy,sx,s,ap)
def coinf():
    a,_=cup(0,0);c,(cx,cy,sx,s,ap)=cup(204,1)
    b=a+c+t(98,226,'물이 없을 때',16,INK,'middle')+t(302,226,'물을 부었을 때',16,INK,'middle')+t(12,26,'벽에 가린다',16,RE)+t(216,26,'꺾여서 보인다',16,GR)
    return svg(400,236,b,'물이 없으면 동전에서 온 빛이 그릇 벽에 막히지만, 물을 부으면 빛이 꺾여 눈에 들어와 동전이 떠 보인다')
def coinq():
    b,(cx,cy,sx,s,ap)=cup(100,1,1,200);b=bg(400,216,'#fdf8ea')+b.replace('height="236" rx="14" fill="#fdf8ea"','height="216" fill="#fdf8ea"')
    b=b.replace(coin(cx,ap,.55),'')
    b+=lab(cx-24,ap+6,'A',19)+lab(cx-26,cy+4,'B',19)+lab(cx+46,cy+2,'C',19)+lab(sx-14,s-8,'D',19)
    b+=f'<circle cx="{cx:.1f}" cy="{ap:.1f}" r="5" fill="{INK}"/><circle cx="{cx+30}" cy="{cy-4}" r="5" fill="{INK}"/><circle cx="{sx:.1f}" cy="{s}" r="5" fill="{INK}"/>'
    return svg(400,216,b,'물이 든 그릇 바닥의 동전 B, 그 위의 A, 옆 바닥 C, 빛이 꺾이는 물의 겉 D')
def fishf():
    s=108;fx,fy=112,206;w=36;a=out(w);sx=fx+(fy-s)*T(w);ap=s+(fy-s)*T(w)/T(a);E=(262,s-(262-sx)/T(a))
    b=f'<rect width="400" height="236" rx="16" fill="#eef7fb"/><path d="M0 {s}H400V220a16 16 0 0 1 -16 16H16a16 16 0 0 1 -16 -16Z" fill="{WA}"/><path d="M0 {s}H400" stroke="#5fa3cf" stroke-width="3"/>'
    b+=dash(sx,s,fx,ap)+fish(fx,round(ap),.45)+fish(fx,fy)+ray(fx+8,fy-10,sx,s,RAY,3.5)+ray(sx,s,*E,RE,3.5,.6)+eye(E[0]+14,E[1]-8,-1,1)
    b+=lab(78,ap+6,'보이는 곳',16,'#5d6675','end')+lab(78,fy+6,'실제 자리',16,'#8a4a10','end')+f'<path d="M372 {s+22}V{fy-4}" stroke="{RE}" stroke-width="5"/><path d="M362 {fy-10}h20l-10 18Z" fill="{RE}"/>'+lab(356,150,'작살은',16,RE,'end')+lab(356,172,'더 아래로',16,RE,'end')
    return svg(400,236,b,'물속 물고기는 실제보다 얕은 곳에 보인다. 작살은 보이는 곳보다 아래를 겨누어야 한다')
def pathq():
    x,y=200,100;a=48;b=f'<rect width="400" height="216" rx="16" fill="#fdf8ea"/><path d="M0 {y}H400V200a16 16 0 0 1 -16 16H16a16 16 0 0 1 -16 -16Z" fill="{WA}"/><path d="M0 {y}H400" stroke="#5fa3cf" stroke-width="3"/>'+norm(x,14,y)
    for n,g in(('E',-30),('A',0),('B',inw(a)),('C',a),('D',70)):
        r=88 if g!=70 else 116;X,Y=x+r*S(g),y+r*math.cos(math.radians(g));b+=ray(x,y,X,Y,'#5d7f9a',2.8,.8)+lab(X+15*S(g),Y+(12 if g==0 else 10),n,19)
    b+=ray(*P(x,y,118,-a),x,y,RAY,4.5,.4)+t(384,34,'공기',16,INK,'end')+t(16,134,'물',16,BL)+t(210,28,'법선',15)
    return svg(400,216,b,'공기에서 물로 비스듬히 들어온 빛과 물속의 다섯 길. A는 법선을 따라, B는 법선과 C 사이, C는 곧게, D는 법선에서 더 멀리, E는 들어온 쪽')
def slab():
    b=bg(400,216,'#fdf8ea')+f'<rect x="60" y="74" width="280" height="68" fill="#d5ece6" stroke="#6aa596" stroke-width="2.5"/>'
    a=52;x,y=170,74;c=inw(a,1.5);X=x+68*T(c)
    b+=norm(x,20,128)+norm(round(X,1),90,200)+ray(*P(x,y,88,-a),x,y,RAY,4,.4)+ray(x,y,X,142,RE,4)
    b+=dash(X,142,X+66,142+66/T(a),RAY)+lab(X+88,142+66/T(a)+6,'?',24,RE)+t(76,132,'유리',16,'#2f6f60')+t(384,34,'공기',16,INK,'end')+t(384,198,'공기',16,INK,'end')
    return svg(400,216,b,'빛이 두꺼운 유리판에 비스듬히 들어가 법선 쪽으로 꺾인 뒤 아래로 나간다')
F.update(chop20=chop(),car20=car(),inout20=inout(),ang20=ang(),coin20=coinf(),fish20=fishf(),pathq20=pathq(),coinq20=coinq(),slabq=slab(),
 angq20=table(['입사각','20°','40°','60°'],[['굴절각','15°','29°','41°']]))
