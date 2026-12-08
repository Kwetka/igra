import sys, os
for f in ['title.py','s1.py','s2.py','s3.py','s4.py','s5.py']:
    p='work2/'+f
    if os.path.exists(p): exec(open(p).read())
doc.save('Отчёт_УСР_МОБ_вариант_а.docx')
print('SAVED')
