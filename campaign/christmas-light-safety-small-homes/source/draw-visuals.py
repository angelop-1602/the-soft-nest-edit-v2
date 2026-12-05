from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
import math, shutil, yaml, csv, json
R=Path(__file__).resolve().parents[3]; slug='christmas-light-safety-small-homes'; C=R/'campaign'/slug; U=R/'public/uploads'; S=C/'source'; S.mkdir(parents=True,exist_ok=True)
for p in ['pinterest','instagram/carousel','instagram/stories','facebook','product-references']:(C/p).mkdir(parents=True,exist_ok=True)
cream='#f5f0e6'; paper='#fffcf5'; olive='#667654'; dark='#29382d'; pale='#dce4d1'; wood='#b58b62'; red='#994e40'; amber='#c68e4d'; gray='#85796b'; line='#d5cbbb'; white='#ffffff'
fontdir='/usr/share/fonts/truetype/dejavu/'
def f(n,b=False,serif=False):return ImageFont.truetype(fontdir+('DejaVuSerif' if serif else 'DejaVuSans')+('-Bold' if b else '')+'.ttf',n)
def txt(d,xy,s,n=30,c=dark,b=False,anchor='la',serif=False):d.text(xy,s,font=f(n,b,serif),fill=c,anchor=anchor)
def rr(d,b,r=22,fill=paper,outline=None,width=3):d.rounded_rectangle(b,r,fill=fill,outline=outline,width=width)
def arrow(d,a,b,c=olive,w=7):
 d.line([a,b],fill=c,width=w); ang=math.atan2(b[1]-a[1],b[0]-a[0]); q=18;d.polygon([b,(b[0]-q*math.cos(ang-.48),b[1]-q*math.sin(ang-.48)),(b[0]-q*math.cos(ang+.48),b[1]-q*math.sin(ang+.48))],fill=c)
def canvas(title,sub):
 im=Image.new('RGB',(1600,1000),cream);d=ImageDraw.Draw(im);txt(d,(72,54),title,51,b=True,serif=True);txt(d,(74,126),sub,27,c=gray);d.line((72,182,1528,182),fill=line,width=3);txt(d,(74,947),'THE SOFT NEST EDIT  /  ORIGINAL EDUCATIONAL ILLUSTRATION',20,c=gray);return im,d
def save(im,key):im.save(U/f'{slug}-{key}.webp','WEBP',quality=92,method=6)
hero=Image.open(S/'hero-original.png').convert('RGB');save(hero,'hero')
# label
im,d=canvas('Read the actual product label','Fictional teaching example — not a real product or safety certification')
rr(d,(100,228,860,870),28,paper,olive,4);txt(d,(145,270),'EXAMPLE ONLY',43,b=True);d.line((145,342,810,342),fill=line,width=3)
rows=[('Input voltage','120 V AC'),('Input current','0.10 A'),('Real input power','6 W'),('Intended location','Indoor only'),('End-to-end connection','See exact model instructions')]
for i,(a,b) in enumerate(rows):
 y=380+i*92;txt(d,(145,y),a,27,c=gray);txt(d,(145,y+33),b,32,b=True);d.line((145,y+73,810,y+73),fill=line,width=2)
for y,head,body in [(315,'Match the supply','Check voltage and frequency.'),(468,'Read input ratings','Watts alone do not give AC current.'),(621,'Check the environment','Indoor does not mean outdoor.'),(774,'Follow the manual','No universal strand count.')]:
 arrow(d,(867,y+8),(960,y+8));txt(d,(980,y-26),head,31,b=True);txt(d,(980,y+16),body,25,c=gray)
save(im,'label')
# hierarchy
im,d=canvas('Every applicable limit matters','More sockets do not create more branch-circuit capacity.')
for i,(a,b) in enumerate([('Branch circuit','May supply other appliances and rooms'),('Wall receptacle','Condition, rating and appropriate protection'),('Optional cord or timer','Intended location and compatible load rating'),('Holiday light string','Exact model and connection instructions')]):
 y=230+i*160;rr(d,(240,y,1360,y+112),25,pale if i%2==0 else paper,olive,3);txt(d,(800,y+28),a,37,b=True,anchor='ma');txt(d,(800,y+76),b,27,c=gray,anchor='ma');
 if i<3:arrow(d,(800,y+114),(800,y+155))
