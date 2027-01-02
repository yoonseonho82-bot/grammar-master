# 원고를 모아 화면(out/index.html)과 인쇄용 교재(out/print_*.html)를 만든다
import re,os,json,html,shutil,sys
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(H);sys.path.insert(0,H)
from fig import F,table
import mathfig
import fig1,fig2,fig3,fig3h,fig4,fig4h,fig5,fig5h,fig6,fig7,fig6h,fig7h,fig8,fig9,fig8h,fig9h,fig11h,fig12h,fig10,fig12,fig13,fig14,fig15,fig16,fig17,fig13h,fig14h,fig18,fig19,fig15h,fig16h,fig20,fig21,fig17h,fig18h,fig22,fig23,fig19h,fig20h,fig24,fig25,fig21h,fig22h,fig26,fig27,figm
U={'s01':dict(sub='과학',no=1,t='물질의 고유한 성질',big='물질의 특성',pic=['saltsugar']),
's02':dict(sub='과학',no=2,t='밀도',big='물질의 특성',pic=[],art='layers'),
's03':dict(sub='과학',no=3,t='용해도',big='물질의 특성',pic=[],art='cola'),
's04':dict(sub='과학',no=4,t='끓는점과 녹는점',big='물질의 특성',pic=[],art='pressure'),
's05':dict(sub='과학',no=5,t='순물질과 혼합물',big='물질의 특성',pic=[],art='grains'),
's06':dict(sub='과학',no=6,t='밀도 차로 나누기',big='물질의 특성',pic=[],art='funnelq'),
's07':dict(sub='과학',no=7,t='용해도 차로 나누기',big='물질의 특성',pic=[],art='chroma'),
's08':dict(sub='과학',no=8,t='끓는점과 녹는점 차로 나누기',big='물질의 특성',pic=[],art='distillq'),
's09':dict(sub='과학',no=9,t='지구계와 지권의 층',big='암석과 지권',pic=[],art='five'),
's10':dict(sub='과학',no=10,t='광물',big='암석과 지권',pic=[],art='streak'),
'h01':dict(sub='역사',no=1,t='역사란 무엇일까',big='문명의 발생',pic=['kad1','kad2','togi','pyr']),
'h02':dict(sub='역사',no=2,t='선사 시대와 농업 혁명',big='문명의 발생',pic=['lascaux','biface','polax','togi']),
'h03':dict(sub='역사',no=3,t='네 곳의 첫 문명',big='문명의 발생',pic=['zig','simjang','dojang','sot']),
'h04':dict(sub='역사',no=4,t='아시리아와 페르시아',big='서아시아와 지중해 세계',pic=['gima','poro','gyeongbi','geumhwa'],art='kingroad'),
'h05':dict(sub='역사',no=5,t='그리스',big='서아시아와 지중해 세계',pic=['parth','dalligi','olppaemi','herodo']),
'h06':dict(sub='역사',no=6,t='알렉산드로스와 헬레니즘',big='서아시아와 지중해 세계',pic=[],art='route'),
'h07':dict(sub='역사',no=7,t='로마 공화정',big='서아시아와 지중해 세계',pic=[],art='repub'),
'h08':dict(sub='역사',no=8,t='로마 제국과 크리스트교',big='서아시아와 지중해 세계',pic=[],art='christ'),
'h09':dict(sub='역사',no=9,t='불교와 인도 왕조',big='인도와 중국',pic=[],art='roads'),
's11':dict(sub='과학',no=11,t='화성암',big='암석과 지권',pic=['hyun','an','yu','ban','seom','hwa']),
's12':dict(sub='과학',no=12,t='퇴적암과 변성암',big='암석과 지권',pic=[],art='change'),
's13':dict(sub='과학',no=13,t='암석의 순환',big='암석과 지권',pic=[],art='cycle'),
's14':dict(sub='과학',no=14,t='광합성의 과정',big='광합성',pic=[],art='photo'),
's15':dict(sub='과학',no=15,t='광합성이 잘 일어나는 조건',big='광합성',pic=[],art='three15'),
's16':dict(sub='과학',no=16,t='풍화와 토양',big='움직이는 땅',pic=[],art='soil4'),
's17':dict(sub='과학',no=17,t='움직이는 대륙',big='움직이는 땅',pic=[],art='fit'),
 's18':dict(sub='과학',no=18,t='화산, 지진과 판',big='움직이는 땅',pic=[],art='safe18'),
 's19':dict(sub='과학',no=19,t='빛의 반사',big='빛과 파동',pic=[],art='see19'),
 's20':dict(sub='과학',no=20,t='빛의 굴절',big='빛과 파동',pic=[],art='chop20'),
 's21':dict(sub='과학',no=21,t='거울의 상',big='빛과 파동',pic=[],art='three21'),
 's22':dict(sub='과학',no=22,t='렌즈의 상',big='빛과 파동',pic=[],art='magni22'),
 's23':dict(sub='과학',no=23,t='물체의 색',big='빛과 파동',pic=[],art='rgb23'),
 's24':dict(sub='과학',no=24,t='파동',big='빛과 파동',pic=[],art='rope24'),
 's25':dict(sub='과학',no=25,t='소리',big='빛과 파동',pic=[],art='loud25'),
 's26':dict(sub='과학',no=26,t='식물의 호흡',big='식물의 호흡과 양분',pic=[],art='day26'),
 's27':dict(sub='과학',no=27,t='광합성 산물의 저장과 이용',big='식물의 호흡과 양분',pic=[],art='use27'),
'h10':dict(sub='역사',no=10,t='제자백가',big='인도와 중국',pic=['dojeon','pojeon']),
'h11':dict(sub='역사',no=11,t='진과 한',big='인도와 중국',pic=[],art='unify'),
'h12':dict(sub='역사',no=12,t='위진 남북조',big='인도와 중국',pic=[],art='wjline'),
'h13':dict(sub='역사',no=13,t='수와 당',big='동아시아와 인도의 발전',pic=[],art='canal'),
'h14':dict(sub='역사',no=14,t='동아시아 문화권과 일본',big='동아시아와 인도의 발전',pic=[],art='eamap'),
 'h15':dict(sub='역사',no=15,t='굽타 왕조와 힌두교, 사산 왕조 페르시아',big='동아시아와 인도의 발전',pic=[],art='guptamap'),
 'h16':dict(sub='역사',no=16,t='이슬람교의 탄생',big='이슬람 세계',pic=[],art='empire'),
 'h17':dict(sub='역사',no=17,t='이슬람 세계의 확대',big='이슬람 세계',pic=[],art='islmap'),
 'h18':dict(sub='역사',no=18,t='게르만족과 프랑크 왕국',big='유럽 세계',pic=[],art='move18'),
 'h19':dict(sub='역사',no=19,t='봉건제와 교황',big='유럽 세계',pic=[],art='canossa19'),
 'h20':dict(sub='역사',no=20,t='비잔티움 제국',big='유럽 세계',pic=[],art='sophiaq'),
 'h21':dict(sub='역사',no=21,t='십자군 전쟁',big='유럽 세계',pic=[],art='seesaw21'),
 'h22':dict(sub='역사',no=22,t='르네상스',big='유럽 세계',pic=[],art='shift22'),
 'k01':dict(sub='국어',no=1,t='따져 보며 읽기: 타당성과 신뢰성',big='중간고사 범위',pic=[]),
 'k02':dict(sub='국어',no=2,t='광고와 홍보물 읽기',big='중간고사 범위',pic=[]),
 'k03':dict(sub='국어',no=3,t='청중을 고려한 발표와 말하기 불안',big='중간고사 범위',pic=[]),
 'k04':dict(sub='국어',no=4,t='피동 표현',big='중간고사 범위',pic=[]),
 'k05':dict(sub='국어',no=5,t='인용 표현',big='중간고사 범위',pic=[]),
 'k06':dict(sub='국어',no=6,t='시의 화자',big='기말고사 범위',pic=[]),
 'k07':dict(sub='국어',no=7,t='소설의 서술자와 시점',big='기말고사 범위',pic=[]),
 'k08':dict(sub='국어',no=8,t='설명 방법',big='기말고사 범위',pic=[]),
 'k09':dict(sub='국어',no=9,t='논증 방법',big='기말고사 범위',pic=[]),
 'k10':dict(sub='국어',no=10,t='설명하는 글 쓰기',big='기말고사 범위',pic=[]),
 'k11':dict(sub='국어',no=11,t='조건에 맞는 서술형 답 쓰기',big='기본기 더하기',pic=[]),
 'k12':dict(sub='국어',no=12,t='품사 다시 보기',big='기본기 더하기',pic=[]),
 'k13':dict(sub='국어',no=13,t='단어의 짜임',big='기본기 더하기',pic=[]),
 'k14':dict(sub='국어',no=14,t='문장 성분과 문장의 짜임',big='기본기 더하기',pic=[]),
 'k15':dict(sub='국어',no=15,t='한자어와 헷갈리는 말',big='기본기 더하기',pic=[]),
 'k16':dict(sub='국어',no=16,t='관용 표현과 속담',big='기본기 더하기',pic=[]),
 'k17':dict(sub='국어',no=17,t='요약하며 읽기',big='기본기 더하기',pic=[])}
