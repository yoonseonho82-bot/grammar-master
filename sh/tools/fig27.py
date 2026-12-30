# 과학 27단원 광합성 산물의 저장과 이용의 그림
import math
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig13 import go
from fig14 import sun,leaf,LF,DG,BL
from fig17 import lab
from fig26 import moon,box,RE
GL,ST,SU='#c8501e','#2b3f86','#b0379a'  # 포도당, 녹말, 설탕
def chip(x,y,s,c,w=78):return f'<rect x="{x-w/2}" y="{y-15}" width="{w}" height="30" rx="15" fill="{c}"/>'+t(x,y+6,s,16.5,'#fff','middle')
def lf(x,y,w,c=LF):  # 줄기에서 뻗은 잎. w가 음수면 왼쪽
    return f'<path d="M{x} {y}Q{x+w*.4} {y-abs(w)*.62} {x+w} {y-abs(w)*.18}Q{x+w*.55} {y+abs(w)*.26} {x} {y}Z" fill="{c}" stroke="{DG}" stroke-width="2.2"/><path d="M{x} {y}Q{x+w*.5} {y-abs(w)*.22} {x+w*.86} {y-abs(w)*.17}" stroke="{DG}" stroke-width="1.5" fill="none"/>'
def road(q=0):
    G=170;b=bg(400,300,'#e8f5fd')+f'<path d="M0 {G}H400V284a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16Z" fill="#a9825c"/><path d="M0 {G}H400" stroke="#7a5a3a" stroke-width="3"/>'+sun(34,34,14)
    b+='<g transform="translate(-28 0)">'+f'<path d="M150 {G+2}Q146 120 156 52" stroke="{DG}" stroke-width="8" fill="none"/>'+lf(150,140,-74)+lf(154,64,-62)+lf(156,54,58)+lf(151,112,96)
    for x,y,X,Y,w in((150,G,96,258,34),(150,G,164,250,28),(150,G,226,238,32)):
        g=math.degrees(math.atan2(Y-y,X-x));b+=f'<path d="M{x} {y}Q{(x+X)/2} {(y+Y)/2-6} {X} {Y}" stroke="#8a3f4a" stroke-width="4" fill="none"/><g transform="translate({X} {Y}) rotate({g:.0f})"><path d="M-34 0Q-16 {-w*.62} 12 {-w*.5}Q34 {-w*.3} 42 0Q34 {w*.3} 12 {w*.5}Q-16 {w*.62} -34 0Z" fill="#b5485e" stroke="#7a2a3c" stroke-width="2.2"/></g>'
    b+=f'<path d="M150 118V{G+30}" stroke="{SU}" stroke-width="3.5" stroke-dasharray="7 5"/><path d="M142 {G+26}H158L150 {G+40}Z" fill="{SU}"/></g>'
    A,B,C=('(가)','(나)','(다)') if q else ('포도당','녹말','설탕')
    b+=chip(228,40,A,GL)+go(270,40,292,40)+chip(334,40,B,ST)+t(281,70,'잎에서 만들고, 잠시 쌓는다',15.5,INK,'middle')
    b+=chip(324,132,C,SU)+f'<path d="M284 132H258L126 146" stroke="{SU}" stroke-width="2" stroke-dasharray="4 4" fill="none"/>'+go(324,82,324,112,'#6b7590')+lab(314,103,'밤',15.5,INK,'end')+lab(324,165,'줄기를 타고 이동한다',15,INK,'middle')
    b+=chip(326,240,B,ST)+go(284,240,262,240,'#fff')+t(326,272,'뿌리에 저장한다',15.5,'#fff','middle')
    return svg(400,300,b,'잎에서 포도당을 만들어 녹말로 쌓고, 밤에 설탕으로 바꾸어 줄기를 타고 뿌리로 옮겨 다시 녹말로 저장한다' if not q else '잎에서 만든 (가)가 (나)로 쌓이고, 밤에 (다)로 바뀌어 이동한 뒤 뿌리에서 다시 (나)로 저장된다')
