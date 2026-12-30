"""따로 뽑은 표지(가장자리까지 색이 차는 쪽)를 첫 쪽에 끼운다: python3 en/merge.py 폴더"""
import sys,os
from pypdf import PdfWriter,PdfReader
d=sys.argv[1]
for f in('본책','정답과해설'):
    c=f'{d}/표지_{f}.pdf'
    if not os.path.exists(c):continue
    w=PdfWriter(clone_from=f'{d}/{f}.pdf');w.insert_page(PdfReader(c).pages[0],0);w.remove_page(1);w.add_metadata({'/Title':f'영어 문법 마스터 {f}'})
    w.compress_identical_objects(remove_duplicates=True,remove_unreferenced=True);w.write(f'{d}/{f}.pdf')