# 수학 중2-1: 원고(book/mNN.html, q/mNN.txt)가 있는 단원만 넣는다. 수식 표시는 mathfig.py
MATH=[('중간고사 범위',['유리수와 소수','유한소수가 되는 분수','순환소수를 분수로','지수법칙','단항식의 곱셈과 나눗셈','다항식의 덧셈과 뺄셈','단항식과 다항식의 곱셈과 나눗셈','부등식과 그 성질','일차부등식 풀기','일차부등식의 활용']),
 ('기말고사 범위',['연립일차방정식과 그 해','가감법과 대입법','여러 가지 연립일차방정식','연립일차방정식의 활용','함수와 함숫값','일차함수와 그 그래프','기울기와 그래프의 성질','일차함수의 식 구하기와 활용','일차함수와 일차방정식','연립일차방정식의 해와 그래프']),
 ('기본기 더하기',['중1 복습: 유리수 계산과 일차방정식','개념원리 서술 쓰는 법'])]
_n=0
for _g,_L in MATH:
    for _t in _L:
        _n+=1;_u=f'm{_n:02d}'
        if os.path.exists(f'{R}/book/{_u}.html') and os.path.exists(f'{R}/q/{_u}.txt'):U[_u]=dict(sub='수학',no=_n,t=_t,big=_g,pic=[])
