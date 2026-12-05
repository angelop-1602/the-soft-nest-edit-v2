from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
import math
ROOT=Path(__file__).resolve().parents[3]; S='small-space-christmas-decorating-guide'; OUT=ROOT/'public/uploads'; C=ROOT/'campaign'/S
BG='#f5f1e8'; INK='#343a30'; OL='#79886a'; PALE='#dce4d0'; WOOD='#b78d65'; CREAM='#e8dbc5'; RED='#b06c58'; RUST='#853f43'; LINE='#aa9d89'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
def text(d,p,s,n=30,fill=INK,bold=False,anchor=None):d.text(p,s,font=ImageFont.truetype(BOLD if bold else FONT,n),fill=fill,anchor=anchor)
def base(w=1600,h=900):return Image.new('RGB',(w,h),BG)
def tree(d,x,y,r):
 for f,col in [(1,OL),(.78,'#64765a'),(.49,'#455e45')]:d.ellipse((x-r*f,y-r*f,x+r*f,y+r*f),fill=col,outline=INK,width=2)
 d.ellipse((x-5,y-5,x+5,y+5),fill=WOOD)
def dim(d,x1,y1,x2,y2,s,offset=0):
 d.line((x1,y1,x2,y2),fill=INK,width=3)
 if y1==y2:
  for x in (x1,x2):d.line((x,y1-10,x,y1+10),fill=INK,width=3)
  if s:text(d,((x1+x2)/2,y1+offset),s,26,anchor='ms' if offset<0 else 'mt')
 else:
  for y in (y1,y2):d.line((x1-10,y,x1+10,y),fill=INK,width=3)
  if s:text(d,(x1+offset,(y1+y2)/2),s,24,anchor='rm' if offset<0 else 'lm')
def header(d,title,sub):text(d,(65,48),title,43,bold=True);text(d,(65,112),sub,26)
def save(im,name):im.save(OUT/f'{S}-{name}.webp','WEBP',quality=94,method=6)
# footprints at 6px/inch, all circle diameters exactly same scale
im=base();d=ImageDraw.Draw(im);header(d,'Measure diameter before buying','Five illustrative decorated widths • identical scale')
for x,diam in zip([250,560,820,1090,1370],[54,42,30,24,18]):
 r=diam*3;tree(d,x,420,r);dim(d,x-r,420,x+r,420,'');text(d,(x,420),f'{diam}″',28,fill='white',bold=True,anchor='mm');text(d,(x,630),f'{math.pi*(diam/24)**2:.2f} sq ft',28,bold=True,anchor='mm')
text(d,(65,790),'Circular projection only. Stand, gifts and clearances are additional.',27);save(im,'footprints')
# clearance two panels each 66 inch width at 9 px/in
im=base();d=ImageDraw.Draw(im);header(d,'Same available span, different result','66 inches available in each example • no extra wall gap assumed')
for x,diam,rem,col in [(80,54,12,'#e8c6b9'),(920,30,36,PALE)]:
 k=9; y=250; w=66*k; h=486;d.rectangle((x,y,x+w,y+h),fill='#e9ddca',outline=INK,width=3);d.rectangle((x+diam*k,y,x+w,y+h),fill=col);tree(d,x+diam*k/2,y+h/2,diam*k/2);d.line((x+w,y,x+w,y+h),fill=INK,width=6);dim(d,x,y-28,x+w,y-28,'66″',-12);dim(d,x+diam*k,y+h+22,x+w,y+h+22,f'{rem}″ clear',12);text(d,(x+diam*k/2,y+h/2),f'{diam}″',32,fill='white',bold=True,anchor='mm')
