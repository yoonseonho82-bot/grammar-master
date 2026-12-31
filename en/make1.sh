# 1권 만들기: ENFONT=글꼴폴더 bash en/make1.sh 새폴더. 본책 218쪽을 지키려고 조판은 1권을 완성한 때(be52064)의 en/을 쓰고, 글과 까닭은 지금 것을 쓴다
set -e
cd "$(dirname "$0")/.."; W="$2"; [ -n "$W" ] || W=$(mktemp -d)/w
git worktree add -q --detach "$W" be52064
for d in src tools; do cp -r $d/. "$W/$d/"; done
trap 'git worktree remove --force "$W"' EXIT
python3 en/why.py "$W"; bash "$W/en/make.sh" v1 "$1"; python3 en/check.py "$1"
