# 과학 26단원 식물의 호흡의 그림
import math
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig13 import go
from fig14 import sun,leaf,tube,LF,DG,BL
from fig17 import lab
RE='#c22f2f';CO='#5d6675'
moon=lambda x,y,r=17,c='#1f2a44':f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffe9a8"/><circle cx="{x+r*.5}" cy="{y-r*.25}" r="{r*.85}" fill="{c}"/>'
def plant(x,y,k=1,night=0):
    """화분에 심은 식물. (x, y)는 화분 윗면 가운데"""
    c,d=('#5f9c6a','#2f6a45') if night else (LF,DG)
    b=f'<path d="M{x} {y}Q{x+4*k} {y-40*k} {x} {y-84*k}" stroke="{d}" stroke-width="{5*k}" fill="none"/>'
    for X,Y,s in((0,-22,-1),(2,-34,1),(1,-50,-1),(1,-62,1),(0,-76,-1),(0,-82,1)):
        a,e=x+X*k,y+Y*k;w=(44 if Y>-55 else 32)*k*s
        b+=f'<path d="M{a:.1f} {e:.1f}Q{a+w*.45:.1f} {e-24*k:.1f} {a+w:.1f} {e-9*k:.1f}Q{a+w*.55:.1f} {e+9*k:.1f} {a:.1f} {e:.1f}Z" fill="{c}" stroke="{d}" stroke-width="{1.8*k}"/>'
    return b+f'<path d="M{x-28*k} {y}H{x+28*k}L{x+21*k} {y+34*k}H{x-21*k}Z" fill="#c8794a"/><rect x="{x-31*k}" y="{y-3*k}" width="{62*k}" height="{9*k}" rx="{3*k}" fill="#b5663a"/>'
def chip(x,y,s,c,w=84,on=1):return f'<rect x="{x-w/2}" y="{y-15}" width="{w}" height="30" rx="15" fill="{c if on else "none"}" stroke="{c}" stroke-width="2"{"" if on else " stroke-dasharray=\'5 4\'"}/>'+t(x,y+6,s,16,'#fff' if on else c,'middle')
def day():
    b='<rect width="196" height="206" rx="14" fill="#e4f3fd"/><rect x="204" width="196" height="206" rx="14" fill="#1f2a44"/>'+sun(34,34,14)+moon(236,34)
    b+=plant(98,124)+plant(302,124,1,1)+t(180,34,'낮',18,INK,'end')+t(384,34,'밤',18,'#fff','end')
    b+=chip(52,184,'광합성','#2f7d3a')+chip(144,184,'호흡',RE)+chip(256,184,'광합성','#8fa0bd',84,0)+chip(348,184,'호흡',RE)
    return svg(400,206,b,'낮에는 광합성과 호흡을 함께 하고 밤에는 호흡만 한다')
def box(x,y,s,c,w=92,h=38):return f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="12" fill="#fff" stroke="{c}" stroke-width="2.5"/>'+t(x,y+6,s,16.5,c,'middle')
def resp():
    b=bg(400,216,'#fdf6f1')+'<rect x="136" y="34" width="128" height="122" rx="22" fill="#fbe3da" stroke="#d08a70" stroke-width="4"/>'+t(200,88,'살아 있는',16.5,INK,'middle')+t(200,110,'세포',18,INK,'middle')
    b+=box(58,66,'포도당',OR)+box(58,126,'산소',GR)+box(342,66,'이산화 탄소',CO,100)+box(342,126,'물',BL,100)
    b+=go(108,70,138,82)+go(108,122,138,110)+go(262,82,290,70)+go(262,110,290,122)+go(200,154,200,180,'#e0a100')+f'<path d="M106 200Q106 184 122 184H278Q294 184 294 200Q294 214 278 214H122Q106 214 106 200Z" fill="#ffc83d"/>'+t(200,205,'에너지(살아가는 힘)',16.5,INK,'middle')
    b+=t(58,24,'들이는 것',15.5,INK,'middle')+t(342,24,'생기는 것',15.5,INK,'middle')
    return svg(400,218,b,'세포가 포도당을 산소로 분해해 이산화 탄소와 물이 생기고 에너지를 얻는다')
