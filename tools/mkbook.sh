# 교재 만들기: 쪽 번호가 맞을 때까지 두 번 돌린다. 사용: RHWP=... bash tools/mkbook.sh
set -e
python3 tools/art.py;COLOR=1 node tools/art.js
for i in 1 2;do python3 tools/book.py
node tools/render.js 1 out/영어문법마스터_본책.hwpx & node tools/render.js 2 out/영어문법마스터_정답과해설.hwpx & wait;done
python3 tools/book.py