# 강의는 교재가 확정된 뒤에 만든다. 음성이 있는 단원만 강의 화면을 연다
LEC={u:L for u in U if(L:=[u+p for p in('','a','b') if os.path.exists(f'{R}/out/lec/{u}{p}.json')])} # 긴 단원은 1편(a), 2편(b)
KIND={0:'되짚기',1:'기본',2:'자주 나오는 유형',3:'함정',4:'서술형',5:'만점 도전',6:'7일 뒤 복습'}
def words():
    W={};bo=lambda s:re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    for l in open(f'{R}/words.txt',encoding='utf8'):
        if l[0]=='#' or not l.strip():continue
        n,*p=l.strip().split('|');row=[x.split(', ',2) for x in p if x[:2] not in('= ','~ ')];m=[x[2:] for x in p if x[:2]=='= '];t=[x[2:] for x in p if x[:2]=='~ ']
        assert n not in W,f'낱말이 겹침: {n}'
        assert len(m)==1 and all(len(x)==3 for x in row),l
        W[n]=f'<div class="word"><h4>{n}{" <small>"+"".join(x[0] for x in row)+"</small>" if row else ""}</h4>'+(('<div class="hz">'+''.join(f'<div><b>{a}</b><small>{b}</small><span>{c}</span></div>' for a,b,c in row)+'</div>') if row else '')+f'<p>{bo(m[0])}</p>'+''.join(f'<p class="also">{x}</p>' for x in t)+'</div>'
    return W
