"""build/*.json → 한글 교재 HWPX 2권 (본책 / 정답과 해설)
차례 쪽번호는 out/pages-*.json(render.mjs가 만든 단원별 시작 쪽)을 읽어 채운다."""
import json,re,zipfile,os,sys
from xml.sax.saxutils import escape
U=json.load(open('build/units.json'));X=json.load(open('build/exams.json'));A=json.load(open('src/appendix.json'))
sys.path.insert(0,'.')
from tools.cur import load,exams
# 차례는 네 권 72단원. u['no'] = 단원 번호(강의가 둘이면 7-1, 7-2), u['part'] = 권
BK,CU,MT=load();QX={e['id']:e['qs'] for e in X}
for u in U:
    c,i=MT[u['n']];two=len(c['m'])>1
    u.update(no=f"{c['n']}-{i+1}" if two else str(c['n']),part=c['b']+1,title=c['p'][i] if two else c['title'])
U.sort(key=lambda u:(MT[u['n']][0]['n'],MT[u['n']][1]))
X=[{**e,'qs':[QX[d][k] for d,k in e['l']]} for e in exams(X,MT)]
PN=['']+[b['t'][3:] for b in BK];PD=['']+[b['d'] for b in BK];NQ=sum(len(u['qs']) for u in U);SOON=[c for c in CU if not c['m']]
BW=48190; GAP=2268; CW=(BW-GAP)//2
NS=' '.join(f'xmlns:{k}="{v}"' for k,v in dict(ha='http://www.hancom.co.kr/hwpml/2011/app',hp='http://www.hancom.co.kr/hwpml/2011/paragraph',hp10='http://www.hancom.co.kr/hwpml/2016/paragraph',hs='http://www.hancom.co.kr/hwpml/2011/section',hc='http://www.hancom.co.kr/hwpml/2011/core',hh='http://www.hancom.co.kr/hwpml/2011/head',hhs='http://www.hancom.co.kr/hwpml/2011/history',hm='http://www.hancom.co.kr/hwpml/2011/master-page',hpf='http://www.hancom.co.kr/schema/2011/hpf',dc='http://purl.org/dc/elements/1.1/',opf='http://www.idpf.org/2007/opf/',ooxmlchart='http://www.hancom.co.kr/hwpml/2016/ooxmlchart',hwpunitchar='http://www.hancom.co.kr/hwpml/2016/HwpUnitChar',epub='http://www.idpf.org/2007/ops',config='urn:oasis:names:tc:opendocument:xmlns:config:1.0').items())
HD='<?xml version="1.0" encoding="UTF-8" standalone="yes" ?>'
LANG=['hangul','latin','hanja','japanese','other','symbol','user']

from PIL import ImageFont
F=[ImageFont.truetype(os.environ['RHWP']+f'/k{w}.ttf',1000) for w in(4,7)]
WC={}
def cw(ch,b):
    k=(ch,b)
    if k not in WC: WC[k]=.5 if ch==' ' else F[b].getlength(ch)/1000
    return WC[k]
