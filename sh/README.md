# 과학·역사 단원 (중2 1학기)
단원 이름은 s11(과학 11단원), h10(역사 10단원), k04(국어), m04(수학)처럼 쓴다. 수학 원고의 수식과 그래프는 `tools/mathfig.py` 맨 위 설명을 따른다.
- `book/` 교재 본문, `q/` 문제(되짚기 5 + 실전 25 + 7일 뒤 복습 5), `lec/` 강의 대본, `img/` 암석 사진(출처는 `img/출처.md`), `out/lec/` 완성된 음성
- `words.txt` 한자어와 용어 풀이. 교재는 `<word>이름</word>`, 강의는 `@h 이름`으로 부른다
- `tools/fig.py` 교재와 강의가 함께 쓰는 그림. `tools/lecture.py`에 대본 쓰는 법이 있다
- 문제 원고(`q/`, `mock/`)의 객관식에는 틀린 보기마다 까닭을 적는다. `! 1,4 글`은 보기 ①④의 까닭, `! ㄱ 글`은 상자 속 ㄱ의 까닭이다. 하나라도 빠지면 `tools/build.py`가 멈추고, 아직 까닭이 없는 문제 수를 맨 끝에 알려 준다
## 만드는 순서
교재와 문제를 먼저 만들고, 확정된 뒤에 강의(1, 2번)를 만든다. 음성이 없는 단원은 앱에 강의가 보이지 않는다.
1. `python3 sh/tools/voice.py synth 0 4` (0~3을 함께 돌린다) → `voice.py mix` → 음성
   고른 단원만: `UNITS="s01 h01" python3 sh/tools/voice.py synth 0 4`, `voice.py mix s01 h01`. 두 편 강의는 `h03a.txt`, `h03b.txt`
2. `python3 sh/tools/hear.py sh/out/lec/s11` 음성을 받아써 대본과 견준다 (sh 폴더에서 실행: `python3 tools/hear.py out/lec/s11`)
3. `python3 sh/tools/build.py` → `sh/out/index.html`과 인쇄용 화면. 새 단원은 이 파일의 U에 한 줄 보탠다
4. `node sh/tools/shot.js 폴더 s11` 세 가지 화면 크기 검사와 인쇄용 PDF

5. `python3 nae/build.py` 다음에 `node nae/test/lec.js s01 h03a` 강의 화면 검사(넘침, 그림에 없는 글자를 짚는 곳)

- 부록: `python3 tools/extra.py extra/세계사_뼈대.html` → `out/세계사_뼈대.pdf` (build.py 다음에)
- 문제는 하나만 떼어 놓아도 풀 수 있어야 한다. '14번의 그림에서'처럼 다른 문제를 가리키지 않고 그림을 다시 넣는다. 옆 문제의 답이 물음에 드러나지 않게 한다.
