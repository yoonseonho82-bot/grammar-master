# 교재 만들기: bash en/make.sh v1 새폴더 (1권 통째) 또는 1-6 새폴더   (글꼴: bash en/fonts.sh 폴더 한 번, ENFONT=그 폴더)
set -e
cd "$(dirname "$0")/.."
one(){ python3 en/build.py $1 "$2" >"$2.log"; node en/pdf.js "$2" $3 >>"$2.log"; }
mkdir -p "$2"
one $1 "$2" 본책; python3 en/note.py "$2" $1; one $1 "$2"; python3 en/note.py "$2" $1 >/dev/null; LAST=1 one $1 "$2"; cat "$2.log"
python3 en/merge.py "$2"
for f in 본책 정답과해설; do echo $f $(pdfinfo "$2/$f.pdf"|grep Pages); done