def grains(x,y,n):
    P=[(-30,2),(-16,-8),(-14,8),(0,-12),(0,3),(0,15),(15,-10),(15,7),(29,-3),(42,1)]
    return ''.join(f'<circle cx="{x+a}" cy="{y+c}" r="5.5" fill="{ST}" stroke="#fff" stroke-width="1.2"/>' for a,c in P[:n])
def night():
    b=''
    for i,(n,s,k,f,c) in enumerate((('해 뜨기 전','거의 없다',1,'#cdd8ee',INK),('해 질 무렵','가장 많다',10,'#fdeed8',INK),('한밤중','설탕이 되어 나간다',5,'#1f2a44','#fff'))):
        x=i*136;b+=f'<rect x="{x}" width="128" height="180" rx="14" fill="{f}"/>'+leaf(x+68,76,96,92,'#9ed27f' if i<2 else '#5f9c6a')+grains(x+62,76,k)+t(x+64,26,n,16.5,c,'middle')+t(x+64,144,'잎의 녹말' if i<2 else '녹말이',14.5,c,'middle')+t(x+64,165,s,14.5 if i==2 else 15.5,c,'middle')
        if i==2:b+=go(x+24,94,x+8,116,'#f08adf')
    return svg(400,180,b,'잎의 녹말은 해 뜨기 전에 거의 없고, 해 질 무렵에 가장 많으며, 밤에 설탕이 되어 빠져나간다')+'<p class="cap">남색 알갱이가 녹말이에요.</p>'
def pipe(q=0):
    b=bg(400,240,'#fdfaf3');x,y=130,124
    b+=f'<circle cx="{x}" cy="{y}" r="98" fill="#8a5a34"/><circle cx="{x}" cy="{y}" r="88" fill="#f0c98f"/><circle cx="{x}" cy="{y}" r="66" fill="#fbf0d6" stroke="{DG}" stroke-width="3"/>'
    for k in range(16):
        g=k*math.pi/8;b+=''.join(f'<circle cx="{x+r*math.cos(g+d):.1f}" cy="{y+r*math.sin(g+d):.1f}" r="{s}" fill="{c}" stroke="#fff" stroke-width="1.4"/>' for r,d,s,c in((77,0,6.5,SU),(54,0,8,BL),(36,.2,6.5,BL)))
    b+=''.join(f'<path d="M{X} {Y}L236 {Z}" stroke="{INK}" stroke-width="1.6"/>' for X,Y,Z in((x+77*math.cos(-math.pi/4),y+77*math.sin(-math.pi/4),58),(x+54,y,140)))
    b+=t(242,64,'B' if q else '체관',20,SU)+t(242,146,'A' if q else '물관',20,BL)
    b+=t(242,88,'바깥쪽',15.5)+('' if q else t(242,109,'양분(설탕)이 다닌다',15.5))+t(242,170,'안쪽',15.5)+('' if q else t(242,191,'물이 올라간다',15.5))+t(242,226,'나무줄기를 자른 면',15.5,'#47516a')
    return svg(400,240,b,'나무줄기의 단면. 안쪽에 물관, 바깥쪽에 체관이 있다' if not q else '나무줄기의 단면. 안쪽에 A, 바깥쪽에 B가 있다')
