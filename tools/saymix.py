import json,hashlib,os,subprocess,numpy as np
import say
SR=44100;OUT='../app/say/';os.makedirs(OUT,exist_ok=True);G={};M={}
for t,n in say.jobs().items():G.setdefault(n,[]).append(t)
low=[]
for n,T in sorted(G.items()):
    buf=[];pos=0
    def add(a):
        global pos;buf.append(a.astype('float32'));pos+=len(a)
    add(np.zeros(SR//4))
    for t in T:
        x=say.spoken(t);z=np.load('../lec/say/'+hashlib.md5(x.encode()).hexdigest()[:12]+'.npz');a=z['a']/32767
        if z['r']<.9:low.append((round(float(z['r']),2),x,str(z['g'])))
        w=441;m=len(a)//w;r=np.sqrt((a[:m*w].reshape(m,w)**2).mean(1));on=np.where(r>.012)[0]
        a=a[max(0,on[0]*w-1300):(on[-1]+1)*w+4000].copy();a*=.11/np.sqrt((r[r>.02]**2).mean())
        if np.abs(a).max()>.93:a=np.tanh(a/.93)*.93
        a[-900:]*=np.linspace(1,0,len(a[-900:]));s=pos;add(a);M[t]=[n,round(s/SR,2),round(pos/SR+.08,2)];add(np.zeros(int(SR*.6)))
    subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-ar','24000','-b:a','48k','-write_xing','0','-map_metadata','-1',f'{OUT}{n:02d}.mp3'],input=(np.concatenate(buf)*32767).astype('int16').tobytes(),check=True)
json.dump(M,open('../app/say.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(M),'묶음',len(G),sum(b-a for _,a,b in M.values())/60,'분');[print(*l) for l in sorted(low)]
