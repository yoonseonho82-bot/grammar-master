# 줄 음성을 이어 mp3와 시간표 만들기
import re,sys,json,hashlib,subprocess,numpy as np,os
from concurrent.futures import ProcessPoolExecutor
from lec import units
from seg import key
W='../lec/wav/';OUT='../app/lec/';SR=44100
def clip(ty,x,slow=0):
    h=key(ty,x,slow)[0]
    z=np.load(W+h+'.npz');a=z['a'].astype('float32')/32767;assert int(z['sr'])==SR
    w=441;m=len(a)//w;r=np.sqrt((a[:m*w].reshape(m,w)**2).mean(1));on=np.where(r>.012)[0]
    a=a[max(0,on[0]*w-1300):min(len(a),(on[-1]+1)*w+3500)].copy()
    v=r[r>.02];a*=.105/np.sqrt((v**2).mean());p=np.abs(a).max()
    if p>.93:a=np.tanh(a*1.0/.93)*.93
    f=220;a[:f]*=np.linspace(0,1,f);a[-f*4:]*=np.linspace(1,0,f*4);return a
def bell():
    t=np.arange(int(SR*.55))/SR;o=np.zeros_like(t)
    for f,s in((1046.5,0),(1318.5,.13)):
        u=np.clip(t-s,0,None);o+=(t>=s)*np.sin(2*np.pi*f*u)*np.exp(-u*9)*.09*np.minimum(1,u*400)
    return o.astype('float32')
def pace(L,C):
    # 느린 강의: 한국어를 1분 235글자 안팎으로 맞춘다
    r=sum(len(re.findall('[가-힣]',l[1])) for l in L if l[0]!='e')/sum(len(c)/SR-.06 for l,c in zip(L,C) if l[0]!='e')*60;k=max(.88,min(1,235/r))
    if k>.985:return C
    f=lambda a:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={k:.4f}','-f','f32le','-'],input=a.astype('float32').tobytes(),capture_output=True,check=True).stdout,'float32')
    return [c if l[0]=='e' else f(c) for l,c in zip(L,C)]
def do(n):
    U=units()[n];L=U['l'];slow=U.get('slow',0);buf=[];pos=0;T=[]
    def add(a):
        nonlocal pos;buf.append(a.astype('float32'));pos+=len(a)
    gap=lambda s:add(np.zeros(int(SR*s)))
    gap(.35)
    C=[clip(l[0],l[1],slow) for l in L];C=pace(L,C) if slow else C
    for i,(ty,x,s,*rep) in enumerate(L):
        a=C[i];st=pos;add(a);T.append([ty,x,s,round(st/SR,2),round(pos/SR-.06,2)]+([1] if rep else []))
        if i+1<len(L):
            t2,_,s2,*_=L[i+1]
            if t2=='a':gap(5 if slow else 3.3);add(bell()*1);gap(.05)
            elif rep:gap(len(a)/SR*1.15+1)
            elif s2!=s:gap((2.2 if U['s'][s2].get('p') else 1.5) if slow else .95)
            elif slow:gap(.8)
            else:gap(.5 if 'e' in(ty,t2) else .34)
    gap(1.0);pcm=(np.clip(np.concatenate(buf),-1,1)*32767).astype('int16')
    f=f'{OUT}u{n:02d}'
    subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-ar','24000','-b:a','48k','-write_xing','0','-map_metadata','-1',f+'.mp3'],input=pcm.tobytes(),check=True)
    json.dump({'d':round(pos/SR,2),'s':U['s'],'l':T},open(f+'.json','w'),ensure_ascii=False,separators=(',',':'))
    return n,pos/SR
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);N=[int(x) for x in sys.argv[1:]] or range(1,61)
    with ProcessPoolExecutor(4) as p:D=dict(p.map(do,N))
    s=open('../app/index-data.js').read()
    old=[round(json.load(open(f'{OUT}u{n:02d}.json'))['d']) if os.path.exists(f'{OUT}u{n:02d}.json') else 180 for n in range(1,61)]
    open('../app/index-data.js','w').write(re.sub(r'const LEC=.*?;\n',lambda m:'const LEC='+json.dumps(old)+';\n',s))
    print(sum(old)/3600,'시간',min(old),max(old),subprocess.run('du -ch ../app/lec/*.mp3|tail -1',shell=True,capture_output=True,text=True).stdout)
