# 18단원 지도 자료 만들기: python3 -I sh/tools/belt.py <지진.csv> <화산.csv> <판경계.json> → sh/tools/belt.json
# 지진: USGS 등(1965~2016, 규모 6.5 이상), 화산: 스미스소니언 GVP(1만 년 안에 분출), 판의 경계: Bird(2003)·Ahlenius·Nordpil, ODC-BY
import csv,json,os,sys
W,L0,K,KY,A1=400,-20,400/360,1.32,76
X=lambda l:((l-L0)%360)*K
Y=lambda a:(A1-a)*KY
def pts(R,g):
    S={(round(X(float(a))/g),round(Y(float(b))/g)) for a,b in R if float(b)>-60}
    return sorted([round(x*g,1),round(y*g,1)] for x,y in S if 3<x*g<397)
E=pts([(r['Longitude'],r['Latitude']) for r in csv.DictReader(open(sys.argv[1])) if float(r['Magnitude'])>=6.5],2.2)
V=pts([(r['Longitude'],r['Latitude']) for r in csv.DictReader(open(sys.argv[2],encoding='latin1')) if not r['Status'].startswith(('Pleis','Fuma','Hot','Uncer'))],4.4)
P=[]
for f in json.load(open(sys.argv[3]))['features']:
    g=f['geometry'];q=[]
    for l,a in g['coordinates']:
        if a<-62 or a>78:
            if len(q)>1:P.append(q)
            q=[];continue
        c=(round(X(l),1),round(Y(a),1))
        if q and abs(c[0]-q[-1][0])>200:
            if len(q)>1:P.append(q)
            q=[]
        if not q or abs(c[0]-q[-1][0])+abs(c[1]-q[-1][1])>2:q.append(c)
    if len(q)>1:P.append(q)
json.dump(dict(E=E,V=V,P=P),open(os.path.dirname(os.path.abspath(__file__))+'/belt.json','w'),separators=(',',':'));print(len(E),len(V),len(P))