# 아이들이 읽는 책이라 글씨를 키웠다(2026-12): 본문 12, 문제 11.5, 표 11, 해설 10.5pt. 왼쪽은 코드에 적힌 역할별 크기, 오른쪽은 실제 크기
SZ={8:9,8.5:10.5,9:11,9.5:11.5,10:12,10.5:12.5,11:12.5,11.5:13,12:13.5,12.5:15,17:20,18:20}
class Book:
    w=BW;H=0;lv=0   # lv: 0 보통, 1·2 단원 설명을 한 쪽에 넣으려고 간격을 줄임
    def height(s,runs,pp):
        """글자 너비로 줄 수를 어림해 문단 높이를 낸다"""
        al,left,ind,prev,nxt,ls,*_=s.pk[pp]
        z=max([s.ck[c][0] for c,_ in runs] or [950]);x=left if ind<=0 else left+ind;base=left-min(ind,0);n=1
        for c,t in runs:
            sz,bd=s.ck[c][:2]
            for tok in re.findall(r'[\t\x01]|[ ]+|[^ \t\x01]+',t):
                if tok in '\t\x01': x=max(x+500,base);continue
                w=sum(cw(ch,bd) for ch in tok)*sz
                if x+w>s.w and tok.strip(): n+=1;x=base
                x+=w
        return prev+nxt+n*z*ls/100
    def __init__(s): s.cs={};s.ps={};s.bs={};s.ts={};s.secs=[];s.id=1000;s.ck={};s.pk={};s.marks=[];s.im={}; s.bf();s.bf(fill=None);s.c();s.p_()
    def nid(s): s.id+=1; return s.id
    def bf(s,l=0,r=0,t=0,b=0,fill=None,col='#000000'):   # 굵기 mm, 0은 없음
        return s.bs.setdefault((l,r,t,b,fill,col),len(s.bs)+1)
    def c(s,sz=9.5,b=0,col='#000000',u=0): k=(int(SZ.get(sz,sz)*100),b,col,u);i=s.cs.setdefault(k,len(s.cs));s.ck[i]=k;return i
    def tab(s,*t): return s.ts.setdefault(t,len(s.ts)+1) if t else 0
    def p_(s,al='LEFT',left=0,ind=0,prev=0,nxt=0,ls=155,keep=0,tabs=(),bf=None,lines=1,out=0):
        if s.lv: q=(1,.62,.4)[s.lv];prev=int(prev*q);nxt=int(nxt*q);ls=max(100,ls-(0,10,20)[s.lv]) if ls>130 else ls
        k=(al,left,ind,prev,nxt,ls,keep,s.tab(*tabs),bf or s.bf(),lines,0);i=s.ps.setdefault(k,len(s.ps));s.pk[i]=k;return i
    # 글: [(글자모양, 문자열)] , \t는 탭
    def run(s,c,t):
        o='<hp:tab width="1000" leader="%d" type="%d"/>'
        x=escape(t).replace('\x01',o%(3,2)).replace('\t',o%(0,1))
        return f'<hp:run charPrIDRef="{c}"><hp:t>{x}</hp:t></hp:run>'
    def P(s,runs,pp,style=0,pre=''):
        s.H+=s.height(runs,pp)
        return f'<hp:p id="{s.nid()}" paraPrIDRef="{pp}" styleIDRef="{style}" pageBreak="0" columnBreak="0" merged="0">{pre}'+(''.join(s.run(c,t) for c,t in runs) or f'<hp:run charPrIDRef="{s.c()}"/>')+'</hp:p>'
    def rich(s,t,sz=9.5,b=0,col='#000000',ul=False):
        """**굵게**, [밑줄](ul), ___ 빈칸"""
        out=[]
        t=re.sub(r'_{3,}','________',t)
        for i,a in enumerate(re.split(r'\*\*(.+?)\*\*',t)):
            for j,z in enumerate(re.split(r'\[([^\]]+)\]',a) if ul else [a]):
                if z: out.append((s.c(sz,1 if b or i%2 else 0,col,j%2),z))
        return out
    def T(s,rows,widths,pad=(300,300,170,170),keep=1,head=0,anchor=None):
        """rows=[[(문단xml, bf, 세로정렬)]]"""
        if s.lv: q=(1,.65,.4)[s.lv];pad=(pad[0],pad[1],int(pad[2]*q),int(pad[3]*q))
        W=sum(widths);x=''
        for r,row in enumerate(rows):
            x+='<hp:tr>'
            for k,(ps,bf,va) in enumerate(row):
                x+=f'<hp:tc name="" header="{int(r<head)}" hasMargin="1" protect="0" editable="0" dirty="0" borderFillIDRef="{bf}"><hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="{va}" linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">{ps}</hp:subList><hp:cellAddr colAddr="{k}" rowAddr="{r}"/><hp:cellSpan colSpan="1" rowSpan="1"/><hp:cellSz width="{widths[k]}" height="1800"/><hp:cellMargin left="{pad[0]}" right="{pad[1]}" top="{pad[2]}" bottom="{pad[3]}"/></hp:tc>'
            x+='</hp:tr>'
        t=f'<hp:tbl id="{s.nid()}" zOrder="0" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" pageBreak="CELL" repeatHeader="{int(head>0)}" rowCnt="{len(rows)}" colCnt="{len(widths)}" cellSpacing="0" borderFillIDRef="{s.bf()}" noAdjust="0"><hp:sz width="{W}" widthRelTo="ABSOLUTE" height="{1800*len(rows)}" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="{keep}" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="COLUMN" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="0" right="0" top="0" bottom="0"/><hp:inMargin left="{pad[0]}" right="{pad[1]}" top="{pad[2]}" bottom="{pad[3]}"/>{x}</hp:tbl>'
        return f'<hp:p id="{s.nid()}" paraPrIDRef="{anchor if anchor is not None else s.p_(ls=100,prev=300,nxt=500)}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="{s.c(9.5)}">{t}<hp:t/></hp:run></hp:p>'
    def sec(s,body,cols=1,head=None,num=True,mark=None,valign=0):
        """새 쪽에서 시작하는 구역 하나"""
        if mark: s.marks.append((len(s.secs),mark))
        pb=''.join(f'<hp:pageBorderFill type="{t}" borderFillIDRef="{s.bf()}" textBorder="PAPER" headerInside="0" footerInside="0" fillArea="PAPER"><hp:offset left="1417" right="1417" top="1417" bottom="1417"/></hp:pageBorderFill>' for t in('BOTH','EVEN','ODD'))
        note=lambda t,l,b,p:f'<hp:{t}><hp:autoNumFormat type="DIGIT" userChar="" prefixChar="" suffixChar=")" supscript="0"/><hp:noteLine length="{l}" type="SOLID" width="0.12 mm" color="#000000"/><hp:noteSpacing betweenNotes="{b}" belowLine="567" aboveLine="850"/><hp:numbering type="CONTINUOUS" newNum="1"/><hp:placement place="{p}" beneathText="0"/></hp:{t}>'
        pr=f'<hp:secPr id="" textDirection="HORIZONTAL" spaceColumns="1134" tabStop="8000" tabStopVal="4000" tabStopUnit="HWPUNIT" outlineShapeIDRef="1" memoShapeIDRef="0" textVerticalWidthHead="0" masterPageCnt="0"><hp:grid lineGrid="0" charGrid="0" wonggojiFormat="0"/><hp:startNum pageStartsOn="BOTH" page="0" pic="0" tbl="0" equation="0"/><hp:visibility hideFirstHeader="0" hideFirstFooter="0" hideFirstMasterPage="0" border="SHOW_ALL" fill="SHOW_ALL" hideFirstPageNum="0" hideFirstEmptyLine="0" showLineNumber="0"/><hp:lineNumberShape restartType="0" countBy="0" distance="0" startNumber="0"/><hp:pagePr landscape="WIDELY" width="59528" height="84186" gutterType="LEFT_ONLY"><hp:margin header="2835" footer="2835" gutter="0" left="5669" right="5669" top="4252" bottom="4252"/></hp:pagePr>{note("footNotePr",-1,283,"EACH_COLUMN")}{note("endNotePr",14692344,0,"END_OF_DOCUMENT")}{pb}</hp:secPr>'
        col='<hp:colPr id="" type="NEWSPAPER" layout="LEFT" colCount="1" sameSz="1" sameGap="0"/>' if cols==1 else f'<hp:colPr id="" type="NEWSPAPER" layout="LEFT" colCount="2" sameSz="1" sameGap="{GAP}"><hp:colLine type="SOLID" width="0.12 mm" color="#A6A6A6"/></hp:colPr>'
        c0=s.c(9.5);ctl=f'<hp:run charPrIDRef="{c0}">{pr}<hp:ctrl>{col}</hp:ctrl></hp:run>'
        sub=lambda t,p,v:f'<hp:ctrl><hp:{t} id="{s.nid()}" applyPageType="BOTH"><hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="{v}" linkListIDRef="0" linkListNextIDRef="0" textWidth="{BW}" textHeight="2835" hasTextRef="0" hasNumRef="0">{p}</hp:subList></hp:{t}></hp:ctrl>'
        inner=sub('header',s.P([(s.c(8,0,'#595959'),head)] if head else [],s.p_('RIGHT',ls=100)),'TOP')
        # 머리말은 다음 구역으로 이어지므로 구역마다 새로 정한다
        inner+=f'<hp:ctrl><hp:pageNum pos="{"BOTTOM_CENTER" if num else "NONE"}" formatType="DIGIT" sideChar=""/></hp:ctrl>'
        ctl+=f'<hp:run charPrIDRef="{c0}">{inner}</hp:run>'
        i=body.index('>')+1   # 첫 문단 안에 구역 정보를 넣는다
        s.secs.append(f'{HD}<hs:sec {NS}>{body[:i]}{ctl}{body[i:]}</hs:sec>')
    # ---- header.xml
    def header(s):
        font=''.join(f'<hh:fontface lang="{l}" fontCnt="1"><hh:font id="0" face="맑은 고딕" type="TTF" isEmbedded="0"><hh:typeInfo familyType="FCAT_GOTHIC" weight="5" proportion="3" contrast="2" strokeVariation="0" armStyle="0" letterform="2" midline="0" xHeight="4"/></hh:font></hh:fontface>' for l in('HANGUL','LATIN','HANJA','JAPANESE','OTHER','SYMBOL','USER'))
        def B(k,i):
            l,r,t,b,f,c=k;w=lambda n,v:f'<hh:{n}Border type="{"SOLID" if v else "NONE"}" width="{v or 0.1} mm" color="{c}"/>'
            return f'<hh:borderFill id="{i}" threeD="0" shadow="0" centerLine="NONE" breakCellSeparateLine="0"><hh:slash type="NONE" Crooked="0" isCounter="0"/><hh:backSlash type="NONE" Crooked="0" isCounter="0"/>{w("left",l)}{w("right",r)}{w("top",t)}{w("bottom",b)}<hh:diagonal type="SOLID" width="0.1 mm" color="#000000"/>'+(f'<hc:fillBrush><hc:winBrush faceColor="{f}" hatchColor="#999999" alpha="0"/></hc:fillBrush>' if f else '')+'</hh:borderFill>'
        al=lambda t,v:f'<hh:{t} '+' '.join(f'{l}="{v}"' for l in LANG)+'/>'
        def C(k,i):
            z,b,c,u=k
            return f'<hh:charPr id="{i}" height="{z}" textColor="{c}" shadeColor="none" useFontSpace="0" useKerning="0" symMark="NONE" borderFillIDRef="1">{al("fontRef",0)}{al("ratio",100)}{al("spacing",0)}{al("relSz",100)}{al("offset",0)}{"<hh:bold/>" if b else ""}<hh:underline type="{"BOTTOM" if u else "NONE"}" shape="SOLID" color="#000000"/><hh:strikeout shape="NONE" color="#000000"/><hh:outline type="NONE"/><hh:shadow type="NONE" color="#C0C0C0" offsetX="10" offsetY="10"/></hh:charPr>'
        CASE='<hp:switch><hp:case hp:required-namespace="http://www.hancom.co.kr/hwpml/2016/HwpUnitChar">%s</hp:case><hp:default>%s</hp:default></hp:switch>'
        def Q(k,i):
            a,l,ind,pv,nx,ls,kp,tb,bf,ln,out=k
            m=lambda f:f'<hh:margin><hc:intent value="{ind*f}" unit="HWPUNIT"/><hc:left value="{l*f}" unit="HWPUNIT"/><hc:right value="0" unit="HWPUNIT"/><hc:prev value="{pv*f}" unit="HWPUNIT"/><hc:next value="{nx*f}" unit="HWPUNIT"/></hh:margin><hh:lineSpacing type="PERCENT" value="{ls}" unit="HWPUNIT"/>'
            return f'<hh:paraPr id="{i}" tabPrIDRef="{tb}" condense="0" fontLineHeight="0" snapToGrid="0" suppressLineNumbers="0" checked="0"><hh:align horizontal="{a}" vertical="BASELINE"/><hh:heading type="{"OUTLINE" if out else "NONE"}" idRef="0" level="{max(0,out-1)}"/><hh:breakSetting breakLatinWord="KEEP_WORD" breakNonLatinWord="BREAK_WORD" widowOrphan="1" keepWithNext="{kp}" keepLines="{ln}" pageBreakBefore="0" lineWrap="BREAK"/><hh:autoSpacing eAsianEng="0" eAsianNum="0"/>{CASE%(m(1),m(2))}<hh:border borderFillIDRef="{bf}" offsetLeft="0" offsetRight="0" offsetTop="0" offsetBottom="0" connect="0" ignoreMargin="0"/></hh:paraPr>'
        def Tb(k,i):
            it=lambda f,u:''.join(f'<hh:tabItem pos="{p*f}" type="{t}" leader="{l}"{u}/>' for p,t,l in k)
            return f'<hh:tabPr id="{i}" autoTabLeft="0" autoTabRight="0">'+''.join(CASE%(f'<hh:tabItem pos="{p}" type="{t}" leader="{l}" unit="HWPUNIT"/>',f'<hh:tabItem pos="{p*2}" type="{t}" leader="{l}"/>') for p,t,l in k)+'</hh:tabPr>'
        st=[('바탕글','Normal',s.p_(),s.c()),('단원 제목','Unit Title',*s.stU),('소제목','Heading',*s.stH),('문제','Question',*s.stQ)]
        styles=''.join(f'<hh:style id="{i}" type="PARA" name="{n}" engName="{e}" paraPrIDRef="{p}" charPrIDRef="{c}" nextStyleIDRef="{i}" langID="1042" lockForm="0"/>' for i,(n,e,p,c) in enumerate(st))
        fm=['DIGIT','HANGUL_SYLLABLE']*3+['CIRCLED_DIGIT','DIGIT','DIGIT','DIGIT']
        num='<hh:numbering id="1" start="0">'+''.join(f'<hh:paraHead start="1" level="{i+1}" align="LEFT" useInstWidth="1" autoIndent="1" widthAdjust="0" textOffsetType="PERCENT" textOffset="50" numFormat="{f}" charPrIDRef="4294967295" checkable="0"/>' for i,f in enumerate(fm))+'</hh:numbering>'
        g=lambda n,d,f,o:f'<hh:{n} itemCnt="{len(d)}">'+''.join(f(k,i) for k,i in d.items())+f'</hh:{n}>'
        cx=g('charProperties',s.cs,C,0);px=g('paraProperties',s.ps,Q,0);bx=g('borderFills',s.bs,B,1)
        tx=f'<hh:tabProperties itemCnt="{len(s.ts)+1}"><hh:tabPr id="0" autoTabLeft="0" autoTabRight="0"/>'+''.join(Tb(k,i) for k,i in s.ts.items())+'</hh:tabProperties>'
        return f'{HD}<hh:head {NS} version="1.5" secCnt="{len(s.secs)}"><hh:beginNum page="1" footnote="1" endnote="1" pic="1" tbl="1" equation="1"/><hh:refList><hh:fontfaces itemCnt="7">{font}</hh:fontfaces>{bx}{cx}{tx}<hh:numberings itemCnt="1">{num}</hh:numberings>{px}<hh:styles itemCnt="{len(st)}">{styles}</hh:styles></hh:refList><hh:compatibleDocument targetProgram="HWP201X"><hh:layoutCompatibility/></hh:compatibleDocument><hh:docOption><hh:linkinfo path="" pageInherit="0" footnoteInherit="0"/></hh:docOption><hh:trackchageConfig flags="56"/></hh:head>'
    def save(s,path,title,prv):
        n=len(s.secs);h=s.header()
        man=''.join(f'<opf:item id="section{i}" href="Contents/section{i}.xml" media-type="application/xml"/>' for i in range(n))
        man+=''.join(f'<opf:item id="image{i}" href="BinData/image{i}.png" media-type="image/png" isEmbeded="1"/>' for i in s.im.values())
        sp=''.join(f'<opf:itemref idref="section{i}" linear="yes"/>' for i in range(n))
        hpf=f'{HD}<opf:package {NS} version="" unique-identifier="" id=""><opf:metadata><opf:title>{escape(title)}</opf:title><opf:language>ko</opf:language><opf:meta name="creator" content="text"/><opf:meta name="subject" content="text"/><opf:meta name="description" content="text"/><opf:meta name="keyword" content="text"/></opf:metadata><opf:manifest><opf:item id="header" href="Contents/header.xml" media-type="application/xml"/>{man}<opf:item id="settings" href="settings.xml" media-type="application/xml"/></opf:manifest><opf:spine><opf:itemref idref="header" linear="yes"/>{sp}</opf:spine></opf:package>'
        R='http://www.w3.org/1999/02/22-rdf-syntax-ns#';K='http://www.hancom.co.kr/hwpml/2016/meta/pkg#'
        parts=[('header','HeaderFile')]+[(f'section{i}','SectionFile') for i in range(n)]
        rdf=f'{HD}<rdf:RDF xmlns:rdf="{R}">'+''.join(f'<rdf:Description rdf:about=""><ns0:hasPart xmlns:ns0="{K}" rdf:resource="Contents/{p}.xml"/></rdf:Description><rdf:Description rdf:about="Contents/{p}.xml"><rdf:type rdf:resource="{K}{t}"/></rdf:Description>' for p,t in parts)+f'<rdf:Description rdf:about=""><rdf:type rdf:resource="{K}Document"/></rdf:Description></rdf:RDF>'
        with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
            z.writestr('mimetype','application/hwp+zip',compress_type=zipfile.ZIP_STORED)
            z.writestr('version.xml',f'{HD}<hv:HCFVersion xmlns:hv="http://www.hancom.co.kr/hwpml/2011/version" tagetApplication="WORDPROCESSOR" major="5" minor="1" micro="1" buildNumber="0" os="1" xmlVersion="1.5" application="Hancom Office Hangul" appVersion="12.0.0.0"/>')
            z.writestr('Contents/header.xml',h)
            for k,i in s.im.items(): z.write(f'build/art/{k}.png',f'BinData/image{i}.png')
            for i,x in enumerate(s.secs): z.writestr(f'Contents/section{i}.xml',x)
            z.writestr('Contents/content.hpf',hpf);z.writestr('Preview/PrvText.txt',prv)
            z.writestr('settings.xml',f'{HD}<ha:HWPApplicationSetting xmlns:ha="http://www.hancom.co.kr/hwpml/2011/app"><ha:CaretPosition listIDRef="0" paraIDRef="0" pos="0"/></ha:HWPApplicationSetting>')
            z.writestr('META-INF/container.xml',f'{HD}<ocf:container xmlns:ocf="urn:oasis:names:tc:opendocument:xmlns:container" xmlns:hpf="http://www.hancom.co.kr/schema/2011/hpf"><ocf:rootfiles><ocf:rootfile full-path="Contents/content.hpf" media-type="application/hwpml-package+xml"/><ocf:rootfile full-path="Preview/PrvText.txt" media-type="text/plain"/><ocf:rootfile full-path="META-INF/container.rdf" media-type="application/rdf+xml"/></ocf:rootfiles></ocf:container>')
            z.writestr('META-INF/container.rdf',rdf)
            z.writestr('META-INF/manifest.xml',f'{HD}<odf:manifest xmlns:odf="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0"/>')

