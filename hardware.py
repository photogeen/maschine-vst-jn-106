"""Generate the live JN-106 control surfaces in physical display coordinates."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageColor
from functools import lru_cache
from math import sin,cos,pi,radians
import random
from params import *
S=3
ink='#f4efdc'; dim='#d9d5c9'; red='#da423b';blue='#70adf1'
def rgb(c):return ImageColor.getrgb(c) if isinstance(c,str) else c
def scale(c,f):return tuple(min(255,max(0,int(x*f))) for x in rgb(c))
def mix(a,b,t):return tuple(round(x+(y-x)*t) for x,y in zip(rgb(a),rgb(b)))
def px(*xy):return tuple(round(x*S) for x in xy)
def rect(im,x,y,w,h,c,r=0):
 ImageDraw.Draw(im).rounded_rectangle(px(x,y,x+w-1/S,y+h-1/S),int(S*r),fill=c)
def line(im,a,b,c,w=1):
 ImageDraw.Draw(im).line([px(*a),px(*b)],fill=c,width=max(1,round(w*S)))
def circle(im,x,y,r,c):
 ImageDraw.Draw(im).ellipse(px(x-r,y-r,x+r,y+r),fill=c)
def ramp(im,x,y,w,h,c1,c2,r=0):
 for a in range(round(S*h)):
  t=a/(h*S)
  cut=max(0,r-min(a/S,h-a/S))
  inset=r-max(0,r*r-cut*cut)**.5
  line(im,(x+inset,y+a/S),(x+w-inset-1/S,y+a/S),mix(c1,c2,t),1/S)
def shadow(im,x,y,w,h,r=2,blur=3,a=190):
 mask=Image.new('L',im.size);rect(mask,x,y,w,h,a,r)
 im.paste((0,0,0),(0,0,*im.size),mask.filter(ImageFilter.GaussianBlur(blur*S)))
@lru_cache(None)
def font(size,face):
 name={'bold':'Arial Bold','narrow':'Arial Narrow Bold','plain':'Arial','heavy':'Arial Black'}[face]
 return ImageFont.truetype('/System/Library/Fonts/Supplemental/'+name+'.ttf',int(S*size))
def label(im,x,y,s,size=14,c=ink,width=106,face='bold'):
 d=ImageDraw.Draw(im)
 while font(size,face).getlength(s)>width*S:size-=.25
 f=font(size,face);box=d.textbbox((0,0),s,font=f)
 d.text((round(x*S-(box[2]+box[0])/2),round(y*S-(box[3]+box[1])/2)),s,font=f,fill=c)
def finish(im):return im.resize((im.width//S,im.height//S),Image.Resampling.LANCZOS)
@lru_cache(None)
def surface(w,h,start=0):
 im=Image.new('RGB',px(w,h))
 for j in range(h*S):
  v=(start+j/S)/237
  c=mix((78,78,79),(54,54,56),v)
  line(im,(0,j/S),(w,j/S),c,1/S)
 return im
def grain(im,x=0,y=0):
 rnd=random.Random(106+y*10+x)
 a=im.load()
 for j in range(im.height):
  for i in range(im.width):
   shift=rnd.choice((-2,-1,-1,0,0,0,1,1,2))
   a[i,j]=tuple(max(0,min(255,c+shift)) for c in a[i,j])
 return im
def screw(im,x,y):
 circle(im,x,y+.55,4.7,'#8e8d89');circle(im,x,y,4.5,'#16171a')
 circle(im,x,y-.3,3.55,'#484749');circle(im,x,y,3,'#2d2d2e')
 for dx,dy in [(2.1,1.1),(1.1,-2.1)]:line(im,(x-dx,y-dy),(x+dx,y+dy),'#090a0d',1.25)
def led(im,x,y,on):
 if on:
  mask=Image.new('L',im.size)
  circle(mask,x,y,8,145);im.paste((255,31,9),(0,0,*im.size),mask.filter(ImageFilter.GaussianBlur(6*S)))
 for r,c in [(6,'#242024'),(5.2,'#0e0a0c'),(4.5,'#b31c12' if on else '#390c0e'),(3.7,'#ff371d' if on else '#681818'),(2.4,'#ff9866' if on else '#461013')]:
  circle(im,x,y,r,c)
 circle(im,x-1.6,y-2,1.05,'#fff6d8' if on else '#bb7770')
def keycap(im,x,y,w,h,c,down=False):
 shadow(im,x+2,y+5,w,h,2,2.4,195)
 rect(im,x-1.5,y-1.5,w+3,h+4,'#1a1b1b',2)
 rect(im,x-1,y-1,w+2,h+3,'#090a0d',1.7)
 off=2 if down else 0
 ramp(im,x,y+off,w,h+1-off,scale(c,.72),scale(c,.39),1.6)
 ramp(im,x+.7,y+off,w-1.5,h-5,c,scale(c,.81),1.5)
 line(im,(x+2,y+off+.8),(x+w-2,y+off+.8),mix(c,'white',.48),1)
 line(im,(x+1,y+off+1),(x+1,y+h-6),mix(c,'white',.25),.8)
 line(im,(x+w-1.2,y+off+1),(x+w-1.2,y+h-5),scale(c,.6),1)
 line(im,(x+2,y+h-5+off),(x+w-2,y+h-5+off),scale(c,.75),.7)
def fader(im,q,i):
 steps=3 if i==25 else 8 if i==48 else 10
 for a in range(steps+1):
  y=13+a*9.6*10/steps
  major=a in (0,steps) or a*2==steps or steps==3
  for s in (-1,1):line(im,(55+s*8,y),(55+s*(29 if major else 22),y),ink if major else dim,1.4 if major else .8)
  if major:
   v=steps-a
   if i in (51,33):v=['+5','0','−5'][a//5]
   label(im,16,y,str(v),10,dim,18,'plain')
 rect(im,49.5,4,11,115,'#777678',4)
 rect(im,49,3,11,115,'#222225',4)
 rect(im,50,4,9,113,'#08080a',3)
 line(im,(51,9),(51,111),'#020204',2)
 y=109-q*96
 shadow(im,32,y-7,53,21,2,2.1,218)
 rect(im,29,y-10,52,22,'#06070a',1.6)
 ramp(im,30,y-9.5,50,20,'#353539','#111214',1)
 ramp(im,30.5,y-9,49,14,'#555459','#222225',1)
 for v in [-7,-5,3,5,7]:
  line(im,(32,y+v),(78,y+v),'#141518',.75)
  line(im,(32,y+v+.85),(78,y+v+.85),'#49494b',.6)
 line(im,(31,y-9),(79,y-9),'#858386',.85)
 rect(im,30,y-1.4,50,2.8,'#f8f2de')
 rect(im,78,y-1.5,2,3,'#c7bfad')
def knob(im,q):
 x,y=55,63
 for n in range(21):
  a=radians(-145+n*14.5);l=39 if n%5==0 else 43
  line(im,(x+l*sin(a),y-l*cos(a)),(x+47*sin(a),y-47*cos(a)),ink,1.6 if n%5==0 else .8)
 for X,Y,val in [(21,106,'0'),(55,8,'5'),(89,106,'10')]:label(im,X,Y,val,10,dim)
 shadow(im,24,34,73,73,36,4,220)
 circle(im,x,y+2,36,'#121215')
 for n in range(100):
  a=n*pi/50
  line(im,(x+29*sin(a),y-29*cos(a)),(x+35*sin(a),y-35*cos(a)),scale('#56565a',.6-.35*sin(a)-.23*cos(a)),1.18)
 circle(im,x,y-1,31,'#08090b')
 circle(im,x,y-2,30,'#676668')
 for n in range(88,0,-1):circle(im,x,y-2,n/3,scale('#363638',.7+.3*n/88))
 a=radians(-145+290*q)
 line(im,(x+10*sin(a),y-2-10*cos(a)),(x+30*sin(a),y-2-30*cos(a)),ink,3.4)
def display(im,s):
 rect(im,3,23,104,75,'#868182',3)
 rect(im,2,21,105,76,'#161416',3)
 ramp(im,5,24,99,70,'#341d21','#170e12',2)
 line(im,(7,25),(102,25),'#664649')
 digits=['abcdef','bc','abdeg','abcdg','bcfg','acdfg','acdefg','abc','abcdefg','abcdfg']
 for j,char in enumerate(s):
  x=21+39*j
  for k,(u,v,w,h) in zip('abcdefg',[(2,0,23,0),(25,2,25,20),(25,24,25,42),(2,44,23,44),(0,24,0,42),(0,2,0,20),(2,22,23,22)]):
   a=(x+u,37+v);b=(x+w,37+h)
   if k in digits[int(char)]:
    line(im,a,b,'#9b2518',6);line(im,a,b,'#ff4629',4.2);line(im,a,b,'#ff9672',1.6)
   else:line(im,a,b,'#492225',4)
 label(im,55,110,'BANK     •     NUMBER',9,dim)
def switch(im,q,values):
 n=len(values);idx=round(q*(n-1))
 x=34
 rect(im,x-12,9,25,106,'#848384',3)
 rect(im,x-13,8,25,106,'#141416',3)
 rect(im,x-10,10,19,100,'#09090a',1)
 for j,name in enumerate(values):
  y=24+j*73/(n-1)
  line(im,(50,y),(56,y),ink,1)
  label(im,82,y,name.upper(),10,ink if idx==j else dim,44,'narrow')
 y=24+idx*73/(n-1)
 shadow(im,19,y-6,34,22,2,3)
 rect(im,17,y-10,34,23,'#0d0e10',2)
 ramp(im,18,y-9,32,18,'#67676a','#212225',1)
 rect(im,18,y-1,32,2.5,ink)
def control(i,j):
 im=surface(110,124,66).copy()
 if i is None:return im
 q=j/63;vals=spec(i)[2];idx=round(q*(len(vals)-1))
 if i==50:display(im,vals[idx])
 elif i in (0,1,2):knob(im,q)
 elif i in (6,10,11,15,18,28,32,38,42,43,44,45,46):switch(im,q,vals)
 elif i==22:
  for a,name in enumerate(vals):
   x=19+36*a;label(im,x,19,name,13);led(im,x,40,a==idx)
   keycap(im,x-16,59,32,39,'#ece8d5',a==idx)
 elif i==49:
  for a,name in enumerate(['60','106','A','B']):
   x=29+(a%2)*52;y=4+60*(a//2);on=idx//2==a if a<2 else idx%2==a-2
   led(im,x,y+8,on);keycap(im,x-23,y+21,46,31,'#85b9ef',on)
   label(im,x,y+35,name,14,'#173459')
 elif i in (7,8,9,19,20,21,39,40,41,47):
  led(im,55,39,idx)
  if i in (19,20):
   pts=[(36,24),(36,12),(55,12),(55,24),(74,24)] if i==19 else [(36,12),(36,24),(74,12),(74,24)]
   for a,b in zip(pts,pts[1:]):line(im,a,b,ink,1.5)
  elif i==21:label(im,55,16,'−1 OCT',11)
  elif i in (39,40,41):
   line(im,(55,6),(55,23),dim,.8)
  keycap(im,20,58,70,43,'#ffae46' if i in (7,39) else '#81b5ec' if i in (9,47) else '#eee9d9',bool(idx))
 else:fader(im,q,i)
 return im
sections=[[(2,'PATCH MEMORY',blue),(2,'VOLUME   /   TUNE',red),(2,'PORTAMENTO',red),(2,'PERFORMANCE',red)],
 [(1,'DCO',red),(3,'WAVE FORM',red),(2,'DCO MIX',red),(2,'PWM',red)],
 [(1,'HPF',red),(3,'VCF',red),(3,'VCF',red),(1,'VCA',red)],
 [(4,'ENV',red),(1,'VCA',red),(3,'CHORUS',blue)],
 [(3,'LFO',red),(1,'DCO',red),(4,'BENDER',red)],
 [(4,'ARPEGGIO',blue),(2,'CLOCK',blue),(2,'KEYBOARD',red)],
 [(1,'MODEL',red),(3,'SYNTHESIZER',red),(1,'MONO',red),(3,'JN-106',blue)]]
names='TUNE|VOLUME|TIME|DCO|VCF|LFO|MODE|TRANSPOSE|HOLD|ON / OFF|MODE|RANGE|RATE|RATE|DELAY TIME|MODE|LFO|PWM|MODE|PULSE|SAW|SUB|RANGE|SUB LEVEL|NOISE|FREQ|FREQ|RES|POLARITY|ENV|LFO|KYBD|MODE|LEVEL|ATTACK|DECAY|SUSTAIN|RELEASE|TYPE|OFF|I|II|VCF OS|OSC TYPE|IGNORE VEL|KEY LIMIT|RETRIGGER|SYNC|DIVISION|GROUP|PATCH|BENDER|MOD WHEEL'.split('|')
def basepanel(n,side):
 im=surface(480,237).copy()
 ramp(im,0,0,480,5,'#15151a','#747479')
 rect(im,0,232,480,5,'#17171a')
 line(im,(0,231),(479,231),'#858383',1)
 for x in (10,470):screw(im,x,13)
 x=-480*side
 for w,title,c in sections[n-1]:
  w*=120
  if 0<=x<480:
   a=x+(20 if x==0 else 4);b=x+w-(20 if x+w==480 else 4)
   rect(im,a,9,b-a,9,c)
   if title=='PATCH MEMORY':
    wordmark(im,68,29,92)
    label(im,176,29,title,11,ink,117)
   else:label(im,(a+b)/2,28,title,13,ink,b-a,'bold')
   if x:line(im,(x,9),(x,198),'#c5c1b6',.8)
   rect(im,x+5,195,w-10,3.3,c)
  x+=w
 if n==7 and side:
  label(im,300,104,'JN-106',49,ink,298,'heavy')
  label(im,300,146,'POLYPHONIC SYNTHESIZER',15,ink,300)
  for a in range(6):rect(im,246+a*19,166,16,5,blue if a<2 else red)
 return im
def key(i):return 'blank' if i==None else params[i]['key']
def wordmark(im,x,y,w):
 label(im,x,y,'JN-106',w*.26,ink,w,'heavy')
def browser(pics):
 im=surface(480,237).copy()
 wordmark(im,66,21,102)
 rect(im,122,10,348,3,blue)
 rect(im,122,32,348,3,blue)
 for x in [9,470]:screw(im,x,20)
 rect(im,8,41,464,189,'#87827b',2);rect(im,7,40,465,189,'#191a1c',2)
 ramp(im,10,43,459,183,'#242327','#151518')
 rect(im,11,123,457,26,'#2e578a')
 rect(im,11,123,457,1,blue);rect(im,11,148,457,1,blue)
 for j in range(7):led(im,28,58+26*j,j==3)
 finish(im).save(pics/'picker.png')
 label(im,296,22,'PATCH   /   60 A     5 / 64',15,width=330)
 for j in range(7):label(im,240,58+26*j,presets[j+1]['name'],17,width=420)
 finish(im).save('preview-picker.png')
def build(pics):
 tiles={}
 for i in ids+[None]:
  strip=Image.new('RGB',(110,124*64))
  frames={}
  for j in range(64):
   opts=spec(i)[2] if i!=None else ['']
   idx=round(j/63*(len(opts)-1)) if opts else j
   if idx not in frames:frames[idx]=grain(finish(control(i,j)))
   strip.paste(frames[idx],(0,124*j))
  strip=strip.convert("RGB")
  strip.save(pics/(key(i)+'.png'))
  tiles[i]=strip
 previews=[]
 for n,(title,row) in enumerate(pages,1):
  preview=Image.new('RGB',(960,237))
  for side in range(2):
   im=basepanel(n,side)
   widgets=[]
   for c in range(4):
    a=4*side+c
    if a>=len(row):break
    i=row[a];x=60+c*120
    label(im,x,52,names[i],14)
    value=norm(i,presets[0]['values']);lo,hi,opts=spec(i)
    val=opts[round(value*(hi-lo))] if opts else f'{lo+value*(hi-lo):.2f}'
    if i==50:val=presets[0]['name'][4:]
    if i==39:val=''
    widgets.append((x,i,round(value*63),val))
   im=grain(finish(im))
   im.save(pics/f'jn106p{n}-{"right" if side else "left"}.png')
   for x,i,j,val in widgets:
    im.paste(tiles[i].crop((0,j*124,110,(j+1)*124)).convert('RGB'),(x-55,66))
    ImageDraw.Draw(im).text((x,218),val,font=ImageFont.truetype('artwork/Jost-600-Semi.ttf',15),fill=ink,anchor='mm')
   preview.paste(im,(480*side,0))
  preview.save(f'preview-{n}.png');previews.append(preview)
 browser(pics)
