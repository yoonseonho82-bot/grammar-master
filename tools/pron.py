import re
W='''a 에이|an 언|the 더|i 아이|my 마이|me 미|mine 마인|you 유|your 유어|yourself 유어셀프|he 히|his 히즈|him 힘|himself 힘셀프|she 쉬|her 허|herself 허셀프|it 잇|its 잇츠|it's 잇츠|self 셀프|we 위|us 어스|they 데이|their 데어|them 뎀
be 비|am 앰|are 아|is 이즈|was 워즈|were 워|been 빈|being 비잉|i'm 아임|isn't 이즌트|aren't 안트|wasn't 워즌트|not 낫|do 두|does 더즈|did 디드|don't 돈트|doesn't 더즌트|didn't 디든트|have 해브|has 해즈|had 해드|having 해빙|haves 해브즈
can 캔|can't 캔트|could 쿠드|may 메이|maybe 메이비|must 머스트|should 슈드|will 윌|would 우드|willn't 윌른트|won't 워운트|better 베터|rather 래더|able 에이블|used 유즈드|going 고잉
s 에스|es 이에스|ed 이디|d 디|ing 아이엔지|er 이알|est 이에스티|ly 엘와이|p.p 피피|y 와이|e 이|h 에이치|n 엔|m 엠|p 피|f 에프|v 브이|u 유|asap 에이에스에이피
to 투|too 투|of 오브|in 인|on 온|at 앳|by 바이|for 포|from 프롬|with 위드|as 애즈|about 어바웃|between 비트윈|among 어망|during 듀링|until 언틸|since 신스|ago 어고|without 위다웃|than 댄|like 라이크
and 앤드|but 벗|or 오어|nor 노어|so 쏘|if 이프|unless 언레스|because 비코즈|though 도우|although 얼도우|despite 디스파이트|while 와일|both 보우스|either 이더|neither 니더|whether 웨더|however 하우에버
that 댓|this 디스|these 디즈|those 도우즈|there 데어|here 히어|who 후|whose 후즈|whom 훔|which 위치|what 왓|when 웬|where 웨어|why 와이|how 하우|ever 에버|whoever 후에버|whomever 후머버|whatever 와레버|whenever 웨네버|matter 매러
yes 예스|no 노|now 나우|yesterday 예스터데이|last 라스트|week 위크|year 이어|every 에브리|each 이치|all 올|some 썸|any 애니|other 아더|others 아더즈|another 어나더|one 원|only 온리|also 올소|almost 올모스트|most 모스트|more 모어|many 메니|much 머치|few 퓨|little 리틀|lot 랏|enough 이너프|something 썸띵|anything 애니띵|thing 띵|things 띵즈|half 해프|number 넘버|twice 트와이스|very 베리|even 이븐|still 스틸|far 파|just 저스트|already 올레디|yet 옛|once 원스|never 네버|often 오픈|hardly 하들리|well 웰
kind 카인드|kindly 카인들리|friendly 프렌들리|beautiful 뷰티풀|easily 이질리|lonely 론리|lovely 러블리|quick 퀵|quickly 퀴클리|water 워터|day 데이|dog 도그|dogs 도그즈|book 북|books 북스|sister 시스터|pretty 프리티|desk 데스크|brother 브라더|brothers 브라더즈|play 플레이|plays 플레이즈|playing 플레잉|games 게임즈|drinks 드링크스|studies 스터디즈|study 스터디|studied 스터디드|studying 스터디잉|leaf 리프|leaves 리브즈|men 멘|feet 핏|children 칠드런|homework 홈워크|homeworks 홈워크스|apple 애플|hour 아워|university 유니버시티|honest 어니스트|people 피플|shoes 슈즈|house 하우스
watch 워치|watched 워치드|go 고|goed 고드|went 웬트|gone 곤|read 리드|reads 리즈|reading 리딩|eat 잇|ate 에이트|eaten 이튼|eating 이팅|saw 쏘|see 씨|seen 씬|seeing 씨잉|stop 스탑|stopped 스탑트|work 워크|tired 타이어드|busy 비지|run 런|runs 런즈|running 러닝|walk 워크|walking 워킹|swim 스윔|swimming 스위밍|look 룩|looked 룩트|listen 리슨|crying 크라잉|want 원트|wants 원츠|wanted 원티드|come 컴|comes 컴즈|coming 커밍|came 케임|broke 브로크|broken 브로큰|know 노우|knew 뉴|known 노운|make 메이크|made 메이드|say 세이|said 새드|tell 텔|told 톨드|let 렛|let's 렛츠|marry 매리|explain 익스플레인|introduce 인트로듀스|discuss 디스커스|give 기브|up 업|live 리브|lives 리브즈|become 비컴|get 겟|turn 턴|think 씽크|clean 클린|cleaned 클린드|called 콜드|wait 웨잇|quiet 콰이엇|stay 스테이|arrive 어라이브|buy 바이|bought 보트|catch 캐치|enjoy 인조이|doing 두잉|try 트라이|smoking 스모킹|bring 브링|leave 리브|left 레프트|dancing 댄싱|boring 보어링|bored 보어드|shocking 쇼킹|written 리튼|hearing 히어링|closed 클로즈드|following 팔로잉|built 빌트|crossed 크로스트|finish 피니시|finished 피니시트|started 스타티드|sleeping 슬리핑|happen 해픈|happened 해픈드|appear 어피어|die 다이|disappeared 디스어피어드|take 테이크|care 케어|speak 스피크|speaks 스피크스|need 니드|needs 니즈|exercises 엑서사이지즈|ended 엔디드|stands 스탠즈|stand 스탠드|standing 스탠딩|found 파운드|travel 트래블|sat 샛|singing 씽잉|teaching 티칭|meeting 미팅|changed 체인지드|invented 인벤티드|delivered 딜리버드|wearing 웨어링|wish 위시
happy 해피|sad 쌔드|sorry 쏘리|good 굿|goodly 굿리|hard 하드|late 레이트|lately 레이틀리|high 하이|highly 하일리|fast 패스트|fastly 패스틀리|easy 이지|easier 이지어|strong 스트롱|tall 톨|alone 얼론|alive 얼라이브|asleep 어슬립|young 영|cold 콜드|salty 솔티|idea 아이디어|park 파크|carrots 캐럿츠|singers 싱어즈|movies 무비즈|mountain 마운틴|boy 보이|bag 백|car 카|teacher 티처|traffic 트래픽|money 머니|order 오더|languages 랭귀지즈|sick 씩|way 웨이|reason 리즌|as 애즈|table 테이블|hill 힐|place 플레이스|fact 팩트|news 뉴스|snow 스노우|strange 스트레인지|extremely 익스트림리|carefully 케어풀리|open 오픈|correctly 커렉틀리|ability 어빌리티|possible 파서블|school 스쿨|piece 피스|advice 어드바이스|two 투|cups 컵스|coffee 커피|tom's 탐즈|tom 탐|bike 바이크|nice 나이스|text 텍스트|cat 캣|likes 라익스|next 넥스트|shall 쉘|happily 해필리|english 잉글리시|plays 플레이즈'''
W+='|o 오|x 엑스|ch 씨에이치|sh 에스에이치|dances 댄시즈|sang 쌩|song 쏭|washes 워시즈|wash 워시|watches 워치즈|fix 픽스|fixes 픽시즈|goes 고우즈|girl 걸|friend 프렌드|friends 프렌즈|man 맨|mina 미나|sings 씽즈|agree 어그리|angry 앵그리|box 박스|cleans 클린즈|hungry 헝그리|r 알|teach 티치|teaches 티치즈|thirsty 써스티|tries 트라이즈|warm 웜|wear 웨어|always 올웨이즈|usually 유주얼리|cook 쿡|cry 크라이|drink 드링크|find 파인드|foot 풋|furniture 퍼니처|ie 아이이|lie 라이|lose 루즈|making 메이킹|plan 플랜|played 플레이드|re 알이|roof 루프|slept 슬렙트|t 티|visit 비짓|weren\'t 원트|write 롸이트|wrote 로우트|paper 페이퍼|sometimes 썸타임즈'
M={}
for x in W.replace('\n','|').split('|'):
    k,v=x.split(' ',1);M[k]=v
