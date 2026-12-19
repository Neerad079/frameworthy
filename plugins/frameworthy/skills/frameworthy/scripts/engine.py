"""One scene description, two outputs: a Slides deck (HTML/CSS) and a PPTX with native animations."""
import html,re,math
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
import pathops
import json,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _theme(p):
    if p and not os.path.isabs(p) and not os.path.exists(p): p=os.path.join(ROOT,'themes',p if p.endswith('.json') else p+'.json')
    return json.load(open(p or os.path.join(ROOT,'themes','ember.json')))
THEME=_theme(os.environ.get('VFS_THEME'))
_c=THEME['colors']
INK,PAPER,PANEL,MUTED,LINE,ACC,TINT,STRONG=(_c[k] for k in ('text','bg','panel','muted','line','accent','tint','accent_text'))
SHADOW=THEME.get('shadow',0)
FD=os.path.join(ROOT,'fonts')+'/'
import uharfbuzz as hb
_F=THEME['fonts']
def _metrics(f):
    T=TTFont(FD+f);u=T['head'].unitsPerEm;o=T['OS/2'];h=T['hhea']
    A,D=(o.sTypoAscender,-o.sTypoDescender) if o.fsSelection&128 else (h.ascent,-h.descent)
    return u,A/u,D/u,(getattr(o,'sCapHeight',0) or .7*u)/u
FAM={}
for k,role in (('O','heading'),('D','display')):
    f=_F[role]["file"];_u,_A,_D,_cp=_metrics(f);FAM[k]=(f,_A,_D,_cp,'ot' if k=='O' else 'dt',_u)
_f={}
def font(w):
    if w not in _f:
        T=TTFont(FD+FAM[w][0]);T.flavor=None;p=os.path.join(__import__('tempfile').gettempdir(),f'vfs-{FAM[w][0]}.ttf');T.save(p);_f[w]=(T,T.getGlyphSet(),hb.Font(hb.Face(hb.Blob.from_file_path(p))))
    return _f[w]
def shape(t,w,ls=0):
    T,gs,f=font(w);b=hb.Buffer();b.add_str(t);b.guess_segment_properties();hb.shape(f,b,{'kern':True,'liga':ls==0});x=0;o=[];names=T.getGlyphOrder()
    for i,p in zip(b.glyph_infos,b.glyph_positions): o.append((names[i.codepoint],x+p.x_offset));x+=p.x_advance+ls*FAM[w][5]
    return o,x-ls*FAM[w][5]
def hw(t,size,w='O',ls=0): return shape(t,w,ls)[1]/FAM[w][5]*size
LH={'O':THEME.get('heading_lh',1.3),'D':THEME.get('display_lh',1.2)}
def off(w): _,A,D,c,_c,_u=FAM[w];return (LH[w]-(A+D))/2+A-c
def outline(t,w='O',ls=0):
    T,gs,f=font(w);P=pathops.Path();cap=FAM[w][3]*FAM[w][5]
    for n,x in shape(t,w,ls)[0]:
        rp=DecomposingRecordingPen(gs);gs[n].draw(rp);pen=P.getPen();g=lambda p,x=x:(p[0]+x,cap-p[1])
        for op,a in rp.value: getattr(pen,op)(*[None if q is None else g(q) for q in a]) if a else getattr(pen,op)()
    P.simplify(fix_winding=True,keep_starting_points=False);return [(op,a) for op,a in P.segments],P.bounds
def pix(ch):
    """the squares of one Doto character, in em units from its cap top"""
    T,gs,f=font('D');p=DecomposingRecordingPen(gs);gs[T.getBestCmap()[ord(ch)]].draw(p);o=[];cur=[]
    for op,a in p.value:
        if op=='moveTo': cur=[a[0]]
        elif op in('closePath','endPath'): u=FAM['D'][5];o.append((min(q[0] for q in cur)/u,FAM['D'][3]-max(q[1] for q in cur)/u))
        else: cur+=[q for q in a if q]
    return o