DK,MD,LT,GR='#404040','#D9D9D9','#F2F2F2','#595959'
def setup(b):
    b.stU=(b.p_('LEFT',ls=130,out=1),b.c(17,1));b.stH=(b.p_('LEFT',prev=1300,nxt=500,ls=130,keep=1,out=2),b.c(12.5,1));b.stQ=(b.p_('LEFT',left=0,ind=-1500,prev=850,nxt=150,keep=1),b.c(9.5))
def band(b,no,title,sub='',w=BW):
    """번호 탭 + 회색 제목 띠"""
    n=4200 if w==BW else 3000
    z=18 if w==BW else 12
    ps=b.P([(b.c(z,1),title)],b.stU[0] if w==BW else b.p_(ls=100,out=1),1 if w==BW else 0)
    if sub: ps+=b.P([(b.c(9.5,0,DK),sub)],b.p_(prev=300,ls=130))
    return b.T([[(b.P([(b.c(z+4 if w==BW else 13,1,'#FFFFFF'),str(no))],b.p_('CENTER',ls=100)),b.bf(fill=DK),'CENTER'),(ps,b.bf(fill=MD),'CENTER')]],[n,w-n],pad=(500,300,500,500) if w==BW else (300,200,260,260),anchor=b.p_(ls=100,nxt=700))
