# 낮은 줄을 쉼에서 잘라 다시 듣기
import sys,json,re,subprocess,numpy as np
sys.path[:0]=['/tmp/claude-0/s/436651213635/scratchpad/st']
import asr
R=asr.rec(2,'ko');n=int(sys.argv[1]);W=sys.argv[2:];f=f'../app/lec/u{n:02d}'
x=(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-f','s16le','-ar','16000','-'],capture_output=True).stdout,'int16')/32768).astype('float32')
for ty,t,s,a,b,*_ in json.load(open(f+'.json'))['l']:
    if ty=='e' or not any(w in t for w in W):continue
    y=x[int(a*16000):int((b+.1)*16000)];w=160;q=np.sqrt((y[:len(y)//w*w].reshape(-1,w)**2).mean(1))>.008;c=[0];i=0
    while i<len(q):
        if not q[i]:
            j=i
            while j<len(q) and not q[j]:j+=1
            if j-i>=30 and j<len(q):c.append((i+j)//2*w)
            i=j
        else:i+=1
    c.append(len(y));print(n,t);print('   ',' / '.join(re.sub('<[^>]*>','',asr.hear(R,np.concatenate([np.zeros(3000),y[p:r],np.zeros(9000)]).astype('float32'),16000)) for p,r in zip(c,c[1:])))