text(d,(80,840),'12″ falls short of the 36″ planning target; 36″ meets it in this straight-span example.',26);save(im,'clearance')
# plan coordinates inches. room 120x144. sofa y12..84 x0..34. table x52..74 y30..66. route x84..120 y42..144. door hinge at (120,144) opens inward to (120,108).
def floor(im,origin,k,labels=True):
 d=ImageDraw.Draw(im);ox,oy=origin
 def xy(x,y):return (ox+x*k,oy+y*k)
 def rect(x1,y1,x2,y2,fill,outline=None,width=3):d.rectangle((*xy(x1,y1),*xy(x2,y2)),fill=fill,outline=outline,width=width)
 rect(0,0,120,144,'#e9ddca',INK,6);rect(84,42,120,144,PALE);rect(0,12,34,84,CREAM,INK);rect(5,15,28,81,'#f6eee0',LINE);rect(52,30,74,66,WOOD,INK);tree(d,*xy(99,21),15*k)
 # door bottom opening; quarter arc from closed to open, keep swing clear
 d.line((*xy(84,144),*xy(120,144)),fill=BG,width=9);d.line((*xy(120,144),*xy(120,108)),fill=INK,width=5);d.arc((*xy(84,108),*xy(156,180)),180,270,fill=LINE,width=3)
 # route arrows, inside stripe
 for y in [64,92,119]:
  a,b=xy(102,y);d.line((a,b+10*k,a,b-4*k),fill='#52664c',width=5);d.polygon([(a,b-8*k),(a-3*k,b-2*k),(a+3*k,b-2*k)],fill='#52664c')
 if labels:
  dim(d,*xy(0,-6),*xy(120,-6),'120″ / 10 ft',-12);dim(d,*xy(-8,0),*xy(-8,144),'144″',-10)
  text(d,xy(17,48),'SOFA',26,bold=True,anchor='mm');text(d,xy(63,48),'TABLE',21,bold=True,anchor='mm');text(d,xy(99,21),'30″',25,fill='white',bold=True,anchor='mm');dim(d,*xy(34,72),*xy(52,72),'18″',10);dim(d,*xy(84,100),*xy(120,100),'36″',10)
 return im
im=base(1600,1080);d=ImageDraw.Draw(im);header(d,'A 10 × 12 ft example living room','120 sq ft • consistent plan scale • assumed furniture sizes');floor(im,(235,220),5.1);d=ImageDraw.Draw(im)
for i,(label,desc) in enumerate([('72 × 34″ sofa','Along the long wall'),('36 × 22″ table','18″ example reach gap'),('30″ tree','Outside the marked passage'),('36″ straight route','Keep door swing clear')]):
 y=255+i*143;text(d,(980,y),label,31,bold=True);text(d,(980,y+48),desc,26)
text(d,(65,1013),'Illustration only: measure actual door opening and check heat sources, access and local requirements.',24);save(im,'floorplan')
# tabletop, 24 x 36 at 16px/in. tray dia12.
def tray_panel(d,x,y,k,group=True,labels=True):
 w,h=36*k,24*k;d.rounded_rectangle((x,y,x+w,y+h),radius=12,fill=WOOD,outline=INK,width=3)
 def ball(cx,cy,r,color):d.ellipse((x+(cx-r)*k,y+(cy-r)*k,x+(cx+r)*k,y+(cy+r)*k),fill=color,outline=INK,width=2)
 if group:
  ball(18,12,6,'#ecd5b3');ball(16,11,2.2,OL);ball(20,13,1.5,CREAM);ball(20,9,.9,RUST)
 else:
  for cx,cy,r,c in [(9,7,3,OL),(26,6,2,CREAM),(24,17,3,RUST),(8,18,2,CREAM),(16,13,1.5,RUST)]:ball(cx,cy,r,c)
 if labels:
  dim(d,x,y-24,x+w,y-24,'36″',-10);dim(d,x-24,y,x-24,y+h,'24″',-9)
