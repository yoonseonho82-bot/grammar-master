import numpy as np,glob,sys
th=float(sys.argv[1]) if len(sys.argv)>1 else .9
R=[]
for f in glob.glob('../lec/wav/*.npz'):
    z=np.load(f);R.append((float(z['r']),int(z['n']),int(z['i']),len(z['a'])/int(z['sr']),str(z['say']),str(z['g']),f[-16:-4]))
R.sort();print(len(R),'평균',np.mean([r[0] for r in R]),'총초',sum(r[3] for r in R))
for t in(.98,.95,.93,.9,.85,.8,.7):print(t,sum(r[0]<t for r in R),end=' | ')
print()
for r in R:
    if r[0]<th:print(f'{r[0]:.2f} {r[1]}-{r[2]} {r[3]:.1f}s\n   말 {r[4]}\n   들 {r[5]}')
