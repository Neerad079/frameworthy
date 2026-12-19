"""Render a built deck and flag layout problems.
python3 check.py OUTDIR [--at 0.5,1.5]   finished state (default) or frames at those seconds
Writes OUTDIR/stills/*.png and OUTDIR/stills/sheet.png; prints text that overlaps, wraps or runs off the safe area."""
import sys,os,glob,argparse
from playwright.sync_api import sync_playwright
from PIL import Image
ap=argparse.ArgumentParser();ap.add_argument('out');ap.add_argument('--at');ap.add_argument('--chrome',default='/usr/bin/google-chrome');a=ap.parse_args()
P=sorted(glob.glob(f'{a.out}/preview/*.html'),key=os.path.getmtime);os.makedirs(f'{a.out}/stills',exist_ok=True)
T=[float(x) for x in a.at.split(',')] if a.at else [None];shots=[];bad=0
JS='''()=>{const out=[];const ps=[...document.querySelectorAll('section p,section h1,section h2')].filter(e=>e.innerText.trim());const R=e=>{const g=document.createRange();g.selectNodeContents(e);return g.getBoundingClientRect()};
for(const e of ps){const r=R(e);if(r.right>1800||r.left<100||r.bottom>1040)out.push('edge: '+e.innerText.slice(0,30));const s=getComputedStyle(e),lh=parseFloat(s.lineHeight),n=e.innerHTML.split('<br>').length;if(!s.writingMode.startsWith('v')&&!/\\b(ot|dt)\\b/.test(e.className)&&Math.round(r.height/lh)>n&&!e.style.height)out.push('wraps: '+e.innerText.slice(0,40))}
for(let i=0;i<ps.length;i++)for(let j=i+1;j<ps.length;j++){const x=R(ps[i]),y=R(ps[j]);if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>3&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>12)out.push('overlap: '+ps[i].innerText.slice(0,20)+' | '+ps[j].innerText.slice(0,20))}return out}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=a.chrome if os.path.exists(a.chrome) else None,args=['--no-sandbox']);pg=b.new_page(viewport={'width':1920,'height':1080})
    for f in P:
        k=os.path.basename(f)[:-5];pg.goto('file://'+os.path.abspath(f));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150)
        for t in T:
            if t is None: pg.evaluate('()=>{document.getAnimations().forEach(a=>{try{a.finish()}catch(e){a.cancel()}});document.querySelectorAll("svg").forEach(s=>{s.pauseAnimations();s.setCurrentTime(0)})}')
            else: pg.evaluate('t=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});document.querySelectorAll("svg").forEach(s=>{s.pauseAnimations();s.setCurrentTime(t)})}',t)
            o=f'{a.out}/stills/{k}{"" if t is None else "-"+str(t)}.png';pg.screenshot(path=o);shots.append(o)
        if T==[None]:
            for m in pg.evaluate(JS): print(k,m);bad+=1
n=len(shots);c=2 if n<=8 else 3;W=960 if c==2 else 640;H=W*9//16;S=Image.new('RGB',(c*(W+8)+8,-(-n//c)*(H+8)+8),'#888')
for i,o in enumerate(shots): S.paste(Image.open(o).convert('RGB').resize((W,H),Image.LANCZOS),(8+i%c*(W+8),8+i//c*(H+8)))
S.save(f'{a.out}/stills/sheet.png');print(n,'stills,',bad,'problems ->',f'{a.out}/stills/sheet.png')
