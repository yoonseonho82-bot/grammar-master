"""en/build.py에 보기별 까닭을 붙인다(1권을 만들던 옛 조판에도 같은 것을 쓴다): python3 en/why.py 폴더"""
import sys
FN='''CUT='<span class="ox">'
def why(q,op):
    """해설 뒤에 붙는 '다른 보기는 왜 아닌지'. 까닭이 같은 보기는 번호를 묶는다"""
    if not q.get('x'):return ''
    D={}
    for j,x in enumerate(op):
        r=q['x'][q['o'].index(x)]
        if r:D.setdefault(r,[]).append('①②③④⑤'[j])
    return ''.join(f'{CUT}<b>{"".join(n)}</b>{f(r)}</span>' for r,n in D.items())
def fe(x):
    a,*z=x.split(CUT,1);return f(a)+(CUT+z[0] if z else '')
def qh(i,q,sd,lv):'''
d=sys.argv[1];p=d+'/en/build.py';t=open(p,encoding='utf8').read()
if 'def why(' not in t:
    for a,b in(('def qh(i,q,sd,lv):',FN),("(an,q['e'])","(an,q['e']+(why(q,op) if q['t']=='c' else ''))"),('</em> {f(x[2])}</span></li>','</em> {fe(x[2])}</span></li>')):
        assert t.count(a)==1,(a,t.count(a));t=t.replace(a,b)
    open(p,'w',encoding='utf8').write(t)
p=d+'/en/base.css';t=open(p,encoding='utf8').read()
if '.ox' not in t:open(p,'a',encoding='utf8').write('\n/* 다른 보기는 왜 아닌지 */\n.an .ox{display:block;font-size:9.5pt;line-height:1.46;color:#4d5a61;padding-left:17px;text-indent:-17px;margin-top:1px}.an .ox b{font:700 11.5pt/1 Pretendard;color:var(--d);margin-right:4px}\n')
