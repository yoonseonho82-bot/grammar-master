# 역사 13단원 수와 당의 그림
from fig import F,svg,t,table,big
from fig1 import INK,OR,GR
from fig2 import bg
from fig3h import Map
from fig7h import bx,man
from fig8h import one
RE='#c22f2f';BL='#1f6fb8'
YZ=[(100,31.4),(103,29),(106.5,29.6),(110.6,31),(113.6,29.8),(116.6,30.2),(119.6,32),(121.6,31.6)]
CN=[(116.3,39.7),(116.4,38.2),(115.2,36.6),(113.6,35.1),(112.6,34.7),(114.3,34.7),(116.4,33.7),(118.4,33.1),(119.4,32.3),(120,31.6),(120.7,31),(120.2,30.2)]
def canal(q=0):
    m=Map(104,127,27.5,42)
    m.blob(116.4,36.6,64,38,'#8fb0d8',.35);m.blob(118.4,30.4,64,36,'#7cc05a',.4)
    m.river('hwang',2.6);m.line(YZ,w=2.6);m.line([(108.9,34.3),(110.3,34.6),(112.5,34.75)],OR,4,'stroke-dasharray="7 5"');m.line(CN,OR,5.5)
    m.dot(116.3,39.7,'줘쥔(베이징 부근)',14,9,-4);m.dot(112.5,34.7,'뤄양',15.5,-8,22,INK,'middle');m.dot(108.9,34.3,'장안(대흥성)',14.5,0,24,INK,'middle');m.dot(119.4,32.35,'양저우',14.5,9,3);m.dot(120.2,30.2,'항저우',14.5,9,12)
    m.tx(114.2,37.6,'화북',19,'#1f4f92');m.tx(115.8,28.8,'강남',19,'#1f6a4e');m.tx(107.4,30.7,'창장강',13.5,BL);m.tx(106.6,38,'황허강',13.5,BL)
    if q:m.tx(117.6,35.4,'(가)',19,OR)
    else:m.tx(118.2,35.4,'대운하',18,OR)
    return m.end('화북의 줘쥔에서 뤄양, 양저우를 거쳐 강남의 항저우까지 이어지는 대운하')+('' if q else '<p class="cap">물길의 자리를 대략 나타냈어요. 곡식이 많은 강남과 정치의 중심인 화북이 이어졌습니다.</p>')
def suifall():
    b=bg(400,128,'#fbf5f0')
    for i,(L,c) in enumerate(((['대운하','큰 공사'],'#d9822b'),(['고구려 원정','살수에서 패배'],'#8a5a9c'),(['지친 백성','곳곳의 반란'],RE),(['수 멸망','618년'],'#4a5262'))):
        x=6+i*99;b+=bx(x,30,88,66,c,L,'#fff',14)+(f'<path d="M{x+89} 54V72L{x+98} 63Z" fill="#6b7590"/>' if i<3 else '')
    return svg(400,128,b,'대운하 공사, 고구려 원정 실패, 백성의 반란, 수의 멸망으로 이어진다')
def tangline():
    b=bg(400,176,'#f6f9fc')+'<path d="M18 84H388" stroke="#9fb0c6" stroke-width="5"/>'
    X=lambda y:26+(y-589)/(907-589)*350
    b+=f'<path d="M{X(589):.0f} 84H{X(618):.0f}" stroke="#d9822b" stroke-width="9"/><path d="M{X(618):.0f} 84H{X(755):.0f}" stroke="{BL}" stroke-width="9"/><path d="M{X(755):.0f} 84H{X(907):.0f}" stroke="{RE}" stroke-width="9"/>'
    for y,s,up,x in((589,'수 통일',1,34),(618,'당 건국',0,58),(668,'고구려 멸망',1,126),(755,'안사의 난',0,X(755)),(780,'양세법',1,X(780)),(875,'황소의 난',0,326),(907,'당 멸망',1,364)):
        a=X(y);b+=f'<circle cx="{a:.0f}" cy="84" r="6" fill="#fff" stroke="{INK}" stroke-width="2.500"/>'
        b+=(t(x,38,s,14.5,INK,'middle')+t(x,57,f'{y}년',13.5,'#5d6675','middle')) if up else (t(x,114,s,14.5,INK,'middle')+t(x,132,f'{y}년',13.5,'#5d6675','middle'))
    b+=t(120,162,'번영하는 당',15.5,BL,'middle')+t(292,162,'기우는 당',15.5,RE,'middle')
    return svg(400,176,b,'589년 수의 통일, 618년 당 건국, 668년 고구려 멸망, 755년 안사의 난, 780년 양세법, 875년 황소의 난, 907년 당 멸망')
