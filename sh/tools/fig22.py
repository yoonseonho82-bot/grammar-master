# 과학 22단원 렌즈의 상의 그림. 상의 자리와 크기는 렌즈 식으로 셈했다
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig17 import lab,clip
from fig19 import ray,RAY,RE,MI
from fig20 import dash
from fig21 import curve
BL='#1f6fb8';GL='#cfe8f3'
def lens(x,y,H,k=1,w=13):
    d=f'M{x} {y-H}Q{x+2*w} {y} {x} {y+H}Q{x-2*w} {y} {x} {y-H}Z' if k else f'M{x-w} {y-H}H{x+w}Q{x-w*.6} {y} {x+w} {y+H}H{x-w}Q{x+w*.6} {y} {x-w} {y-H}Z'
    return f'<path d="{d}" fill="{GL}" fill-opacity=".85" stroke="{MI}" stroke-width="2.5" stroke-linejoin="round"/>'
def tree(x,y,k,o=1):return f'<g opacity="{o}" transform="translate({x:.1f} {y:.1f}) scale({abs(k):.3f} {k:.3f})"><rect x="-5" y="4" width="10" height="36" fill="#8a5a2b"/><path d="M0 -40L22 -8H12L26 14H-26L-12 -8H-22Z" fill="{GR}"/></g>'
def loupe(n,x,y,r,b):return f'<path d="M{x+r*.7:.1f} {y+r*.7:.1f}l28 28" stroke="#8a5a2b" stroke-width="11" stroke-linecap="round"/>'+clip(n,f'<circle cx="{x}" cy="{y}" r="{r}"/>',f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="#eef7fb"/>'+b)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{MI}" stroke-width="6"/>'
def magni():
    b=''.join(f'<rect x="{x}" width="196" height="206" rx="14" fill="{c}"/>' for x,c in((0,'#fdf8ea'),(204,'#e6f3fb')))
    b+=''.join(t(20,y,'과학 렌즈 빛 상 굴절 모음',15,'#6b7590') for y in(32,72,104,136))+loupe('mg1',94,92,48,t(94,108,'빛',46,INK,'middle'))
    b+=f'<path d="M204 140H400V170H204Z" fill="#cfe6b8"/>'+tree(384,104,.8)+tree(222,110,.7)+loupe('mg2',302,86,48,f'<rect x="250" y="34" width="104" height="38" fill="#cfe6b8"/>'+tree(302,86,-.62))
    return svg(400,206,b+t(98,194,'가까이: 크고 바로',17,INK,'middle')+t(302,194,'멀리: 작고 거꾸로',17,INK,'middle'),'돋보기를 글자에 가까이 대면 크게 보이고, 먼 나무를 보면 작고 거꾸로 보인다')
def prism():
    b=''
    for i in(0,1):
        x=i*204+98;s=1 if i==0 else -1;Y=lambda v:92+s*(v-92)
        b+=f'<rect x="{x-98}" width="196" height="186" rx="14" fill="#fdf8ea"/><path d="M{x} {Y(36)}L{x+50} {Y(140)}H{x-50}Z" fill="{GL}" stroke="{MI}" stroke-width="2.5" stroke-linejoin="round"/>'
        b+=ray(x-90,Y(84),x-25,Y(88),RAY,3.5)+ray(x-25,Y(88),x+27,Y(94),RE,3.5)+ray(x+27,Y(94),x+90,Y(124),RE,3.5,.7)
        b+=lab(x,Y(126)+5,'두꺼운 쪽',15,BL)+t(x,176,('아래가 두꺼우면 아래로','위가 두꺼우면 위로')[i],15.5,INK,'middle')
    return svg(400,186,b,'세모 유리를 지난 빛은 들어갈 때와 나올 때 두 번 꺾여 두꺼운 쪽으로 나간다')
def pass_(x,y,k,L=70,H=(-32,0,32),f=62,R=92):
    b=''
    for h in H:
        b+=ray(x-L,y+h,x,y+h,RAY,3)
        if k:b+=ray(x,y+h,x+R,y+h-h*R/f,RE,3,.8)
        else:b+=ray(x,y+h,x+R*.86,y+h+h*R*.86/f*.55,RE,3,.72)
    return b
def two(q=0):
    b=''
    for i in(0,1):
        x=i*204;b+=f'<rect x="{x}" width="196" height="196" rx="14" fill="#f4f8fc"/>'+lens(x+86,84,56,1-i)+pass_(x+86,84,1-i)
        b+=t(x+98,176 if q else 164,('(가)','(나)')[i] if q else('볼록 렌즈','오목 렌즈')[i],18,INK,'middle')+('' if q else t(x+98,186,('한 점에 모은다','퍼뜨린다')[i],16,RE,'middle'))
    return svg(400,196,b,'가운데가 두꺼운 렌즈는 나란한 빛을 한 점에 모으고, 가장자리가 두꺼운 렌즈는 퍼뜨린다')
def far(q=0):
    y=96;ox=46;x=190;f=52;d=x-ox;v=1/(1/f-1/d);m=v/d;h=46;I=x+v;b=bg(400,212 if not q else 196,'#fdf8ea')
    b+=f'<path d="M16 {y}H384" stroke="#c3cbd6" stroke-width="1.8" stroke-dasharray="6 5"/>'+tree(ox,y,1.15)+lens(x,y,62)
    b+=f'<rect x="{I-3:.1f}" y="40" width="7" height="112" rx="2" fill="#fff" stroke="#8a94a6" stroke-width="2"/>'
    if not q:
        for s,c in((-1,RAY),(1,BL)):b+=ray(ox+6,y+s*h,x,y+s*h,c,2.8)+ray(x,y+s*h,I,y-s*h*m,c,2.8,.75)+ray(ox+6,y+s*h,I,y-s*h*m,c,2.8,.3)
        b+=tree(I+22,y,-1.15*m)+lab(ox,y+72,'먼 나무',16)+lab(x,y-68,'볼록 렌즈',16)+lab(I+24,y+72,'거꾸로 선 상',16,RE)+t(200,202,'위에서 온 빛은 아래로, 아래에서 온 빛은 위로',15.5,INK,'middle')
    else:b+=f'<rect x="{x-20}" y="{y-66}" width="40" height="66" fill="#333"/>'+lab(x,y+84,'위쪽 절반을 가렸다',15.5)+lab(I+34,y+6,'상은?',18,RE)+lab(ox,y+72,'나무',16)
    return svg(400,212 if not q else 196,b,'먼 나무의 위와 아래에서 온 빛이 볼록 렌즈를 지나 엇갈려 거꾸로 선 상을 만든다' if not q else '볼록 렌즈의 위쪽 절반을 검은 종이로 가리고 흰 종이에 나무의 상을 비춘다')
def pair():
    b=''
    for i,(n,s,c,a,d) in enumerate((('모으는 짝','가까우면 크고 바로, 멀면 거꾸로','#e8f3ea','오목거울','볼록 렌즈'),('퍼뜨리는 짝 (볼거리 오렌지)','언제나 작고 바로','#fdf0e4','볼록거울','오목 렌즈'))):
        y=i*140;b+=f'<rect y="{y}" width="400" height="132" rx="14" fill="{c}"/>'+t(200,y+26,n,17.5,GR if i==0 else OR,'middle')+t(200,y+122,s,15.5,INK,'middle')
        V=128;b+=f'<path d="M{V-(10 if i==0 else 0)} {y+42}Q{V+(12 if i==0 else -14)} {y+68} {V-(10 if i==0 else 0)} {y+94}" transform="translate(5 0)" stroke="#bcd3e2" stroke-width="8" fill="none"/><path d="M{V-(10 if i==0 else 0)} {y+42}Q{V+(12 if i==0 else -14)} {y+68} {V-(10 if i==0 else 0)} {y+94}" stroke="{MI}" stroke-width="4" fill="none"/>'+t(V-24,y+74,a,17,INK,'end')
        b+=lens(262,y+68,27,1-i,8)+t(286,y+74,d,17,INK)+t(198,y+75,'=',24,'#6b7590','middle')
    return svg(400,272,b,'오목거울과 볼록 렌즈는 빛을 모으는 짝, 볼록거울과 오목 렌즈는 빛을 퍼뜨리는 짝')
def eyep(x0,y0,k,g,W=196,H=128,q=0):
    """k=0 근시, 1 원시. g=1이면 안경을 씀"""
    y=y0+54;cx=x0+134;r=38;p=cx-r+8;R=cx+r;b=f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" rx="14" fill="{"#eef6ee" if g else "#fdf8ea"}"/><circle cx="{cx}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.5"/><path d="M{cx+r*.5:.1f} {y-r*.866:.1f}A{r} {r} 0 0 1 {cx+r*.5:.1f} {y+r*.866:.1f}" fill="none" stroke="{RE}" stroke-width="5"/>'+lens(p,y,17,1,6)
    G=x0+44
    for s in(-1,1):
        a=12*s
        if k==0:
            if g:b+=ray(x0+8,y+9*s,G,y+9*s,RAY,2.6)+ray(G,y+9*s,p,y+a*1.1,RAY,2.6)+f'<path d="M{p} {y+a*1.1:.1f}L{R} {y}" stroke="{RAY}" stroke-width="2.6"/>'
            else:F0=cx+8;b+=ray(x0+8,y+a,p,y+a,RAY,2.6)+f'<path d="M{p} {y+a}L{R-2} {y-a*(R-2-F0)/(F0-p):.1f}" stroke="{RAY}" stroke-width="2.6"/>'
        else:
            O=x0+10
            if g:b+=ray(O,y,G,y+8*s,RAY,2.6)+ray(G,y+8*s,p,y+11*s,RAY,2.6)+f'<path d="M{p} {y+11*s}L{R} {y}" stroke="{RAY}" stroke-width="2.6"/>'
            else:F0=R+20;b+=ray(O,y,p,y+a,RAY,2.6)+f'<path d="M{p} {y+a}L{R-2} {y+a*(F0-R+2)/(F0-p):.1f}" stroke="{RAY}" stroke-width="2.6"/>'+dash(R,y+a*(F0-R)/(F0-p),F0,y)
    if g:b+=lens(G,y,26,k,6)
    return b
def eyes():
    b=eyep(0,0,0,0)+eyep(204,0,0,1)+eyep(0,136,1,0)+eyep(204,136,1,1)
    for x,y,s,c in((98,116,'근시: 망막 앞에 모인다',INK),(302,116,'오목 렌즈로 뒤로 보낸다',GR),(98,252,'원시: 망막 뒤에 모이려 한다',INK),(302,252,'볼록 렌즈로 앞으로 당긴다',GR)):b+=t(x,y,s,14.5,c,'middle')
    return svg(400,264,b,'근시는 빛이 망막 앞에 모여 오목 렌즈로, 원시는 망막 뒤에 모이려 하여 볼록 렌즈로 바로잡는다')+'<p class="cap">눈 안쪽의 빨간 부분이 망막이에요.</p>'
def eyeq():
    b=eyep(100,0,0,0,200,128).replace('rx="14" fill="#fdf8ea"','rx="0" fill="#fdf8ea"');b=bg(400,128,'#fdf8ea')+b+lab(290,30,'망막',16,RE,'start')
    return svg(400,128,b,'먼 곳에서 온 빛이 눈 안의 망막보다 앞에 모인다')
F.update(magni22=magni(),prism22=prism(),lens22=two(),lensq=two(1),far22=far(),coverq=far(1),pair22=pair(),eye22=eyes(),eyeq22=eyeq(),
 pairq=table(['렌즈','나란한 빛을','닮은 거울'],[['볼록 렌즈','(가)','(나)'],['오목 렌즈','(다)','(라)']]))