SC=[(-560,-260),(420,-380),(-300,420),(620,180),(-700,120),(260,460),(-160,-480),(700,-140),(120,-520),(-480,360),(520,380),(-640,-60)]
class S:
    def __init__(s,n,id,title,notes): s.n=n;s.id=id;s.title=title;s.notes=notes;s.e=[]
    def add(s,**k):
        k['a']=[(n,round(t,2),round(d,2)) for n,t,d in k.get('a',[])]
        for q in('begin','dur'):
            if q in k: k[q]=round(k[q],2)
        if 'segs' in k: k['segs']=[(round(t0,2),round(t1,2),p,q) for t0,t1,p,q in k['segs']]
        s.e.append(k);return k
    def rect(s,x,y,w,h,fill,a=(),name='',**k): return s.add(k='rect',x=x,y=y,w=w,h=h,fill=fill,a=list(a),name=name,**k)
    def dot(s,x,y,w,h,fill,a=(),name='',**k): return s.add(k='dot',x=x,y=y,w=w,h=h,fill=fill,a=list(a),name=name,**k)
    def head(s,t,x,y,size,color,a=(),w='O',tag='p',name='',right=False,ls=0,**k):
        wd=hw(t,size,w,ls); x=x-wd if right else x
        return s.add(k='head',t=t,x=x,y=y,w=wd,size=size,color=color,a=list(a),wt=w,ls=ls,tag=tag,name=name,right=right,**k)
    def text(s,t,x,y,w,size,color,a=(),b=False,al='left',lh=1.3,name='',h=None,**k): return s.add(k='text',t=t,x=x,y=y,w=w,size=size,color=color,a=list(a),b=b,al=al,lh=lh,name=name,h=h,**k)
    def line(s,x1,y1,x2,y2,color,w=5,a=(),head=False,dash=False,name='',**k): return s.add(k='line',p=(x1,y1,x2,y2),color=color,lw=w,a=list(a),arrow=head,dash=dash,name=name,**k)
    def poly(s,pts,color,w=4,a=(),head=False,dash=False,name='',**k): return s.add(k='poly',pts=pts,color=color,lw=w,a=list(a),arrow=head,dash=dash,name=name,**k)
    def path(s,d,x,y,w,h,vb,fill=None,stroke=None,sw=0,a=(),name='',**k): return s.add(k='path',d=d,x=x,y=y,w=w,h=h,vb=vb,fill=fill,stroke=stroke,sw=sw,a=list(a),name=name,**k)
    def vhead(s,t,x,y,w,h,size,color,fill,a=(),name='',**k): return s.add(k='vhead',t=t,x=x,y=y,w=w,h=h,size=size,color=color,fill=fill,a=list(a),name=name,**k)
    def cen(s,t,x,w,y,size,color,a=(),wt='O',**k): return s.head(t,x+(w-hw(t,size,wt))/2,y,size,color,a,w=wt,**k)
    def packet(s,pts,begin,dur,color,size=22,name='',**k): return s.add(k='packet',pts=pts,begin=begin,dur=dur,fill=color,size=size,name=name,**k)
    def travel(s,x,y,w,h,fill,segs,name='',**k):
        """segs: (t0,t1,(dx0,dy0),(dx1,dy1)) offsets from the resting place, last one ends at (0,0)"""
        return s.add(k='travel',x=x,y=y,w=w,h=h,fill=fill,segs=segs,name=name,**k)
    def runner(s,x,y,size,fill,border,pts,dur,name=''): return s.add(k='runner',x=x,y=y,w=size,h=size,fill=fill,border=border,pts=pts,dur=dur,name=name)

# ------------------------------------------------------------------ HTML
KF='''@keyframes inL{from{transform:translate(-110px,0px);opacity:0}}
@keyframes inR{from{transform:translate(110px,0px);opacity:0}}
@keyframes inU{from{transform:translate(0px,80px);opacity:0}}
@keyframes inD{from{transform:translate(0px,-80px);opacity:0}}
@keyframes farL{from{transform:translate(-1000px,0px);opacity:0}}
@keyframes farR{from{transform:translate(1000px,0px);opacity:0}}
@keyframes fade{from{opacity:0}}
@keyframes pop{from{transform:scale(0.2);opacity:0}}
@keyframes wipeL{from{clip-path:inset(0% 100% 0% 0%);opacity:0}to{clip-path:inset(0% 0% 0% 0%);opacity:1}}
@keyframes wipeR{from{clip-path:inset(0% 0% 0% 100%);opacity:0}to{clip-path:inset(0% 0% 0% 0%);opacity:1}}
@keyframes wipeU{from{clip-path:inset(100% 0% 0% 0%);opacity:0}to{clip-path:inset(0% 0% 0% 0%);opacity:1}}
@keyframes wipeD{from{clip-path:inset(0% 0% 100% 0%);opacity:0}to{clip-path:inset(0% 0% 0% 0%);opacity:1}}
@keyframes pulse{from{transform:scale(1)}to{transform:scale(1.07)}}
@keyframes glow{from{opacity:1}to{opacity:0.45}}
'''
_b,_m=_F['body']['family'],_F['mono']['family']
BASE=f"""section{{position:relative;background:{PAPER};color:{INK};font-family:'{_b}',Arial,sans-serif;overflow:hidden}}
.a{{position:absolute;margin:0}}
.ot{{font-family:'{_F['heading']['family']}',Arial,sans-serif;font-weight:{_F['heading']['weight']};line-height:{LH['O']};white-space:nowrap}}
.dt{{font-family:'{_F['display']['family']}',Arial,sans-serif;font-weight:{_F['display']['weight']};line-height:{LH['D']};white-space:nowrap}}
.t{{font-weight:400}}
.tb{{font-weight:600}}
.mo{{font-family:'{_m}','Courier New',monospace;font-weight:400;white-space:nowrap}}
"""
KF+=''.join(f'@keyframes sc{i}{{from{{transform:translate({x}px,{y}px);opacity:0}}}}\n' for i,(x,y) in enumerate(SC))
def anim_css(a):
    o=[]
    for x in a:
        if x[0] in('pulse','glow'): o.append(f'{x[0]} {x[2]}s ease-in-out {x[1]}s infinite alternate')
        else: o.append(f'{x[0]} {x[2]}s cubic-bezier(0.16,1,0.3,1) {x[1]}s both')
    return ','.join(o)
