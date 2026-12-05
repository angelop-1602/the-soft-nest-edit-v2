from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
import math, shutil
R=Path(__file__).resolve().parents[3] if 'source' in Path(__file__).parts else Path('/mnt/data/article05-materials')
# Source is stored campaign/<slug>/source; use explicit root when copied.
if not (R/'public/uploads').is_dir(): R=Path('/mnt/data/article05-materials')
S='wool-vs-jute-vs-synthetic-rugs'; U=R/'public/uploads'; C=R/'campaign'/S
BG='#f6f2e9'; INK='#303b2d'; OL='#788765'; LITE='#dce4d1'; WOOD='#b49571'; JUTE='#c8ac7c'; CREAM='#e8ddc9'; BLUE='#7299a9'; RED='#a15e4d'; LINE='#b7ad9d'; WHITE='#fffdf8'
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; SER='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
def font(n,b=False,ser=False):return ImageFont.truetype(SER if ser else B if b else F,n)
def text(d,xy,s,n=30,c=INK,b=False,anchor=None):d.text(xy,s,font=font(n,b),fill=c,anchor=anchor)
def rr(d,box,fill=WHITE,outline=None,r=24,w=3):d.rounded_rectangle(box,r,fill=fill,outline=outline,width=w)
def arrow(d,a,b,c=OL,w=6):
 d.line([a,b],fill=c,width=w);ang=math.atan2(b[1]-a[1],b[0]-a[0]);d.polygon([b,(b[0]-17*math.cos(ang-.5),b[1]-17*math.sin(ang-.5)),(b[0]-17*math.cos(ang+.5),b[1]-17*math.sin(ang+.5))],fill=c)
def canvas(title,subtitle):
 im=Image.new('RGB',(1600,1000),BG);d=ImageDraw.Draw(im);d.text((72,44),title,font=font(51,ser=True),fill=INK);text(d,(76,117),subtitle,27);d.line((76,166,1524,166),fill=LINE,width=2);return im,d
def foot(d,s):text(d,(76,947),s,23,c='#5e6156')
def save(im,key):im.save(U/f'{S}-{key}.webp','WEBP',quality=93,method=6)
def wave(d,x,y,w,h,color,width=8,cycles=4):
 pts=[(x+i*w/180,y+math.sin(i/180*math.pi*2*cycles)*h) for i in range(181)];d.line(pts,fill=color,width=width,joint='curve')
def drop(d,x,y,size,c=BLUE):d.polygon([(x,y-size),(x-size*.68,y+size*.1),(x+size*.68,y+size*.1)],fill=c);d.ellipse((x-size*.68,y-size*.15,x+size*.68,y+size*.98),fill=c)
def rug(d,x,y,w,h,kind='tuft',damage=None):
 base=y+h*.69; pad=h*.13; d.rectangle((x,base,x+w,base+pad),fill=WOOD,outline='#8c755c',width=3)
 if kind=='flat':
  for i in range(5):wave(d,x+10,base-12-i*12,w-20,6,JUTE if i%2 else OL,11,7)
 elif kind=='knotted':
  for i in range(10):
   xx=x+w*(i+.5)/10;d.line((xx-8,base+7,xx-8,y+h*.2),fill=OL,width=9);d.line((xx+8,base+7,xx+8,y+h*.2),fill=OL,width=9);d.arc((xx-10,base-6,xx+10,base+17),0,180,fill=OL,width=7)
  d.line((x,base+8,x+w,base+8),fill=JUTE,width=6)
 elif kind=='woven':
  for i in range(15):
   xx=x+w*(i+.5)/15;d.line((xx,base+5,xx,y+h*.25),fill=OL if i%2 else JUTE,width=9)
  wave(d,x,base+6,w,5,CREAM,8,10)
 else:
  for i in range(11):
   xx=x+w*(i+.5)/11; top=y+h*.19
   if damage=='flat' and 3<=i<=7:top=base-h*.1
   if damage=='abrade' and 3<=i<=7:top=base-h*.24
   if damage=='snag' and i==5:top=y-h*.05
   d.line((xx-7,base,xx-7,top+10),fill=OL,width=9);d.arc((xx-7,top,xx+7,top+20),180,360,fill=OL,width=8);d.line((xx+7,top+10,xx+7,base),fill=OL,width=9)
  d.rectangle((x,base+pad,x+w,base+pad+6),fill='#9c8c6e')
  if damage=='peel':d.polygon([(x,base+pad+9),(x+w*.65,base+pad+9),(x+w,base+pad+h*.22),(x+w,base+pad+h*.29),(x+w*.65,base+pad+17),(x,base+pad+17)],fill='#a79a85')
  else:d.rectangle((x,base+pad+8,x+w,base+pad+22),fill='#a79a85')