def trunk(x,after,q=0):
    b=f'<rect x="{x-20}" y="58" width="40" height="150" fill="#8a5a34"/><path d="M{x-20} 208Q{x-34} 214 {x-42} 218H{x+42}Q{x+34} 214 {x+20} 208Z" fill="#8a5a34"/>'
    b+=''.join(f'<ellipse cx="{x+a}" cy="{c}" rx="36" ry="22" fill="{f}"/>' for a,c,f in((-30,46,'#5fa844'),(32,44,'#5fa844'),(0,34,LF)))
    R=(15,7) if after else (11,11)
    if after:b+=f'<path d="M{x-20} 100Q{x-34} 122 {x-20} 134H{x+20}Q{x+34} 122 {x+20} 100Z" fill="#8a5a34"/>'
    b+=f'<rect x="{x-20}" y="134" width="40" height="26" fill="#f6e3bd"/>'+''.join(f'<path d="M{x+a} 134V160" stroke="{BL}" stroke-width="2.5"/>' for a in(-9,0,9))+f'<path d="M{x-20} 134H{x+20}M{x-20} 160H{x+20}" stroke="#5a3a1e" stroke-width="2"/>'
    for (X,Y),r in zip(((58,88),(58,184)),R):b+=f'<path d="M{x+18} {Y+4}Q{x+38} {Y-6} {x+X} {Y-4}" stroke="#8a5a34" stroke-width="5" fill="none"/><circle cx="{x+X}" cy="{Y+r-2}" r="{r}" fill="#d8402f"/><path d="M{x+X} {Y-3}q3 -7 8 -8" stroke="{DG}" stroke-width="2.5" fill="none"/>'
    return b
def ring():
    b='<rect width="196" height="272" rx="14" fill="#f2faf0"/><rect x="204" width="196" height="272" rx="14" fill="#f2faf0"/>'+trunk(76,0)+trunk(280,1)
    b+=t(98,244,'껍질을 벗긴 직후',16.5,INK,'middle')+t(302,244,'몇 달 뒤',16.5,INK,'middle')+t(98,264,'물관(파란 줄)은 남는다',14.5,BL,'middle')+t(302,264,'위쪽이 부푼다',15,RE,'middle')
    b+=go(232,96,232,122,SU)+t(226,90,'양분',15,SU,'middle')+f'<path d="M224 128H242" stroke="{RE}" stroke-width="4"/>'
    b+=t(338,134,'크다',15.5,RE,'middle')+t(338,215,'작다',15.5,BL,'middle')
    return svg(400,272,b,'껍질을 고리 모양으로 벗기면 몇 달 뒤 위쪽이 부풀고 위쪽 열매는 크고 아래쪽 열매는 작다')
def ringq():
    b=bg(400,232,'#f2faf0')+trunk(180,0)+lab(276,104,'(가)',19,RE)+lab(276,200,'(나)',19,RE)+f'<path d="M156 147H112" stroke="{INK}" stroke-width="1.6"/>'+t(106,143,'껍질을',15.5,INK,'end')+t(106,163,'벗긴 곳',15.5,INK,'end')
    return svg(400,232,b,'줄기의 가운데 껍질을 고리 모양으로 벗긴 나무. 벗긴 곳의 위에 열매 (가), 아래에 열매 (나)가 있다')
def gird():
    b=''
    for i in(0,1):
        y=i*112;b+=f'<rect y="{y}" width="400" height="104" rx="14" fill="#f2faf0"/>'+t(18,y+34,('(가)','(나)')[i],18.5,INK)+f'<rect x="20" y="{y+52}" width="330" height="13" rx="6" fill="#8a5a34"/><rect x="120" y="{y+52}" width="24" height="13" fill="#f6e3bd"/><path d="M120 {y+56}H144M120 {y+61}H144" stroke="{BL}" stroke-width="1.8"/>'+t(132,y+84,'벗긴 곳',14.5,INK,'middle')
        if i==0:b+=lf(200,y+53,46)+lf(236,y+53,46)+lf(318,y+53,44)+lf(290,y+53,-34)
        else:b+=''.join(f'<path d="M{a} {y+53}v-7" stroke="#5a3a1e" stroke-width="3"/>' for a in(200,236,290,318))
        b+=f'<path d="M262 {y+64}v7" stroke="{DG}" stroke-width="3"/><circle cx="262" cy="{y+81}" r="11" fill="#d8402f"/>'+t(16,y+92,'나무 쪽',14.5,'#47516a')+t(384,y+92,'끝 쪽',14.5,'#47516a','end')
    return svg(400,216,b,'껍질을 벗긴 두 나뭇가지. (가)는 벗긴 곳의 바깥쪽에 잎과 열매가 있고 (나)는 잎 없이 열매만 있다')