im=base();d=ImageDraw.Draw(im);header(d,'Replace scattered decor with one removable group','Illustrative table: 24 × 36 inches • example tray: 12-inch diameter')
tray_panel(d,140,280,16,False);tray_panel(d,920,280,16,True);text(d,(428,720),'Scattered across the surface',29,bold=True,anchor='mm');text(d,(1208,720),'Grouped on one tray',29,bold=True,anchor='mm');text(d,(65,821),'Tray area ≈ 113 sq in; table area = 864 sq in. Lift heavy or fragile items separately.',26);save(im,'tray')
# two independent safety schematics. heat separation scaled 7px/in
im=base();d=ImageDraw.Draw(im);header(d,'Plan heat separation and cord routing','Two independent examples • follow equipment instructions and local requirements')
x=70;y=330;k=8;d.rounded_rectangle((x,y,x+12*k,y+180),radius=10,fill='#b87d68',outline=INK,width=3);tree(d,x+63*k,y+90,15*k);dim(d,x+12*k,y+250,x+48*k,y+250,'36″ minimum',10);text(d,(x+48,y-45),'Heat source',27,bold=True,anchor='mm');text(d,(x+63*k,y-65),'Tree edge',27,bold=True,anchor='mm');text(d,(80,690),'Three feet between nearest edges',27,bold=True)
# cord schematic outlet and route along wall, rug away from cord
x=850;y=235;d.rectangle((x,y,x+640,y+420),fill=CREAM,outline=INK,width=5);d.rectangle((x+180,y+120,x+430,y+400),fill=PALE,outline=OL,width=3);d.rectangle((x+200,y+140,x+410,y+380),fill='#c7b599',outline=LINE,width=3);text(d,(x+305,y+250),'Rug',30,anchor='mm');d.rectangle((x+20,y+15,x+60,y+50),fill='white',outline=INK,width=2);tree(d,x+540,y+75,55);d.line((x+40,y+35,x+40,y+65,x+480,y+65,x+485,y+75),fill='#536b50',width=6);text(d,(x+55,y+100),'Outlet',23);text(d,(x+340,y+95),'Cord beside wall',24,anchor='mm');text(d,(x+320,y+460),'No cord through the rug or walkway',26,bold=True,anchor='mm');text(d,(65,815),'Source: USFA holiday fire safety; ESFI cord safety. Layout is schematic, not a site assessment.',25);save(im,'safety')
# four distinct text-free pins: native portrait plus 3 diagrams rendered directly to 1000x1500
P=C/'pinterest';
def jpg(im,p):im.convert('RGB').save(p,'JPEG',quality=93,subsampling=0)
portrait=Image.open(C/'source/pin-01-original.png').convert('RGB');jpg(ImageOps.fit(portrait,(1000,1500),method=Image.Resampling.LANCZOS),P/'pin-01.jpg')
im=base(1000,1500);floor(im,(100,270),6.67,False);jpg(im,P/'pin-02.jpg')
im=base(1000,1500);d=ImageDraw.Draw(im)
for cx,cy,diam in [(500,460,54),(500,1010,30)]:tree(d,cx,cy,diam*6)
# no labels; same scale; visual contrast
jpg(im,P/'pin-03.jpg')
im=base(1000,1500);d=ImageDraw.Draw(im);tray_panel(d,104,160,22,False,False);tray_panel(d,104,820,22,True,False);d.polygon([(500,755),(465,710),(535,710)],fill=OL);jpg(im,P/'pin-04.jpg')
# site hero, native unchanged
hero=Image.open(C/'source/hero-original.png').convert('RGB');save(hero,'hero')
# social assets, educational layout with readable text; source artwork reused appropriately
slides=[('Measure first.','Reserve everyday walking routes.',OUT/f'{S}-floorplan.webp'),('Choose by width.','Compare tree footprints, not just height.',OUT/f'{S}-footprints.webp'),('Keep the route open.','66″ available: a 30″ tree leaves 36″.',OUT/f'{S}-clearance.webp'),('Group, then remove.','One tray can free the table in one move.',OUT/f'{S}-tray.webp'),('Plan for safety.','Check heat sources, outlets and cords.',OUT/f'{S}-safety.webp'),('Make room for real life.','Use what you own. Read the full guide.',OUT/f'{S}-hero.webp')]
def social(title,subtitle,asset,size,path):
 w,h=size;im=base(w,h);d=ImageDraw.Draw(im);text(d,(65,130 if h>1500 else 65),'THE SOFT NEST EDIT  /  JOURNAL',27,bold=True);y=200 if h>1500 else 135;text(d,(65,y),title,50,bold=True);text(d,(65,y+78),subtitle,27);a=Image.open(asset).convert('RGB');a.thumbnail((w-80,h-y-320),Image.Resampling.LANCZOS);im.paste(a,((w-a.width)//2,y+165+(h-y-320-a.height)//2));text(d,(65,h-140 if h>1500 else h-80),'Illustrative examples • Full guide on the Journal',25);jpg(im,path)
for i,(t,st,a) in enumerate(slides,1):social(t,st,a,(1080,1350),C/'instagram/carousel'/f'{i:02}.jpg')
for i,idx in enumerate([0,2,5],1):social(*slides[idx],(1080,1920),C/'instagram/stories'/f'{i:02}.jpg')
social(*slides[0],(1080,1350),C/'facebook/post.jpg')