def heading(b,t): return b.P([(b.c(12.5,1),'■ '),*b.rich(t,12.5,1)],b.stH[0],2)
def box(b,label,t,fill,line,w=BW):
    k=3600
    f=lambda l,r:b.bf(l,r,line,line,fill)
    return b.T([[(b.P([(b.c(9.5,1),label)],b.p_('CENTER',ls=130)),f(line,0),'CENTER'),(b.P(b.rich(t,9.5,label=='정리'),b.p_(ls=150)),f(0,line),'CENTER')]],[k,w-k],pad=(300,400,350,350),anchor=b.p_(ls=100,prev=700,nxt=500))
def notes(b,label,rows,fill,line=0,w=BW):
    k=4400;n=len(rows);f=lambda l,r:b.bf(l,r,line,line,fill)
    lab=''.join(b.P([(b.c(9.5,1),t)],b.p_('CENTER',ls=125)) for t in label.split('\n'))
    return b.T([[(lab,f(line,0),'CENTER'),(''.join(b.P(r,b.p_(ls=150,nxt=150 if i<n-1 else 0)) for i,r in enumerate(rows)),f(0,line),'CENTER')]],[k,w-k],pad=(300,400,350,350),anchor=b.p_(ls=100,prev=500,nxt=500))
def picture(b,k):
    from PIL import Image
    p=f'build/art/{k}.png';a,c=Image.open(p).size;w=41000;h=w*c//a
    n=b.im.setdefault(k,len(b.im)+1);z=f'width="{w}" height="{h}"';M=lambda t:f'<hc:{t}Matrix e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"/>'
    x=f'<hp:pic id="{b.nid()}" zOrder="0" numberingType="PICTURE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" href="" groupLevel="0" instid="{b.nid()}" reverse="0"><hp:offset x="0" y="0"/><hp:orgSz {z}/><hp:curSz {z}/><hp:flip horizontal="0" vertical="0"/><hp:rotationInfo angle="0" centerX="{w//2}" centerY="{h//2}" rotateimage="1"/><hp:renderingInfo>{M("trans")}{M("sca")}{M("rot")}</hp:renderingInfo><hc:img binaryItemIDRef="image{n}" bright="0" contrast="0" effect="REAL_PIC" alpha="0"/><hp:imgRect><hc:pt0 x="0" y="0"/><hc:pt1 x="{w}" y="0"/><hc:pt2 x="{w}" y="{h}"/><hc:pt3 x="0" y="{h}"/></hp:imgRect><hp:imgClip left="0" right="{w}" top="0" bottom="{h}"/><hp:inMargin left="0" right="0" top="0" bottom="0"/><hp:imgDim dimwidth="{w}" dimheight="{h}"/><hp:effects/><hp:sz width="{w}" widthRelTo="ABSOLUTE" height="{h}" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="COLUMN" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="0" right="0" top="0" bottom="0"/></hp:pic>'
    return f'<hp:p id="{b.nid()}" paraPrIDRef="{b.p_("CENTER",ls=100,prev=300,nxt=500)}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="{b.c(9.5)}">{x}<hp:t/></hp:run></hp:p>'
