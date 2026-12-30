# 영어 강의의 음성 도구를 그대로 쓴다.  voice.py synth k N | voice.py mix [단원 …]  (UNITS="s01 h01"로 만들 단원을 고른다)
import sys,os,types,runpy,json
H=os.path.dirname(os.path.abspath(__file__));T=os.path.join(H,'../../tools');sys.path[:0]=[H,T]
import lecture
fake=types.ModuleType('lec');fake.units=lambda *a:{lecture.NUM[u]:lecture.read(u) for u in os.environ.get('UNITS','').split() or lecture.UNITS};sys.modules['lec']=fake
os.chdir(T);OUT=os.path.join(H,'../out/lec/');os.makedirs(OUT,exist_ok=True)
c=sys.argv[1]
if c=='synth':sys.argv=['synth2.py',*sys.argv[2:]];runpy.run_path('synth2.py',run_name='__main__')
elif c=='mix':
    import mix
    from concurrent.futures import ProcessPoolExecutor
    mix.OUT=OUT;mix.BR='32k'
    def one(u):
        n=lecture.NUM[u];r=mix.do(n)
        for e in('mp3','json'):os.replace(f'{OUT}u{n:02d}.{e}',f'{OUT}{u}.{e}')
        return u,round(r[1]/60,1)
    with ProcessPoolExecutor(4) as p:
        for r in p.map(one,sys.argv[2:] or lecture.UNITS):print(*r,'분')