def sam6(q=0):
    b=bg(400,214,'#fbf7f0')+bx(152,8,96,36,'#c9992b',['황제'],'#fff',17)
    N=(('중서성','만든다'),('문하성','살핀다'),('상서성','실행한다'))
    for i,((n,d),c) in enumerate(zip(N,('#3f79c4','#2f8f6b',RE))):
        x=14+i*130;b+=f'<path d="M200 44L{x+56} 66" stroke="#6b7590" stroke-width="2.500"/>'+bx(x,66,112,56,c,[('(가)','(나)','(다)')[i] if q else n,'정책을 '+d],'#fff',15.5)+(f'<path d="M{x+114} 85V103L{x+127} 94Z" fill="#6b7590"/>' if i<2 else '')
    b+='<path d="M330 122V138M36 138H364'+''.join(f'M{36+i*65.6:.0f} 138V150' for i in range(6))+'" stroke="#6b7590" stroke-width="2.500" fill="none"/>'
    for i,(n,d) in enumerate((('이부','관리'),('호부','세금'),('예부','의례'),('병부','군사'),('형부','법'),('공부','공사'))):b+=bx(8+i*65.6,150,58,50,'#fff',[n,d],INK,14.5)
    return svg(400,214,b,'황제 아래 중서성은 정책을 만들고 문하성은 살피고 상서성은 6부를 거느리고 실행한다' if not q else '정책을 만드는 (가), 살피는 (나), 6부를 거느리고 실행하는 (다)')
def systems(q=0):
    b=bg(400,232,'#f8f7fb')+t(116,28,'안사의 난 전',16,BL,'middle')+t(318,28,'안사의 난 뒤',16,RE,'middle')
    R=(('땅','균전제','나라가 나누어 준다','장원 확대','귀족이 차지한다'),('세금','조용조','땅 받은 농민이 똑같이','양세법','재산만큼, 한 해 두 번'),('군대','부병제','농민이 병사가 된다','모병제','돈 주고 모집한다'))
    for i,(k,a,c,d,e) in enumerate(R):
        y=42+i*62;b+=t(22,y+32,k,16,INK,'middle')+f'<rect x="44" y="{y}" width="146" height="50" rx="10" fill="{BL}"/><rect x="242" y="{y}" width="150" height="50" rx="10" fill="{RE}"/><path d="M196 {y+25}H224" stroke="#6b7590" stroke-width="4"/><path d="M222 {y+16}V{y+34}L236 {y+25}Z" fill="#6b7590"/>'
        dd='㉠' if q and i==1 else '㉡' if q and i==2 else d
        b+=t(117,y+21,a,16.5,'#fff','middle')+t(117,y+40,c,12.8,'#e8f1fb','middle')+(t(317,y+31,dd,20,'#fff','middle') if dd in '㉠㉡' else t(317,y+21,d,16.5,'#fff','middle')+t(317,y+40,e,12.8,'#fdeaea','middle'))
    return svg(400,232,b,'땅은 균전제에서 장원으로, 세금은 조용조에서 양세법으로, 군대는 부병제에서 모병제로 바뀌었다' if not q else '균전제는 장원 확대로, 조용조는 ㉠으로, 부병제는 ㉡으로 바뀌었다')
