# 강의 대본(sh/lec/과목번호.txt)을 읽는다
# =# 큰 차례 / = 장면 제목 / - 말 / @ 판서 / @@ 큰 판서 / @n 외우기 / @x 틀린 말 / @o 맞는 말 / @f 그림이름 / @> 그림 단계(k 표시가 없는 그림은 칸이나 줄 차례) / @* 그림 속 글자 짚기(여럿은 |) / @t 표(줄은 //, 칸은 |, 첫 줄은 제목) / @h 용어 풀이(words.txt) / @? 물음 >> 답, 다음 '! ' 줄이 답하는 말
import re,os,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(u):
    S=[];L=[];part=None;q=None
    for x in open(f'{R}/lec/{u}.txt',encoding='utf8'):
        x=x.strip()
        if not x:continue
        if x.startswith('=# '):part=x[3:];continue
        if x.startswith('= '):
            S.append({'t':x[2:],'i':[]})
            if part:S[-1]['p']=part;part=None
            continue
        k=len(L)
        if x[:2] in('- ','! '):
            if x[0]=='!':assert q,x;q[3]=k;q=None
            L.append(['a' if x[0]=='!' else 'k',x[2:],len(S)-1]);continue
        m=re.match(r'@(\?|>|@|\*|n|x|o|f|h|t)? (.*)',x);assert m,x
        t,v=m[1] or 'b',m[2]
        if t=='?':a,c=v.split(' >> ');q=['q',a,c,None,k];S[-1]['i'].append(q)
        else:S[-1]['i'].append([{'@':'m','>':'step','*':'pt'}.get(t,t),v,k])
    assert not q;return {'s':S,'l':L,'slow':1}
UNITS=sorted(os.path.basename(f)[:-4] for f in glob.glob(R+'/lec/*.txt'))
NUM={u:(1000 if u[0]=='s' else 2000)+int(u[1:3])+(500 if u[3:]=='b' else 0) for u in UNITS}
