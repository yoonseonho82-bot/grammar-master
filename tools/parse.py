import re,json,glob,sys,random,collections
R='/home/user/grammar-master/'
errs=[]
def q(line,where):
    t=line[1]; parts=[p.strip() for p in line[2:].split(' :: ')]
    if len(parts)!=3: errs.append(f'{where}: 필드 {len(parts)}개: {line[:70]}'); return None
    p,a,e=parts; p=p.replace('\\n','\n')
    if t in 'cC':
        o=[x.strip() for x in a.split(' | ')]
        if t=='c':
            k=o[0]
            if all(x[0] in '①②③④⑤⑥' for x in o) and all(len(x)==1 for x in o): o.sort()
            elif all(re.match(r'\([A-E]\)$',x) for x in o): o.sort()
            else: random.Random(p+k).shuffle(o)
            ans=o.index(k)
        else:
            s=[i for i,x in enumerate(o) if x.startswith('*')]
            if len(s)!=1: errs.append(f'{where}: * 개수: {line[:70]}'); return None
            ans=s[0]; o[ans]=o[ans][1:].strip()
        if len(o)<2 or len(set(o))!=len(o): errs.append(f'{where}: 보기 오류: {line[:70]}')
        return dict(t='c',q=p,o=o,a=ans,e=e)
    if t in 'wo':
        A=[x.strip() for x in a.split(' / ')]
        d=dict(t=t,q=p,a=A,e=e)
        if t=='o':
            w=re.sub(r'[.?!]$','',A[0]).split()
            if len(w)<3: errs.append(f'{where}: 배열 짧음: {line[:70]}')
            for b in A[1:]:
                n=lambda s:sorted(re.sub(r'[.?!,]','',s).lower().split())
                if n(b)!=n(A[0]): errs.append(f'{where}: 배열 대안의 단어가 다름: {b}')
            if not re.match(r"(I|I'\w+|[A-Z][a-z]+)$",w[0]) or w[0] not in KEEP: w[0]=w[0][0].lower()+w[0][1:]
            o=w[:]; r=random.Random(p)
            for _ in range(9):
                r.shuffle(o)
                if o!=w: break
            d['w']=o
        return d
    errs.append(f'{where}: 유형 {t}')
KEEP={'I',"I'm","I've","I'd","I'll",'Tom','Jane','Minsu','Sora','Mr.','Ms.','Mina','Jinho','Korean','Seoul','Korea','English','Jiho','Yuna','Mike','Amy','Kate','Ben','Emma','Dad','Mom','Suji','Sam','Anna','Paul','Lisa','David','Mary','Hana'}
KO='[가-힣]'
def split(t):
    """물음과 영어 문장을 다른 줄로 나눈다. 물음 바로 뒤 괄호(조건)는 물음 줄에 두고, 괄호만 있으면 나누지 않는다"""
    a,*z=t.split('\n',1)
    m=re.match(r"(.*?[가-힣)\]'’][?.](?: \((?![^()]* / [^()]* / )[^()]*\))?) (?=(?:['‘\"“]*(?:\d{4}|\[?[A-Za-z]|_{3})|[ⓐ<]|\[보기|\([^()]* / |['‘][^'’]*[가-힣]))(.+)$",a)
    if m and re.search(KO,m[1][-14:]+m[1]) and re.search(r"[A-Za-z]|^['‘]",m[2]):
        b=m[2];k=re.match(r"(['‘][^'’]*[가-힣][^'’]*['’])\s+(?=[A-Z_(\[])(.+)$",b);a=m[1]+'\n'+(k[1]+'\n'+k[2] if k else b)
    t='\n'.join([a,*z])
    return re.sub(r' (?=[B-D]: )','\n',t) if re.search(r'^A: ',t,re.M) else t
def parse(f):
    u=dict(body=[],qs=[]); lv=0
    for n,l in enumerate(open(f,encoding='utf8'),1):
        l=l.rstrip('\n').strip(); w=f'{f.split("/")[-1]}:{n}'
        if not l: continue
        if l[:2]=='#U': a=l[2:].split('|'); u.update(n=int(a[0]),title=a[1].strip(),part=int(a[2]))
        elif l[:2]=='#G': u['goal']=l[2:].strip()
        elif re.match(r'=\d$',l): lv=int(l[1])
        elif l[0]=='@':
            x=q(l,w)
            if x: x['l']=lv; x['q']=split(x['q']); u['qs'].append(x)
        elif lv: errs.append(f'{w}: 알 수 없는 줄 {l[:50]}')
        elif l[:3]=='## ': u['body'].append(['h',l[3:]])
        elif l[:2]=='- ': u['body'].append(['b',l[2:]])
        elif l[:2]=='* ':
            i=l.find(' = ')
            if i<0: errs.append(f'{w}: 예문 해석 없음'); continue
            u['body'].append(['x',l[2:i].strip(),l[i+3:].strip()])
        elif l[0]=='|':
            r=[c.strip() for c in l[1:-1].split('|')]
            if u['body'] and u['body'][-1][0]=='t':
                if len(u['body'][-1][1][0])!=len(r): errs.append(f'{w}: 표 열 수')
                u['body'][-1][1].append(r)
            else: u['body'].append(['t',[r]])
        elif l[:2]=='! ': u['body'].append(['n',l[2:]])
        elif l[:2]=='& ': u['body'].append(['m',l[2:]])
        elif l[:2]=='? ':
            m=re.match(r'\? (.+?) >> (.+?) :: (.+)$',l)
            if not m: errs.append(f'{w}: 바로 확인 형식'); continue
            u['body'].append(['c',*m.groups()])
        elif l[0]=='%': a,b=l[1:].split('|',1);u['body'].append(['i',a.strip(),b.strip()]);assert __import__('os').path.exists(R+f'src/art/{a.strip()}.svg'),a
        elif l[:2]=='/ ':
            e,k,f=re.split(r' = ',l[2:],maxsplit=2);e,k=[[y.strip() for y in x.split(' / ')] for x in(e,k)]
            if len(e)!=len(k): errs.append(f'{w}: 끊어 읽기 칸 수')
            u['body'].append(['r',e,k,f.strip()])
        elif l[:2]=='~ ': u['body'].append(['s',l[2:]])
        else: u['body'].append(['p',l])
    return u