WORD=words()
fg=lambda n:f'<div class="fig f-{n}">{F[n]}</div>'
def book(u):
    s=open(f'{R}/book/{u}.html',encoding='utf8').read()
    def sub(tag,f):
        nonlocal s;s=re.sub(rf'<{tag}>(.*?)</{tag}>',lambda m:f(*m[1].split('|')),s,flags=re.S)
    if os.path.basename(u)[0]=='m':s=re.sub(r'<graph>(.*?)</graph>',lambda m:'<div class="fig f-mg">'+mathfig.graph(m[1])+'</div>',s);s=re.sub(r'<nline>(.*?)</nline>',lambda m:'<div class="fig f-mg">'+mathfig.nline(m[1])+'</div>',s);s=mathfig.mt(s)
    s=re.sub(r'<fig n="(\w+)"></fig>',lambda m:fg(m[1]),s);s=s.replace('<x></x>','<span class="no">틀린 말</span>')
    sub('ask',lambda a,b:f'<div class="ask"><h2>{a}</h2><p>{b}</p></div>')
    sub('word',lambda a:WORD[a])
    sub('ck',lambda a,b:f'<details class="ck"><summary><small>바로 확인</small>{a}</summary><p>{b}</p></details>')
    sub('say',lambda a,b:f'<details class="ck say"><summary><small>내 말로 설명하기</small>{a}</summary><p>{b}</p></details>')
    sub('fill',lambda a,b:f'<section class="fill"><h3>{a}</h3><p class="how">빈칸을 먼저 말하거나 써 보고, 눌러서 답을 확인하세요.</p>'+re.sub('<i>(.*?)</i>',r'<button class="bk" aria-label="빈칸, 누르면 답이 보임"><span>\1</span></button>',b)+'<p class="again">내일, 3일 뒤, 7일 뒤에 한 번씩 다시 채워 보세요.</p></section>')
    for t in('tip','trap','sum'):sub(t,lambda a,b,t=t:f'<section class="{t}"><h3>{a}</h3><div>{b}</div></section>')
    sub('note',lambda a,b=None:f'<section class="note"><h3>{a}</h3><div>{b}</div></section>' if b else f'<div class="note"><p>{a}</p></div>')
    assert not re.search(r'<(fig|x|ask|word|ck|say|fill|tip|trap|sum|note)>',s);return s
def mathq(Q): # 수학 문제: 수식을 화면용으로 바꾸고, 단답은 정확히 같은 꼴만 정답(앱의 q.m)
    mt=mathfig.mt
    for q in Q:
        q['m']=1
        for k in('q','x','e','w'):
            if k in q:q[k]=mt(q[k])
        for k in('c','p'):
            if k in q:q[k]=[mt(x) for x in q[k]]
        if 'r' in q:q['r']=[[a,mt(b),*z] for a,b,*z in q['r']]
        if q.get('t')=='es':q['a']=mt(q['a'])
        if q.get('t')=='sa':q['ad']=mt(q['ad']) if 'ad' in q else mathfig.ans(q['a'][0])
