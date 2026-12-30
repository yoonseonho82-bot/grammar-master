# 모의고사에만 쓰는 그림
from fig import F,svg,t
from fig1 import INK,OR,GR
from fig2 import bg
from fig4 import ax,pl
BL='#2a6fdb'
def mheat():
    b,Y=ax(236,20,80,(20,53,80),'시간(분)',[(94,'(가)'),(146,'(나)'),(196,'(다)'),(250,'(라)'),(304,'(마)')])
    for x in(122,170,222,278):b+=f'<path d="M{x} 62V192" stroke="#b9c2d0" stroke-width="1.5" stroke-dasharray="4 4"/>'
    P=[(66,20),(122,53),(170,53),(200,80)];Q=[(200,80),(222,53),(278,53),(330,24)]
    return svg(400,236,b+pl([(x,Y(v)) for x,v in P],OR)+pl([(x,Y(v)) for x,v in Q],BL)+t(214,38,'가열을 멈춤',14.5,INK),'고체를 가열할 때 53도에서 평평하고 식힐 때도 53도에서 평평한 그래프')
def mchrom():
    X=[(70,'A'),(130,'B'),(190,'C'),(250,'D'),(330,'X')];y={'A':52,'B':84,'C':116,'D':150};c={'A':'#e0a800','B':'#c22f2f','C':BL,'D':'#2c8a57'}
    b=bg(400,232,'#f4f6fa')+'<rect x="30" y="16" width="340" height="180" rx="6" fill="#fffef6" stroke="#8a94a6" stroke-width="2"/><path d="M34 180H366" stroke="#8a94a6" stroke-width="2" stroke-dasharray="6 5"/>'
    for x,n in X:
        b+=f'<circle cx="{x}" cy="180" r="4.5" fill="{INK}"/>'+t(x,220,n,18,INK,'middle')
        for k in('ACD' if n=='X' else n):b+=f'<ellipse cx="{x}" cy="{y[k]}" rx="15" ry="9" fill="{c[k]}"/>'
    return svg(400,232,b,'색소 A, B, C, D와 잉크 X의 크로마토그래피. X의 점 세 개는 A, C, D와 높이가 같다')
def mrock():
    b=bg(400,258,'#fdfdfb')+f'<path d="M70 24V206H372" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    for y in(70,):b+=''
    b+=t(16,20,'어두운색 광물의 양',15)+t(62,54,'많다',15,INK,'end')+t(62,186,'적다',15,INK,'end')+t(120,228,'작다',15,INK,'middle')+t(300,228,'크다',15,INK,'middle')+t(372,246,'결정의 크기',15,INK,'end')
    for x,y,n,c in((130,62,'A','#4a4f5c'),(290,62,'B','#4a4f5c'),(130,164,'C','#d9a47e'),(290,164,'D','#d9a47e')):b+=f'<circle cx="{x}" cy="{y}" r="21" fill="{c}"/>'+t(x,y+7,n,19,'#fff' if y<99 else INK,'middle')
    return svg(400,258,b,'가로는 결정의 크기, 세로는 어두운색 광물의 양. A는 작고 많다, B는 크고 많다, C는 작고 적다, D는 크고 적다')
def mdots():
    X=lambda v:58+v*6.4;Y=lambda v:206-v*2.7;b=bg(400,252,'#fdfdfb')
    for v in range(0,51,10):b+=f'<path d="M{X(v)} 36V206" stroke="#e1e5ec"/>'+t(X(v),225,v,15,INK,'middle')
    for v in range(20,61,20):b+=f'<path d="M58 {Y(v)}H378" stroke="#e1e5ec"/>'+t(50,Y(v)+5,v,15,INK,'end')
    b+=f'<path d="M58 26V206H380" fill="none" stroke="{INK}" stroke-width="2.5"/>'+t(12,20,'질량(g)',15)+t(384,246,'부피(cm³)',15,INK,'end')
    for v,m,n in((10,20,'P'),(10,40,'Q'),(30,60,'R'),(40,20,'S')):b+=f'<circle cx="{X(v)}" cy="{Y(m)}" r="6.5" fill="{OR}"/>'+t(X(v)+12,Y(m)-6,n,18,INK)
    return svg(400,252,b,'P는 10세제곱센티미터 20그램, Q는 10, 40, R은 30, 60, S는 40, 20인 점')
