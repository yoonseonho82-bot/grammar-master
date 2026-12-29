"""build/*.json → app/ 데이터 파일"""
import json,glob,sys
sys.path.insert(0,'.')
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
U=json.load(open('build/units.json'));X=json.load(open('build/exams.json'))
from tools.cur import load,exams
B,C,M=load();idx=[];LEC=[l for l in open('app/index-data.js') if l.startswith('const LEC')]
import re
# IDX = 자료(강의 하나 + 교재 + 문제) 목록. u 단원 번호, p 그 단원의 몇 번째 강의인지(하나뿐이면 0)
for u in U:
    c,i=M[u['n']];xs=[b for b in u['body'] if b[0]=='x' and not re.search('[가-힣+~=→/]',b[1])]
    x=min(xs[:4],key=lambda b:abs(len(b[1])-24));two=len(c['m'])>1
    idx.append(dict(n=u['n'],u=c['n'],p=i+1 if two else 0,c=len(u['qs']),title=c['p'][i] if two else c['title'],x=[x[1].replace('**',''),x[2].replace('**','')],
      s=next(b[1] for b in u['body'] if b[0]=='s').replace('**',''),k=' '.join([u['title'],u['goal']]+[b[1] for b in u['body'] if b[0]=='h']).replace('**','')))
open('app/index-data.js','w').write('// 자료 목록(IDX), 권(BOOK)과 72단원(CUR), 시험(EX)\nconst IDX=[\n'+',\n'.join(map(J,idx))+'\n];\nconst BOOK='+J(B)+';\nconst CUR=[\n'+',\n'.join(J({k:v for k,v in c.items() if k!='p'}) for c in C)+'\n];\nconst EX='+J(exams(X,M))+';\n'+''.join(LEC)+'const ART='+J({p.split('/')[-1][:-4]:open(p,encoding='utf8').read() for p in sorted(glob.glob('src/art/*.svg'))})+';\n')
for n,d in(('units',U),('exams',X)): open(f'app/{n}.json','w').write('[\n'+',\n'.join(map(J,d))+'\n]\n')
open('app/appendix.json','w').write(J(json.load(open('src/appendix.json'))))
