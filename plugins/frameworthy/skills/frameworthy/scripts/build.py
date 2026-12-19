"""Build a deck: python3 build.py DECK.py --theme ember --out OUTDIR [--font-urls urls.json]
Writes OUTDIR/project/ (Slides artifact files), OUTDIR/preview/*.html (local preview) and OUTDIR/<title>.pptx."""
import argparse,os,sys,json,datetime,importlib.util
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('deck');ap.add_argument('--theme',default='ember');ap.add_argument('--out',required=True);ap.add_argument('--font-urls');ap.add_argument('--no-pptx',action='store_true')
ARGS=ap.parse_args();os.environ['VFS_THEME']=ARGS.theme;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
spec=importlib.util.spec_from_file_location('deck',ARGS.deck);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
D=m.DECK;TITLE=getattr(m,'TITLE','Deck');O=ARGS.out
for d in('project/slides','preview'): os.makedirs(f'{O}/{d}',exist_ok=True)
css=BASE+KF;html={}
for s in D: h,c=to_html(s,s is D[-1]);html[s.id]=h;css+=c
css+=''.join(f'.{c}{{{r}}}\n' for r,c in RULES.items())
open(f'{O}/project/deck.css','w').write(css)
for k,h in html.items(): open(f'{O}/project/slides/{k}.html','w').write(h)
urls=json.load(open(ARGS.font_urls)) if ARGS.font_urls else {}
faces={}
for role in('heading','display','body','mono'):
    f=THEME['fonts'][role];key=f['family'].lower().replace(' ','-');e=faces.setdefault(key,{'family':f['family']})
    if f['file'] in urls: e.setdefault('files',[]).append({'src':urls[f['file']],'weight':f['weight'],**({'style':'italic'} if 'italic' in f['file'] else {})});e.setdefault('src',urls[f['file']])
    elif f.get('google') and 'files' not in e: e['href']=f['google']
missing=[k for k,v in faces.items() if 'src' not in v and 'href' not in v]
for k in missing: faces.pop(k)
now=datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%dT%H:%M:%SZ')
json.dump({"v":5,"createdOnFiles":{"v":1,"at":now},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},"title":TITLE,"cover":D[0].id,"order":[s.id for s in D],"sections":getattr(m,'SECTIONS',{"a":{"description":TITLE,"start":D[0].id}}),"faces":faces,"designSystems":[]},open(f'{O}/project/deck.json','w'),indent=1,ensure_ascii=False)
seen=set();ff=''
for role in('heading','display','body','mono'):
    f=THEME['fonts'][role]
    if f['file'] in seen: continue
    seen.add(f['file']);ff+=f"@font-face{{font-family:'{f['family']}';font-weight:{f['weight']};{'font-style:italic;' if 'italic' in f['file'] else ''}src:url({Path(FD,f['file']).resolve().as_uri()})}}"
for s in D: open(f'{O}/preview/{s.id}.html','w').write(f'<!doctype html><meta charset=utf-8><style>{ff}body{{margin:0}}section{{width:1920px;height:1080px}}aside{{display:none}}{css}</style>'+html[s.id])
if missing: print('NOTE: no web source for fonts',missing,'- upload them and pass --font-urls, or the live deck falls back to Arial')
print('slides',len(D),'elements',[len(s.e) for s in D])
if ARGS.no_pptx: sys.exit()
from pptx_out import write_pptx
import re
p=write_pptx(D,TITLE,f'{O}/'+(re.sub(r'[^A-Za-z0-9 ._-]','',TITLE).strip() or 'deck')+'.pptx');print('pptx',p)