def cuts(b,xs):
    """끊어 읽기: 칸마다 영어, 뜻, 아래에 자연스러운 우리말"""
    h=''
    for e,k,f in xs:
        m=[max(vis(x)*1.28,vis(y)*1.05)+2 for x,y in zip(e,k)];q=min(1300,BW/sum(m));W=[int(x*q) for x in m];g=lambda i:b.bf(0,0 if i==len(e)-1 else .3,0,0,LT,'#7F7F7F')
        h+=b.T([[(b.P(b.rich(x,10,1),b.p_('CENTER',ls=130,keep=1))+b.P(b.rich(y,9,0,DK),b.p_('CENTER',ls=130)),g(i),'CENTER') for i,(x,y) in enumerate(zip(e,k))]],W,pad=(200,200,260,260),anchor=b.p_(ls=100,prev=300,nxt=0,keep=1))+b.P([(b.c(9,0,DK),'→ '),*b.rich(f,9,0,DK)],b.p_(left=300,prev=200,nxt=450,ls=140))
    return h
def vis(t): return sum(1 if ord(c)>0x2000 else .55 for c in re.sub(r'\*\*|[\[\]]','',t))
def grid(b,rows,w=BW,keep=1,sz=9,widths=None):
    n=len(rows[0])
    if not widths:
        m=[max(4,min(26,max(vis(r[i]) for r in rows)+1.5)) for i in range(n)];tot=sum(m);widths=[int(w*x/tot) for x in m];widths[-1]+=w-sum(widths)
    out=[]
    for i,r in enumerate(rows):
        hd=i==0
        f=b.bf(0,0,.4 if hd else 0,.12,MD if hd else None)
        out.append([(b.P(b.rich(c,sz,hd),b.p_('CENTER' if hd else 'LEFT',ls=135)),f,'CENTER') for c in r])
    return b.T(out,widths,keep=keep,head=1,pad=(350,250,200,200))
