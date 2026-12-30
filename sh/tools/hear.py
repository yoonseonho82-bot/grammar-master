# 만든 음성을 다시 글로 받아써 대본과 견준다
import sys,json,re,subprocess,difflib,unicodedata,numpy as np
sys.path[:0]=['/tmp/claude-0/s/436651213635/scratchpad/st']
import asr,os
sys.path.append("../tools")
from pron import ko
R=asr.rec(1,'auto')
for n in sys.argv[1:]:
    f=f'{n}';x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-f','s16le','-ar','16000','-'],capture_output=True).stdout,'int16')/32768
    r=[];bad=[]
    for ty,t,s,a,b,*_ in json.load(open(f+'.json'))['l']:
        g=re.sub('<[^>]*>','',asr.hear(R,np.append(x[int(a*16000):int((b+.1)*16000)],np.zeros(9000)).astype('float32'),16000)).lower()
        q=lambda s:unicodedata.normalize('NFD',re.sub('[^가-힣a-z]','',s.lower()))
        r.append(difflib.SequenceMatcher(None,q(g),q(t if ty=='e' else ko(t)),autojunk=False).ratio());bad.append((r[-1],g,t))
    for v,g,t in sorted(bad)[:9]:print('  %.2f'%v,g,'|',t)
    print(n,'평균 %.3f 최저 %.2f'%(np.mean(r),min(r)),'음량 %.3f'%np.sqrt((x**2).mean()),'최대 %.2f'%np.abs(x).max())