RULES={}
def to_html(sl,last):
    css=[];out=[];esc=lambda t:html.escape(t,quote=False)
    for i,e in enumerate(sl.e):
        c=f's{sl.n}e{i}';k=e['k'];idp=f' id="{e["m"]}"' if e.get('m') else ''
        rule=''
        if e.get('a'): rule=f'animation:{anim_css(e["a"])}'
        cls=f'a {c}' if rule or k in('travel','runner') else 'a'
        if k in('rect','dot'):
            b=f';border:{e["bw"]}px solid {e["bc"]};box-sizing:border-box' if e.get('bw') else ''
            f=(f';background:{e["fill"]}' if e['fill'] else '')+(f';box-shadow:{SHADOW}px {SHADOW}px 0 {INK}' if e.get('sh') and SHADOW else '')
            out.append(f'<div{idp} class="{cls}" style="left:{e["x"]}px;top:{e["y"]}px;width:{e["w"]}px;height:{e["h"]}px{f}{b}{";border-radius:50%" if k=="dot" else ""}"></div>')
        elif k=='head':
            top=round(e['y']-off(e['wt'])*e['size'],1);pad=12
            if e['right']: e=dict(e,x=e['x']-pad)
            out.append(f'<{e["tag"]}{idp} class="{cls} {FAM[e["wt"]][4]}" style="left:{round(e["x"],1)}px;top:{top}px;width:{math.ceil(e["w"])+pad}px;font-size:{e["size"]}px;color:{e["color"]}{";text-align:right" if e["right"] else ""}{f";letter-spacing:{e['ls']}em" if e["ls"] else ""}">{esc(e["t"])}</{e["tag"]}>')
        elif k=='vhead':
            out.append(f'<div{idp} class="{cls}" style="left:{e["x"]}px;top:{e["y"]}px;width:{e["w"]}px;height:{e["h"]}px;background:{e["fill"]};display:flex;align-items:center;justify-content:center"><p class="ot" style="font-size:{e["size"]}px;color:{e["color"]};writing-mode:vertical-rl">{esc(e["t"])}</p></div>')
        elif k=='text':
            t='<br>'.join(esc(x) for x in e['t'].split('\n'))
            h=f'height:{e["h"]}px;align-content:center;' if e.get('h') else ''
            out.append(f'<p{idp} class="{cls} {"mo" if e.get("mono") else "tb" if e["b"] else "t"}" style="left:{e["x"]}px;top:{e["y"]}px;width:{e["w"]}px;{h}font-size:{e["size"]}px;line-height:{e["lh"]};color:{e["color"]};text-align:{e["al"]}">{t}</p>')
        elif k=='line':
            x1,y1,x2,y2=e['p'];w=e['lw'];p=16;L=math.hypot(x2-x1,y2-y1);ux,uy=(x2-x1)/L,(y2-y1)/L;hd=w*3.2 if e['arrow'] else 0
            x0,y0=min(x1,x2)-p,min(y1,y2)-p;W,H=abs(x2-x1)+2*p,abs(y2-y1)+2*p
            g=f'<path d="M{x1-x0:.1f} {y1-y0:.1f}L{x2-x0-ux*hd:.1f} {y2-y0-uy*hd:.1f}" fill="none" stroke="{e["color"]}" stroke-width="{w}"'+(' stroke-dasharray="14 10"' if e['dash'] else '')+'/>'
            if hd:
                bx,by=x2-x0-ux*hd,y2-y0-uy*hd;n=w*1.7
                g+=f'<path d="M{x2-x0:.1f} {y2-y0:.1f}L{bx-uy*n:.1f} {by+ux*n:.1f}L{bx+uy*n:.1f} {by-ux*n:.1f}Z" fill="{e["color"]}"/>'
            out.append(f'<svg class="{cls}" style="left:{x0:g}px;top:{y0:g}px" width="{W:g}" height="{H:g}" viewBox="0 0 {W:g} {H:g}" aria-label="" data-alt="decorative">{g}</svg>')
        elif k=='poly':
            P=e['pts'];w=e['lw'];p=16;x0,y0=min(q[0] for q in P)-p,min(q[1] for q in P)-p;W,H=max(q[0] for q in P)-x0+p,max(q[1] for q in P)-y0+p
            (ax,ay),(bx,by)=P[-2],P[-1];L=math.hypot(bx-ax,by-ay);ux,uy=(bx-ax)/L,(by-ay)/L;hd=w*3.2 if e['arrow'] else 0
            Q=[(q[0]-x0,q[1]-y0) for q in P[:-1]]+[(bx-x0-ux*hd,by-y0-uy*hd)]
            g='<path d="M'+'L'.join(f'{q[0]:g} {q[1]:g}' for q in Q)+f'" fill="none" stroke="{e["color"]}" stroke-width="{w}"'+(' stroke-dasharray="14 10"' if e['dash'] else '')+'/>'
            if hd:
                cx,cy=Q[-1];n=w*1.7;g+=f'<path d="M{bx-x0:g} {by-y0:g}L{cx-uy*n:g} {cy+ux*n:g}L{cx+uy*n:g} {cy-ux*n:g}Z" fill="{e["color"]}"/>'
            out.append(f'<svg class="{cls}" style="left:{x0:g}px;top:{y0:g}px" width="{W:g}" height="{H:g}" viewBox="0 0 {W:g} {H:g}" aria-label="" data-alt="decorative">{g}</svg>')
        elif k=='assemble':
            # the squares fly in inside one drawing; a paper sheet hides the real ones until they land
            g=f'<rect width="1920" height="1080" fill="{PAPER}" opacity="0" x="0" y="0"><set attributeName="opacity" to="1" begin="0s" dur="{e["T"]}s"/></rect>'.replace('width="1920" height="1080" fill','width="{0}" height="{1}" fill'.format(*e['cover'][2:])).replace('x="0" y="0"','x="{0}" y="{1}"'.format(*e['cover'][:2]))
            for (x,y,z),(dx,dy),d in e['sq']:
                g+=f'<rect x="{x-e["x"]:g}" y="{y-e["y"]:g}" width="{z:g}" height="{z:g}" fill="{ACC}"><animateMotion path="M{dx} {dy}L0 0" dur="{d:g}s" begin="0s"/></rect>'
            out.append(f'<svg class="a" style="left:{e["x"]}px;top:{e["y"]}px;overflow:visible" width="{e["w"]}" height="{e["h"]}" viewBox="0 0 {e["w"]} {e["h"]}" aria-label="" data-alt="decorative">{g}</svg>')
        elif k=='path':
            vw,vh=e['vb'];lab=e.get('alt','')
            at=(f'fill="{e["fill"]}"' if e['fill'] else 'fill="none"')+(f' stroke="{e["stroke"]}" stroke-width="{e["sw"]*vw/e["w"]:.2f}" stroke-linejoin="miter"' if e['stroke'] else '')
            sc=e['w']/vw
            out.append(f'<svg class="{cls}" style="left:{e["x"]}px;top:{e["y"]}px" width="{e["w"]}" height="{e["h"]}" viewBox="0 0 {e["w"]} {e["h"]}" aria-label="{lab}"{"" if lab else " data-alt=\'decorative\'".replace(chr(39),chr(34))}><g transform="scale({sc:.5f})"><path fill-rule="evenodd" d="{e["d"]}" {at}/></g></svg>')
        elif k=='packet':
            (x0,y0)=e['pts'][0];xs=[p[0] for p in e['pts']];ys=[p[1] for p in e['pts']];z=e['size'];lx,ly=min(xs)-z,min(ys)-z;W,H=max(xs)-min(xs)+2*z,max(ys)-min(ys)+2*z
            d='M0 0'+''.join(f'L{p[0]-x0:g} {p[1]-y0:g}' for p in e['pts'][1:])
            rule=f'animation:fade 0.35s linear {e["begin"]}s both'
            out.append(f'<svg class="a {c}" style="left:{lx:g}px;top:{ly:g}px" width="{W:g}" height="{H:g}" viewBox="0 0 {W:g} {H:g}" aria-label="" data-alt="decorative"><rect x="{x0-lx-z/2:g}" y="{y0-ly-z/2:g}" width="{z}" height="{z}" fill="{e["fill"]}"><animateMotion path="{d}" dur="{e["dur"]}s" begin="{e["begin"]}s" repeatCount="indefinite"/></rect></svg>')
        elif k=='travel':
            t0=e['segs'][0][0];t1=e['segs'][-1][1];D=t1-t0;kf=[]
            for a,b,p,q in e['segs']:
                kf.append((round((a-t0)/D*100,2),p));kf.append((round((b-t0)/D*100,2),q))
            seen={}
            for pc,p in kf: seen[pc]=p
            body=''.join(f'{pc:g}%{{transform:translate({p[0]}px,{p[1]}px)}}' for n,(pc,p) in enumerate(sorted(seen.items())))
            css.append(f'@keyframes k{c}{{{body}}}');rule=f'animation:fade 0.35s linear {t0}s both,k{c} {D:g}s ease-in-out {t0}s both'
            out.append(f'<div class="{cls}" style="left:{e["x"]}px;top:{e["y"]}px;width:{e["w"]}px;height:{e["h"]}px{"" if e.get("d") else ";background:"+(e["bd"][1] if e.get("bd") else e["fill"])}">'+(f'<div style="position:absolute;left:{e["bd"][0]}px;top:{e["bd"][0]}px;width:{e["w"]-2*e["bd"][0]}px;height:{e["h"]-2*e["bd"][0]}px;background:{e["fill"]}"></div>' if e.get("bd") else "")+(f'<svg style="width:{e["w"]}px;height:{e["h"]}px" width="{e["w"]}" height="{e["h"]}" viewBox="0 0 {e["vb"][0]} {e["vb"][1]}" aria-label="" data-alt="decorative"><path d="{e["d"]}" fill="{e["fill"]}" stroke="{e["stroke"]}" stroke-width="{e["sw"]}"/></svg>' if e.get("d") else "")+'</div>')
        elif k=='runner':
            P=e['pts'];d=[math.dist(P[j],P[j+1]) for j in range(len(P)-1)];tot=sum(d);acc=0;body=''
            for j,p in enumerate(P):
                body+=f'{acc/tot*100:.2f}%{{transform:translate({p[0]-P[0][0]}px,{p[1]-P[0][1]}px)}}'
                if j<len(d): acc+=d[j]
            css.append(f'@keyframes k{c}{{{body}}}');rule=f'animation:fade 0.4s linear 0.8s both,k{c} {e["dur"]}s linear 1.6s infinite'
            out.append(f'<div class="{cls}" style="left:{e["x"]}px;top:{e["y"]}px;width:{e["w"]}px;height:{e["h"]}px;background:{e["border"][1]}"><div style="position:absolute;left:{e["border"][0]}px;top:{e["border"][0]}px;width:{e["w"]-2*e["border"][0]}px;height:{e["h"]-2*e["border"][0]}px;background:{e["fill"]}"></div></div>')
        if rule:
            k0=RULES.setdefault(rule,f'm{len(RULES)}')
            out[-1]=out[-1].replace(f' {c}"',f' {k0}"',1).replace(f' {c} ',f' {k0} ',1)
    tr='' if last else ' data-transition="magic" data-transition-style="1000ms"'
    return f'<section id="{sl.id}"{tr}>\n'+'\n'.join(out)+f'\n<aside>{esc(sl.notes)}</aside>\n</section>\n','\n'.join(css)+'\n'

