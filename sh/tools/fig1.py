# 1단원의 그림과 나중에 보탠 사진
from fig import F,svg,t,table,big,N,IMG
INK='#26304a';OR='#c94a17';GR='#1c6a59'
def box(x,y,w,h,c,s,z=16,f=INK,r=12,k=''):
    n=len(s);y0=y+h/2-(n-1)*z*.7+z*.35
    return f'<g{k}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'+''.join(t(x+w/2,round(y0+i*z*1.4,1),l,z,f,'middle') for i,l in enumerate(s))+'</g>'
def objmat():
    b='<rect width="400" height="232" rx="16" fill="#fdf8f4"/>'
    for i,(x,nm,c,s) in enumerate(((74,'유리','#d8eefa','#7fb2cc'),(200,'종이','#f3dfc4','#c39a63'),(326,'금속','#c9ced8','#7f8797'))):
        b+=f'<path d="M{x-34} 50H{x+34}L{x+25} 132H{x-25}Z" fill="{c}" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>'
        if i==0:b+=f'<path d="M{x-20} 62L{x-14} 118" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        if i==1:b+=f'<path d="M{x-31} 74H{x+31}L{x+28} 102H{x-28}Z" fill="{OR}" opacity=".75"/>'
        if i==2:b+=f'<path d="M{x+33} 64q24 4 20 26t-26 18" fill="none" stroke="{s}" stroke-width="6"/><path d="M{x-18} 62L{x-13} 120" stroke="#eef1f5" stroke-width="7" stroke-linecap="round"/>'
        b+=box(x-44,172,88,38,'#ffe3d3',[nm],19,OR)
    b+=t(200,30,'물체: 모두 컵',19,INK,'middle')+t(200,160,'물질(재료)은 저마다 달라요',16,'#5b6479','middle')
    return svg(400,232,b,'유리컵, 종이컵, 금속 컵. 물체는 모두 컵이지만 물질은 유리, 종이, 금속으로 다르다')
def cupbucket():
    b='<rect width="400" height="206" rx="16" fill="#eef7fd"/>'
    b+='<path d="M72 96H122L116 162H78Z" fill="#fff" stroke="#7c93a8" stroke-width="3"/><path d="M74 112H120L115.500 159H78.500Z" fill="#6fbcec"/>'
    b+='<path d="M226 40H350L334 162H242Z" fill="#f6f8fa" stroke="#7c93a8" stroke-width="3.500"/><path d="M230 62H346L333 159H243Z" fill="#6fbcec"/><path d="M226 40Q288 -14 350 40" fill="none" stroke="#7c93a8" stroke-width="4"/>'
    b+=t(97,190,'한 컵, 200 cm³',16,INK,'middle')+t(288,190,'한 양동이, 10000 cm³',16,INK,'middle')
    T=table(['','한 컵','한 양동이'],[['질량','약 200 g','약 10000 g'],['부피','200 cm³','10000 cm³'],['<span class="same">끓는점</span>','약 100 ℃','약 100 ℃'],['<span class="same">밀도</span>','약 1 g/cm³','약 1 g/cm³']]).replace('<tr><th><span class="same">','<tr class="hl"><th><span>')
    return svg(400,206,b,'물 한 컵과 물 한 양동이')+T+'<p class="cap">위의 둘은 양에 따라 달라지고, 색칠한 둘은 그대로입니다. 밀도는 1 cm³의 질량이에요.</p>'
def yesno():
    a=lambda c,h,s,L:f'<div class="yn" style="--k:{c}"><b>{h}</b><small>{s}</small>'+''.join(f'<p>{x}</p>' for x in L)+'</div>'
    return '<div class="four">'+a('#137a4b','특성이에요','물질을 구별할 수 있다',['색, 냄새, 맛, 촉감,<br>결정 모양','밀도, 용해도','녹는점, 어는점,<br>끓는점'])+a('#c22f2f','특성이 아니에요','이것만으로는 구별할 수 없다',['질량, 부피','길이, 넓이','온도'])+'</div>'