def use():
    b=bg(400,234,'#fdfaf3')+chip(200,30,'잎에서 온 양분',SU,150)
    for x,c,L in((68,RE,('에너지','호흡으로 분해')),(200,'#2f7d3a',('몸 만들기','새 잎, 줄기, 뿌리')),(332,ST,('저장','뿌리, 열매, 씨'))):b+=go(200+(x-200)*.3,50,x,78,c)+f'<rect x="{x-62}" y="84" width="124" height="138" rx="14" fill="#fff" stroke="{c}" stroke-width="2.5"/>'+t(x,180,L[0],17.5,c,'middle')+t(x,205,L[1],14.5,INK,'middle')
    b+='<path d="M72 96L50 130H66L58 160L88 122H71L82 96Z" fill="#ffc83d" stroke="#b07a00" stroke-width="2" stroke-linejoin="round"/>'
    b+=f'<path d="M200 160V112" stroke="{DG}" stroke-width="5"/>'+lf(200,132,-34)+lf(200,122,34)+'<path d="M176 160H224" stroke="#8a5a34" stroke-width="6" stroke-linecap="round"/>'
    b+='<g transform="translate(330 128) rotate(-18)"><path d="M-36 0Q-18 -22 12 -18Q34 -10 40 0Q34 10 12 18Q-18 22 -36 0Z" fill="#b5485e" stroke="#7a2a3c" stroke-width="2.4"/><path d="M-12 -7l8 2M6 6l9 -2M14 -8l7 2" stroke="#7a2a3c" stroke-width="2"/></g>'
    return svg(400,234,b,'양분은 호흡으로 에너지를 얻고, 몸을 만들고, 저장하는 데 쓰인다')
def leafq():
    x0,y0=52,176;P=[(0,.12),(.12,.2),(.3,.55),(.48,.9),(.5,.92),(.52,.9),(.7,.55),(.88,.2),(1,.12)];X=lambda u:x0+300*u;Y=lambda v:y0-136*v
    b=bg(400,226,'#fdfdfb')+f'<rect x="{X(.5)}" y="30" width="150" height="{y0-30}" fill="#dfe4f0"/><path d="M{x0} 28V{y0}H{x0+318}" stroke="{INK}" stroke-width="2.4" fill="none"/><path d="M{X(0)} {Y(.12):.1f}C{X(.16)} {Y(.12):.1f} {X(.34)} {Y(.92):.1f} {X(.5)} {Y(.92):.1f}C{X(.66)} {Y(.92):.1f} {X(.84)} {Y(.12):.1f} {X(1)} {Y(.12):.1f}" stroke="{ST}" stroke-width="4.5" fill="none"/>'
    for n,u,v,s in(('A',0,.12,'해 뜰 때'),('B',.5,.92,'해 질 때'),('C',1,.12,'해 뜰 때')):b+=f'<circle cx="{X(u)}" cy="{Y(v):.1f}" r="6" fill="{INK}"/>'+t(X(u)+(12 if u<1 else 0),Y(v)-10,n,18,INK,'start' if u<1 else 'middle')+t(X(u),y0+24,s,15,INK,'middle')
    b+=t(X(.25),y0+44,'낮',16,'#a55a00','middle')+t(X(.75),y0+44,'밤',16,ST,'middle')+t(12,20,'녹말의 양',15)
    return svg(400,226,b,'잎의 녹말은 해 뜰 때 A에서 적고 낮 동안 늘어 해 질 때 B에서 가장 많고 밤 동안 줄어 C에서 다시 적다')
F.update(road27=road(),roadq27=road(1),night27=night(),pipe27=pipe(),pipeq27=pipe(1),ring27=ring(),ringq27=ringq(),girdq27=gird(),use27=use(),leafq27=leafq())
