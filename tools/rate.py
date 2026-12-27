import json,re,sys
for n in map(int,sys.argv[1:]):
    d=json.load(open(f'/home/user/grammar-master/app/lec/u{n:02d}.json'));L=d['l'];K=[l for l in L if l[0]!='e'];E=[l for l in L if l[0]=='e']
    kt=sum(l[4]-l[3] for l in K);et=sum(l[4]-l[3] for l in E);rp=sum(b[3]-a[4] for a,b in zip(L,L[1:]) if len(a)>5);th=sum(b[3]-a[4] for a,b in zip(L,L[1:]) if b[0]=='a')
    print(n,round(d['d']),'한국어',round(kt),'초',round(sum(len(re.findall('[가-힣]',l[1])) for l in K)/kt*60),'글자/분, 영어',round(et),'초',round(sum(len(l[1].split()) for l in E)/et*60),'단어/분, 따라 말하기',round(rp),'생각',round(th),'그 밖의 쉼',round(d['d']-kt-et-rp-th))
