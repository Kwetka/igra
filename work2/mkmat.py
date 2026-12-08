import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib as mpl
mpl.rcParams['font.family']='DejaVu Sans'
from matplotlib.patches import FancyArrowPatch

def block(rows, path, fs=13, colw=1.0, rowh=0.62, bracket=True, paren=False, padx=0.28):
    nr=len(rows); nc=max(len(r) for r in rows)
    w=nc*colw+0.5; h=nr*rowh+0.3
    fig=plt.figure(figsize=(w*0.62,h*0.62),dpi=240)
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,w); ax.set_ylim(0,h); ax.axis('off')
    x0=(w-nc*colw)/2; y0=(h-nr*rowh)/2
    for i,r in enumerate(rows):
        for j,v in enumerate(r):
            ax.text(x0+colw*(j+0.5), y0+rowh*(nr-i-0.5), v, ha='center', va='center', fontsize=fs)
    if bracket:
        top=y0+nr*rowh; bot=y0
        lx=x0-0.16; rx=x0+nc*colw+0.16
        for xx,s in ((lx,1),(rx,-1)):
            ax.plot([xx,xx+s*0.09,xx+s*0.09,xx],[top,top,top-0.10,top-0.10],color='k',lw=1.1)
            ax.plot([xx,xx+s*0.09,xx+s*0.09,xx],[bot,bot,bot+0.10,bot+0.10],color='k',lw=1.1)
    fig.savefig(path,transparent=True,pad_inches=0.02,bbox_inches='tight')
    plt.close(fig)

def compose(path, items, fs=13, gap=0.22):
    """items: list of (rows|None, text). Matrices get per-column widths from content."""
    def mwidth(rows):
        nc=max(len(r) for r in rows)
        return sum(colw_j(rows,j) for j in range(nc))+0.55
    def colw_j(rows,j):
        return max(1.05, max(len(r[j]) for r in rows if len(r)>j)*0.135*fs/13+0.42)
    widths=[]; heights=[]
    for rows,txt in items:
        if rows is None:
            widths.append(len(txt)*0.150*fs/13+0.34); heights.append(0.9)
        else:
            widths.append(mwidth(rows)); heights.append(len(rows)*0.62+0.4)
    W=sum(widths)+gap*(len(items)-1)+0.3; H=max(heights)+0.35
    fig=plt.figure(figsize=(W*0.85,H*0.85),dpi=240)
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off')
    x=0.15
    for (rows,txt),w,h in zip(items,widths,heights):
        cy=H/2
        if rows is None:
            ax.text(x,cy,txt,ha='left',va='center',fontsize=fs)
        else:
            nr=len(rows); nc=max(len(r) for r in rows)
            rowh=0.62
            cw=[colw_j(rows,j) for j in range(nc)]
            bx=x+0.28; by=cy-nr*rowh/2
            cx=bx
            for j in range(nc):
                for i in range(nr):
                    ax.text(cx+cw[j]/2, by+rowh*(nr-i-0.5), rows[i][j], ha='center', va='center', fontsize=fs)
                cx+=cw[j]
            top=by+nr*rowh; bot=by
            lx=bx-0.22; rx=cx+0.22
            for xx,sgn in ((lx,1),(rx,-1)):
                ax.plot([xx,xx],[bot,top],color='k',lw=1.2,solid_capstyle='butt')
                ax.plot([xx,xx+sgn*0.12],[top,top],color='k',lw=1.2)
                ax.plot([xx,xx+sgn*0.12],[bot,bot],color='k',lw=1.2)
        x+=w+gap
    fig.savefig(path,transparent=True,pad_inches=0.03,bbox_inches='tight')
    plt.close(fig)

