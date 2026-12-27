# 완성된 강의에서 인식률이 낮은 줄 찾기
import sys,json,re,subprocess,difflib,unicodedata,numpy as np
sys.path[:0]=['/tmp/claude-0/s/436651213635/scratchpad/st']
import asr
from pron import ko
R={'e':asr.rec(1,'en'),'k':asr.rec(1,'ko')};n=int(sys.argv[1]);f=f'../app/lec/u{n:02d}'
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-f','s16le','-ar','16000','-'],capture_output=True).stdout,'int16')/32768
q=lambda s:unicodedata.normalize('NFD',re.sub('[^가-힣a-z]','',s.lower()));A=[]
for ty,t,s,a,b,*_ in json.load(open(f+'.json'))['l']:
    g=re.sub('<[^>]*>','',asr.hear(R['e' if ty=='e' else 'k'],np.append(x[int(a*16000):int((b+.1)*16000)],np.zeros(9000)).astype('float32'),16000))
    r=difflib.SequenceMatcher(None,q(g),q(t if ty=='e' else ko(t)),autojunk=False).ratio();A.append(r)
    if r<.92:print(n,round(r,2),t,'|',g)
print(n,'평균',round(np.mean(A),3),'최저',round(min(A),2))