from fig19 import ray,arc,P,RAY,RE
from fig20 import norm,WA
from fig17 import lab
from fig24 import plot,wave
from fig13 import go
import math
def mrefr():
    x,y=200,124;b=bg(400,228,'#fdf8ea')+f'<path d="M0 {y}H400V212a16 16 0 0 1 -16 16H16a16 16 0 0 1 -16 -16Z" fill="{WA}"/><path d="M0 {y}H400" stroke="#5fa3cf" stroke-width="3"/>'+norm(x,20,220)
    for n,g in(('A',-32),('B',0),('E',17),('C',32),('D',52)):
        X,Y=P(x,y,92,g);b+=ray(x,y,X,Y,'#5d7f9a',2.8,.8);q=P(x,y,109,g);b+=lab(q[0],q[1]+6,n,19)
    X,Y=P(x,y,102,212);b+=ray(X,Y,x,y,RAY,4.5,.5)
    return svg(400,228,b+t(384,30,'공기',16,INK,'end')+t(384,150,'물',16,BL,'end'),'물속 왼쪽 아래에서 온 빛과 공기 속의 다섯 길. A는 왼쪽, B는 법선, E는 법선과 C 사이, C는 곧게, D는 법선에서 가장 멀리')
def mboth():
    x,y=200,120;b=bg(400,236,'#fdf8ea')+f'<path d="M0 {y}H400V220a16 16 0 0 1 -16 16H16a16 16 0 0 1 -16 -16Z" fill="#d5ece6"/><path d="M0 {y}H400" stroke="#4c9a86" stroke-width="3"/>'+norm(x,14,228)
    b+=arc(x,y,44,-60,0,'#2467b3')+arc(x,y,40,145,180,'#2f7d3a')+arc(x,y,60,60,145,'#8a4bb0',.2)
    b+=ray(*P(x,y,165,-60),x,y,RAY,4.5,.4)+ray(x,y,*P(x,y,165,60),RE,4.5,.6)+ray(x,y,*P(x,y,120,145),RE,4.5,.7)
    b+=lab(166,66,'60°',17,'#2467b3')+lab(222,190,'35°',17,'#2f7d3a')+lab(278,142,'㉠',20,'#8a4bb0')
    return svg(400,236,b+t(16,28,'공기',16)+t(16,222,'유리',16)+lab(352,66,'반사 광선',15,RE)+lab(326,214,'굴절 광선',15,RE),'입사각 60도, 굴절각 35도. 반사 광선과 굴절 광선이 이루는 각이 ㉠')
def yl(*L):return ''.join(t(44,y,s,14.5,INK,'end') for y,s in L)
def mwd():return svg(400,216,bg(400,216,'#fdfdfb')+plot(50,96,320,60,45,8,3,4,'거리(cm)','높이(cm)',4)+yl((56,'4'),(101,'0'),(146,'−4')),'가로축이 거리인 그래프. 마루가 3 cm와 15 cm에 있고 높이는 4 cm이다')
def mwt():return svg(400,216,bg(400,216,'#fdfdfb')+plot(50,96,320,60,40,8,.1,3,'시간(초)','높이(cm)',4)+yl((61,'2'),(101,'0'),(141,'−2')),'가로축이 시간인 그래프. 마루가 0.1초와 0.5초에 있고 높이는 2 cm이다')
def msnd():
    b=''
    for i,(n,A,m) in enumerate((('A',15,6),('B',30,11),('C',30,3),('D',8,3))):
        x,y=i%2*204,i//2*112;b+=f'<rect x="{x}" y="{y}" width="196" height="104" rx="14" fill="#f0f6fc"/><path d="M{x+30} {y+52}H{x+186}" stroke="#8a94a6" stroke-width="1.5" stroke-dasharray="5 4"/>'+wave(x+34,x+184,y+52,A,150/m,0,BL,3)+t(x+16,y+58,n,19,INK,'middle')
    return svg(400,216,b,'A는 진폭이 보통이고 물결 6개, B는 진폭이 크고 11개, C는 진폭이 크고 3개, D는 진폭이 작고 3개')
def mnext():
    y,A,L=96,42,240;h=lambda x:y-A*math.sin(2*math.pi*(x-40)/L);b=bg(400,176,'#fdfdfb')+f'<path d="M30 {y}H384" stroke="#8a94a6" stroke-width="2" stroke-dasharray="6 5"/>'+wave(40,380,y,A,L,0,BL,4)
    for n,x,d in(('A',65,-16),('B',100,-16),('C',145,-16),('D',220,32)):b+=f'<circle cx="{x}" cy="{h(x):.1f}" r="7" fill="{OR}" stroke="#fff" stroke-width="2"/>'+lab(x+(0 if n in'BD' else 16 if n=='C' else -16),h(x)+(d if n in'BD' else -4),n,19)
    return svg(400,176,b+go(240,24,360,24,BL)+t(232,30,'나아가는 방향',15,BL,'end'),'오른쪽으로 나아가는 파동. A는 마루 왼쪽, B는 마루, C는 마루 오른쪽, D는 골')
F.update(mrefr=mrefr(),mboth=mboth(),mwd=mwd(),mwt=mwt(),msnd=msnd(),mnext=mnext(),mheat=mheat(),mchrom=mchrom(),mrock=mrock(),mdots=mdots())
