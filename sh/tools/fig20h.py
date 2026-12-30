# 역사 20단원 비잔티움 제국의 그림
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig3h import Map
from fig7h import bx,man
from fig13 import go
from fig17 import lab
RE='#c22f2f';BL='#1f6fb8';PU='#8a5a9c'
def line():
    X=lambda y:20+(y-300)*360/1240;b=bg(400,176,'#f7f8fc')
    for y,c,n,e in((62,'#c96a4a','서로마',476),(104,PU,'비잔티움(동로마)',1453)):b+=f'<rect x="{X(395):.0f}" y="{y-14}" width="{X(e)-X(395):.0f}" height="28" rx="6" fill="{c}"/>'+(t(X(476)+8,y+6,n,16.5,c) if e==476 else t((X(395)+X(e))/2,y+6,n,16.5,'#fff','middle'))
    b+=f'<path d="M14 134H386" stroke="#6b7590" stroke-width="2.5"/>'+''.join(f'<path d="M{X(y):.0f} {p}V140" stroke="#6b7590" stroke-width="2" stroke-dasharray="4 4"/>'+t(X(y)+d,160,f'{y}',15.5,INK,'middle') for y,p,d in((395,46,-10),(476,78,12),(1453,118,0)))
    b+=t(X(395),30,'동서로 나뉨',15,INK)+t(X(965),160,'천 년 가까이 더',16,RE,'middle')
    return svg(400,176,b,'395년에 동서로 나뉜 뒤 서로마는 476년, 비잔티움 제국은 1453년까지 이어졌다')
def city(q=0):
    m=Map(8,56,26,56);m.line([(28.95,41.05),(37,40.6),(44,38),(51.6,35.6),(56,36.6)],'#7a4a1f',4,'stroke-dasharray="8 6"');m.line([(28.95,41.05),(26,39.4),(24,36.4),(16,36),(12.4,37.8)],BL,4);m.line([(28.95,41.05),(29.6,43),(31,46.4),(30.6,50.4)],GR,4);m.line([(25,36.4),(30,31.4)],BL,4)
    m.tx(47.6,40.4,'비단길',16,'#7a4a1f');m.tx(17,34.2,'지중해',16,BL);m.tx(38,43.4,'흑해',16,BL);m.tx(14,49,'유럽',19,'#5d6675');m.tx(34,37.6,'아시아',19,'#5d6675');m.tx(38,49.6,'모피, 꿀, 곡식' if not q else '북쪽 길',14.5,GR);m.dot(31,30.6,'이집트',14.5,8,10)
    m.dot(28.95,41.05,'(가)' if q else '콘스탄티노폴리스',20 if q else 17,-9,-9,RE,'end')
    return m.end('콘스탄티노폴리스는 유럽과 아시아, 흑해와 지중해가 만나는 길목에 있다' if not q else '유럽과 아시아, 흑해와 지중해가 만나는 곳의 도시 (가)')
def sophia(q=0):
    b=bg(400,232,'#dcebf7')+'<rect y="196" width="400" height="36" fill="#cbbf9f"/>';W='#e8c9a8';E='#8a6a4c'
    b+=f'<path d="M70 196V138H330V196Z" fill="{W}" stroke="{E}" stroke-width="2.5"/><path d="M96 138a46 46 0 0 1 58 -40V138Z" fill="#9fb0bf" stroke="{E}" stroke-width="2"/><path d="M304 138a46 46 0 0 0 -58 -40V138Z" fill="#9fb0bf" stroke="{E}" stroke-width="2"/><rect x="136" y="92" width="128" height="104" fill="{W}" stroke="{E}" stroke-width="2.5"/><path d="M144 92A56 50 0 0 1 256 92Z" fill="#9fb0bf" stroke="{E}" stroke-width="2.5"/><path d="M200 42v-20M193 29h14" stroke="#c28a1e" stroke-width="3.5"/>'
    b+=''.join(f'<rect x="{150+i*10.6:.1f}" y="82" width="5.5" height="9" rx="2.5" fill="#fff3b8"/>' for i in range(10))+''.join(f'<path d="M{x} {y}v-14a7 7 0 0 1 14 0v14Z" fill="#6b4a34"/>' for x,y in((152,132),(178,132),(208,132),(234,132),(84,176),(108,176),(280,176),(304,176)))+'<path d="M184 196v-26a16 16 0 0 1 32 0v26Z" fill="#4a3526"/>'
    if not q:
        b+=lab(282,54,'돔(둥근 지붕)',17,RE,'start')+f'<path d="M278 50L250 62" stroke="{RE}" stroke-width="2.5"/>'+lab(138,58,'빛이 드는 40개의 창',15,BL,'end')+f'<path d="M128 64L150 84" stroke="{BL}" stroke-width="2.5"/>'+lab(200,220,'안쪽 벽은 색유리와 돌 조각의 모자이크',16)
    return svg(400,232,b,'네모난 벽 위에 큰 돔을 얹은 성 소피아 대성당')+('' if q else '<p class="cap">처음 세웠을 무렵을 간단히 나타낸 그림이에요. 둘레의 뾰족한 탑은 뒷날 모스크가 되며 세운 것이라 그리지 않았습니다.</p>')