# ------------------------------------------------------------------ PPTX
E=6350
NS='xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
SCH={INK:'tx1',PAPER:'bg1',MUTED:'tx2',PANEL:'bg2',ACC:'accent1',LINE:'accent2',TINT:'accent3',STRONG:'accent4'}
def clr(c): return f'<a:schemeClr val="{SCH[c]}"/>' if c in SCH else f'<a:srgbClr val="{c.lstrip("#").upper()}"/>'
fillx=lambda c:f'<a:solidFill>{clr(c)}</a:solidFill>' if c else '<a:noFill/>'
def ptpath(d):
    """SVG path (M L H V C Q Z, absolute) to DrawingML"""
    tk=re.findall(r'[MLHVCQZ]|-?\d+\.?\d*',d);i=0;o='';cx=cy=0;cmd=''
    pt=lambda x,y:f'<a:pt x="{round(x*100)}" y="{round(y*100)}"/>'
    while i<len(tk):
        if tk[i].isalpha(): cmd=tk[i];i+=1
        n=lambda k:[float(v) for v in tk[i:i+k]]
        if cmd=='M': cx,cy=n(2);i+=2;o+=f'<a:moveTo>{pt(cx,cy)}</a:moveTo>';cmd='L'
        elif cmd=='L': cx,cy=n(2);i+=2;o+=f'<a:lnTo>{pt(cx,cy)}</a:lnTo>'
        elif cmd=='H': cx=n(1)[0];i+=1;o+=f'<a:lnTo>{pt(cx,cy)}</a:lnTo>'
        elif cmd=='V': cy=n(1)[0];i+=1;o+=f'<a:lnTo>{pt(cx,cy)}</a:lnTo>'
        elif cmd=='C': v=n(6);i+=6;o+='<a:cubicBezTo>'+pt(*v[:2])+pt(*v[2:4])+pt(*v[4:])+'</a:cubicBezTo>';cx,cy=v[4:]
        elif cmd=='Q': v=n(4);i+=4;o+='<a:quadBezTo>'+pt(*v[:2])+pt(*v[2:])+'</a:quadBezTo>';cx,cy=v[2:]
        elif cmd=='Z': o+='<a:close/>'
    return o