save(im,'limits')
# energy
im,d=canvas('LED and incandescent energy','Assumed 3 strings × 6 hours per day × 30 days; not product ratings')
for y,val,label,power,col,cost in [(300,2.7,'LED example','5 W per string',olive,'$0.49'),(565,21.6,'Incandescent example','40 W per string',wood,'$3.89')]:
 txt(d,(120,y-65),label,37,b=True);txt(d,(120,y-18),power,27,c=gray);rr(d,(120,y+35,1400,y+118),18,'#e3dcd1');rr(d,(120,y+35,120+1280*val/21.6,y+118),18,col);txt(d,(1420,y+75),f'{val:g} kWh',30,b=True,anchor='rm');txt(d,(120,y+135),f'Estimated cost: {cost} at $0.18/kWh',28)
txt(d,(120,840),'87.5% less energy in this example; not a safety or brightness comparison.',30,b=True);save(im,'energy')
# room plan helper, use normalized coords, tree center x 275, y 67, outlet top wall at 235/60. rug interior, bad path through rug. 
def room(d,x,y,s,good=True,labels=True):
 def p(a,b):return (int(x+a*s),int(y+b*s))
 def box(a,b,c,e):return (*p(a,b),*p(c,e))
 d.rectangle(box(0,0,360,280),fill='#e8d8bf',outline=dark,width=max(3,int(4*s)))
 # open door opening bottom right, door swing omitted conceptual
 d.line([p(267,280),p(335,280)],fill=cream,width=max(7,int(8*s)))
 d.line([p(335,280),p(335,214)],fill=gray,width=max(2,int(3*s)))
 d.arc(box(269,214,401,346),180,270,fill=gray,width=max(2,int(2*s))) if False else None
 rr(d,box(10,65,83,225),int(9*s),paper,gray,max(2,int(2*s)))
 for yy in [75,125,175]:rr(d,box(25,yy,74,yy+45),int(5*s),'#e6dfd2',gray,max(1,int(s)))
 rr(d,box(102,110,248,255),int(5*s),'#f5eddb',line,max(2,int(2*s)))
 rr(d,box(135,144,216,210),int(16*s),wood,gray,max(2,int(2*s)))
 d.ellipse(box(248,18,320,90),fill=olive,outline=dark,width=max(2,int(2*s)))
 d.ellipse(box(260,30,308,78),fill='#82946b');d.ellipse(box(276,46,292,62),fill='#bfa676')
 # accessible outlet on top wall vs far left bottom
 out=p(240,7) if good else p(8,246)
 rr(d,(out[0]-int(8*s),out[1]-int(7*s),out[0]+int(8*s),out[1]+int(7*s)),int(2*s),paper,dark,max(1,int(s)))
 for off in [-3,3]:d.line([ (out[0]+int(off*s),out[1]-int(3*s)),(out[0]+int(off*s),out[1]+int(3*s))],fill=dark,width=max(1,int(s)))
 pts=[p(240,14),p(240,46),p(248,54)] if good else [p(12,246),p(170,236),p(228,151),p(284,86)]
 d.line(pts,fill=olive if good else red,width=max(5,int(5*s)),joint='curve')
 if labels:
  txt(d,p(180,271),'Rug',int(11*s),gray,anchor='ms');txt(d,p(285,102),'Tree',int(12*s),dark,b=True,anchor='ma')
 # status circle
 cx,cy=p(335,17);r=int(15*s);d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=olive if good else red)
 if good:d.line([(cx-r//2,cy),(cx-r//7,cy+r//3),(cx+r//2,cy-r//3)],fill=white,width=max(3,int(3*s)))
 else:d.line([(cx-r//3,cy-r//3),(cx+r//3,cy+r//3)],fill=white,width=max(3,int(3*s)));d.line([(cx-r//3,cy+r//3),(cx+r//3,cy-r//3)],fill=white,width=max(3,int(3*s)))
im,d=canvas('Choose the location before the cord','Conceptual top views • inspect your actual room and equipment')
for x,g in [(100,True),(830,False)]:
 txt(d,(x,240),'Prefer a short visible route' if g else 'Reject a route across the rug',31,c=olive if g else red,b=True);room(d,x,315,1.82,g);txt(d,(x,862),'Nearby accessible outlet' if g else 'Cord crosses the living area',26,c=gray)
save(im,'routing')
# heat
im,d=canvas('Localized heating can occur','Conceptual comparison at the same assumed current (1 A)')
for y,g in [(260,True),(590,False)]:
 rr(d,(105,y,1495,y+260),24,pale if g else '#f1ddd2');txt(d,(150,y+25),'Sound contact' if g else 'Deteriorated contact',36,b=True,c=olive if g else red)
 rr(d,(180,y+112,645,y+160),18,olive);rr(d,(955,y+112,1420,y+160),18,olive)
 if not g:
  for rad,col in [(96,'#eac8a0'),(67,'#e8aa7f'),(38,'#d9895d')]:d.ellipse((800-rad,y+136-rad,800+rad,y+136+rad),fill=col)
 d.line([(645,y+136),(785,y+136),(800,y+136 if g else y+128),(817,y+136),(955,y+136)],fill=wood,width=15)
 txt(d,(150,y+205),'0.1 Ω → 0.1 W heat (illustrative)' if g else '2 Ω → 2 W heat (illustrative)',31,b=True)
save(im,'heat')
# inspection
im,d=canvas('Inspect before switching on','Unplug first • stop using damaged equipment • seek qualified help for outlet faults')
for i,(a,b) in enumerate([('Damaged insulation','Exposed conductor'),('Discolored plug','Possible overheating'),('Crushed cord','Possible insulation damage')]):
 x=90+i*495;rr(d,(x,240,x+435,855),28,paper,line,3);txt(d,(x+217,286),a,31,b=True,anchor='ma');txt(d,(x+217,333),b,24,c=gray,anchor='ma')
 if i==0:
  d.line((x+55,540,x+380,540),fill=olive,width=36);d.rectangle((x+170,510,x+265,570),fill=paper);d.line((x+170,535,x+265,535),fill=wood,width=8);d.line((x+170,550,x+265,550),fill=wood,width=8)
 elif i==1:
  rr(d,(x+110,455,x+295,645),25,'#433e36');d.rectangle((x+295,483,x+365,512),fill=wood);d.rectangle((x+295,586,x+365,615),fill=wood);d.ellipse((x+245,465,x+310,530),fill=red);d.line((x+55,550,x+110,550),fill=olive,width=25)
 else:
  d.line((x+50,565,x+385,565),fill=olive,width=32);rr(d,(x+145,414,x+285,561),12,wood);d.rectangle((x+145,552,x+285,577),fill='#4f5c41')
 txt(d,(x+217,735),'STOP USING',31,b=True,c=red,anchor='ma');txt(d,(x+217,785),'Do not improvise repairs.',22,c=gray,anchor='ma')
save(im,'inspection')
# Four distinct text-free native 1000x1500 vector pins, no photo crops.
def pinbase():
 im=Image.new('RGB',(1000,1500),cream);d=ImageDraw.Draw(im);rr(d,(50,50,950,1450),46,paper,line,3);return im,d
def jpg(im,p):im.convert('RGB').save(p,'JPEG',quality=94,subsampling=0,optimize=True)
def tree(d,x,y,s):
 d.rectangle((x-20*s,y+370*s,x+20*s,y+445*s),fill=wood)
 for a,b,c in [(0,100,110),(80,220,170),(170,335,235),(265,410,280)]:d.polygon([(x,y+a*s),(x-c*s,y+b*s),(x+c*s,y+b*s)],fill=olive if a%2==0 else '#718260',outline=dark)
 for k in range(25):
  yy=y+(75+(k*47)%320)*s;xx=x+math.sin(k*2.3)*(yy-y)*.58;rad=7*s;d.ellipse((xx-rad,yy-rad,xx+rad,yy+rad),fill='#f4d995')
# 1 tree vignette with clear walkway visually
im,d=pinbase();d.rectangle((85,85,915,1040),fill='#e9ddc8');d.rectangle((85,1040,915,1415),fill='#c9a17c');rr(d,(120,215,435,675),18,'#586b6b',wood,12);d.line((278,225,278,665),fill=cream,width=10);d.line((130,440,425,440),fill=cream,width=10);rr(d,(120,820,520,1125),38,'#e9dfd0',gray,4);rr(d,(140,840,495,1000),28,paper);rr(d,(145,870,260,970),16,olive);rr(d,(283,875,400,970),16,cream,line,3);tree(d,700,500,.77);rr(d,(545,845,855,1000),30,wood);d.ellipse((290,1170,580,1300),fill='#aa845e',outline=gray,width=4);d.rectangle((405,1285,430,1360),fill=wood);jpg(im,C/'pinterest/pin-01.jpg')
# 2 light bulb types, no labels, relative visual energy depiction omitted to avoid ambiguity
im,d=pinbase()
for yy,g in [(120,True),(760,False)]:
 rr(d,(110,yy,890,yy+570),35,pale if g else '#eedec8');cx=500
 # stylized bulb silhouette
 for rad,col in [(185,'#e9dfba'),(145,'#f4e6b6')]:d.ellipse((cx-rad,yy+250-rad,cx+rad,yy+250+rad),fill=col)
 if g:
  rr(d,(cx-78,yy+100,cx+78,yy+315),70,'#fcf8dd',olive,5);d.line((cx-50,yy+285,cx+50,yy+285),fill=wood,width=10);d.rectangle((cx-24,yy+250,cx+24,yy+285),fill=amber)
 else:
  d.ellipse((cx-92,yy+90,cx+92,yy+330),fill='#fff1bd',outline=amber,width=6);d.line((cx-35,yy+293,cx-35,yy+214,cx-12,yy+195,cx+12,yy+225,cx+35,yy+205,cx+35,yy+293),fill=amber,width=7)
 rr(d,(cx-70,yy+310,cx+70,yy+435),20,olive);d.line((cx,yy+435,cx,yy+510),fill=olive,width=16)
jpg(im,C/'pinterest/pin-02.jpg')
# 3 route contrast
im,d=pinbase();room(d,104,112,2.20,True,False);room(d,104,778,2.20,False,False);jpg(im,C/'pinterest/pin-03.jpg')
# 4 battery pillar decorative still life vector no simulated flame touching greenery
im,d=pinbase();d.rectangle((90,90,910,1000),fill='#e9dec9');d.rectangle((90,1000,910,1410),fill=wood);d.ellipse((170,970,830,1235),fill='#9e7751',outline=dark,width=4);d.ellipse((200,970,800,1198),fill='#c4a079');
for cx,h in [(375,370),(610,240)]:
 y=1060-h;rr(d,(cx-95,y,cx+95,1060),25,'#f7edd5',gray,3);d.ellipse((cx-95,y-20,cx+95,y+32),fill='#fff3d2',outline=gray,width=3);d.ellipse((cx-12,y-22,cx+12,y+8),fill=amber);d.ellipse((cx-20,y-35,cx+20,y+10),outline='#e8cc89',width=3)
# battery compartment icon inset, no real product details
rr(d,(330,215,670,430),26,paper,line,4);rr(d,(385,270,615,375),12,olive);d.rectangle((615,300,633,345),fill=olive);d.rectangle((410,292,588,353),fill='#c6d1b6');jpg(im,C/'pinterest/pin-04.jpg')
# social images with readable titles, each derived from a relevant original visual
figs=['label','limits','energy','routing','inspection'];heads=['Read the label','Respect every limit','Estimate energy, not safety','Plan your cord route','Inspect and switch off']
def slide(title,sub,img=None,sz=(1080,1350)):
 w,h=sz;im=Image.new('RGB',sz,cream);d=ImageDraw.Draw(im);txt(d,(65,62),'THE SOFT NEST EDIT',24,c=olive,b=True);d.line((65,106,w-65,106),fill=line,width=3)
 # wrap based on measured width
 def wrap(text,size,b=False):
  ls=[];cur='';font=f(size,b,True if b else False)
  for word in text.split():
   q=(cur+' '+word).strip()
   if d.textlength(q,font=font)>w-130:ls.append(cur);cur=word
   else:cur=q
  if cur:ls.append(cur)
  return ls
 y=150
 for l in wrap(title,56,True):txt(d,(65,y),l,56,b=True,serif=True);y+=70
 for l in wrap(sub,29):txt(d,(65,y+10),l,29,c=gray);y+=39
 if img:
  box=(w-130,h-y-135); pic=ImageOps.contain(img,box,Image.Resampling.LANCZOS);im.paste(pic,((w-pic.width)//2,y+50))
 txt(d,(65,h-75),'Read the full guide in our Journal.',25,c=olive,b=True);return im
jpg(slide('Christmas lighting for small homes','A practical guide to labels, cords and everyday safety.',hero),C/'instagram/carousel/01-cover.jpg')
for i,(key,head) in enumerate(zip(figs,heads),2):jpg(slide(head,'Original illustrative example. See the article for context.',Image.open(U/f'{slug}-{key}.webp')),C/f'instagram/carousel/{i:02d}-{key}.jpg')
for i,(title,sub,key) in enumerate([('Start with a plan','Choose a nearby accessible outlet.','routing'),('Compare electricity use','Use actual watts and operating hours.','energy'),('Turn off before sleep','Read the full safety guide before decorating.','inspection')],1):jpg(slide(title,sub,Image.open(U/f'{slug}-{key}.webp'),(1080,1920)),C/f'instagram/stories/{i:02d}-{key}.jpg')
jpg(ImageOps.fit(hero,(1200,630),Image.Resampling.LANCZOS),C/'facebook/post.jpg')
# Individual category concept images: do not use as exact branded product images
for num,key in [(2,'ge-staybright-warm-white-led-mini-lights'),(4,'homekaren-battery-operated-christmas-wreath')]:
 if num==2: im=Image.open(C/'pinterest/pin-02.jpg'); # do not represent exact LED, separate graphic below
 im,d=pinbase()
 if num==2:
  for i in range(6):
   cx=190+(i%3)*310;cy=360+(i//3)*620;rr(d,(cx-45,cy-140,cx+45,cy+35),42,'#fff1c3',olive,4);rr(d,(cx-40,cy+25,cx+40,cy+115),18,olive);d.line((cx,cy+115,cx,cy+240),fill=olive,width=14)
 else:
  for a in range(0,360,9):
   x=500+270*math.cos(math.radians(a));y=720+270*math.sin(math.radians(a));d.ellipse((x-85,y-65,x+85,y+65),fill=olive if a%18==0 else '#7e8c69')
  for a in range(0,360,36):
   x=500+270*math.cos(math.radians(a));y=720+270*math.sin(math.radians(a));d.ellipse((x-12,y-12,x+12,y+12),fill='#f9dc92')
 jpg(im,C/f'product-references/{key}-concept.jpg')
im,d=pinbase();rr(d,(260,330,740,1150),52,paper,gray,6);d.ellipse((320,410,680,770),fill='#dedbd2',outline=dark,width=6)
for a in range(0,360,15):
 ang=math.radians(a);d.line((500+145*math.cos(ang),590+145*math.sin(ang),500+168*math.cos(ang),590+168*math.sin(ang)),fill=gray,width=5)
d.line((500,590,585,520),fill=dark,width=8);rr(d,(360,840,640,1040),25,'#e3dfd5',gray,5)
# intentionally generic symbolic timer, no actual receptacle geometry or ratings
jpg(im,C/'product-references/ultrapro-grounded-mechanical-timer-concept.jpg')
# copy source
# Source file already lives here.
# preview montage
imgs=[U/f'{slug}-hero.webp']+[U/f'{slug}-{k}.webp' for k in ['label','limits','energy','routing','heat','inspection']]+list(sorted((C/'pinterest').glob('*.jpg')))
prev=Image.new('RGB',(1200,1080),cream);dd=ImageDraw.Draw(prev)
for i,p in enumerate(imgs):
 pic=ImageOps.contain(Image.open(p),(375,240));x=15+(i%3)*400;y=12+(i//3)*265;prev.paste(pic,(x+(375-pic.width)//2,y));txt(dd,(x+5,y+242),p.stem.replace(slug+'-',''),17,c=dark)
jpg(prev,S/'visual-preview.jpg')