def examples(b,xs):
    e=int(max(BW*.36,min(BW*.55,max(vis(x[1]) for x in xs)*1150+1300)));f=b.bf(0,0,0,.12,None,'#A6A6A6')
    return b.T([[(b.P(b.rich(x[1],10,0),b.p_(ls=135)),f,'CENTER'),(b.P(b.rich(x[2],9,0,DK),b.p_(ls=135)),f,'CENTER')] for x in xs],[e,BW-e],pad=(500,250,190,190),anchor=b.p_(ls=100,prev=100,nxt=500))
FIT=json.load(open('out/fit.json')) if os.path.exists('out/fit.json') else {}   # 1이면 간격만 조금 줄여 한 쪽에 넣음 (tools/fit.py)
def lesson(b,u):
    b.lv=FIT.get(str(u['n']),0)
    try: return lesson_(b,u,False)
    finally: b.lv=0
def lesson_(b,u,two):
    hs=[i for i,k in enumerate(u['body']) if k[0]=='h'];cut=hs[max(1,round(len(hs)*.6))] if two else -1
    h=band(b,u['no'],u['title'],u['goal']);i=0;B=u['body'];A=[]
    while i<len(B):
        k=B[i]
        if k[0]=='x':
            j=i
            while j<len(B) and B[j][0]=='x': j+=1
            h+=examples(b,B[i:j]);i=j;continue
        if k[0]=='r':
            j=i
            while j<len(B) and B[j][0]=='r': j+=1
            h+=cuts(b,[x[1:] for x in B[i:j]]);i=j;continue
        if k[0]=='h':
            x=heading(b,k[1]);h+=x.replace('pageBreak="0"','pageBreak="1"',1) if i==cut else x
        elif k[0]=='p': h+=b.P(b.rich(k[1],10),b.p_(ls=160,nxt=250))
        elif k[0]=='b': h+=b.P([(b.c(10),'• '),*b.rich(k[1],10)],b.p_(left=400,ind=-1080,ls=155,nxt=150))
        elif k[0]=='i': h+=picture(b,k[1])
        elif k[0]=='t': h+=grid(b,k[1])
        elif k[0]=='n': h+=box(b,'주의',k[1],LT,0)
        elif k[0]=='m':
            j=i
            while j<len(B) and B[j][0]=='m': j+=1
            h+=notes(b,'외우는\n방법',[([(b.c(9.5),'• ')] if j-i>1 else [])+b.rich(x[1],9.5) for x in B[i:j]],LT);i=j;continue
        elif k[0]=='c':
            j=i;R=[]
            while j<len(B) and B[j][0]=='c': A.append(B[j]);R.append([(b.c(9.5,1),f'{len(A)}  '),*b.rich(B[j][1],9.5)]);j+=1
            h+=notes(b,'바로\n확인',R,None,.4);i=j;continue
        elif k[0]=='s': h+=box(b,'정리',k[1],None,.4)
        i+=1
    if A: h+=b.P([(b.c(9,1),'바로 확인 정답')],b.p_(prev=500,nxt=100,ls=140,keep=1))+''.join(b.P([(b.c(9,1),f'{n}  {x[2]}  '),*b.rich(x[3],8.5,0,DK)],b.p_(left=850,ind=-850,ls=140)) for n,x in enumerate(A,1))
    return h
CIR='①②③④⑤'
def question(b,n,q):
    L=2050;qs=b.p_('LEFT',left=0,ind=-L,prev=820,nxt=150,keep=1,tabs=((L,'LEFT','NONE'),),ls=150)
    first,*rest=q['q'].split('\n')
    if q['t']=='o': first='다음 뜻이 되도록 단어를 배열하세요. '+first
    long=bool(rest)
    h=b.P([(b.c(10,1),f'{n}\t'),*b.rich(first,9.5,ul=True)],qs,3)
    for r in rest: h+=b.P(b.rich(r,9.5,ul=True),b.p_('LEFT',left=L,nxt=200,ls=165,keep=1,bf=None))
    if q['t']=='c':
        o=q['o'];same=all(CIR[i]==x for i,x in enumerate(o))
        lab=[CIR[i] if same else f'{CIR[i]} {x}' for i,x in enumerate(o)]
        W=(CW-L)/1150;m=max(map(vis,lab));k=len(o) if m<W/len(o)-.9 else 2 if m<W/2-.9 else 1
        step=(CW-L)//k;tabs=tuple((L+step*i,'LEFT','NONE') for i in range(1,k))
        rows=[lab[i:i+k] for i in range(0,len(lab),k)]
        for i,r in enumerate(rows):
            runs=[]
            for j,x in enumerate(r):
                if j: runs.append((b.c(9.5),'\t'))
                runs+=b.rich(x,9.5,ul=True)
            h+=b.P(runs,b.p_('LEFT',left=L,ind=0 if k>1 else -1520,ls=145,keep=int(i<len(rows)-1),tabs=tabs))
        return h
    if q['t']=='o': h+=b.P([(b.c(9.5),'('+' / '.join(q['w'])+')')],b.p_('LEFT',left=L,ls=150,keep=1))
    return h+b.P([(b.c(9.5,0,GR),'답')],b.p_('LEFT',left=L,prev=b.gap,ls=150,bf=b.bf(0,0,0,.12,None,'#7F7F7F')))
def bar(b,t,first=0):
    h=b.H;x=b.T([[(b.P([(b.c(10.5,1),t)],b.p_(ls=100,keep=1)),b.bf(fill=MD),'CENTER')]],[CW],pad=(400,200,200,200),anchor=b.p_(ls=100,prev=0 if first else 1100,nxt=0,keep=1));b.H=h+(1750 if first else 2950);return x
