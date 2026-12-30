# 원고를 모아 화면(out/index.html)과 인쇄용 교재(out/print_*.html)를 만든다
import re,os,json,html,shutil,sys
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(H);sys.path.insert(0,H)
from fig import F
U={'s11':dict(sub='과학',no=11,t='화성암',big='암석과 지권',pic='hwa'),'h10':dict(sub='역사',no=10,t='제자백가',big='춘추 전국 시대',pic='')}
KIND={0:'되짚기',1:'기본',2:'자주 나오는 유형',3:'함정',4:'서술형',5:'만점 도전'}
def words():
    W={};bo=lambda s:re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    for l in open(f'{R}/words.txt',encoding='utf8'):
        if l[0]=='#' or not l.strip():continue
        n,*p=l.strip().split('|');row=[x.split(', ',2) for x in p if x[:2] not in('= ','~ ')];m=[x[2:] for x in p if x[:2]=='= '];t=[x[2:] for x in p if x[:2]=='~ ']
        assert len(m)==1 and all(len(x)==3 for x in row),l
        W[n]=f'<div class="word"><h4>{n}{" <small>"+"".join(x[0] for x in row)+"</small>" if row else ""}</h4>'+(('<div class="hz">'+''.join(f'<div><b>{a}</b><small>{b}</small><span>{c}</span></div>' for a,b,c in row)+'</div>') if row else '')+f'<p>{bo(m[0])}</p>'+''.join(f'<p class="also">{x}</p>' for x in t)+'</div>'
    return W
WORD=words()
fg=lambda n:f'<div class="fig f-{n}">{F[n]}</div>'
def book(u):
    s=open(f'{R}/book/{u}.html',encoding='utf8').read()
    def sub(tag,f):
        nonlocal s;s=re.sub(rf'<{tag}>(.*?)</{tag}>',lambda m:f(*m[1].split('|')),s,flags=re.S)
    s=re.sub(r'<fig n="(\w+)"></fig>',lambda m:fg(m[1]),s);s=s.replace('<x></x>','<span class="no">틀린 말</span>')
    sub('ask',lambda a,b:f'<div class="ask"><h2>{a}</h2><p>{b}</p></div>')
    sub('word',lambda a:WORD[a])
    sub('ck',lambda a,b:f'<details class="ck"><summary><small>바로 확인</small>{a}</summary><p>{b}</p></details>')
    for t in('tip','trap','sum'):sub(t,lambda a,b,t=t:f'<section class="{t}"><h3>{a}</h3><div>{b}</div></section>')
    sub('note',lambda a,b=None:f'<section class="note"><h3>{a}</h3><div>{b}</div></section>' if b else f'<div class="note"><p>{a}</p></div>')
    assert not re.search(r'<(fig|x|ask|word|ck|tip|trap|sum|note)>',s);return s
def quiz(u):
    Q=[];kind=0;ref='';body='';inbox=0
    txt=open(f'{R}/q/{u}.txt',encoding='utf8').read()
    txt=re.sub(r'\{box\}(.*?)\{/box\}',lambda m:'{B}'+m[1].replace('\n','<br>'),txt,flags=re.S)
    for l in txt.split('\n'):
        l=l.strip()
        if not l:continue
        c,v=l[0],l[2:]
        if re.match(r'=\d ',l):kind=int(l[1]);continue
        if c=='#':ref=l[1:];continue
        if c=='?':q=dict(k=kind,q=v,x='',ref=ref if kind else '');Q.append(q);continue
        if c=='{':
            if l[:3]=='{B}':
                b=l[3:];q['x']+='<div class="bx">'+''.join(f'<p>{p}</p>' for p in b.split('<br>'))+'</div>'
            else:q['x']+=fg(l[1:-1])
            continue
        if l[:3]=='OX ':q['t']='ox';q['a']=v.strip();continue
        if c in'-*':q['t']='mc';q.setdefault('c',[]).append(v);
        if c=='*':q['a']=len(q['c'])-1
        if c=='=':q['t']='sa';q['a']=v.split('|')
        if c=='~':q['t']='es';q['a']=v
        if c=='+':q.setdefault('p',[]).append(v)
        if c=='>':q['e']=v
    for q in Q:
        assert q.get('e') and 'a' in q,q
        if q['t']=='mc':assert len(q['c'])==5 and len(set(q['c']))==5,q
    return Q
for u,m in U.items():m['q']=quiz(u);m['b']=book(u)
os.makedirs(R+'/out/lec',exist_ok=True)
lecfig={}
for u in U:U[u]['min']=str(round(json.load(open(f'{R}/out/lec/{u}.json'))['d']/60))+'분'
for u in U:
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
def pr(u):
    m=U[u];n=0;A='';O=['','']
    for k in range(6):
        O[k>0]+=f'<h2>{"앞 단원 " if not k else ""}{KIND[k]}</h2>'
        for q in[q for q in m['q'] if q['k']==k]:
            n+=1;w={'mc':'<ol>'+''.join(f'<li>{N[i]} {c}</li>' for i,c in enumerate(q.get('c',[])))+'</ol>','ox':'<p class="wr">( O , X )</p>','sa':'<p class="wr">답: ____________________</p>','es':'<div class="ln"></div>'*3}[q['t']]
            O[k>0]+=f'<div class="q"><p><b>{n}.</b> {q["q"]}</p>{q["x"]}{w}</div>'
            a=N[q['a']] if q['t']=='mc' else q['a'][0] if q['t']=='sa' else q['a']
            A+=f'<div class="q"><p><b>{n}. {a}</b></p>'+('<p class="pts">점수 받는 곳: '+' / '.join(q['p'])+'</p>' if q.get('p') else '')+f'<p>{q["e"]}</p></div>'
    o=f'<header class="cover"><small>중2 {m["sub"]} {m["no"]}단원</small><h1>{m["t"]}</h1><p>{m["big"]}</p></header><section class="pq">{O[0]}</section><main class="book first">{m["b"].replace("<details","<details open")}</main><section class="pq first"><h1>실전 문제</h1>{O[1]}</section>'
    return f'<!DOCTYPE html><html lang="ko"><meta charset="utf-8"><title>{m["t"]}</title><style>{FONT}{css}{open(H+"/print.css").read()}</style><body class="print {u}">{o}<section class="pq first ans"><h1>정답과 해설</h1>{A}</section></body></html>'
P='/tmp/claude-0/s/436651213635/scratchpad/npm/'
import glob
FONT=''
for n,d in(('Jua','jua'),('Gowun Dodum','gowun-dodum')):
    for f in glob.glob(f'{P}fontsource-{d}-6.0.1/**/index.css',recursive=True)[:1]:FONT+=re.sub(r'url\(\./',f'url(file://{os.path.dirname(f)}/',open(f).read())
for u in U:open(f'{R}/out/print_{u}.html','w').write(pr(u))
for u,m in U.items():
    from collections import Counter
    print(u,len(m['q']),Counter(q['k'] for q in m['q']),'정답 자리',sorted(Counter(q['a']+1 for q in m['q'] if q['t']=='mc').items()))
