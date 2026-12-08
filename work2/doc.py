# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import sys
sys.path.insert(0,'work2')
from omml import *

doc=Document()
for s in doc.sections:
    s.page_width=Cm(21); s.page_height=Cm(29.7)
    s.top_margin=Cm(2); s.bottom_margin=Cm(2)
    s.left_margin=Cm(3); s.right_margin=Cm(1.5)

st=doc.styles['Normal']
st.font.name='Times New Roman'; st.font.size=Pt(14)
st.element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman')
pf=st.paragraph_format
pf.first_line_indent=Cm(1.25); pf.line_spacing=1.5
pf.space_after=Pt(0); pf.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY

def para(text='', bold=False, size=14, align=None, indent=Cm(1.25), sb=0, sa=0, ls=1.5):
    p=doc.add_paragraph()
    p.paragraph_format.first_line_indent=indent
    p.paragraph_format.space_before=Pt(sb)
    p.paragraph_format.space_after=Pt(sa)
    p.paragraph_format.line_spacing=ls
    if align is not None: p.alignment=align
    if text:
        r=p.add_run(text); r.bold=bold; r.font.size=Pt(size)
    return p

def h1(t): return para(t,bold=True,size=15,align=WD_ALIGN_PARAGRAPH.LEFT,sb=12,sa=8,indent=Cm(0),ls=1.15)
def h2(t): return para(t,bold=True,size=14,align=WD_ALIGN_PARAGRAPH.LEFT,sb=8,sa=4,indent=Cm(0),ls=1.15)
def ctr(t='',bold=False,size=14,sb=0,sa=0,ls=1.15):
    return para(t,bold=bold,size=size,align=WD_ALIGN_PARAGRAPH.CENTER,indent=Cm(0),sb=sb,sa=sa,ls=ls)

def eq(inner, display=True, sb=4, sa=4):
    p=doc.add_paragraph()
    p.paragraph_format.first_line_indent=Cm(0)
    p.paragraph_format.space_before=Pt(sb); p.paragraph_format.space_after=Pt(sa)
    p.paragraph_format.line_spacing=1.0
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p._p.append(omath(inner, display))
    return p

def imeq(par, inner):
    """inline math appended to an existing paragraph"""
    par._p.append(omath(inner, False))
    return par

def pic(name, width):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent=Cm(0)
    p.paragraph_format.space_before=Pt(8); p.paragraph_format.space_after=Pt(2)
    p.add_run().add_picture('work2/figs/'+name, width=Cm(width))

def mat(name, width, sb=6, sa=2):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent=Cm(0)
    p.paragraph_format.space_before=Pt(sb); p.paragraph_format.space_after=Pt(sa)
    p.paragraph_format.line_spacing=1.0
    p.add_run().add_picture('work2/figs/'+name, width=Cm(width))
    return p

def cap(t, size=12):
    c=doc.add_paragraph(); c.alignment=WD_ALIGN_PARAGRAPH.LEFT
    c.paragraph_format.first_line_indent=Cm(0)
    c.paragraph_format.space_before=Pt(8); c.paragraph_format.space_after=Pt(3)
    c.paragraph_format.line_spacing=1.0
    r=c.add_run(t); r.font.size=Pt(size)
    return c

def set_borders(table):
    tblPr=table._tbl.tblPr
    b=OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el=OxmlElement(f'w:{edge}')
        el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4')
        el.set(qn('w:space'),'0'); el.set(qn('w:color'),'000000')
        b.append(el)
    tblPr.append(b)

def cell_text(cell, val, size=11, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER):
    cell.text=''
    p=cell.paragraphs[0]
    p.paragraph_format.first_line_indent=Cm(0)
    p.paragraph_format.space_before=Pt(1); p.paragraph_format.space_after=Pt(1)
    p.paragraph_format.line_spacing=1.0
    p.alignment=align
    if isinstance(val,str):
        r=p.add_run(val); r.font.size=Pt(size); r.font.name='Times New Roman'; r.bold=bold
    else:  # OMML fragment
        p._p.append(omath(val, False))

def table(data, widths=None, font=11, hdr=1, first_left=True, aligns=None):
    t=doc.add_table(rows=len(data), cols=len(data[0]))
    t.alignment=WD_TABLE_ALIGNMENT.CENTER
    set_borders(t)
    for i,row in enumerate(data):
        for j,val in enumerate(row):
            al=WD_ALIGN_PARAGRAPH.CENTER
            if aligns: al=aligns[j]
            elif first_left and j==0: al=WD_ALIGN_PARAGRAPH.LEFT
            cell_text(t.cell(i,j), val, size=font, bold=(i<hdr), align=al)
    if widths:
        for j,w in enumerate(widths):
            for i in range(len(data)):
                t.cell(i,j).width=Cm(w)
    return t

def pagebreak():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