def icon(d,x,y,k,scale=1):
 # small pictograms, anchored in a 200x160 cell
 if k=='cloth':
  rr(d,(x-70*scale,y-35*scale,x+70*scale,y+35*scale),WHITE,LINE,r=int(8*scale));d.line((x-50*scale,y-14*scale,x+42*scale,y+22*scale),fill=LINE,width=max(1,int(3*scale)));drop(d,x+58*scale,y-46*scale,17*scale)
 elif k=='tag':
  d.polygon([(x-60*scale,y-42*scale),(x+24*scale,y-42*scale),(x+60*scale,y),(x+24*scale,y+42*scale),(x-60*scale,y+42*scale)],fill=CREAM,outline=WOOD);d.ellipse((x+24*scale,y-7*scale,x+38*scale,y+7*scale),fill=BG);d.line((x-38*scale,y-15*scale,x+7*scale,y-15*scale),fill=OL,width=max(2,int(5*scale)));d.line((x-38*scale,y+8*scale,x+7*scale,y+8*scale),fill=OL,width=max(2,int(5*scale)))
 elif k=='lift':
  d.rectangle((x-78*scale,y+20*scale,x+78*scale,y+35*scale),fill=WOOD);d.polygon([(x-72*scale,y+18*scale),(x+68*scale,y+18*scale),(x+68*scale,y-48*scale),(x+18*scale,y-14*scale),(x-72*scale,y-14*scale)],fill=OL);arrow(d,(x+95*scale,y+10*scale),(x+95*scale,y-55*scale),OL,max(2,int(5*scale)))
 elif k=='dry':
  d.ellipse((x-38*scale,y-38*scale,x+38*scale,y+38*scale),outline=OL,width=max(2,int(6*scale)));d.ellipse((x-7*scale,y-7*scale,x+7*scale,y+7*scale),fill=OL)
  for a in [0,120,240]:
   p=math.radians(a);d.ellipse((x+math.cos(p)*20*scale-12*scale,y+math.sin(p)*20*scale-12*scale,x+math.cos(p)*20*scale+12*scale,y+math.sin(p)*20*scale+12*scale),fill=OL)
  for i in range(3):arrow(d,(x+50*scale,y+(i-1)*27*scale),(x+90*scale,y+(i-1)*27*scale),BLUE,max(2,int(3*scale)))
 elif k=='bottle':
  rr(d,(x-40*scale,y-15*scale,x+40*scale,y+52*scale),CREAM,WOOD,r=int(10*scale));d.rectangle((x-23*scale,y-46*scale,x+23*scale,y-15*scale),fill=OL);d.rectangle((x-22*scale,y+8*scale,x+22*scale,y+30*scale),fill=WHITE);d.line((x+48*scale,y+7*scale,x+59*scale,y+20*scale,x+82*scale,y-12*scale),fill=OL,width=max(2,int(5*scale)))
 elif k=='solids':
  d.ellipse((x-55*scale,y+14*scale,x+55*scale,y+45*scale),fill=JUTE);d.ellipse((x-20*scale,y-10*scale,x+10*scale,y+19*scale),fill=RED);d.ellipse((x+15*scale,y-8*scale,x+40*scale,y+17*scale),fill=WOOD);arrow(d,(x,y-8*scale),(x,y-60*scale),OL,max(2,int(5*scale)))
# figure 1
im,d=canvas('From fiber to finished rug','Three structural levels — not interchangeable descriptions')
for i,(name,desc) in enumerate([('Fiber','Raw textile component'),('Yarn','Assembled strands and twist'),('Finished rug','Face, foundation and backing')]):
 x=76+i*493;rr(d,(x,205,x+454,870));text(d,(x+26,240),f'0{i+1}',27,c=OL,b=True);text(d,(x+26,290),name,40,b=True);text(d,(x+26,351),desc,24)
 if i==0:
  for j in range(7):wave(d,x+45,460+j*39,363,13,OL if j%2 else JUTE,10,4)
 elif i==1:
  for j in range(5):wave(d,x+40,552+j*13,370,55,OL if j%2 else JUTE,13,3)
 else:rug(d,x+40,447,370,310)
