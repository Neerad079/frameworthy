"""Ready-made pieces for a slide. Import after engine: from kit import *"""
from engine import *
import numpy as np
ON=THEME['colors'].get('on_accent',INK)
LS=-.02 if THEME.get('heading_tight',True) else 0
def top(s,title,lead=None,n=None,t=.3):
    """Heading block shared by content slides: optional number, title, one-line lead, rule."""
    x=128
    if n is not None:
        if THEME['signature']=='pixel': put_pixels(s,word(f'{n:02d}',122,126,168,0),ACC)
        else: s.head(f'{n:02d}',128,128,72,ACC,[('fade',t,.4)],w='D')
        x=376
    s.head(title,x,124,72,INK,[('wipeL',t+.05,.6)],tag='h2',ls=LS)
    if lead: s.text(lead,x,206,1792-x,32,MUTED,[('fade',t+.4,.5)],lh=1.5)
    s.rect(128,288,1664,4,INK,m='rule')
def box(s,x,y,w,h,label,a=(),size=30,fill=None,c=None,m=None,sub=None):
    """A labelled box. Ember gets hard offset shadows, every theme a 4px ink border."""
    fill=fill or PANEL;c=c or INK
    s.rect(x,y,w,h,fill,a,bw=3 if THEME['dark'] else 4,bc=LINE if THEME['dark'] else INK,sh=True,name=label or 'Box',**({'m':m} if m else {}))
    if label:
        yy=y+(h-FAM['O'][3]*size)/2-(18 if sub else 0);s.cen(label,x,w,yy,size,c,a,ls=LS if size>40 else 0)
        if sub: s.text(sub,x,yy+size+8,w,24,c if fill==ACC else MUTED,a,al='center',lh=1.35)
def elbow(s,pts,t,color=None,dash=False,d=.35):
    s.poly(pts,color or INK,4,[('wipeR' if pts[-1][0]<pts[0][0] else 'wipeL',t,d)],head=True,dash=dash)
def foot(s,label,n,total,right_on_accent=False):
    c=MUTED
    s.text(label,128,984,900,24,c,mono=True,lh=1.4);s.text(f'{n} / {total}',1492,984,300,24,ON if right_on_accent else c,mono=True,lh=1.4,al='right')
# pixel words: only meaningful with a pixel display font (Ember)
def word(t,x,y,size,ls=.02):
    o=[]
    for i,ch in enumerate(t):
        for px,py in pix(ch): o.append((round(x+i*(.6+ls)*size+px*size,1),round(y+py*size,1),round(.09*size,1)))
    return o
def put_pixels(s,pts,color,a=None,prefix='q'):
    for i,(x,y,z) in enumerate(pts): s.rect(x,y,z,z,color,a(i,x,y) if a else [('pop',.2+i*.01,.3)],name=f'{prefix}{i}')
def match(prev,tgt):
    """Pair squares on one slide with squares on the next, shortest total flight (for Morph)."""
    from scipy.optimize import linear_sum_assignment as lsa
    ids=list(prev);A=np.array([prev[i][:2] for i in ids]);B=np.array([t[:2] for t in tgt]);c=((A[:,None]-B[None])**2).sum(2)**.5
    r,k=lsa(c);return {ids[i]:tgt[j] for i,j in zip(r,k)}
