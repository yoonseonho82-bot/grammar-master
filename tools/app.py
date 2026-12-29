"""build/*.json → app/ 데이터 파일"""
import json,glob
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
U=json.load(open('build/units.json'));X=json.load(open('build/exams.json'))
P=['','첫걸음','기본 다지기','문장 확장','준동사, 완료, 수동태','절','수능 어법']
idx=[];LEC=[l for l in open('app/index-data.js') if l.startswith('const LEC')]
import re
for u in U:
    xs=[b for b in u['body'] if b[0]=='x' and not re.search('[가-힣+~=→/]',b[1])]
    x=min(xs[:4],key=lambda b:abs(len(b[1])-24))
    idx.append(dict(n=u['n'],c=len(u['qs']),title=u['title'],part=f"{u['part']}부 {P[u['part']]}",x=[x[1].replace('**',''),x[2].replace('**','')],
      s=next(b[1] for b in u['body'] if b[0]=='s').replace('**',''),k=' '.join([u['goal']]+[b[1] for b in u['body'] if b[0]=='h']).replace('**','')))
open('app/index-data.js','w').write('// 단원 목록과 시험 목록\nconst IDX=[\n'+',\n'.join(map(J,idx))+'\n];\nconst EX='+J([{k:e[k] for k in('id','title','desc','min')} for e in X])+';\n'+''.join(LEC)+'const ART='+J({p.split('/')[-1][:-4]:open(p,encoding='utf8').read() for p in sorted(glob.glob('src/art/*.svg'))})+';\n')
for n,d in(('units',U),('exams',X)): open(f'app/{n}.json','w').write('[\n'+',\n'.join(map(J,d))+'\n]\n')
open('app/appendix.json','w').write(J(json.load(open('src/appendix.json'))))