SHD=f'<a:effectLst><a:outerShdw blurRad="0" dist="{round(SHADOW*1.41421*6350)}" dir="2700000" algn="tl" rotWithShape="0"><a:schemeClr val="tx1"/></a:outerShdw></a:effectLst>'
def sp(id,name,x,y,w,h,geom,fill,ln='<a:ln><a:noFill/></a:ln>',txt='',alt='',txbox=False,flip='',sh=False):
    al=html.escape(alt);dec='' if alt or txbox else '<a:extLst><a:ext uri="{C183D7F6-B498-43B3-948B-1728B52AA6E4}"><adec:decorative xmlns:adec="http://schemas.microsoft.com/office/drawing/2017/decorative" val="1"/></a:ext></a:extLst>'
    body=txt or '<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="en-GB"/></a:p></p:txBody>'
    nv=f'<p:cNvPr id="{id}" name="{html.escape(name)}" descr="{al}">{dec}</p:cNvPr>' if dec else f'<p:cNvPr id="{id}" name="{html.escape(name)}"'+(f' descr="{al}"' if alt else '')+'/>'
    return f'<p:sp {NS}><p:nvSpPr>{nv}<p:cNvSpPr{" txBox=%s1%s"%(chr(34),chr(34)) if txbox else ""}/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm{flip}><a:off x="{round(x*E)}" y="{round(y*E)}"/><a:ext cx="{round(w*E)}" cy="{round(h*E)}"/></a:xfrm>{geom}{fillx(fill)}{ln}{SHD if sh and SHADOW else ''}</p:spPr>{body}</p:sp>'