def flow(b,blocks,top=0):
    """blocks=[(만드는 함수, 앞 조각과 붙일지)] 문제 하나가 단 사이에서 잘리지 않게 단을 나눈다"""
    b.w=CW;best=None
    # 문제가 단 사이에서 잘리지 않게 나누되, 쪽수가 가장 적은 채우기를 고른다. 그다음 답 쓸 자리를 조금 줄여 본다
    for gap in (800,500):
        b.gap=gap;made=[]
        for f,glue in blocks:
            b.H=0;x=f();made.append([x,b.H,glue])
        for lim in (.925,.945,.96,.975):
            out='';y=top;i=0;col=0
            while i<len(made):
                j=i+1;x,h,_=made[i]
                while made[j-1][2] and j<len(made): x+=made[j][0];h+=made[j][1];j+=1
                if y and y+h>70012*lim: x=x.replace('columnBreak="0"','columnBreak="1"',1);y=0;col+=1
                out+=x;y+=h;i=j
            if best is None or col//2<best[0]: best=(col//2,out)
    b.w=BW;return best[1]
def cover(b,sub,desc):
    g=lambda n:''.join(b.P([],b.p_()) for _ in range(n))
    line=b.bf(0,0,1.0,0)
    h=b.P([],b.p_())+g(9)+b.P([(b.c(14,0,DK),'중·고등학생을 위한 기초부터 수능 어법까지')],b.p_(ls=130,nxt=900))
    h+=b.T([[(b.P([(b.c(40,1,'#FFFFFF'),'영어 문법 마스터')],b.p_(ls=110)),b.bf(fill=DK),'CENTER')]],[BW],pad=(1800,600,2600,2600))
    h+=b.P([(b.c(22,1),sub)],b.p_(prev=1600,nxt=700,ls=130))
    for d in desc:h+=b.P([(b.c(11.5,0,DK),d)],b.p_(ls=170))
    return h
def divider(b,k):
    us=[(str(c['n']),c['title']+('' if c['m'] else ' (준비 중)')) for c in CU if c['b']+1==k]
    h=b.P([],b.p_())+''.join(b.P([],b.p_()) for _ in range(9 if len(us)<20 else 1))
    h+=b.P([(b.c(64,1,'#A6A6A6'),str(k))],b.p_(ls=100,nxt=600))+b.P([(b.c(28,1),f'{k}권 {PN[k]}')],b.p_(ls=120,nxt=900))
    h+=b.P([(b.c(11.5,0,DK),PD[k])],b.p_(ls=160,nxt=1800))
    r=b.bf(0,0,0,.12,None,'#A6A6A6')
    return h+b.T([[(b.P([(b.c(10.5,1),u[0])],b.p_('CENTER',ls=120)),r,'CENTER'),(b.P([(b.c(10.5),u[1])],b.p_(ls=120)),r,'CENTER')] for u in us],[4000,BW-4000],pad=(300,300,*(170,170)))
def toc(b,items,cols):
    w=CW if cols==2 else BW
    h=''
    for i,(t,p,lv) in enumerate(items):
        pp=b.p_('LEFT',left=0,ind=-1800 if lv else 0,prev=900 if not lv else 0,ls=138 if lv else 145,tabs=((w,'RIGHT','DOT'),),keep=int(not lv))
        h+=b.P([(b.c(9 if lv else 11,0 if lv else 1),f'{t}\x01{p}')],pp)
    return h
def exam(b,e):
    f=lambda:bar(b,e['title'],1)+b.P([(b.c(9),f"30문항, 제한 시간 {e['min']}분")],b.p_(prev=400,ls=140))+b.P([(b.c(9),'날짜          맞힌 개수        / 30')],b.p_(prev=300,ls=140,bf=b.bf(0,0,0,.12)))
    return flow(b,[(f,1)]+[(lambda i=i,q=q:question(b,i,q),0) for i,q in enumerate(e['qs'],1)])
def answers(b,qs,ref=0):
    def one(i,q):
        a=CIR[q['a']]+(''if q['o'][q['a']] in CIR or len(q['o'][q['a']])>26 else ' '+re.sub(r'\*\*|[\[\]]','',q['o'][q['a']])) if q['t']=='c' else ' / '.join(q['a'][:3])
        e=q['e']+(f" ({MT[q['u']][0]['n']}단원)" if ref else '')
        return b.P([(b.c(9,1),f'{i}\t{a}  '),*b.rich(e,8.5,0,DK)],b.p_('LEFT',left=0,ind=-1950,ls=140,nxt=170,tabs=((1950,'LEFT','NONE'),)))
    return [(lambda i=i,q=q:one(i,q),0) for i,q in enumerate(qs,1)]
bars=lambda b,t,first:[(lambda:bar(b,t,first),1)]
pages=lambda k:json.load(open(f'out/pages-{k}.json')) if os.path.exists(f'out/pages-{k}.json') else {}

