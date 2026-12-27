# 최종 MP3에서 say.json 구간을 잘라 다시 받아쓴다: python3 hearsay.py k N
import sys,json,re,subprocess,difflib,numpy as np
sys.path[:0]=['/tmp/claude-0/s/436651213635/scratchpad/st']
import asr,say
R=asr.rec(1,'en');k,N=int(sys.argv[1]),int(sys.argv[2]);M=json.load(open('../app/say.json'));C={};r=[]
def wav(n):
    if n not in C:C.clear();C[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../app/say/{n:02d}.mp3','-f','s16le','-ar','16000','-'],capture_output=True).stdout,'int16')/32768
    return C[n]
q=lambda s:re.sub('[^a-z]','',s.lower())
for t,(n,a,b) in M.items():
    if n%N!=k:continue
    x=wav(n);assert b<=len(x)/16000+.1,(t,b,len(x)/16000)
    g=re.sub('<[^>]*>','',asr.hear(R,np.append(x[int(a*16000):int(b*16000)],np.zeros(9000)).astype('float32'),16000))
    v=difflib.SequenceMatcher(None,q(g),q(say.spoken(t)),autojunk=False).ratio();r.append(v)
    if v<.88:print(round(v,2),t,'|',g)
print(k,'문장',len(r),'평균 %.3f 최저 %.2f'%(np.mean(r),min(r)))