foot(d,'Conceptual illustrations • no microscope scale or exact product structure.');save(im,'structure')
# moisture
im,d=canvas('Moisture regain is not spill absorption','Reference moisture mass as a percentage of dry fiber mass')
vals=[('Wool',16,'13.6–16.0%'),('Nylon 6',4.5,'3.8–4.5%'),('Polyester',.4,'0.4%'),('Polypropylene',.1,'0.1%')]; x0=390; scale=49
for i,(name,v,lab) in enumerate(vals):
 y=240+i*145;text(d,(78,y+30),name,32,b=True);rr(d,(x0,y,x0+784,y+64),'#e4e2d8',r=10);d.rectangle((x0,y,x0+scale*v,y+64),fill=OL);text(d,(1505,y+32),lab,31,b=True,anchor='rm')
for v in [0,4,8,12,16]:text(d,(x0+v*scale,833),str(v)+'%',23,anchor='mm')
foot(d,'ACT glossary reference values; upper endpoints shown. No jute value from this same source.');save(im,'moisture')
# penetration
im,d=canvas('A dry-looking face can hide moisture','Liquid can travel through gaps, backing and a separate pad')
x,y,w=210,350,1000; rug(d,x,y,w,350);d.rectangle((x,650,x+w,715),fill='#bfb2a0');d.rectangle((x-35,715,x+w+35,755),fill=WOOD)
for xx in [505,650,810]:drop(d,xx,270,28);arrow(d,(xx,308),(xx,685),BLUE,10)
d.ellipse((455,655,875,711),fill='#7299a9');d.ellipse((555,716,820,737),fill='#7394a1');
for yy,lab in [(420,'Face yarn'),(608,'Backing'),(682,'Pad'),(739,'Floor')]:d.line((1210,yy,1285,yy),fill=LINE,width=3);text(d,(1300,yy),lab,25,anchor='lm')
foot(d,'Schematic only • not a measured flow test or a statement that every rug has a pad.');save(im,'penetration')
# construction
im,d=canvas('Construction changes how a rug behaves','Representative cutaways of four common rug types')
for i,(name,k,desc) in enumerate([('Hand-knotted','knotted','Pile knots integrated with foundation'),('Tufted','tuft','Yarn through substrate; secured backing'),('Flatwoven','flat','Interlaced yarns; no raised pile'),('Machine-woven pile','woven','Mechanically produced pile and foundation')]):
 x=76+(i%2)*740;y=195+(i//2)*350;rr(d,(x,y,x+710,y+326));text(d,(x+26,y+20),name,33,b=True);text(d,(x+26,y+68),desc,22);rug(d,x+68,y+120,574,172,k)
foot(d,'Simplified structures; exact knot, weave and backing systems vary.');save(im,'construction')
# wear
im,d=canvas('Four ways a rug can wear','Observe the surface, edges and backing — not just the material name')
for i,(name,k,desc) in enumerate([('Abrasion','abrade','Surface fibers wear down'),('Compression','flat','Pile remains flattened'),('Snagging','snag','A loop or yarn pulls upward'),('Backing separation','peel','Layers lose support')]):
 x=76+(i%2)*740;y=195+(i//2)*350;rr(d,(x,y,x+710,y+326));text(d,(x+26,y+20),name,33,b=True);text(d,(x+26,y+70),desc,23);rug(d,x+68,y+130,574,151,damage=k)
foot(d,'Conceptual failure modes • not abrasion-test data or lifespan predictions.');save(im,'wear')
# household matrix
im,d=canvas('Match the rug to the household','Select a construction and a care routine, not just a fiber')
for i,(title,sub,detail,kind) in enumerate([('Quiet living room','Dense wool is a starting point','Check feel and specialist care','tuft'),('Dry reading nook','Jute flatweave','Avoid frequent wet cleaning','flat'),('Children or pets','Low, dense easy-care surface','Confirm exact washing instructions','woven'),('Dining area','Low pile for chair movement','Check oily-spill care and stability','woven')]):
 x=76+(i%2)*740;y=195+(i//2)*350;rr(d,(x,y,x+710,y+326));text(d,(x+26,y+20),title,34,b=True);text(d,(x+26,y+70),sub,25);text(d,(x+26,y+108),detail,22);rug(d,x+77,y+166,555,125,kind)
foot(d,'Starting choices, not universal material recommendations or test results.');save(im,'households')
# care
im,d=canvas('A practical spill-response routine','For a small fresh spill; follow the exact rug care instructions')
steps=[('Lift loose solids','solids'),('Blot with white cloth','cloth'),('Read the care label','tag'),('Use compatible method','bottle'),('Inspect pad and floor','lift'),('Dry or seek expert help','dry')]
for i,(t,k) in enumerate(steps):
 x=76+(i%3)*493;y=195+(i//3)*350;rr(d,(x,y,x+454,y+326));text(d,(x+25,y+20),str(i+1).zfill(2),28,b=True,c=OL);icon(d,x+224,y+155,k,1.5);text(d,(x+227,y+275),t,24,b=True,anchor='mm')
foot(d,'Avoid rubbing, saturation and mixing chemicals. Large spills may need specialist care.');save(im,'care')
# cost
im,d=canvas('Compare annual ownership costs','Illustrative scenarios — not actual prices or tested service lives')
for i,(t,p,years,care,cost) in enumerate([('Rug A',300,8,30,67.5),('Rug B',120,3,15,55),('Rug B — shorter life',120,2,15,75)]):
 y=225+i*211;text(d,(80,y),t,34,b=True);text(d,(80,y+48),f'${p} / {years} years + ${care} care',25);rr(d,(565,y+12,1415,y+88),'#e4e2d8',r=10);rr(d,(565,y+12,565+850*cost/80,y+88),OL if i!=2 else WOOD,r=10);text(d,(1500,y+50),f'${cost:.2f}',30,b=True,anchor='rm')
foot(d,'Purchase price ÷ assumed years + annual care; excludes inflation and resale.');save(im,'cost')
# hero native, no enlargement
orig=C/'source/hero-original.png'; hero=Image.open(orig).convert('RGB');assert hero.size==(1672,941);save(hero,'hero')
# text-free portrait Pins, individually rendered at 1000 x 1500. No scaled-up photo.
def pinbase():return Image.new('RGB',(1000,1500),BG)
def pin(im,n):p=C/'pinterest';p.mkdir(parents=True,exist_ok=True);im.save(p/f'pin-{n:02}.jpg',quality=94,subsampling=0)
im=pinbase();d=ImageDraw.Draw(im);photo=ImageOps.contain(hero,(1000,900));im.paste(photo,(0,180));
for i,k in enumerate(['tuft','flat','woven']):
 x=75+i*302;rr(d,(x,850,x+274,1300));rug(d,x+23,955,228,218,k)
pin(im,1)
im=pinbase();d=ImageDraw.Draw(im)
for i,k in enumerate(['knotted','tuft','flat','woven']):
 y=55+i*350;rr(d,(65,y,935,y+300));rug(d,145,y+32,710,245,k)
pin(im,2)
im=pinbase();d=ImageDraw.Draw(im);rr(d,(60,115,940,1375));rug(d,140,440,720,540);d.rectangle((140,955,860,1040),fill='#bfb2a0');d.rectangle((115,1040,885,1090),fill=WOOD)
for x in [285,500,715]:drop(d,x,285,44);arrow(d,(x,350),(x,1010),BLUE,12)
d.ellipse((300,970,700,1033),fill=BLUE);pin(im,3)
im=pinbase();d=ImageDraw.Draw(im)
for i,(_,k) in enumerate(steps):
 x=65+(i%2)*450;y=75+(i//2)*450;rr(d,(x,y,x+420,y+385));icon(d,x+210,y+180,k,2.2)
pin(im,4)
# social crops: fit without distortion on neutral canvas, preserve labels
for sub,keys,size in [('instagram/carousel',['hero','structure','moisture','construction','care','cost'],(1080,1350)),('instagram/stories',['hero','penetration','care'],(1080,1920)),('facebook',['households'],(1080,1350))]:
 p=C/sub;p.mkdir(parents=True,exist_ok=True)
 for i,k in enumerate(keys):
  im=Image.new('RGB',size,BG);a=ImageOps.contain(Image.open(U/f'{S}-{k}.webp').convert('RGB'),(size[0]-80,size[1]-260));im.paste(a,((size[0]-a.width)//2,(size[1]-a.height)//2-70));d=ImageDraw.Draw(im)
  if sub!='instagram/stories' or i!=2:text(d,(size[0]//2,100),'The Soft Nest Edit',35,anchor='mm')
  if sub=='instagram/stories' and i==2:text(d,(size[0]//2,size[1]-300),'Read the complete guide',36,b=True,anchor='mm')
  im.save(p/('post.jpg' if sub=='facebook' else f'{i+1:02}-{k}.jpg'),quality=94,subsampling=0)
# preview all 9 figures and pins (contact sheet only)
items=list(sorted(U.glob('*.webp')))+list(sorted((C/'pinterest').glob('*.jpg'))); out=Image.new('RGB',(1500,math.ceil(len(items)/3)*365),BG);d=ImageDraw.Draw(out)
for i,p in enumerate(items):
 a=ImageOps.contain(Image.open(p).convert('RGB'),(470,315));x=(i%3)*500;y=(i//3)*365;out.paste(a,(x+(500-a.width)//2,y+8));text(d,(x+250,y+345),p.stem.replace(S+'-',''),23,anchor='mm')
out.save(R.parent/'article05-visual-preview.jpg',quality=91)