def mirror(q=0):
    b=''
    for i,(n,c,f) in enumerate((('광합성','#2f7d3a','#eef8ea'),('호흡',RE,'#fdf0ec'))):
        y=i*112;b+=f'<rect y="{y}" width="400" height="104" rx="14" fill="{f}"/>'+t(200,y+25,('(가)','(나)')[i] if q else n,18.5,c,'middle')
        L=('이산화 탄소 + 물','포도당 + 산소');A,B=L if i==0 else L[::-1]
        b+=t(80,y+63,A,17,INK,'middle')+t(320,y+63,B,17,INK,'middle')+go(160,y+57,240,y+57,c)
        if i==0:b+=t(200,y+90,'빛에너지를 넣는다',15.5,'#a55a00','middle')+go(200,y+77,200,y+62,'#e0a100')
        else:b+=t(200,y+94,'에너지를 꺼낸다',15.5,'#a55a00','middle')+go(200,y+60,200,y+77,'#e0a100')
    return svg(400,216,b,'광합성은 이산화 탄소와 물로 포도당과 산소를 만들고, 호흡은 거꾸로 포도당과 산소로 이산화 탄소와 물을 만든다' if not q else '(가)는 빛에너지로 포도당과 산소를 만들고, (나)는 포도당과 산소에서 에너지를 꺼낸다')
def gas(q=0):
    P=[('낮','광합성 > 호흡','#e4f3fd',INK),('아침, 저녁','광합성 = 호흡','#fdeed8',INK),('밤','호흡만','#1f2a44','#fff')];b='';H=214 if q else 246
    if q:P=[P[2],P[0],P[1]]
    for i,(n,s,f,c) in enumerate(P):
        x=i*136;k={'낮':0,'밤':2}.get(n,1);b+=f'<rect x="{x}" width="128" height="{H}" rx="14" fill="{f}"/>'+plant(x+64,152,.66,k==2)
        if not q:b+=[sun(x+24,24,8),f'<path d="M{x+10} 32a14 14 0 0 1 28 0Z" fill="#f08a3c"/><path d="M{x+6} 33H{x+42}" stroke="#b9783a" stroke-width="2"/>',moon(x+24,22,11)][k]
        A,B=('#c9d2e4','#7fd6a4') if k==2 else ('#8a94a6',GR)
        if k==1:b+=t(x+64,62,'드나듦이',14.5,c,'middle')+t(x+64,80,'없어 보인다',14.5,c,'middle')
        else:
            I,O=('이산화 탄소','산소') if k==0 else ('산소','이산화 탄소')
            b+=go(x+14,74,x+38,98,A if k==0 else B)+go(x+90,98,x+114,74,B if k==0 else A)+t(x+7,66,I,14.5,c)+t(x+122,66 if k==0 else 48,O,14.5,c,'end')
        b+=t(x+64,204,('(가)','(나)','(다)')[i] if q else n,17.5,c,'middle')+('' if q else t(x+64,230,s,15,c,'middle'))
    return svg(400,H,b,'낮에는 이산화 탄소가 들어오고 산소가 나가며, 아침저녁에는 드나듦이 없어 보이고, 밤에는 산소가 들어오고 이산화 탄소가 나간다' if not q else '(가)는 산소가 들어오고 이산화 탄소가 나간다. (나)는 이산화 탄소가 들어오고 산소가 나간다. (다)는 드나듦이 없어 보인다')
def bag(x,y,v):
    b=f'<path d="M{x-12} {y-46}Q{x-46} {y-34} {x-44} {y+10}Q{x-42} {y+42} {x} {y+42}Q{x+42} {y+42} {x+44} {y+10}Q{x+46} {y-34} {x+12} {y-46}Z" fill="#fff" opacity=".85"/>'
    if v:b+=''.join(f'<path d="M{x+a} {y+36}Q{x+a*1.6-14} {y+4} {x+a*1.8} {y-20+abs(a)*.5}Q{x+a*1.6+15} {y+4} {x+a} {y+36}Z" fill="{c}" stroke="{DG}" stroke-width="1.8"/>' for a,c in((-14,'#4f9a45'),(14,'#4f9a45'),(0,LF)))
    return b+f'<path d="M{x-12} {y-46}Q{x-46} {y-34} {x-44} {y+10}Q{x-42} {y+42} {x} {y+42}Q{x+42} {y+42} {x+44} {y+10}Q{x+46} {y-34} {x+12} {y-46}M{x-12} {y-46}H{x+12}M{x-12} {y-46}L{x-18} {y-60}H{x+18}L{x+12} {y-46}" fill="none" stroke="#7c93a8" stroke-width="2.5"/>'
