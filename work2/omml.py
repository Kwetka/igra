# -*- coding: utf-8 -*-
"""Минимальный конструктор OMML: матрицы, дроби, индексы."""
from docx.oxml.ns import qn, nsmap
from docx.oxml import parse_xml

M='http://schemas.openxmlformats.org/officeDocument/2006/math'
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS=f'xmlns:m="{M}" xmlns:w="{W}"'

def esc(s):
    return (str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;'))

def r(text, plain=False):
    if plain:
        return f'<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t xml:space="preserve">{esc(text)}</m:t></m:r>'
    return f'<m:r><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t xml:space="preserve">{esc(text)}</m:t></m:r>'

def sub(base, s):
    return f'<m:sSub><m:e>{base}</m:e><m:sub>{s}</m:sub></m:sSub>'

def sup(base, s):
    return f'<m:sSup><m:e>{base}</m:e><m:sup>{s}</m:sup></m:sSup>'

def frac(num, den):
    return f'<m:f><m:num>{num}</m:num><m:den>{den}</m:den></m:f>'

def matrix(rows, beg='[', end=']', align='center'):
    """rows: list of list of OMML fragments (strings)."""
    mr=''.join('<m:mr>'+''.join(f'<m:e>{c}</m:e>' for c in row)+'</m:mr>' for row in rows)
    mat=f'<m:m><m:mPr><m:mcs><m:mc><m:mcPr><m:count m:val="{len(rows[0])}"/><m:mcJc m:val="{align}"/></m:mcPr></m:mc></m:mcs></m:mPr>{mr}</m:m>'
    dpr=f'<m:dPr><m:begChr m:val="{beg}"/><m:endChr m:val="{end}"/></m:dPr>'
    return f'<m:d>{dpr}<m:e>{mat}</m:e></m:d>'

def paren(inner, beg='(', end=')'):
    return f'<m:d><m:dPr><m:begChr m:val="{beg}"/><m:endChr m:val="{end}"/></m:dPr><m:e>{inner}</m:e></m:d>'

def nary(sub_, sup_, body, chr_='∑'):
    return (f'<m:nary><m:naryPr><m:chr m:val="{chr_}"/><m:limLoc m:val="undOvr"/>'
            f'<m:supHide m:val="0"/><m:subHide m:val="0"/></m:naryPr>'
            f'<m:sub>{sub_}</m:sub><m:sup>{sup_}</m:sup><m:e>{body}</m:e></m:nary>')

def cases(items):
    rows=''.join(f'<m:mr><m:e>{it}</m:e></m:mr>' for it in items)
    mat=f'<m:m><m:mPr><m:mcs><m:mc><m:mcPr><m:count m:val="1"/><m:mcJc m:val="left"/></m:mcPr></m:mc></m:mcs></m:mPr>{rows}</m:m>'
    return f'<m:d><m:dPr><m:begChr m:val="{{"/><m:endChr m:val=""/></m:dPr><m:e>{mat}</m:e></m:d>'

def omath(inner, display=False):
    xml=f'<m:oMath {NS}>{inner}</m:oMath>'
    if display:
        xml=f'<m:oMathPara {NS}><m:oMath>{inner}</m:oMath></m:oMathPara>'
    return parse_xml(xml)

def add_math(par, inner, display=False):
    par._p.append(omath(inner, display))
    return par