PR=lambda n:f'<a:prstGeom prst="{n}"><a:avLst/></a:prstGeom>'
def headxml(id,e):
    segs,(bx0,by0,bx1,by1)=outline(e['t'],e['wt'],e.get('ls',0));k=e['size']/FAM[e['wt']][5];o=''
    pt=lambda p:f'<a:pt x="{round(p[0]-bx0)}" y="{round(p[1]-by0)}"/>'
    for op,a in segs:
        if op=='moveTo': o+=f'<a:moveTo>{pt(a[0])}</a:moveTo>';cur=a[0]
        elif op=='lineTo': o+=f'<a:lnTo>{pt(a[0])}</a:lnTo>';cur=a[0]
        elif op=='qCurveTo':
            pts=list(a)
            if pts[-1] is None:
                F=pts[:-1];md=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2);o+=f'<a:moveTo>{pt(md(F[-1],F[0]))}</a:moveTo>'
                for j,c in enumerate(F): o+=f'<a:quadBezTo>{pt(c)}{pt(md(c,F[(j+1)%len(F)]))}</a:quadBezTo>'
                continue
            for j in range(len(pts)-1):
                c=pts[j];en=pts[j+1] if j==len(pts)-2 else ((pts[j][0]+pts[j+1][0])/2,(pts[j][1]+pts[j+1][1])/2)
                o+=f'<a:quadBezTo>{pt(c)}{pt(en)}</a:quadBezTo>'
        elif op=='curveTo': o+='<a:cubicBezTo>'+''.join(pt(p) for p in a)+'</a:cubicBezTo>'
        elif op in('closePath','endPath'): o+='<a:close/>'
    W,H=round(bx1-bx0),round(by1-by0)
    geom=f'<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="{W}" h="{H}">{o}</a:path></a:pathLst></a:custGeom>'
    return sp(id,e.get('pn') or e['name'] or e['t'],e['x']+bx0*k,e['y']+by0*k,W*k,H*k,geom,e['color'],alt=e['t'])
class Tm:
    def __init__(s): s.i=4;s.fx='';s.bld=[];s.first=True;s.g={}
    def id(s): s.i+=1;return s.i
    tgt=staticmethod(lambda q:f'<p:tgtEl><p:spTgt spid="{q}"/></p:tgtEl>')
    def eff(s,q,cls,pid,sub,delay,body,rep=False,bld=True,bg=True,extra=''):
        n='afterEffect' if s.first else 'withEffect';s.first=False
        n_=s.g.get(q,-1)+1;s.g[q]=n_;g=f' grpId="{n_}"' if bld else ''
        if bld: s.bld.append((q,bg,n_))
        s.fx+=f'<p:par><p:cTn id="{s.id()}" presetID="{pid}" presetClass="{cls}" presetSubtype="{sub}"{" repeatCount=%sindefinite%s"%(chr(34),chr(34)) if rep else ""} {extra} fill="hold"{g} nodeType="{n}"><p:stCondLst><p:cond delay="{round(delay*1000)}"/></p:stCondLst><p:childTnLst>{body}</p:childTnLst></p:cTn></p:par>'
    def vis(s,q): return f'<p:set><p:cBhvr><p:cTn id="{s.id()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>{s.tgt(q)}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
    def flt(s,q,f,d): return f'<p:animEffect transition="in" filter="{f}"><p:cBhvr><p:cTn id="{s.id()}" dur="{round(d*1000)}"/>{s.tgt(q)}</p:cBhvr></p:animEffect>'
    def mv(s,q,attr,fr,d): return f'<p:anim calcmode="lin" valueType="num"><p:cBhvr additive="base"><p:cTn id="{s.id()}" dur="{round(d*1000)}" decel="100000" fill="hold"/>{s.tgt(q)}<p:attrNameLst><p:attrName>{attr}</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:strVal val="{fr}"/></p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="#{attr}"/></p:val></p:tav></p:tavLst></p:anim>'
    def entr(s,q,n,t,d,bg,bld=True):
        V=s.vis(q);o={'inL':('ppt_x',-110/1920),'inR':('ppt_x',110/1920),'inU':('ppt_y',80/1080),'inD':('ppt_y',-80/1080),'farL':('ppt_x',-1000/1920),'farR':('ppt_x',1000/1920)}
        if n in o:
            at,v=o[n];s.eff(q,'entr',2 if n[0]=='f' else 42,{'inL':8,'farL':8,'inR':2,'farR':2,'inU':4,'inD':1}[n] if n[0]=='f' else 0,t,V+s.flt(q,'fade',min(d,.4))+s.mv(q,at,f'#{at}{v:+.4f}',d),bld=bld,bg=bg)
        elif n[:2]=='sc':
            dx,dy=SC[int(n[2:])];s.eff(q,'entr',42,0,t,V+s.flt(q,'fade',min(d,.4))+s.mv(q,'ppt_x',f'#ppt_x{dx/1920:+.4f}',d)+s.mv(q,'ppt_y',f'#ppt_y{dy/1080:+.4f}',d),bld=bld,bg=bg)
        elif n=='fade': s.eff(q,'entr',10,0,t,V+s.flt(q,'fade',d),bld=bld,bg=bg)
        elif n[:4]=='wipe': f,sub={'L':('left',8),'R':('right',2),'U':('down',4),'D':('up',1)}[n[4]];s.eff(q,'entr',22,sub,t,V+s.flt(q,f'wipe({f})',d),bld=bld,bg=bg)
        elif n=='pop':
            z=lambda at:f'<p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="{s.id()}" dur="{round(d*1000)}" decel="100000" fill="hold"/>{s.tgt(q)}<p:attrNameLst><p:attrName>{at}</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:fltVal val="0"/></p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="#{at}"/></p:val></p:tav></p:tavLst></p:anim>'
            s.eff(q,'entr',53,16,t,V+z('ppt_w')+z('ppt_h')+s.flt(q,'fade',d),bld=bld,bg=bg)
        elif n=='pulse': s.eff(q,'emph',6,0,t,f'<p:animScale><p:cBhvr><p:cTn id="{s.id()}" dur="{round(d*1000)}" fill="hold"/>{s.tgt(q)}</p:cBhvr><p:by x="107000" y="107000"/></p:animScale>',rep=True,bld=bld,bg=bg,extra=' autoRev="1"')
        elif n=='glow': s.eff(q,'emph',26,0,t,f'<p:animEffect transition="out" filter="fade"><p:cBhvr><p:cTn id="{s.id()}" dur="{round(d*2000)}" tmFilter="0, 0; .5, .5; 1, 0"/>{s.tgt(q)}</p:cBhvr></p:animEffect>',rep=True,bld=bld,bg=bg)
    def motion(s,q,pts,t,d,rep=False,bld=True,ease=False):
        pa='M '+' L '.join(f'{x/1920:.5f} {y/1080:.5f}' for x,y in pts)+' E'
        b=f'<p:animMotion origin="layout" path="{pa}" pathEditMode="relative" ptsTypes="{"A"*len(pts)}"><p:cBhvr><p:cTn id="{s.id()}" dur="{round(d*1000)}" fill="hold"/>{s.tgt(q)}<p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst></p:cBhvr></p:animMotion>'
        s.eff(q,'path',0,0,t,b,rep=rep,bld=bld,bg=True,extra=' accel="50000" decel="50000"' if ease else '')
    def xml(s):
        if not s.fx: return ''
        b=''.join(f'<p:bldP spid="{q}" grpId="{g}"{" animBg=%s1%s"%(chr(34),chr(34)) if bg else ""}/>' for q,bg,g in s.bld)
        return f'<p:timing {NS}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst><p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst><p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{s.fx}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'+(f'<p:bldLst>{b}</p:bldLst>' if b else '')+'</p:timing>'