def whys(qs,key):
    """src/why/key.txt: 틀린 보기마다 아닌 까닭. '@문제 번호' 아래에 '- 보기 | 보기 :: 까닭'. 파일이 있으면 빠진 보기가 하나도 없어야 한다"""
    p=R+f'src/why/{key}.txt'
    if not __import__('os').path.exists(p): return
    W={}; n=0
    for l in open(p,encoding='utf8').read().strip().split('\n'):
        if l[0]=='@': n=int(l[1:]); W[n]={}; continue
        a,b=l[2:].split(' :: ')
        for x in a.split(' | '): W[n][x]=b
        if not re.search(r'[다요]\.$',b): errs.append(f'까닭 {key}-{n}: 끝맺음 {b[-15:]}')
    for i,x in enumerate(qs,1):
        if x['t']!='c': continue
        w=W.pop(i,{}); need=[o for k,o in enumerate(x['o']) if k!=x['a']]
        if set(w)!=set(need): errs.append(f'까닭 {key}-{i}: 빠짐 {set(need)-set(w)} 남음 {set(w)-set(need)}')
        x['x']=[w.get(o,'') for o in x['o']]
    if W: errs.append(f'까닭 {key}: 없는 문제 {list(W)}')
def exam(f):
    d={}
    for n,l in enumerate(open(f,encoding='utf8'),1):
        l=l.strip(); w=f'{f.split("/")[-1]}:{n}'
        if not l: continue
        if l[:2]=='#E': a=l[2:].split('|'); d=dict(id=a[0].strip(),title=a[1].strip(),desc=a[2].strip(),min=int(a[3]),qs=[])
        elif l[0]=='@':
            m=re.search(r'\s#(\d+)$',l)
            if not m: errs.append(f'{w}: 단원 태그 없음'); continue
            x=q(l[:m.start()],w)
            if x: x['q']=split(x['q']); x['u']=int(m[1]); d['qs'].append(x)
        else: errs.append(f'{w}: {l[:40]}')
    whys(d['qs'],f.split('/')[-1][:-4])
    return d
if __name__=='__main__':
    # 72단원의 본문과 문제 35개는 src/book/NN.txt, 시험은 src/e0~e5.txt. 시험 문항 끝의 #N은 그것을 배우는 단원 번호
    sys.path.insert(0,R+'tools');sys.modules['parse']=sys.modules['__main__'];from bparse import book
    K=book();assert len(K)==72;U=[dict(n=n,title=u['title'],goal=u['goal'],qs=u['qs']) for n,u in K.items()]
    B=[{'n':n,**{k:u[k] for k in('title','goal','body')}} for n,u in K.items()]
    seen=collections.defaultdict(list)
    for u in U:
        for i,x in enumerate(u['qs'],1): seen[(x['q'],str(sorted(x.get('o',x['a']))))].append((u['n'],i))
    for k,v in seen.items():
        if len(v)>1: errs.append(f'중복 {v} {k[0][:50]}')
    X=[exam(f) for f in sorted(glob.glob(R+'src/e*.txt'))]
    for d in X:
        if len(d['qs'])!=30: errs.append(f"{d['title']} 문항 {len(d['qs'])}")
        for i,x in enumerate(d['qs'],1):
            k=(x['q'],str(sorted(x.get('o',x['a']))))
            if k in seen: errs.append(f"중복 {d['id']}-{i} {seen[k]}")
            seen[k].append((d['id'],i))
    json.dump(X,open(R+'build/exams.json','w'),ensure_ascii=False)
    json.dump(B,open(R+'build/book.json','w'),ensure_ascii=False)
    json.dump(U,open(R+'build/units.json','w'),ensure_ascii=False)
    print(len(B),'단원,',sum(len(u['qs']) for u in U),'문항 + 시험',sum(len(d['qs']) for d in X)); print('\n'.join(errs) or '오류 없음')
