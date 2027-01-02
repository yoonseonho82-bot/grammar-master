# 중등 내신 마스터 플러스 (nae2)
기존 '중등 내신 마스터'(`nae/`)를 복사해 수행평가 도구와 새 과목을 더해 가는 새 앱이다. 기존 앱은 손대지 않는다([앱 설계](../기획/앱_중등내신.md), [수행평가 설계](../기획/수행평가.md)).

- 만들기: `python3 nae2/build.py` → `nae2/out/`. Claude 안의 판과 설치 주소 판은 같다(01-02 사용자 결정으로 한 판). 수행평가 견본은 `src/pa.js`의 paSeed
- 설치용: `python3 nae2/site.py` → `../naesin-plus`(저장소를 만들기 전이다)
- 수학(01-02): 원고 `sh/book/m01~m22.html`, `sh/q/m01~m22.txt`. 수식·그래프는 `sh/tools/mathfig.py`, 수학 단답 채점은 `src/app.js`의 `mz`·`mq`(q.m인 문제만). 점검 `node nae2/test/math.js nae2/out`
- 점검: `node nae2/test/pa.js nae2/out`(수행평가, 누가 공부하나, 기록 가져오기. jsdom 필요), `node nae2/test/t.js`(기존 학습 기능, playwright 필요)
- 과학·역사 단원은 `sh/`에서 함께 만든다. `sh/`를 고치면 두 앱 모두 다시 만든다
- 수행평가 화면은 `src/pa.js`, 과목·학기 차림표는 `menu.py`. 새 과목은 차림표에 한 줄 더하고 단원 원고를 넣는다
- 기록은 `naesin2`(누가 공부하나)와 `naesin2-사람`에 저장한다. 기존 앱의 `naesin-v1`은 읽기만 한다. 설치 캐시 이름은 `n2-`로 시작해 기존 앱(`ns-`)과 겹치지 않는다
- 교과서 단원(가족 암호): 비공개 저장소 `study-private/교과서/<과목 id>/`에 `units.json`(`[{"src":"kt01","t":"제목"}]`), `book/kt01.html`, `q/kt01.txt`를 두면 `build.py`가 그 과목 끝에 '교과서 작품' 묶음을 만들고, 단원 파일을 `study-private/앱/가족암호.txt`의 암호로 잠가 `u/<id>.enc`로만 내보낸다(AES-GCM, PBKDF2 20만 번). 앱은 처음 열 때 암호를 묻고 풀쇠를 `naesin2-lock`에 둔다. 원문은 공개 저장소에 넣지 않는다. 시험: `NAE_PRIV=다른폴더/ python3 nae2/build.py`