F='work2/figs/'
E=[['1','0','0'],['0','1','0'],['0','0','1']]
A=[['0,1333','0,0909','0,1818'],['0,3333','0,2727','0,1818'],['0,2667','0,1212','0,3636']]
EA=[['0,8667','−0,0909','−0,1818'],['−0,3333','0,7273','−0,1818'],['−0,2667','−0,1212','0,6364']]
B=[['1,3962','0,2531','0,4712'],['0,8255','1,5934','0,6911'],['0,7423','0,4095','1,9005']]
Yp=[['35'],['70'],['50']]
Xp=[['90,1396'],['174,9825'],['149,6742']]
M4=[['−46,2','20'],['20','−41,8']]
M4i=[['−0,0273','−0,0131'],['−0,0131','−0,0302']]
b4=[['−75'],['−60']]
p4=[['2,8312'],['2,7900']]
M5=[['−51','25','20'],['15','−60,5','20'],['20','20','−49']]
M5i=[['−0,03551','−0,02250','−0,02368'],['−0,01572','−0,02907','−0,01828'],['−0,02091','−0,02105','−0,03753']]
b5=[['−6'],['−25,5'],['−13,5']]
p5=[['1,1066'],['1,0823'],['1,1689']]

compose(F+'m_E.png',[(None,'E ='),(E,None)],fs=14)
compose(F+'m_A.png',[(None,'A ='),(A,None)],fs=13)
compose(F+'m_EA.png',[(None,'E − A ='),(EA,None)],fs=13)
compose(F+'m_B.png',[(None,'B = (E − A)⁻¹ ='),(B,None)],fs=13)
compose(F+'m_Xpl.png',[(None,'Xпл = B · Yпл ='),(B,None),(None,'·'),(Yp,None),(None,'='),(Xp,None)],fs=12)
compose(F+'m_p4.png',[(None,'p₁ ='),(M4,None),(None,'⁻¹ ·'),(b4,None),(None,'='),(p4,None)],fs=13)
compose(F+'m_M4i.png',[(None,'M⁻¹ ='),(M4i,None)],fs=13)
compose(F+'m_M5i.png',[(None,'M⁻¹ ='),(M5i,None)],fs=12)
compose(F+'m_p5.png',[(None,'p ='),(M5,None),(None,'⁻¹'),(None,'·'),(b5,None),(None,'='),(p5,None)],fs=12)
print('ok')

# дополнительные системы уравнений
compose(F+'m_sys4a.png',[(None,'10p₁ + 25·3 + 20p₃ + p₁·(6·0,8 + 14) = 75p₁',None)] if False else [(None,'10p₁ + 25·3 + 20p₃ + p₁·(6·0,8 + 14) = 75p₁')],fs=12)
compose(F+'m_sys4b.png',[(None,'20p₁ + 20·3 + 40p₃ + p₃·(9·0,8 + 21) = 110p₃')],fs=12)
compose(F+'m_sys5a.png',[(None,'10p₁ + 25p₂ + 20p₃ + 6 + 14p₁ = 75p₁')],fs=12)
compose(F+'m_sys5b.png',[(None,'15p₁ + 45p₂ + 20p₃ + 25,5 + 59,5p₂ = 165p₂')],fs=12)
compose(F+'m_sys5c.png',[(None,'20p₁ + 20p₂ + 40p₃ + 9·1,5 + 21p₃ = 110p₃')],fs=12)
compose(F+'m_sys4r.png',[(None,'−46,2p₁ + 20p₃ = −75,    20p₁ − 41,8p₃ = −60')],fs=12)
compose(F+'m_sys5r.png',[(None,'−51p₁ + 25p₂ + 20p₃ = −6')],fs=12)
compose(F+'m_sys5r2.png',[(None,'15p₁ − 60,5p₂ + 20p₃ = −25,5')],fs=12)
compose(F+'m_sys5r3.png',[(None,'20p₁ + 20p₂ − 49p₃ = −13,5')],fs=12)
compose(F+'m_EminusA.png',[(None,'E − A ='),(EA,None)],fs=12)
X=[['10','15','20'],['25','45','20'],['20','20','40']]
Yo=[['30'],['75'],['30']]
compose(F+'m_xotch_1.png',[(None,'xij(отч) ='),(X,None),(None,'   Y(отч) ='),(Yo,None)],fs=12)
compose(F+'m_Ypl.png',[(None,'Y(пл) ='),(Yp,None)],fs=12)
compose(F+'m_sys4_M.png',[(None,'M ='),([[r'−46,2',r'20'],[r'20',r'−41,8']],None),(None,',  d ='),([[r'−75'],[r'−60']],None)],fs=12)
print('extra ok')