def changan():
    b=bg(400,300,'#f7f1e4');X0,Y0,W,H=70,30,260,232
    b+=f'<rect x="{X0-5}" y="{Y0-5}" width="{W+10}" height="{H+10}" fill="none" stroke="#7a5a35" stroke-width="5"/>'
    for r in range(10):
        for c in range(10):
            x=X0+4+c*25.6+(4 if c>=5 else 0);y=Y0+4+r*22.8
            if r<4 and 3<=c<=6:continue
            b+=f'<rect x="{x:.1f}" y="{y:.1f}" width="21" height="18.500" rx="2" fill="#dcc79c"/>'
    b+=f'<rect x="150" y="{Y0+3}" width="104" height="44" fill="#c9992b"/><rect x="150" y="{Y0+52}" width="104" height="38" fill="#b5532e"/>'+t(202,60,'궁성',16,'#fff','middle')+t(202,107,'황성(관청)',15,'#fff','middle')
    for x,n in((100,'서시'),(253,'동시')):b+=f'<rect x="{x-1}" y="122" width="50" height="41" fill="{BL}"/>'+t(x+24,148,n,15.500,'#fff','middle')
    b+=f'<path d="M202 124V262" stroke="#fff" stroke-width="8"/>'+t(212,216,'주작대로',15,INK,'start','stroke="#f7f1e4" stroke-width="4" paint-order="stroke"')
    b+=t(200,18,'북',14,'#5d6675','middle')+t(34,140,'서역',14.5,BL,'middle')+t(34,158,'상인',14.5,BL,'middle')+f'<path d="M22 168H50" stroke="{BL}" stroke-width="3"/><path d="M48 161V175L60 168Z" fill="{BL}"/>'+t(200,288,'바둑판처럼 나눈 백여 개의 네모난 마을',15,INK,'middle')
    return svg(400,300,b,'북쪽에 궁성과 황성이 있고 남북으로 주작대로가 나며 동시와 서시 두 시장이 있는 바둑판 모양의 장안')+'<p class="cap">장안의 짜임을 간단히 나타낸 그림. 서쪽 시장(서시)에는 서역의 물건이 많았어요.</p>'
def pair2(a,b,x,y):
    im=lambda n,s:f'<img src="img/{n}.webp" alt="{s}" loading="lazy">'
    return f'<div class="pair"><figure class="k1">{im(a,x)}<figcaption>{x}</figcaption></figure><figure class="k2">{im(b,y)}<figcaption>{y}</figcaption></figure></div>'
F.update(canal=canal(),canalq=canal(1),suifall=suifall(),tangline=tangline(),sam6=sam6(),sam6q=sam6(1),systems=systems(),sysq=systems(1),changan=changan(),
 sancai=pair2('sancai','cameltang','당삼채(8세기 초)','낙타(8세기)')+'<p class="cap">모두 당의 무덤에 넣은 도자기예요. 낙타는 비단길의 사막을 건너던 짐꾼이었습니다.</p>',
 sancaiq=big('cameltang','','당의 무덤에 넣은 낙타 도자기(8세기)','혹이 두 개인 갈색 낙타 도자기'),
 hangan=big('hangan','','한간이 그린 것으로 전하는 황제의 말(8세기 중반). 붉은 도장은 뒷날 그림을 가졌던 사람들이 찍은 것이에요.','기둥에 묶인 채 날뛰는 흰 말을 그린 먹그림'),
 tangsay=one('어느 관리의 글(가상)','“난리가 난 뒤 땅을 잃고 떠도는 백성이 셀 수 없습니다. 나누어 줄 땅이 없으니 정해진 곡식과 옷감을 거둘 수도, 농민을 불러 병사로 삼을 수도 없습니다.”'),
 diary13=one('어느 신라 유학생의 일기(가상)','장안에 온 지 석 달. 길이 ㉠ 바둑판처럼 반듯하다. 나는 ㉡ 9품중정제 시험을 준비하고 있다. 시장에서 ㉢ 서역 상인을 보았고, ㉣ 이백의 시를 외웠다. 인도에 다녀온 ㉤ 현장 스님의 이야기도 들었다.'))