KEEP={"I am hungry","Sora drinks milk","My shoes are dirty","She is in the garden","Is he a cook","We are not late","We aren't late","I don't like carrots","Does he plays","Does he have a bike","We play baseball","It is cold today","Was he tired yesterday","Did you see Tom","I walk to school","I am studying English","Did you get up","Where does she live","She sings well","You are happy","You are happily","Give it to me","Don't be late","What a nice day","However tired you are","If I were rich","in Paris I met her","Here it comes","Why don't we"}
D='영일이삼사오육칠팔구'
def sino(n):
    if n==0:return '영'
    s='';
    for u,m in((1000,'천'),(100,'백'),(10,'십'),(1,'')):
        q=n//u;n%=u
        if q:s+=('' if q==1 and m else D[q])+m
    return s
def big(n):
    o=''
    for u,m in((10**8,'억 '),(10**4,'만 '),(1,'')):
        q=n//u;n%=u
        if q or u==1 and not o:o+=('' if q==1 and m=='만 ' else sino(q))+m
    return o.strip()
H=['','한','두','세','네','다섯','여섯','일곱']
def num(t):
    t=re.sub(r'(\d+)시',lambda m:H[int(m[1])]+' 시',t)
    t=re.sub(r'(?<=\d),(?=\d{3})','',t)
    t=re.sub(r'(\d+)\.(\d+)',lambda m:big(int(m[1]))+' 점 '+''.join('영'if c=='0'else D[int(c)]for c in m[2]),t)
    t=re.sub(r'(?<!\d)0{2,}(?!\d)',lambda m:'공'*len(m[0]),t)
    return re.sub(r'\d+',lambda m:big(int(m[0])),t)
