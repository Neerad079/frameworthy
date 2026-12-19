from engine import *
from pptx import Presentation
from pptx.util import Emu
from lxml import etree
import copy,datetime
P='{http://schemas.openxmlformats.org/presentationml/2006/main}';A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
def write_pptx(D,TITLE,path,AUTHOR=''):
    pr=Presentation();pr.slide_width=Emu(12192000);pr.slide_height=Emu(6858000)
    m=pr.slide_master;keep=[l for l in pr.slide_layouts if l.name=='Title Only'][0]
    for l in list(pr.slide_layouts):
        if l is not keep and l.name!=keep.name: pr.slide_layouts.remove(l)
    # theme
    tp=[r.target_part for r in m.part.rels.values() if r.reltype.endswith('/theme')][0]
    th=etree.fromstring(tp.blob);th.set('name',THEME['name']);cs=th.find(f'.//{A}clrScheme');cs.set('name',THEME['name'])
    h=lambda c:c.lstrip('#').upper()
    col=dict(dk1=h(INK),lt1=h(PAPER),dk2=h(MUTED),lt2=h(PANEL),accent1=h(ACC),accent2=h(LINE),accent3=h(TINT),accent4=h(STRONG),accent5=h(MUTED),accent6=h(INK),hlink=h(STRONG),folHlink=h(MUTED))
    for k,v in col.items():
        e=cs.find(A+k);[e.remove(c) for c in list(e)];etree.SubElement(e,A+'srgbClr').set('val',v)
    fs=th.find(f'.//{A}fontScheme');fs.set('name',THEME['name'])
    for f in('majorFont','minorFont'): fs.find(A+f).find(A+'latin').set('typeface','Arial')
    tp._blob=etree.tostring(th,xml_declaration=True,encoding='UTF-8',standalone=True)
    # dark background on the master, light default text
    cm=m._element.find(P+'cSld');bg=cm.find(P+'bg')
    if bg is not None: cm.remove(bg)
    cm.insert(0,etree.fromstring(f'<p:bg {NS}><p:bgPr><a:solidFill><a:schemeClr val="bg1"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'))
    for ly in (m,keep):
        for s in list(ly.placeholders):
            t=s.placeholder_format.type
            if 'TITLE' in str(t): s.left,s.top,s.width,s.height=[Emu(v*6350) for v in(128,100,1664,120)]
            elif 'BODY' in str(t): s.left,s.top,s.width,s.height=[Emu(v*6350) for v in(128,272,1664,640)]
            else: s._element.getparent().remove(s._element)
    for rp in m._element.iter(A+'defRPr'):
        for f in rp.findall(A+'solidFill'):
            for c in f: c.set('val','tx1') if c.tag==A+'schemeClr' else None
    MC='http://schemas.openxmlformats.org/markup-compatibility/2006'
    def trans(first):
        if first: return etree.fromstring(f'<p:transition {NS} spd="med"><p:fade/></p:transition>')
        return etree.fromstring(f'<mc:AlternateContent xmlns:mc="{MC}" {NS}><mc:Choice xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159"><p:transition spd="slow" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" p14:dur="1300"><p159:morph option="byObject"/></p:transition></mc:Choice><mc:Fallback><p:transition spd="slow"><p:push dir="l"/></p:transition></mc:Fallback></mc:AlternateContent>')
    n=[]
    for s in D:
        sl=pr.slides.add_slide(keep);t=sl.shapes.title;t.text=s.title;t.name='Slide title (read by screen readers)'
        t.left,t.top,t.width,t.height=Emu(128*6350),Emu(-260*6350),Emu(1664*6350),Emu(120*6350)
        xs,tm=to_pptx(s);tree=sl.shapes._spTree
        for x in xs: tree.append(etree.fromstring(x))
        sl.notes_slide.notes_text_frame.text=s.notes
        root=sl._element;root.append(trans(s is D[0]))
        if tm: root.append(etree.fromstring(tm))
        n.append(tm.count('presetClass='))
    c=pr.core_properties;c.title=TITLE;c.author=AUTHOR;c.subject='';c.keywords='';c.comments='';c.last_modified_by='';c.created=c.modified=datetime.datetime.now()
    pr.save(path);return path
    