def pend():
    b=bg(400,190,'#f7f8fc')
    b+='<rect x="34" y="104" width="100" height="62" fill="#e8c9a8" stroke="#8a6a4c" stroke-width="3"/>'+t(84,142,'네모 벽',16,INK,'middle')+'<path d="M34 78A50 46 0 0 1 134 78Z" fill="#9fb0bf" stroke="#8a6a4c" stroke-width="3"/>'+t(84,66,'둥근 돔',16,INK,'middle')+lab(84,99,'?',20,RE)
    b+=go(156,104,196,104)+'<path d="M240 58H352V170H240Z" fill="none" stroke="#8a6a4c" stroke-width="3"/><ellipse cx="296" cy="114" rx="56" ry="56" fill="#dfe6ec" stroke="#5f7f98" stroke-width="3"/>'
    for x,y,s,u in((240,58,1,1),(352,58,-1,1),(240,170,1,-1),(352,170,-1,-1)):b+=f'<path d="M{x} {y}H{x+s*56}A56 56 0 0 {0 if s*u>0 else 1} {x} {y+u*56}Z" fill="{OR}" opacity=".8"/>'
    return svg(400,190,b+t(296,119,'위에서 본 돔',15.5,INK,'middle')+t(296,40,'모서리의 휜 세모',15.5,OR,'middle'),'네모난 벽 위에 둥근 돔을 얹으려고 네 모서리에 휜 세모꼴 벽을 대었다')
def split():
    b=bg(400,262,'#fdf8f1')+bx(120,10,160,36,INK,['크리스트교'],'#fff',17)+go(170,46,104,76)+go(230,46,296,76)
    for x,c,n,L in((10,BL,'서쪽: 로마 교회',('교황이 이끈다','성상으로 전도한다')),(206,PU,'동쪽: 비잔티움',('황제가 이끈다','성상 파괴령을 내렸다'))):
        b+=f'<rect x="{x}" y="80" width="184" height="94" rx="14" fill="#fff" stroke="{c}" stroke-width="2.5"/>'+t(x+92,106,n,17,c,'middle')+t(x+92,134,L[0],15.5,INK,'middle')+t(x+92,158,L[1],15.5,INK,'middle')+go(x+92,174,x+92,214)+bx(x,216,184,38,c,[('로마 가톨릭교회','그리스 정교회')[c==PU]],'#fff',17)
    return svg(400,262,b+lab(200,202,'1054년',18,RE),'성상 파괴령을 둘러싼 다툼 끝에 1054년 로마 가톨릭교회와 그리스 정교회로 갈라졌다')
def spread():
    m=Map(4,54,33,60);m.area([(20,40),(23,36.6),(28,36.4),(36,36.6),(42,40),(41,41.4),(35,42),(29,41.2),(28,43.6),(22,44.6),(19.6,42)],PU,.4)
    m.arrow([(28.8,42),(27.6,43.4),(26,44.6)],PU,5);m.arrow([(29.2,42),(31,46),(30.7,49.4)],PU,6);m.arrow([(31.4,51.4),(34,54),(36.6,55.4)],PU,5);m.arrow([(27,41.2),(20,41.6),(13.6,43.4)],OR,5)
    m.dot(28.95,41.05,'콘스탄티노폴리스',14.5,-2,20,INK,'middle');m.dot(30.5,50.4,'키예프',15,-9,4,INK,'end');m.dot(37.6,55.7,'모스크바',15,8,4);m.tx(42.4,47.4,'그리스 정교, 문자',16,PU);m.tx(43,44.8,'→ 슬라브 문화',15.5,PU);m.tx(12.6,46.4,'그리스의 책',16,OR);m.tx(12.6,44.4,'→ 이탈리아',15,OR)
    return m.end('비잔티움 제국에서 그리스 정교와 문자는 북쪽 슬라브족에게, 그리스의 책은 이탈리아로 전해졌다')+'<p class="cap">보라색은 11세기 초의 비잔티움 제국을 대략 나타낸 것이에요.</p>'
F.update(line20h=line(),city20h=city(),cityq20=city(1),sophia20h=sophia(),sophiaq=sophia(1),pendq=pend(),split20h=split(),spread20h=spread(),
 coin20h=big('solidus','','유스티니아누스 대제의 금화(538~565년). 투구와 갑옷 차림에 십자가가 달린 공을 들고 있어요.','투구를 쓰고 정면을 보는 황제를 새긴 금화'),
 icon20h=big('hodegetria','','아기 예수를 안은 성모의 상아 조각(10~11세기). 성상 파괴령이 끝난 뒤 다시 만들어진 성상이에요.','아기 예수를 안고 선 성모의 상아 조각'),
 cmpq20=table(['','서유럽','비잔티움 제국'],[['교회','(가)','황제가 다스림'],['말','라틴어','(나)'],['경제','(다)','(라)']]))
