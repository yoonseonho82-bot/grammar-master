import sys,os,re,json,time,difflib,unicodedata,numpy as np
sys.path[:0]=['/tmp/claude-0/s/436651213635/scratchpad/st']
import tts,asr
from lec import units
from pron import ko
k,N=int(sys.argv[1]),int(sys.argv[2]);only=[int(x) for x in sys.argv[3:]]
O='/home/user/grammar-master/lec/wav/'
U=units();T=tts.make(1);RK=asr.rec(1,'ko');RE=asr.rec(1,'en')
def norm(s,e):
    s=re.sub('<[^>]*>','',s).lower()
    if e:
        return re.sub("[^a-z]",'',s)
    return unicodedata.normalize('NFD',re.sub('[^가-힣a-z]','',s))
def sim(a,b):return difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
def rs(a,sr):
    n=int(len(a)*16000/sr);return np.interp(np.arange(n)*sr/16000,np.arange(len(a)),a).astype('float32')
import hashlib
for n in only or [n for n in U if n%N==k]:
    log=[]
    for i,(ty,x,s) in enumerate(U[n]['l']):
        e=ty=='e';say=x if e else ko(x)
        h=hashlib.md5((ty[0]+say).encode()).hexdigest()[:12];f=f'{O}{h}.npz'
        if os.path.exists(f):continue
        best=None
        for t in range(3):
            a,sr=tts.say(T,say,'en' if e else 'ko',5 if e else 0,.92 if e else 1.0,8)
            a=np.array(a,'float32');g=asr.hear(RE if e else RK,rs(a,sr),16000)
            r=sim(norm(g,e),norm(say,e))
            if best is None or r>best[0]:best=(r,a,sr,g)
            if r>.93:break
        r,a,sr,g=best
        np.savez(f,a=(np.clip(a,-1,1)*32767).astype('int16'),sr=sr,r=r,g=g,say=say,n=n,i=i)
    print(n,time.strftime('%X'),flush=True)