def quiz(u,d='q'):
    Q=[];kind=0;ref='';body='';inbox=0
    txt=open(f'{R}/{d}/{u}.txt',encoding='utf8').read()
    txt=re.sub(r'\{box\}(.*?)\{/box\}',lambda m:'{B}'+m[1].replace('\n','<br>'),txt,flags=re.S)
    for l in txt.split('\n'):
        l=l.strip()
        if not l:continue
        c,v=l[0],l[2:]
        if re.match(r'=\d ',l):kind=int(l[1]);continue
        if c=='#':ref=l[1:];continue
        if c=='?':
            n,v=re.match(r'\?(\d+) (.*)',l).groups();q=dict(id=int(n),k=kind,q=v,x='',ref=ref if kind else '');Q.append(q);continue  # 번호는 한 번 정하면 바꾸지 않고, 지운 번호는 다시 쓰지 않는다
        if c=='{':
            if l[:3]=='{T}':
                h,*r=[x.split('|') for x in l[3:].split('//')];q['x']+='<div class="fig f-mt">'+table(h,r)+'</div>'
            elif l[:3]=='{G ':q['x']+='<div class="fig f-mg">'+mathfig.graph(l[3:-1])+'</div>'
            elif l[:3]=='{N ':q['x']+='<div class="fig f-mg">'+mathfig.nline(l[3:-1])+'</div>'
            elif l[:3]=='{B}':
                b=l[3:];q['x']+='<div class="bx">'+''.join(f'<p>{p}</p>' for p in b.split('<br>'))+'</div>'
            else:q['x']+=fg(l[1:-1])
            continue
        if l[:3]=='OX ':q['t']='ox';q['a']=v.strip();continue
        if c in'-*':q['t']='mc';q.setdefault('c',[]).append(v);
        if c=='*':q['a']=len(q['c'])-1
        if c=='=':q['t']='sa';q['a']=v.split('|')
        if c=='~':q['t']='es';q['a']=v
        if c=='+':q.setdefault('p',[]).append(v)
        if c=='&':q['w']=v
        if c=='!':a,b=v.split(' ',1);q.setdefault('r',[]).append([[int(i)-1 for i in a.split(',')] if a[0].isdigit() else a,b])  # 까닭: '! 1,4 글'은 보기 번호, '! ㄱ 글'은 상자 속 말
        if c=='>':q['e']=v
        if c=='%':q['ad']=v  # 수학: 단답 정답을 화면에 보일 꼴
    assert len({q['id'] for q in Q})==len(Q),u
    if u[0]=='m':mathq(Q)
    for q in Q:
        assert q.get('e') and 'a' in q,q
        assert q['t']!='es' or q.get('w'),q
        if q['t']=='mc':
            assert len(q['c'])==5 and len(set(q['c']))==5,q
            if r:=q.get('r'): # 틀린 보기, 또는 상자 속 말이 하나도 빠지지 않아야 한다
                if isinstance(r[0][0],list):assert sorted(i for a,_ in r for i in a)==[i for i in range(5) if i!=q['a']],(u,q['id'])
                else:
                    L=[a for a,_ in r];assert L==(re.findall(r'(?:<p>|　)([ㄱ-ㅎ]|[가-힣]+)[.:] ',q['x']) or re.findall(r'<tr><t[dh][^>]*>([ㄱ-ㅎ])</t',q['x'])) and set(L)=={y for x in q['c'] for y in x.split(', ')},(u,q['id'],L);q['r']=[[a,b,int(a in q['c'][q['a']].split(', '))] for a,b in r]
            else:NOR.append((u,q['id']))
    return Q
NOR=[]
for u,m in U.items():
    m['q']=quiz(u);m['b']=book(u)
    if m.get('art'):m['artsvg']=re.search(r'<svg.*?</svg>',F[m['art']],re.S)[0]
# 모의시험: 원고는 mock/, 이름은 과목(s h), 시험(m 중간 f 기말), 회. 문제마다 '#s02 a5'로 이어진 단원을 적는다
MOCK={}
for a,sub in(('s','과학'),('h','역사'),('k','국어'),('m','수학')):
    for b,ex in(('m','중간고사'),('f','기말고사')):
        for n in(1,2):
            k=f'{a}{b}{n}'
            if not os.path.exists(f'{R}/mock/{k}.txt'):continue
            Q=quiz(k,'mock')
            for q in Q:q['u'],q['ref']=q['ref'].split();assert q['u'] in U and f'id="{q["ref"]}"' in U[q['u']]['b'],(k,q['id'])
            assert len(Q)==25 and sum(q['t']=='es' for q in Q)==3 and all(len(q['p'])==2 for q in Q if q['t']=='es'),k
            MOCK[k]=dict(sub=sub,ex=ex,n=n,lv='기본' if n==1 else '도전',q=Q,r={'s':((1,15),(16,27)),'h':((1,12),(13,22)),'k':((1,5),(6,10)),'m':((1,10),(11,20))}[a][b=='f'])
os.makedirs(R+'/out/lec',exist_ok=True)
lecfig={}
for u in LEC:U[u]['min']=str(round(sum(json.load(open(f'{R}/out/lec/{x}.json'))['d'] for x in LEC[u])/60))+'분'
for u in[x for L in LEC.values() for x in L]:
    for s in json.load(open(f'{R}/out/lec/{u}.json'))['s']:
        for i in s['i']:
            if i[0]=='f':lecfig[i[1]]=F[i[1]]
            if i[0]=='h':lecfig[i[1]]=WORD[i[1]]