miss=set()
def word(w,last):
    k=w.lower().strip('.').replace('’',"'")
    if k in M:return M[k]
    miss.add(w);return w
def ko(t):
    def f(m):
        s=m[0];end='';core=s
        while core and core[-1] in ".'": end=core[-1]+end;core=core[:-1]
        if end.endswith("'") : end=end[:-1]
        if core=='p.p': end=end[1:]
        if core.endswith('p.p') : end=end[1:]
        if core in KEEP and not re.match('[가-힣]',m.string[m.end():m.end()+1]):return core+end
        out=[]
        for p in core.split(' '):
            e='';
            while p.endswith('.') and p!='p.p.': p=p[:-1];e='.'
            out.append(('어' if p=='a' and len(core.split())>1 else word(p,0))+e)
        return ' '.join(out)+end
    t=re.sub(r"[A-Za-z][A-Za-z.'’]*(?: [A-Za-z][A-Za-z.'’]*)*",f,t)
    t=re.sub(r"(?<![A-Za-z])'|'(?![A-Za-z])",'',num(t).replace('"','').replace('’',"'").replace('~',''))
    return re.sub(r'\s+',' ',t).strip()
# 영어 음성에 넘길 때만 바꿔 읽는 말: 과거형 read는 '레드', 한글은 Hangul
RED={"He read the book yesterday.","He read a book.","I read three books during the vacation.","I read it.","The book which I read was fun.","He read a book, listening to music.","The book I read was fun.","He didn't go out. Instead, he read a book."}
def en(t):return (re.sub(r'\bread\b','red',t) if t in RED else t).replace('Hangeul','Hangul')
