from pathlib import Path
import json, shutil, math, hashlib, csv
from PIL import Image, ImageDraw, ImageFont, ImageOps
import yaml
R=Path(__file__).resolve().parents[3]; S='how-to-choose-living-room-rug-size'; C=R/'campaign'/S; U=R/'public/uploads'; P=R/'src/content/posts'; D=R/'src/content/products'
for p in [C/'source',C/'pinterest',C/'instagram/carousel',C/'instagram/stories',C/'facebook',U,P,D]:p.mkdir(parents=True,exist_ok=True)
hero=Image.open(C/'source/hero-original.png').convert('RGB');hero.save(U/f'{S}-hero.webp',quality=93)
cream='#f8f4eb'; ink='#34382e'; olive='#8c9b7c'; dark='#4c6740'; tan='#e6d6bb'; wood='#ae8159'; red='#9e5d48'; muted='#65675c'; line='#b6ab98'
def font(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/lato/Lato-'+('Bold' if b else 'Regular')+'.ttf',n)
def canvas(w=1600,h=1000):return Image.new('RGB',(w,h),cream)
def txt(d,xy,s,n=34,b=False,fill=ink,anchor=None):d.text(xy,s,font=font(n,b),fill=fill,anchor=anchor)
def heading(im,title,sub):
 d=ImageDraw.Draw(im);txt(d,(70,52),title,52,True);txt(d,(70,122),sub,30,fill=muted);return d
def foot(im,s):
 d=ImageDraw.Draw(im); n=25
 while d.textlength(s,font=font(n))>1460: n-=1
 txt(d,(70,950),s,n,fill=muted)
def save(im,name):im.save(U/f'{S}-{name}.webp',quality=92)
# fixed plan inches; same coordinates for every comparison
furn=[(42,24,84,30,'sofa'),(38,110,30,30,'chair'),(100,110,30,30,'chair'),(63,72,42,20,'table')]
legs=[(49,31),(119,31),(49,47),(119,47),(45,117),(61,117),(45,133),(61,133),(107,117),(123,117),(107,133),(123,133)]
def plan(im,x,y,k,room=(168,180),rug=(84,82,120,96),furniture=furn,contacts=legs,path=36,labels=True):
 d=ImageDraw.Draw(im); W,H=room; cx,cy,rw,rh=rug; box=lambda a,b,c,e:(round(x+a*k),round(y+b*k),round(x+c*k),round(y+e*k));d.rectangle(box(0,0,W,H),fill=tan,outline=ink,width=max(2,round(k*.7)))
 for a in range(12,W,12):d.line([box(a,0,a,H)[:2],box(a,0,a,H)[2:]],fill='#d2c1a5',width=1)
 d.rectangle(box(cx-rw/2,cy-rh/2,cx+rw/2,cy+rh/2),fill=olive,outline=dark,width=max(2,round(k*.6)))
 d.rectangle(box(cx-rw/2+3,cy-rh/2+3,cx+rw/2-3,cy+rh/2-3),outline='#e6ead9',width=max(1,round(k*.3)))
 if path:
  for b in range(0,H,10):d.line([box(W-path,b,W-path,min(H,b+5))[:2],box(W-path,b,W-path,min(H,b+5))[2:]],fill=dark,width=max(2,round(k*.5)))
  d.line([box(W-path/2,H-12,W-path/2,12)[:2],box(W-path/2,H-12,W-path/2,12)[2:]],fill=dark,width=max(2,round(k*.45)))
  d.polygon([box(W-path/2,8,W-path/2,8)[:2],box(W-path/2-4,15,0,0)[:2],box(W-path/2+4,15,0,0)[:2]],fill=dark)
  if labels:txt(d,(x+(W-path/2)*k,y+(H-5)*k),f'{path} in',max(14,round(k*5)),True,anchor='ms')
 for a,b,w,h,kind in furniture:
  d.rounded_rectangle(box(a,b,a+w,b+h),radius=max(2,round(k*3)),fill=wood if kind=='table' else '#fffaf0',outline='#766e5f',width=max(1,round(k*.45)))
  if kind!='table':d.rounded_rectangle(box(a+5,b+5,a+w-5,b+h-5),radius=max(2,round(k*2)),fill='#e4dacb',outline=line,width=1)
  if kind=='sofa' and w>60:
   for q in [1,2]:d.line([box(a+w*q/3,b+5,0,0)[:2],box(a+w*q/3,b+h-5,0,0)[:2]],fill=line,width=1)
 inside=lambda p:abs(p[0]-cx)<=rw/2 and abs(p[1]-cy)<=rh/2
 for a,b in contacts:
  rr=max(4,round(k*1.7));xx,yy=box(a,b,0,0)[:2];d.ellipse((xx-rr,yy-rr,xx+rr,yy+rr),fill=dark if inside((a,b)) else red,outline='white',width=1)
 return sum(map(inside,contacts))
# 3 rug comparisons fixed room and fixed center
im=canvas();d=heading(im,'Same room. Three rug sizes.','14 × 15 ft room • identical furniture, scale and rug center');counts=[]
for j,(rw,rh,name) in enumerate([(84,60,'5 × 7 ft'),(120,96,'8 × 10 ft'),(144,108,'9 × 12 ft')]):
 x=75+j*510;y=248;k=2.45;cnt=plan(im,x,y,k,rug=(84,82,rw,rh));counts.append(cnt);txt(d,(x+206,195),name,40,True,anchor='mt');txt(d,(x+206,720),f'{cnt}/12 seating contacts',32,True,anchor='mt');txt(d,(x+206,775),['Coffee table only','Front feet on','All modeled feet on'][j],27,anchor='mt')
txt(d,(75,860),'Green = contact on rug     Terracotta = contact off rug     Dashed line = 36 in furniture-free strip',30);foot(im,'Illustrative contact points, not actual furniture specifications. Keep rug edges stable.');save(im,'comparison');assert counts==[0,6,12],counts
# width diagram
im=canvas();d=heading(im,'Measure width across the sofa','84 in sofa + 12 in at each end = 108 in starting width');plan(im,500,220,3.8,rug=(84,82,108,96),contacts=[],path=0);d.line((500+(84-54)*3.8,585,500+(84+54)*3.8,585),fill=ink,width=4);txt(d,(820,610),'108 in',32,True,anchor='mt');txt(d,(80,340),'84 in sofa',40,True);txt(d,(80,410),'12 in each end',30);txt(d,(80,500),'Depth is a\nseparate decision.',32);foot(im,'Example width only. Measure actual feet, chaise and surrounding furniture.');save(im,'measure')
# small / sectional / open plan at common scale 3 px/in
scenarios=[('small','Compact apartment','10 × 12 ft room • 6 × 9 ft rug', (120,144),(53,66,108,72),[(17,15,72,30,'sofa'),(37,63,36,20,'table'),(22,99,28,28,'chair')],0,'Check doorway swing; this example has no swinging door.'),('sectional','Size the whole sectional','15 × 16 ft room • 9 × 12 ft rug', (180,192),(78,90,144,108),[(12,18,120,36,'sofa'),(12,54,36,48,'chair'),(65,72,42,24,'table')],36,'Measure the chaise extension separately; preserve a route to the room.'),('open-plan','Define a seating zone','18 × 20 ft room • 8 × 10 ft living-zone rug',(216,240),(70,66,120,96),[(20,16,96,36,'sofa'),(50,70,42,20,'table'),(22,106,30,30,'chair'),(92,106,30,30,'chair'),(53,172,84,36,'table')],36,'Dining furniture is a separate zone; this is not a full accessibility assessment.')]
# compact example rug x -1 invalid fix center 60; route not modeled
scenarios[0]=('small','Compact apartment','10 × 12 ft room • 6 × 9 ft rug',(120,144),(60,66,108,72),scenarios[0][5],0,scenarios[0][7])
for name,title,sub,room,rug,ff,pa,note in scenarios:
 im=canvas();d=heading(im,title,sub);k=2.8;x=760-room[0]*k/2;y=190;plan(im,x,y,k,room,rug,ff,[],pa);txt(d,(80,355),'Measured\nexample',44,True);txt(d,(80,475),'Furniture\nfootprints\nshown to scale.',32);foot(im,note);save(im,name)
# nominal exact comparison same scale
im=canvas();d=heading(im,'Nominal size is not always actual size','Compare an exact 8 × 10 ft rectangle with a 7 ft 6 in × 9 ft 6 in rectangle.');k=4
for x,w,h,label,area in [(150,120,96,'Exact 8 × 10 ft','80 sq ft'),(880,114,90,'7 ft 6 in × 9 ft 6 in','71.25 sq ft')]:
 d.rectangle((x,280,x+w*k,280+h*k),fill=olive,outline=dark,width=4);txt(d,(x,210),label,38,True);txt(d,(x+w*k/2,280+h*k/2),area,40,True,anchor='mm');txt(d,(x,720),f'{w} × {h} in',32)
foot(im,'Difference: 8.75 sq ft (10.94%). Same scale; actual dimensions vary by product.');save(im,'nominal')
# clearance schematic with accurate vertical exaggeration, gap examples
im=canvas();d=heading(im,'Door gap versus rug + pad','Example cross-section • vertical dimensions enlarged for clarity');
for x,thick,pad,label in [(100,2,1,'1/8 in rug + 1/16 in pad'),(850,4,2,'1/4 in rug + 1/8 in pad')]:
 base=690;scale=32; gap=6*scale;d.rectangle((x,base,x+600,base+55),fill=wood);d.rectangle((x+200,base-pad*scale,x+590,base),fill='#b5aea2');d.rectangle((x+185,base-(pad+thick)*scale,x+605,base-pad*scale),fill=olive);d.rectangle((x+35,260,x+430,base-gap),fill='#e5d8c3',outline=ink,width=3);txt(d,(x,195),label,30,True);txt(d,(x+45,780), '3/16 in remains' if thick+pad==3 else 'Zero remaining gap',34,True,fill=dark if thick+pad==3 else red)
foot(im,'Both doors have a hypothetical 3/8 in gap. Test the entire swing; do not modify rated doors.');save(im,'clearance')
# checklist
im=canvas();d=heading(im,'Before you order','Measure first, compare actual dimensions, then check construction.');
for i,(a,b) in enumerate([('01','Measure usable floor, not just wall-to-wall size'),('02','Mark furniture feet and chaise footprint'),('03','Tape the actual rug outline; check walking routes'),('04','Check doors, edges, rug + pad thickness'),('05','Confirm backing, floor finish and cleaning method'),('06','Confirm selected size and return conditions')]):
 y=205+i*115;d.rounded_rectangle((75,y,160,y+82),radius=14,fill=olive);txt(d,(117,y+41),a,36,True,anchor='mm');txt(d,(200,y+40),b,36,anchor='lm')
foot(im,'Use floor-safe removable markers; do not leave tape or paper as a trip hazard.');save(im,'checklist')
# social compositions, no text for pins. portrait hero crop reused, others independently drawn
for i in range(1,5):
 im=canvas(1000,1500);d=ImageDraw.Draw(im)
 if i==1:
  photo=hero.copy();photo.thumbnail((1000,900));im.paste(photo,((1000-photo.width)//2,100));plan(im,264,760,2.8,rug=(84,82,120,96),labels=False);
 elif i==2:
  for j,(w,h) in enumerate([(84,60),(120,96),(144,108)]):plan(im,310,55+j*475,2.4,rug=(84,82,w,h),labels=False)
 elif i==3:
  a=scenarios[1];plan(im,80,220,4.6,a[3],a[4],a[5],[],a[6],False)
 else:
  # material cross-section drawing, no exact product claim
  for j,(rug,pad) in enumerate([(26,12),(50,32),(90,20)]):
   y=310+j*390;d.rounded_rectangle((105,y+100,900,y+180),18,fill=wood);d.rectangle((145,y+100-pad,860,y+100),fill='#b3aca3');d.rectangle((125,y+100-pad-rug,880,y+100-pad),fill=olive)
   for q in range(140,875,18):d.line((q,y+100-pad-rug,q+8,y+100-pad),fill='#dce3cf',width=3)
 im.save(C/f'pinterest/pin-{i:02}.jpg',quality=94)
# social variants: fit instead of cropping diagrams and keep legibility
for i,name in enumerate(['hero','comparison','measure','sectional','clearance','checklist'],1):
 src=Image.open(U/f'{S}-{name}.webp').convert('RGB');out=canvas(1080,1350);d=ImageDraw.Draw(out);txt(d,(55,55),'THE SOFT NEST EDIT',30,True);txt(d,(55,115),['Find the right rug','Compare three sizes','Measure the sofa','Plan the sectional','Check door clearance','Before you order'][i-1],46,True);src.thumbnail((1000,900));out.paste(src,((1080-src.width)//2,250+(850-src.height)//2));txt(d,(55,1260),'Read the measured guide',34,True);out.save(C/f'instagram/carousel/{i:02}-{name}.jpg',quality=94)
for i,name in enumerate(['hero','comparison','checklist'],1):
 src=Image.open(U/f'{S}-{name}.webp').convert('RGB');out=canvas(1080,1920);d=ImageDraw.Draw(out);txt(d,(65,145),['Find a rug that fits','Measure before ordering','Save the rug checklist'][i-1],48,True);src.thumbnail((1000,1200));out.paste(src,((1080-src.width)//2,430));txt(d,(65,1510),'Full guide in Journal',39,True);out.save(C/f'instagram/stories/{i:02}-{name}.jpg',quality=94)
out=canvas(1080,1350);d=ImageDraw.Draw(out);txt(d,(65,80),'Measure before you buy',48,True);h=hero.copy();h.thumbnail((1000,800));out.paste(h,((1080-h.width)//2,210));a=Image.open(U/f'{S}-comparison.webp');a.thumbnail((1000,500));out.paste(a,((1080-a.width)//2,810));out.save(C/'facebook/post.jpg',quality=94)
print('hero',hero.size,'counts',counts)
