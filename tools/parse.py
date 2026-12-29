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
            if x: x['l']=lv; u['qs'].append(x)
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
            if x: x['u']=int(m[1]); d['qs'].append(x)
        else: errs.append(f'{w}: {l[:40]}')
    return d
if __name__=='__main__':
    # 문제 묶음: 1~60은 src/uNN.txt의 30문항(본문은 옛 원고라 쓰지 않는다) + src/book의 =4, 61부터는 모두 src/book
    sys.path.insert(0,R+'tools');sys.modules['parse']=sys.modules['__main__'];from bparse import book;from cur import load
    U=[parse(f) for f in sorted(glob.glob(R+'src/u*.txt'))];K=book();assert len(K)==72
    for u in U: u['qs']=[x for x in u['qs'] if x['l']<4]
    for c in load()[1]:
        m=c['m'][-1];x=K[c['n']]['qs']
        if m<=60: U[m-1]['qs']+=x
        else: U.append(dict(n=m,title=c['title'],goal=K[c['n']]['goal'],qs=x))
    U.sort(key=lambda u:u['n'])
    B=[{'n':n,**{k:u[k] for k in('title','goal','body')}} for n,u in book().items()]
    seen=collections.defaultdict(list)
    for u in U:
        c=collections.Counter(x['l'] for x in u['qs'])
        if any(c[i]!=10 for i in (1,2,3)) or c[4]>10: errs.append(f"{u['n']}단원 문항 수 {dict(c)}")
        for i,x in enumerate(u['qs'],1): seen[(x['q'],str(sorted(x.get('o',x['a']))))].append((u['n'],i))
    for k,v in seen.items():
        if len(v)>1: errs.append(f'중복 {v} {k[0][:50]}')
    X=[exam(f) for f in sorted(glob.glob(R+'src/e*.txt'))]
    for d in X:
        if len(d['qs'])!=(34 if d['id']=='m2' else 30): errs.append(f"{d['title']} 문항 {len(d['qs'])}")
        for i,x in enumerate(d['qs'],1):
            k=(x['q'],str(sorted(x.get('o',x['a']))))
            if k in seen: errs.append(f"중복 {d['id']}-{i} {seen[k]}")
            seen[k].append((d['id'],i))
    json.dump(X,open(R+'build/exams.json','w'),ensure_ascii=False)
    for u in U: u.pop('body',0)
    json.dump(B,open(R+'build/book.json','w'),ensure_ascii=False)
    json.dump(U,open(R+'build/units.json','w'),ensure_ascii=False)
    print(len(B),'단원 본문,',len(U),'묶음',sum(len(u['qs']) for u in U),'문항 + 시험',sum(len(d['qs']) for d in X)); print('\n'.join(errs) or '오류 없음')