D=json.dumps({'units':U,'fig':lecfig,'kind':KIND},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
css=open(H+'/style.css').read()
page=open(H+'/page.html').read().replace('/*CSS*/',css).replace('/*DATA*/','const DATA='+D+';').replace('/*JS*/',open(H+'/app.js').read())
open(R+'/out/index.html','w').write(page)
shutil.copytree(R+'/img',R+'/out/img',dirs_exist_ok=True)
N='①②③④⑤'
def oth(q): # 다른 보기의 까닭
    return '<ul class="oth">'+''.join('<li><i>'+(''.join(N[i] for i in a[0]) if isinstance(a[0],list) else a[0]+(' ○' if a[2] else ' ×'))+f'</i><span>{a[1]}</span></li>' for a in q['r'])+'</ul>' if q.get('r') else ''
def pr(u):
    m=U[u];n=0;A='';O=['','']
    for k in range(7):
        if not any(q['k']==k for q in m['q']):continue
        if k==6:O[1]+='</section><section class="pq first">'
        O[k>0]+=f'<h2>{"앞 단원 " if not k else ""}{KIND[k]}</h2>'+('<p class="sub">일주일 뒤에 풀어 보세요. 새로운 상황에서도 배운 것이 떠오르는지 봅니다.</p>' if k==6 else '')
        for q in[q for q in m['q'] if q['k']==k]:
            n+=1;w={'mc':'<ol>'+''.join(f'<li>{N[i]} {"" if c==N[i] else c}</li>' for i,c in enumerate(q.get('c',[])))+'</ol>','ox':'<p class="wr">( O , X )</p>','sa':'<p class="wr">답: ____________________</p>','es':'<div class="ln"></div>'*3}[q['t']]
            O[k>0]+=f'<div class="q"><p><b>{n}.</b> {q["q"]}</p>{q["x"]}{w}</div>'
            a=N[q['a']] if q['t']=='mc' else q['a'][0] if q['t']=='sa' else q['a']
            A+=f'<div class="q"><p><b>{n}. {a}</b></p>'+('<p class="pts">점수 받는 곳: '+' / '.join(q['p'])+f'<br>꼭 들어갈 말: {q["w"]}</p>' if q.get('p') else '')+f'<p>{q["e"]}</p>{oth(q)}</div>'
    ca=[]
    def ck(x):
        ca.append((x[2],x[3]));return f'<div class="ck{x[1] or ""}"><small>확인 {len(ca)}{" · 내 말로 설명하기" if x[1] else ""}</small><p>{x[2]}</p>'+'<div class="ln"></div>'*(2 if x[1] else 1)+'</div>'
    bk=re.sub(r'<details class="ck( say)?"><summary><small>.*?</small>(.*?)</summary><p>(.*?)</p></details>',ck,m['b'])
    fl=re.search(r'<section class="fill">.*?</section>',bk,re.S)[0];key=re.sub(r'<p class="(how|again)">.*?</p>|</?section[^>]*>|<h3>.*?</h3>','',re.sub(r'<button.*?><span>(.*?)</span></button>',r'<b class="ky">\1</b>',fl))
    bk=re.sub(r'<button.*?><span>(.*?)</span></button>','<span class="bk"></span>',bk).replace('빈칸을 먼저 말하거나 써 보고, 눌러서 답을 확인하세요','책을 보지 않고 빈칸을 채운 뒤, 다음 쪽의 답과 견주세요').replace('내일, 3일 뒤, 7일 뒤에 한 번씩 다시 채워 보세요.','다시 채운 날: □ 내일 □ 3일 뒤 □ 7일 뒤')
    sr=re.search(r'<section class="src">.*?</section>',bk,re.S);sr=sr[0] if sr else '';bk=bk.replace(sr,'') if sr else bk  # 인쇄본에서 한눈에 정리는 답 쪽으로, 사진 출처는 맨 끝으로
    sm=re.search(r'<section class="sum">.*?</section>',bk,re.S)[0];bk=bk.replace(sm,'')
    CA=sm+'<h1>본문 확인 답</h1><section class="pq ans">'+''.join(f'<div class="q"><p><b>확인 {i+1}.</b> {b}</p></div>' for i,(a,b) in enumerate(ca))+f'</section><h3 class="kh">책 덮고 채우기 답</h3><div class="key">{key}</div>'
    o=f'<header class="cover"><small>중2 {m["sub"]} {m["no"]}단원</small><h1>{m["t"]}</h1><p>{m["big"]}</p></header>{'<section class="pq">'+O[0]+'</section>' if O[0] else ''}<main class="book{' first' if O[0] else ''}">{bk}</main><section class="first cka">{CA}</section><section class="pq first"><h1>실전 문제</h1>{O[1]}</section>'
    return f'<!DOCTYPE html><html lang="ko"><meta charset="utf-8"><title>{m["t"]}</title><style>{FONT}{css}{open(H+"/print.css").read()}</style><body class="print {u} {u[0]}u">{o}<section class="pq first ans"><h1>정답과 해설</h1>{A}{sr}</section></body></html>'
def prm(k):
    m=MOCK[k];B=A=''
    for q in m['q']:
        n=q['id'];w='<ol>'+''.join(f'<li>{N[i]} {"" if c==N[i] else c}</li>' for i,c in enumerate(q['c']))+'</ol>' if q['t']=='mc' else '<div class="ln"></div>'*4
        if n==23:B+='<h2>서술형</h2>'
        B+=f'<div class="q"><p><b>{n}.</b> {q["q"]} <small class="pts">[4점]</small></p>{q["x"]}{w}</div>'
        A+=f'<div class="q"><p><b>{n}. {N[q["a"]] if q["t"]=="mc" else q["a"]}</b> <small class="pts">{m["sub"]} {U[q["u"]]["no"]}단원 {U[q["u"]]["t"]}</small></p>'+('<p class="pts">2점씩: '+' / '.join(q['p'])+f'<br>꼭 들어갈 말: {q["w"]}</p>' if q.get('p') else '')+f'<p>{q["e"]}</p>{oth(q)}</div>'
    key='<table class="cmp mk">'+''.join('<tr>'+''.join(f'<th>{i}</th><td>{N[m["q"][i-1]["a"]] if m["q"][i-1]["t"]=="mc" else "서술형"}</td>' for i in range(r,r+5))+'</tr>' for r in range(1,26,5))+'</table>'
    un={}
    for q in m['q']:un.setdefault(q['u'],[]).append(str(q['id']))
    un='<p class="mu">'+' · '.join(f'<b>{U[u]["no"]}단원</b> {", ".join(v)}번' for u,v in sorted(un.items()))+'</p>'
    h=f'<header class="cover"><small>중2 {m["sub"]} · {m["r"][0]}~{m["r"][1]}단원 · {m["lv"]}</small><h1>{m["ex"]} 모의시험 {m["n"]}회</h1><p>45분 · 100점</p></header><div class="nm"><span>이름</span><span>날짜</span><span>점수</span></div><p class="sub">선택형 22문제, 서술형 3문제입니다. 한 문제에 4점이고, 서술형은 점수 받는 곳마다 2점입니다.</p>'
    return f'<!DOCTYPE html><html lang="ko"><meta charset="utf-8"><title>{m["ex"]} 모의시험</title><style>{FONT}{css}{open(H+"/print.css").read()}</style><body class="print {k} {k[0]}u">{h}<section class="pq">{B}</section><section class="first"><h1 class="mh">정답</h1>{key}<h3 class="kh">틀린 문제가 있는 단원을 다시 보세요</h3>{un}</section><section class="pq ans">{A}</section></body></html>'
P='/tmp/claude-0/s/436651213635/scratchpad/npm/'
import glob
FONT=''
for n,d in(('Jua','jua'),('Gowun Dodum','gowun-dodum')):
    for f in glob.glob(f'{P}fontsource-{d}-6.0.1/**/index.css',recursive=True)[:1]:FONT+=re.sub(r'url\(\./',f'url(file://{os.path.dirname(f)}/',open(f).read())
for u in U:open(f'{R}/out/print_{u}.html','w').write(pr(u))
for k in MOCK:open(f'{R}/out/print_{k}.html','w').write(prm(k))
for u,m in [*U.items(),*MOCK.items()]:
    from collections import Counter
    print(u,len(m['q']),Counter(q['k'] for q in m['q']),'정답 자리',sorted(Counter(q['a']+1 for q in m['q'] if q['t']=='mc').items()))

x=Counter(u for u,_ in NOR);print('보기 까닭이 없는 객관식',len(NOR),dict(x))
