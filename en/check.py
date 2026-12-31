"""책에 찍힌 정답 번호의 보기가 원고의 정답과 같은지 모두 대조한다: python3 en/check.py 폴더"""
import sys,re,html,glob
sys.path[:0]=['tools'];import bparse,parse
d=sys.argv[1];B=bparse.book();X=[parse.exam(p) for p in sorted(glob.glob('src/e*.txt'))]
cl=lambda s:re.sub(r'\s+|_','',html.unescape(re.sub(r'<[^>]+>','',s)));raw=lambda s:re.sub(r'[\[\]*_\s]','',s)
def arts(f):
    h=open(f'{d}/{f}.html').read();return {m[1]:m[2] for m in re.finditer(r'<article style="page:(\w+)"[^>]*>(.*?)</article>',h,re.S)}
H,A=arts('본책'),arts('정답과해설');t=w=bad=0
assert H,'책에서 단원을 찾지 못함'
for k,h in H.items():
    if k=='ap':continue
    qs=B[int(k[1:])]['qs'] if k[0]=='u' else X[int(k[1:])]['qs']
    Q=re.split(r'<div class="q"><b class="qn">\d+</b>',h)[1:];L=re.findall(r'<li><b>(\d+)</b><span><em[^>]*>(.*?)</em>',A[k].split('<h2>문제</h2>')[-1])
    assert len(Q)==len(L)==len(qs),(k,len(Q),len(L),len(qs))
    for q,x,(i,a) in zip(qs,Q,L):
        if q['t']!='c':
            w+=1
            if cl(a)!=raw(' / '.join(q['a'])):bad+=1;print(k,i,a,q['a'])
            continue
        t+=1;ok=q['o'][q['a'] if isinstance(q.get('a'),int) else 0];op=re.findall(r'<li><i>.</i>(.*?)</li>',x)
        g=op['①②③④⑤'.index(a)] if op else a
        if cl(g)!=raw(ok):bad+=1;print(k,i,a,g,ok)
# 해설책의 '다른 보기' 까닭이 그 번호의 보기와 맞는지
wx=wb=0;ku=lambda s:re.sub(r'<u class="bl"></u>|[*_\s]','',s.replace('<u>','[').replace('</u>',']') if '<u>' in s else s) # 밑줄 자리까지 견준다
key=lambda s:re.sub(r'<[^>]+>','',html.unescape(ku(s)))
for k,h in H.items():
    if k=='ap':continue
    qs=B[int(k[1:])]['qs'] if k[0]=='u' else X[int(k[1:])]['qs']
    Q=re.split(r'<div class="q"><b class="qn">\d+</b>',h)[1:];L=re.findall(r'<li><b>\d+</b>(.*?)</li>',A[k].split('<h2>문제</h2>')[-1],re.S)
    for i,(q,x,l) in enumerate(zip(qs,Q,L),1):
        if not q.get('x'):continue
        op=re.findall(r'<li><i>.</i>(.*?)</li>',x) or list('①②③④⑤'[:len(q['o'])]);G={key(o):q['x'][j] for j,o in enumerate(q['o']) if j!=q['a']};n=0
        while '<span class="nw">' in l:   # 줄 끝에서 갈라지지 않게 묶은 표시는 벗기고 읽는다
            m=re.sub(r'<span class="nw">([^<]*)</span>',r'\1',l)
            if m==l:break
            l=m
        for z,y in re.findall(r'<span class="ox"><b>([①-⑤]+)</b>(.*?)</span>',l):
            for c in z:
                n+=1;wx+=1
                if cl(y)!=raw(html.unescape(G.get(key(op['①②③④⑤'.index(c)]),'?'))):wb+=1;print('까닭',k,i,c,y[:50])
        if n!=len(G):wb+=1;print('까닭 수',k,i,n)
print(f'다른 보기 까닭 {wx}, 어긋남 {wb}')
print(f'고르는 문제 {t}, 쓰는 문제 {w}, 정답 어긋남 {bad}')