MONO='<a:latin typeface="Courier New"/><a:cs typeface="Courier New"/>'
def to_pptx(sl):
    xml=[];tm=Tm();id=10
    for e in sl.e:
        if e['k']=='assemble': continue
        id+=1;k=e['k'];nm=('!!'+e['m']) if e.get('m') else (e.get('name') or k.title()+f' {id}');bld=True;bg=True
        if k in('rect','dot'):
            ln=f'<a:ln w="{round(e["bw"]*E)}">{fillx(e["bc"])}<a:miter lim="800000"/></a:ln>' if e.get('bw') else '<a:ln><a:noFill/></a:ln>';b=(e.get('bw') or 0)/2
            xml.append(sp(id,nm,e['x']+b,e['y']+b,e['w']-2*b,e['h']-2*b,PR('ellipse' if k=='dot' else 'rect'),e['fill'],ln,sh=e.get('sh',False)))
        elif k=='head': e['pn']=nm if e.get('m') else 'Headline: '+e['t'];xml.append(headxml(id,e))
        elif k=='vhead':
            xml.append(sp(id,nm,e['x'],e['y'],e['w'],e['h'],PR('rect'),e['fill']));id+=1
            segs=dict(t=e['t'],wt='O',size=e['size'],x=0,y=0,color=e['color'],name='Headline: '+e['t']);wd=hw(e['t'],e['size']);ch=FAM['O'][3]*e['size'];cx,cy=e['x']+e['w']/2,e['y']+e['h']/2
            segs['x'],segs['y']=cx-wd/2,cy-ch/2;xml.append(headxml(id,segs).replace('<a:xfrm>','<a:xfrm rot="5400000">',1))
        elif k=='text':
            al={'left':'l','right':'r','center':'ctr'}[e['al']];z=round(e['size']*50);L=e['t'].split('\n');sz=e.get('pz') or z
            ps=''.join(f'<a:p><a:pPr algn="{al}"><a:lnSpc><a:spcPct val="{round(min(e["lh"]/1.15,1.1)*100000)}"/></a:lnSpc></a:pPr>{"<a:fld id=%s{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}%s type=%sslidenum%s>"%((chr(34),)*4) if e.get("num") else "<a:r>"}<a:rPr lang="en-GB" sz="{sz}"{" b=%s1%s"%(chr(34),chr(34)) if e["b"] else ""} dirty="0">{fillx(e["color"])}{MONO if e.get("mono") else ""}</a:rPr><a:t>{html.escape(t,quote=False)}</a:t>{"</a:fld>" if e.get("num") else "</a:r>"}</a:p>' for t in L)
            h=e.get('h') or e['size']*e['lh']*len(L)*(1 if e.get('lines') is None else e['lines']/len(L))+4
            bd=f'<p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="{"ctr" if e.get("h") else "t"}"><a:noAutofit/></a:bodyPr><a:lstStyle/>{ps}</p:txBody>'
            xml.append(sp(id,nm if e.get('m') else 'Text: '+L[0][:28],e['x'],e['y'],e['w'],h,PR('rect'),None,'<a:ln><a:noFill/></a:ln>',bd,txbox=True));bg=False
        elif k=='line':
            x1,y1,x2,y2=e['p'];fl=(' flipH="1"' if x2<x1 else '')+(' flipV="1"' if y2<y1 else '');bld=False
            xml.append(f'<p:cxnSp {NS}><p:nvCxnSpPr><p:cNvPr id="{id}" name="{nm}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr><p:spPr><a:xfrm{fl}><a:off x="{round(min(x1,x2)*E)}" y="{round(min(y1,y2)*E)}"/><a:ext cx="{round(abs(x2-x1)*E)}" cy="{round(abs(y2-y1)*E)}"/></a:xfrm>{PR("line")}<a:ln w="{round(e["lw"]*E)}">{fillx(e["color"])}'+('<a:prstDash val="dash"/>' if e['dash'] else '')+('<a:tailEnd type="triangle" w="med" len="med"/>' if e['arrow'] else '')+'</a:ln></p:spPr></p:cxnSp>')
        elif k=='poly':
            P=e['pts'];x0,y0=min(q[0] for q in P),min(q[1] for q in P);W,H=max(q[0] for q in P)-x0,max(q[1] for q in P)-y0;pt=lambda q:f'<a:pt x="{round((q[0]-x0)*100)}" y="{round((q[1]-y0)*100)}"/>'
            g=f'<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="{round(W*100)}" h="{round(H*100)}" fill="none"><a:moveTo>{pt(P[0])}</a:moveTo>'+''.join(f'<a:lnTo>{pt(q)}</a:lnTo>' for q in P[1:])+'</a:path></a:pathLst></a:custGeom>'
            ln=f'<a:ln w="{round(e["lw"]*E)}">{fillx(e["color"])}'+('<a:prstDash val="dash"/>' if e['dash'] else '')+'<a:miter lim="800000"/>'+('<a:tailEnd type="triangle" w="med" len="med"/>' if e['arrow'] else '')+'</a:ln>'
            xml.append(sp(id,nm,x0,y0,W,H,g,None,ln))
        elif k=='path':
            vw,vh=e['vb'];g=f'<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="{round(vw*100)}" h="{round(vh*100)}"{"" if e["fill"] else " fill=%snone%s"%(chr(34),chr(34))}>{ptpath(e["d"])}</a:path></a:pathLst></a:custGeom>'
            ln=f'<a:ln w="{round(e["sw"]*E)}">{fillx(e["stroke"])}<a:miter lim="800000"/></a:ln>' if e['stroke'] else '<a:ln><a:noFill/></a:ln>'
            xml.append(sp(id,nm,e['x'],e['y'],e['w'],e['h'],g,e['fill'],ln,alt=e.get('alt','')))
        elif k=='packet':
            x,y=e['pts'][0];z=e['size'];xml.append(sp(id,nm,x-z/2,y-z/2,z,z,PR('rect'),e['fill']));tm.entr(id,'fade',e['begin'],.3,True);tm.motion(id,[(p[0]-x,p[1]-y) for p in e['pts']],e['begin'],e['dur'],rep=True)
        elif k=='travel':
            if e.get('d'): g=f'<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="{round(e["vb"][0]*100)}" h="{round(e["vb"][1]*100)}">{ptpath(e["d"])}</a:path></a:pathLst></a:custGeom>';ln=f'<a:ln w="{round(e["sw"]*e["w"]/e["vb"][0]*E)}">{fillx(e["stroke"])}<a:miter lim="800000"/></a:ln>'
            else: g,ln=PR('rect'),'<a:ln><a:noFill/></a:ln>'
            b=0
            if e.get('bd'): b=e['bd'][0]/2;ln=f'<a:ln w="{round(e["bd"][0]*E)}">{fillx(e["bd"][1])}<a:miter lim="800000"/></a:ln>'
            xml.append(sp(id,nm,e['x']+b,e['y']+b,e['w']-2*b,e['h']-2*b,g,e['fill'],ln))
            sg=e['segs'];tm.entr(id,'fade',sg[0][0],.2,True)
            if len(sg)>3: tm.motion(id,[sg[0][2]]+[q[3] for q in sg],sg[0][0],sg[-1][1]-sg[0][0])
            else:
                for a_,b_,p_,q_ in sg: tm.motion(id,[p_,q_],a_,b_-a_,ease=True)
        elif k=='runner':
            b=e['border'][0];xml.append(sp(id,nm,e['x']+b/2,e['y']+b/2,e['w']-b,e['h']-b,PR('rect'),e['fill'],f'<a:ln w="{b*E}">{fillx(e["border"][1])}<a:miter lim="800000"/></a:ln>'))
            x,y=e['pts'][0];tm.entr(id,'fade',.8,.4,True);tm.motion(id,[(p[0]-x,p[1]-y) for p in e['pts']],1.6,e['dur'],rep=True)
        for n,t,d in e.get('pa') or e.get('a',[]): tm.entr(id,n,t,d,bg,bld)
    return xml,tm.xml()