def main():
    b=Book();setup(b);pg=pages(1);P=lambda k:pg.get(k,'0')
    b.sec(cover(b,'본책',[f'네 권 72단원 과정, 지금 {72-len(SOON)}단원과 문제 {NQ:,}문항','진단평가와 모의고사 5회 180문항','불규칙동사, 구동사, 전치사 숙어 암기표']),num=False)
    g=b.P([(b.c(18,1),'이 책을 공부하는 방법')],b.p_(nxt=900,ls=130))
    for t,d in [('시작점을 찾는다','먼저 진단평가 30문항을 풉니다. 맞힌 문제가 열에 여덟보다 적은 권이 있으면 그 권의 첫 단원부터 시작합니다. 처음 배우는 사람은 1단원부터 차례로 봅니다.'),('설명을 읽고 예문을 소리 내어 읽는다','굵은 글씨와 예문을 먼저 봅니다. 주의 상자에는 우리말 때문에 자주 틀리는 점을, 정리 상자에는 그 단원에서 꼭 기억할 한 줄을 적었습니다.'),('세 단계로 문제를 푼다','기본 10문항은 개념 확인, 응용 10문항은 비슷한 것 구별하기, 실전 10문항은 직접 쓰기와 배열하기입니다. 24문항 이상 맞히면 다음 단원으로 넘어갑니다.'),('틀린 문제는 번호에 표시하고 다시 푼다','정답과 해설은 따로 묶었습니다. 틀린 까닭을 읽고, 사흘 뒤에 표시한 문제만 다시 풉니다.'),('정해진 단원까지 마치면 모의고사를 본다','1회는 14단원, 2회는 21단원, 3회는 2권, 4회는 3권, 5회는 4권의 수능 어법을 마친 뒤에 시간을 재고 풉니다.')]:
        g+=heading(b,t)+b.P(b.rich(d,10.5),b.p_(ls=170))
    g+=heading(b,'네 권의 차례')+grid(b,[['권','단원','배울 때'],*[[b2['t'],f"{min(c['n'] for c in CU if c['b']==i)}~{max(c['n'] for c in CU if c['b']==i)}단원",b2['w']] for i,b2 in enumerate(BK)]],widths=[18000,14000,BW-32000])
    g+=b.P(b.rich('권마다 첫 쪽에 "준비 중"이라고 적힌 단원은 아직 만들지 않은 단원입니다. 만들어지는 대로 넣습니다.',10.5),b.p_(ls=170,prev=600))
    b.sec(g)
    it=[]
    it.append(('진단평가',P('dx'),0))
    for k in range(1,5):
        it.append((f'{k}권 {PN[k]}',P(f'part{k}'),0));it+=[(f"{u['no']}  {u['title']}",P(f"u{u['n']}"),1) for u in U if u['part']==k]
    it.append(('모의고사',P('m1'),0));it+=[(e['title'].replace('모의고사 ',''),P(e['id']),1) for e in X[1:]]
    it.append(('부록',P('irregular'),0));it+=[(t,P(k),1) for k,t in(('irregular','불규칙동사'),('phrasal','구동사'),('prep','전치사 숙어'),('confuse','헷갈리는 단어'))]
    b.sec(b.P([(b.c(18,1),'차례')],b.p_(nxt=500,ls=130))+toc(b,it,2),2,mark='toc')
    b.sec(exam(b,X[0]),2,'진단평가',mark='dx')
    for k in range(1,5):
        b.sec(divider(b,k),num=False,mark=f'part{k}')
        for u in U:
            if u['part']!=k: continue
            n=f"{u['no']}. {u['title']}"
            b.sec(lesson(b,u),1,n,mark=f"u{u['n']}")
            h=[];i=0
            for l,t in((1,'기본 문제'),(2,'응용 문제'),(3,'실전 문제'),(4,'서술형과 도전 문제')):
                if not any(q['l']==l for q in u['qs']): continue
                h+=bars(b,t,l==1)
                for q in u['qs']:
                    if q['l']==l: i+=1;h.append((lambda i=i,q=q:question(b,i,q),0))
            b.sec(flow(b,h),2,n+' 문제',mark=f"q{u['n']}")
    for e in X[1:]: b.sec(exam(b,e),2,e['title'],mark=e['id'])
    for k,t,hd,w in(('irregular','불규칙동사',['원형','과거형','과거분사','뜻'],None),('phrasal','구동사',['표현','뜻'],None),('prep','전치사 숙어',['표현','뜻'],None),('confuse','헷갈리는 단어',['단어','구별하기'],[14000,BW-14000])):
        w1=CW if k!='confuse' else BW
        if k=='irregular': w=[4700,6000,6000,CW-16700]
        elif k!='confuse': w=[11000,CW-11000]
        b.sec(band(b,'표',t,w=w1)+grid(b,[hd]+[[c.replace('/',' / ') if k=='irregular' else c for c in x] for x in A[k]],w1,keep=0,sz=9,widths=w),2 if k!='confuse' else 1,'부록 '+t,mark=k)
    b.save('out/영어문법마스터_본책.hwpx','영어 문법 마스터 본책','영어 문법 마스터 본책\r\n네 권 72단원 과정\r\n')
    json.dump(b.marks,open('out/marks-1.json','w'))
    b=Book();setup(b);pg=pages(2);P=lambda k:pg.get(k,'0')
    b.sec(cover(b,'정답과 해설',['단원별 문제, 진단평가, 모의고사 전 문항 해설']),num=False)
    it=[('진단평가',P('dx'),0)]
    for k in range(1,5): it.append((f'{k}권 {PN[k]}',P(f"part{k}"),0))
    it.append(('모의고사',P('m1'),0))
    note='쓰기 문제에서는 뜻과 문법이 맞으면 다른 답도 정답입니다. 줄임말(do not과 don\'t)은 같은 답으로 봅니다. 빗금(/)으로 나눈 답은 모두 맞습니다.'
    b.sec(b.P([(b.c(18,1),'차례')],b.p_(nxt=500,ls=130))+toc(b,it,1)+box(b,'채점',note,LT,0),1)
    b.sec(flow(b,bars(b,'진단평가',1)+answers(b,X[0]['qs'],1)),2,'진단평가 해설',mark='dx')
    for k in range(1,5):
        h=[]
        for j,u in enumerate([u for u in U if u['part']==k]): h+=bars(b,f"{u['no']}. {u['title']}",j==0)+answers(b,u['qs'])
        b.sec(flow(b,h),2,f'{k}권 {PN[k]} 해설',mark=f'part{k}')
    b.sec(flow(b,sum((bars(b,e['title'],j==0)+answers(b,e['qs'],1) for j,e in enumerate(X[1:])),[])),2,'모의고사 해설',mark='m1')
    b.save('out/영어문법마스터_정답과해설.hwpx','영어 문법 마스터 정답과 해설','영어 문법 마스터 정답과 해설\r\n')
    json.dump(b.marks,open('out/marks-2.json','w'))
main()
