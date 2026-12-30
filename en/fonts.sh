# 교재 글꼴(모두 무료 글꼴)을 받는다: bash en/fonts.sh 폴더
set -e
mkdir -p "$1"; cd "$1"
for p in pretendard@1.3.9 @fontsource/poppins@6.0.0 @fontsource/jua@6.0.1 @fontsource/gaegu@6.0.1; do
  t=$(npm pack --silent $p); mkdir -p "${t%.tgz}"; tar xzf $t -C "${t%.tgz}"
done