def lime(q=0):
    b='<rect width="196" height="196" rx="14" fill="#3a4560"/><rect x="216" width="184" height="196" rx="14" fill="#f4f8fc"/>'+go(192,98,222,98)
    for x,n in((49,'A'),(147,'B')):b+=bag(x,92,n=='B')+t(x,158,n,19,'#fff','middle')+t(x,181,'공기' if n=='A' else '시금치',16,'#fff','middle')
    b+=t(98,22,'어두운 곳에서 하룻밤',15.5,'#fff','middle')+t(308,22,'석회수에 넣으면',15.5,INK,'middle')
    for x,n in((262,'A'),(354,'B')):
        m=n=='B' and not q;b+=f'<path d="M{x-20} 64V118a20 20 0 0 0 40 0V64Z" fill="{"#dfe2e6" if m else "#d8ecf8"}"/>'+(''.join(f'<circle cx="{x+a}" cy="{c}" r="6" fill="#fff" opacity=".9"/>' for a,c in((-8,78),(8,90),(-6,106),(9,114),(0,126))) if m else '')+f'<path d="M{x-20} 42V118a20 20 0 0 0 40 0V42" fill="none" stroke="#7c93a8" stroke-width="3"/>'+t(x,160,n,18,INK,'middle')+t(x,183,'?' if q else '뿌옇다' if m else '맑다',16,OR if m or q else BL,'middle')
    return svg(400,196,b,'공기만 든 봉지 A와 시금치를 넣은 봉지 B를 어두운 곳에 두었다가 석회수에 넣는다'+('' if q else '. B만 뿌옇게 흐려진다'))
def dayq():
    x0,y0,W,H=44,186,326,140;X=lambda h:x0+W*h/24;Y=lambda v:y0-H*v
    f=lambda h:max(0,math.sin(math.pi*(h-5)/14))*.92 if 5<h<19 else 0;r=.22
    b=bg(400,244,'#fdfdfb')+f'<path d="M{x0} 30V{y0}H{x0+W+10}" stroke="{INK}" stroke-width="2.4" fill="none"/><path d="M'+'L'.join(f'{X(h/4):.1f} {Y(f(h/4)):.1f}' for h in range(97))+f'" stroke="#2f7d3a" stroke-width="4" fill="none"/><path d="M{x0} {Y(r):.1f}H{x0+W}" stroke="{RE}" stroke-width="4" stroke-dasharray="9 5"/>'
    d=14/math.pi*math.asin(r/.92)
    for n,h in zip('ABCDE',(2.5,5+d,12,19-d,21.5)):b+=f'<path d="M{X(h):.1f} {y0}V{Y(max(f(h),r)):.1f}" stroke="#8a94a6" stroke-width="1.6" stroke-dasharray="4 4"/><circle cx="{X(h):.1f}" cy="{Y(max(f(h),r)):.1f}" r="5" fill="{INK}"/>'+t(X(h),y0+20,n,17,INK,'middle')
    b+=t(X(16)+6,Y(.78),'광합성량',16,'#2f7d3a')+t(X(0)+6,Y(r)-10,'호흡량',16,RE)+t(x0-34,20,'기체의 양',14.5)
    b+=''.join(t(X(h),y0+44,s,14.5,'#47516a',a) for h,s,a in((0,'0시','middle'),(12,'낮 12시','middle'),(24,'24시','middle')))
    return svg(400,244,b,'하루 동안 광합성량은 낮에 산처럼 솟고 호흡량은 일정하다. B와 D에서 두 선이 만난다')
F.update(day26=day(),resp26=resp(),mirror26=mirror(),mirrorq26=mirror(1),gas26=gas()+'<p class="cap">화살표는 잎 밖에서 본 기체의 드나듦이에요.</p>',gasq26=gas(1),lime26=lime(),limeq26=lime(1),dayq26=dayq())
