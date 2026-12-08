# -*- coding: utf-8 -*-
exec(open('work2/doc.py').read())

para('МИНИСТЕРСТВО ОБРАЗОВАНИЯ РЕСПУБЛИКИ БЕЛАРУСЬ',bold=True,size=13,
     align=WD_ALIGN_PARAGRAPH.CENTER,indent=Cm(0),ls=1.0)
para('УО «ПОЛЕССКИЙ ГОСУДАРСТВЕННЫЙ УНИВЕРСИТЕТ»',bold=True,size=13,
     align=WD_ALIGN_PARAGRAPH.CENTER,indent=Cm(0),ls=1.0,sa=4)
para('Инженерный факультет',size=13,align=WD_ALIGN_PARAGRAPH.CENTER,indent=Cm(0),ls=1.0)
para('Кафедра информационных технологий и интеллектуальных систем',size=13,
     align=WD_ALIGN_PARAGRAPH.CENTER,indent=Cm(0),ls=1.0)
for _ in range(6): para('',indent=Cm(0),ls=1.0)
para('ОТЧЁТ',bold=True,size=18,align=WD_ALIGN_PARAGRAPH.CENTER,indent=Cm(0),ls=1.0)
para('УСР №1',bold=True,size=15,align=WD_ALIGN_PARAGRAPH.CENTER,indent=Cm(0),ls=1.0)
para('',indent=Cm(0),ls=1.0)
para('по дисциплине: «Эконометрика и исследование операций в экономике»',size=13,
     align=WD_ALIGN_PARAGRAPH.CENTER,indent=Cm(0),ls=1.0)
para('на тему: «Модели межотраслевого баланса»',bold=True,size=13,
     align=WD_ALIGN_PARAGRAPH.CENTER,indent=Cm(0),ls=1.0)
para('Вариант «а»',bold=True,size=13,align=WD_ALIGN_PARAGRAPH.CENTER,indent=Cm(0),ls=1.0)
for _ in range(8): para('',indent=Cm(0),ls=1.0)
data=[['Выполнил:','студент группы 24ИТ-3','Ильич Э.С.'],
      ['Проверил:','ассистент','Верич А.И.']]
t=doc.add_table(rows=2,cols=3); t.alignment=WD_TABLE_ALIGNMENT.CENTER
for i,row in enumerate(data):
    for j,v in enumerate(row):
        c=t.cell(i,j); c.text=''
        p=c.paragraphs[0]; p.paragraph_format.first_line_indent=Cm(0)
        p.paragraph_format.line_spacing=1.0
        p.alignment=WD_ALIGN_PARAGRAPH.RIGHT if j==2 else WD_ALIGN_PARAGRAPH.LEFT
        r_=p.add_run(v); r_.font.size=Pt(13)
for i in range(2):
    t.cell(i,0).width=Cm(4); t.cell(i,1).width=Cm(8); t.cell(i,2).width=Cm(4.5)
for _ in range(8): para('',indent=Cm(0),ls=1.0)
para('ПИНСК 2026',bold=True,size=13,align=WD_ALIGN_PARAGRAPH.CENTER,indent=Cm(0),ls=1.0)
pagebreak()

h1('ЗАДАЧА 1.6')
para('Для условной экономики, состоящей из трёх отраслей, за отчётный период известны '
     'межотраслевые потоки продукции и вектор конечного использования продукции. Учитывая, что '
     '30 % ВДС приходится на заработную плату, требуется:')
for s in ['1) построить схему МОБ за отчётный период с дополнительным выделением промежуточного '
          'потребления, промежуточных затрат, заработной платы и прочих элементов ВДС;',
          '2) рассчитать матрицу коэффициентов прямых затрат A;',
          '3) определить в плановом периоде валовой выпуск продукции Xпл, если конечное '
          'использование определяется вектором Yпл, и построить схему МОБ в плановом периоде;',
          '4) определить, как изменятся цены в отраслях, если цена на продукцию во второй отрасли '
          'увеличится в 3 раза, при этом учесть, что рост заработной платы во всех отраслях '
          'отстаёт от роста цен на 20 %;',
          '5) определить, как изменятся индексы цен на продукцию отраслей, если заработная плата '
          'в третьей отрасли увеличится на 50 %, а в других отраслях останется неизменной.']:
    para(s,sa=2)

h2('Исходные данные')
para('Согласно варианту «а» (табл. 1.3 методички) за отчётный период известны межотраслевые потоки '
     'продукции и вектор конечного использования (млн. руб.):')
mat('m_xotch_1.png', 7.0)
para('Параметры варианта: доля заработной платы в ВДС p = 30 %; плановый вектор конечного '
     'использования Yпл = (35; 70; 50)ᵀ (рис. 1).')
mat('m_Ypl.png', 3.2)
cap('Рисунок 1 – Вектор конечного использования продукции в плановом периоде')
para('В задаче 4: отрасль n1 = 2, индекс роста цен r = 3, отставание заработной платы от роста '
     'цен p1 = 20 %, то есть коэффициент эластичности заработной платы от цен составляет '
     '1 – 0,2 = 0,8. В задаче 5: отрасль n2 = 3, рост заработной платы p2 = 50 % (в 1,5 раза).')
