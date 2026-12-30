# 시안 한 번에 보기: bash en/try.sh 새폴더 단원
S=$1;mkdir -p "$S"
for t in A B;do python3 en/build.py $2 $t $S/$t.html;done
for t in A B;do (node en/pdf.js $S/$t.html $S/$t.pdf && pdfinfo $S/$t.pdf|grep Pages; pdftoppm -r 70 -png $S/$t.pdf $S/$t; montage $S/$t-*.png -tile 4x -geometry +6+6 -background '#888' $S/m$t.png)& done;wait
