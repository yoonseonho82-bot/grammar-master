"""build/*.json → app/ 데이터 파일"""
import json,glob,sys
sys.path.insert(0,'.')
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
U=json.load(open('build/units.json'));X=json.load(open('build/exams.json'))
from tools.cur import load,exams
K=json.load(open('build/book.json'))
B,C=load();LEC=[l for l in open('app/index-data.js') if l.startswith('const LEC')];P=lambda t:t.replace('**','')
# CUR의 c = 문항 수, k = 찾기에 쓰는 말. LEC = 강의가 있는 단원과 길이(초), tools/mix.py가 쓴다
for c,u in zip(C,U):c['c']=len(u['qs'])
for c,k in zip(C,K):c['k']=P(' '.join([k['goal']]+[b[1] for b in k['body'] if b[0]=='h' and b[1] not in('되짚기','자주 틀리는 것','시험에는 이렇게 나옵니다','끊어 읽기','한눈에 정리')]))
open('app/index-data.js','w').write('// 권(BOOK)과 72단원(CUR), 시험(EX), 강의(LEC)\nconst BOOK='+J(B)+';\nconst CUR=[\n'+',\n'.join(J(c) for c in C)+'\n];\nconst EX='+J(exams(X,C))+';\n'+''.join(LEC)+'const ART='+J({p.split('/')[-1][:-4]:open(p,encoding='utf8').read() for p in sorted(glob.glob('src/art/*.svg'))})+';\n')
for n,d in(('units',U),('book',K),('exams',X)): open(f'app/{n}.json','w').write('[\n'+',\n'.join(map(J,d))+'\n]\n')
open('app/appendix.json','w').write(J(json.load(open('src/appendix.json'))))
