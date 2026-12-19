"""Template preview deck: the same three slides in any theme. python3 build.py sampler.py --theme NAME --out DIR"""
from kit import *
TITLE=f"Template preview: {THEME['name']}"
SIG=THEME['signature'];DECK=[]
# 1 cover --------------------------------------------------------------
s=S(1,'cover',THEME['name'],f"{THEME['name']}. {THEME['mood']}");DECK.append(s)
s.text('TEMPLATE PREVIEW',128,112,700,24,MUTED,[('fade',.2,.5)],mono=True,lh=1.4)
if SIG=='split':
    s.rect(1180,0,740,1080,ACC,[('wipeR',.1,.9)],m='field');s.head('YOUR',128,250,260,INK,[('farL',.4,.9)],w='D');s.head('TITLE',1236,250,260,ON,[('farR',.4,.9)],w='D')
    s.text('One line that says what the talk is about',128,600,980,40,INK,[('inL',1.2,.6)],b=True);s.text('Presenter names, place',1236,620,520,32,ON,[('inR',1.4,.6)])
else:
    if SIG=='pixel': put_pixels(s,word('YOUR TITLE',120,300,150,.02),ACC,lambda i,x,y:[('pop',.25+(x-120)/1400,.35)])
    elif SIG=='poster': s.head('TITLE',96,250,440,ACC,[('farL',.3,1.0)],w='D')
    elif SIG=='editorial': s.head('Your title,',128,280,150,INK,[('inU',.3,.8)],w='D');s.head('told as a story',128,450,150,ACC,[('inU',.6,.8)],w='D')
    else: s.head('Your Title',128,300,180,INK if SIG!='grid' else ACC,[('wipeL',.3,.8)],w='D',ls=LS)
    if SIG=='grid':
        for i in range(9): s.rect(128+i*208,0,1,1080,LINE,[('fade',.1+i*.04,.5)],name='Grid')
    if SIG=='cards':
        s.rect(1180,180,612,640,PANEL,[('inU',.9,.7)],bw=2,bc=LINE,name='Product card');s.rect(1220,220,532,300,TINT,[('fade',1.1,.5)],name='Screen');s.rect(1220,560,300,30,LINE,[('fade',1.2,.4)],name='Line');s.rect(1220,610,420,24,LINE,[('fade',1.25,.4)],name='Line');s.rect(1220,700,200,72,ACC,[('pop',1.4,.4)],name='Button')
    y=720 if SIG!='poster' else 760
    s.head('One line that says what the talk is about',128,y,48,INK,[('inU',1.0,.6)],ls=LS)
    s.text('Presenter names, place, date',128,y+80,900,32,MUTED,[('fade',1.3,.5)],lh=1.5)
foot(s,THEME['name'],1,3,SIG=='split')
# 2 flow -----------------------------------------------------------------
s=S(2,'flow','How it works','A process slide: four steps, the one that matters in the accent colour, a request travelling along the line.');DECK.append(s)
top(s,'How it works','Four steps. The one that matters is in colour.',n=2)
xs=[128+i*428 for i in range(4)]
for i in range(3): s.line(xs[i]+380,560,xs[i+1],560,INK if not THEME['dark'] else MUTED,4,[('wipeL',.9+i*.25,.25)],head=True)
s.packet([(128+190,560),(xs[3]+190,560)],2.4,4,ACC,22)
for i,(h,t) in enumerate((('Collect','gather the inputs'),('Check','separate facts from guesses'),('Decide','a person approves'),('Act','then verify it worked'))):
    g=i==2;box(s,xs[i],470,380,180,h,[('inU',.6+i*.25,.5)],42,fill=ACC if g else None,c=ON if g else INK,sub=t)
s.text('Detail lives in the speaker notes, not on the slide.',128,760,1300,30,MUTED,[('fade',2.0,.5)],lh=1.45)
foot(s,THEME['name'],2,3)
# 3 number ------------------------------------------------------------------
s=S(3,'number','One number','A statement slide: one big figure and one line of context.');DECK.append(s)
top(s,'One number, one point','A single figure carries the slide.',n=3)
if SIG=='pixel': put_pixels(s,word('0',150,360,400,0),ACC,lambda i,x,y:[('pop',.5+i*.03,.3)])
else: s.head('0',128,340,400,ACC,[('inU',.5,.8)],w='D')
s.head('unapproved actions',560,470,72,INK,[('inR',1.0,.6)],ls=LS);s.text('our target on every test run',560,570,900,36,MUTED,[('inR',1.2,.6)],lh=1.45)
foot(s,THEME['name'],3,3)
