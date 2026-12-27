# 빠진 줄을 만들고, 인식률이 TH보다 낮은 줄은 다시 읽어 더 나은 쪽을 남긴다
import sys,os,re,time,difflib,unicodedata,numpy as np
sys.path[:0]=['/tmp/claude-0/s/436651213635/scratchpad/st']
import tts,asr
from lec import units
from seg import key
k,N=int(sys.argv[1]),int(sys.argv[2]);TH=float(os.environ.get('TH','0'));TRY=int(os.environ.get('TRY','3'))
O='/home/user/grammar-master/lec/wav/'
def norm(s,e):
    s=re.sub('<[^>]*>','',s).lower()
    return re.sub("[^a-z]",'',s) if e else unicodedata.normalize('NFD',re.sub('[^가-힣a-z]','',s))
sim=lambda a,b:difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
def rs(a,sr):
    n=int(len(a)*16000/sr);return np.interp(np.arange(n)*sr/16000,np.arange(len(a)),a).astype('float32')
import say as SAY
O=O.replace('/wav/','/say/');os.makedirs(O,exist_ok=True);J=[]
for t,n in SAY.jobs().items():
    x=SAY.spoken(t);f=O+__import__('hashlib').md5(x.encode()).hexdigest()[:12]+'.npz';old=float(np.load(f)['r']) if os.path.exists(f) else -1
    if old<0 or old<TH:J.append((n,0,'e',[('en',5,x)],x,f,old))
J=J[k::N];print(len(J),flush=True)
if J:T=tts.make(1);RK=asr.rec(1,'ko');RE=asr.rec(1,'en')
for n,i,ty,sg,say,f,old in J:
    parts=[];rr=1;gs=[]
    for lg,sid,tx in sg:
        en=lg=='en';sp=.92 if en else 1.0;best=None
        for t in range(TRY):
            a,sr=tts.say(T,tx,lg,sid,sp*[1,.96,1.04,.92,.98,.9][t%6],[8,10,8,12,14,12][t%6])
            a=np.array(a,'float32');g=asr.hear(RE if en else RK,np.append(rs(a,sr),np.zeros(12000,'float32')),16000);r=sim(norm(g,en),norm(tx,en))
            if best is None or r>best[0]:best=(r,a,g)
            if r>max(.93,TH):break
        r,a,g=best;rr=min(rr,r);gs.append(g)
        if len(sg)>1:
            w=441;m=len(a)//w;q=np.sqrt((a[:m*w].reshape(m,w)**2).mean(1));on=np.where(q>.012)[0]
            a=a[max(0,on[0]*w-900):(on[-1]+1)*w+1500]*(.05/np.sqrt((q[q>.02]**2).mean()));parts+=[a,np.zeros(int(sr*.18),'float32')]
        else:parts=[a]
    if rr>old:np.savez(f,a=(np.clip(np.concatenate(parts),-1,1)*32767).astype('int16'),sr=sr,r=rr,g=' / '.join(gs),say=say,n=n,i=i)
print('끝',flush=True)