def metal():return table(['금속','밀도(g/cm³)','녹는점(℃)'],[['(가)','2.7','660'],['(나)','7.9','1538'],['(다)','10.5','962']])
def unk():return table(['조각','색','질량(g)','부피(cm³)'],[['A','은색','27','10'],['B','은색','54','20'],['C','은색','79','10'],['D','붉은색','90','10']])
def liquid():return table(['','P','Q'],[['색','투명','투명'],['부피','50 mL','50 mL'],['온도','20 ℃','20 ℃'],['끓는점(1기압)','100 ℃','78 ℃']])
def ph(n,alt,c,pos=''):return f'<figure><img src="{IMG}{n}.webp" alt="{alt}"{pos}><figcaption>{c}</figcaption></figure>'
def saltsugar():return big('saltsugar','<span class="lb" style="left:20%;top:88%">소금</span><span class="lb" style="left:80%;top:88%">설탕</span>','현미경으로 본 실제 사진입니다. 알갱이의 크기는 제품마다 달라서 크기만으로는 가려낼 수 없어요.','왼쪽은 소금, 오른쪽은 설탕 알갱이를 현미경으로 본 사진')
def twohis():
    import random
    R=random.Random(5);b='<defs><marker id="mk1" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.500" markerHeight="4.500" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6b7590"/></marker></defs><rect width="400" height="246" rx="16" fill="#f1f8f5"/>'
    P=[(28+i%5*28,62+i//5*27) for i in range(20)];pick={3,6,12,14,17}
    for i,(x,y) in enumerate(P):b+=f'<circle cx="{x}" cy="{y}" r="9" fill="{"#e8a33d" if i in pick else "#b9c6d2"}"/>'
    b+=t(84,36,'있었던 모든 일',17,INK,'middle')+'<path d="M172 102H226" stroke="#6b7590" stroke-width="4" marker-end="url(#mk1)"/>'+t(198,86,'고르고',15,GR,'middle')+t(198,128,'풀이하고',15,GR,'middle')
    b+='<path d="M246 52Q280 40 314 54Q348 40 382 52V150Q348 138 314 152Q280 138 246 150Z" fill="#fff" stroke="#8a99ad" stroke-width="2.500"/><path d="M314 54V152" stroke="#8a99ad" stroke-width="2"/>'
    for i in range(5):
        x=262 if i<3 else 330;y=72+(i%3)*24;b+=f'<circle cx="{x}" cy="{y}" r="7" fill="#e8a33d"/><path d="M{x+13} {y}H{x+36}" stroke="#aab4c3" stroke-width="4" stroke-linecap="round"/>'
    b+=t(314,36,'역사가가 쓴 책',17,INK,'middle')
    b+=box(10,176,150,58,'#dfe6ee',['사실로서의 역사','객관적'],16)+box(240,176,150,58,'#bfe3d7',['기록으로서의 역사','주관적'],16)
    return svg(400,246,b,'있었던 모든 일 가운데 역사가가 몇 가지를 골라 풀이해 책으로 쓰는 그림')
def kcard(q=0):
    A=('이집트의 기록','#b8651b','왕이 홀로 적진에 뛰어들어 셀 수 없이 많은 적을 물리쳤다. 왕의 <u>큰 승리</u>였다.','신전 벽에 새김')
    B=('히타이트의 기록','#2a6fdb','이집트 왕은 <u>패하여 물러났다</u>. 우리 왕이 이겼다.','점토판에 새김')
    c=lambda x,n:f'<div style="--k:{x[1]}"><b>{n+" " if q else ""}{x[0]}</b><small>{x[3]}</small><p>“{x[2] if not q else x[2].replace("<u>","").replace("</u>","")}”</p></div>'
    return f'<div class="four one">{c(A,"(가)")}{c(B,"(나)")}</div><p class="cap">옛 기록의 뜻을 쉽게 풀어 쓴 것입니다.</p>'
def kadesh():return '<div class="pair">'+ph('kad1','아부심벨 신전 벽의 전차를 탄 왕 새김','이집트 신전 벽의 새김')+ph('kad2','쐐기 모양 글자로 적힌 평화 조약 점토판','히타이트의 평화 조약 점토판')+'</div><div style="height:10px"></div>'+kcard()
def sources():return '<div class="tri">'+ph('togi','신석기 시대 토기 사진','<i>유물</i> 토기')+ph('pyr','피라미드 사진','<i>유적</i> 피라미드')+ph('kad2','글자가 빽빽이 새겨진 점토판 사진','<i>기록</i> 점토판')+'</div>'+'<p class="cap">피라미드 사진: Nina Aldin Thune</p>'
def steps():
    b='<defs><marker id="mk2" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6b7590"/></marker></defs>'
    L=[('물음','무엇이 궁금한가'),('사료 모으기','유물, 유적, 기록'),('사료 비판','믿을 만한가'),('풀이해 쓰기','근거를 들어')]
    for i,(a,c) in enumerate(L):
        x=2+(i%2)*206;y=4+(i//2)*94
        b+=f'<rect x="{x}" y="{y}" width="190" height="66" rx="13" fill="{["#dfe6ee","#fff0c2","#ffd9cc","#bfe3d7"][i]}"/><circle cx="{x+24}" cy="{y+33}" r="14" fill="{GR}"/>'+t(x+24,y+39,str(i+1),17,'#fff','middle')+t(x+46,y+29,a,18)+t(x+46,y+51,c,15,'#47516a')
    b+='<path d="M193 37H204" stroke="#6b7590" stroke-width="3.500" marker-end="url(#mk2)"/><path d="M300 72V84H100V92" fill="none" stroke="#6b7590" stroke-width="3.500" marker-end="url(#mk2)"/><path d="M193 131H204" stroke="#6b7590" stroke-width="3.500" marker-end="url(#mk2)"/>'
    return svg(400,168,b,'역사 탐구의 차례: 물음, 사료 모으기, 사료 비판, 풀이해 쓰기')
def era():
    b='<rect width="400" height="196" rx="16" fill="#f1f8f5"/><path d="M12 86H200V112H12Z" fill="#c9d3de"/><path d="M200 86H378l12 13-12 13H200Z" fill="#8fcfba"/>'
    b+=t(100,105,'기원전 (B.C.)',17,INK,'middle')+t(292,105,'기원후 (A.D.)',17,INK,'middle')
    for x,s,u in((44,'기원전 770년',1),(118,'기원전 221년',0),(278,'313년',1),(344,'1453년',0)):
        b+=f'<path d="M{x} {68 if u else 112}V{86 if u else 130}" stroke="{INK}" stroke-width="2.500"/>'+t(max(x,56),60 if u else 148,s,15.5,INK,'middle')
    b+=f'<path d="M200 44V124" stroke="{OR}" stroke-width="3"/>'+t(200,36,'기준 (0년은 없음)',16,OR,'middle')+t(12,180,'← 숫자가 클수록 옛날',15.500,GR)+t(388,180,'숫자가 클수록 나중 →',15.500,GR,'end')
    return svg(400,196,b,'기원전은 숫자가 클수록 옛날이고 기원후는 숫자가 클수록 나중임을 나타낸 연표')
def money():return '<div class="pair">'+ph('dojeon','칼 모양으로 생긴 옛 돈 사진','칼 모양 돈(도전)')+ph('pojeon','다리가 둘 달린 농기구 모양의 옛 돈 사진','농기구 모양 돈(포전)')+'</div>'
def jusang():return big('jusang','','용암이 식으며 기둥 모양으로 갈라진 절벽의 실제 사진입니다.','돌기둥이 늘어선 주상 절리 절벽 사진')
F.update(objmat=objmat(),cupbucket=cupbucket(),yesno=yesno(),metal=metal(),unk=unk(),liquid=liquid(),saltsugar=saltsugar(),twohis=twohis(),kadesh=kadesh(),kq=kcard(1),sources=sources(),steps=steps(),era=era(),money=money(),jusang=jusang())
