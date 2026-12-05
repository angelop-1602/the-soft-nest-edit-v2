from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
import math
R=Path(__file__).resolve().parents[3]; slug='christmas-decorating-using-what-you-own'; C=R/'campaign'/slug; U=R/'public/uploads'
cream='#f3eee2'; paper='#fbf8f0'; dark='#2f3c31'; olive='#768366'; pine='#405b43'; wood='#b58a60'; walnut='#806247'; red='#873d46'; gold='#b89b62'; gray='#746d61'; line='#d7ccbb'; pale='#e1e7d7'; white='#fffdf7'
fonts='/usr/share/fonts/truetype/dejavu/'
def f(n,b=False,serif=False): return ImageFont.truetype(fonts+('DejaVuSerif' if serif else 'DejaVuSans')+('-Bold' if b else '')+'.ttf',n)
def t(d,xy,s,n=26,c=dark,b=False,a='la',serif=False):d.text(xy,s,font=f(n,b,serif),fill=c,anchor=a)
def rr(d,b,rad=16,fill=paper,outline=None,w=2):d.rounded_rectangle(b,rad,fill=fill,outline=outline,width=w)
def box(d,b,fill,outline=None,w=2):d.rectangle(b,fill=fill,outline=outline,width=w)
def circ(d,x,y,r,fill,outline=None,w=2):d.ellipse((x-r,y-r,x+r,y+r),fill=fill,outline=outline,width=w)
def panel(title,sub):
 im=Image.new('RGB',(1600,1000),cream);d=ImageDraw.Draw(im);t(d,(70,48),title,48,b=True,serif=True);t(d,(72,122),sub,26,gray);d.line((70,177,1530,177),fill=line,width=3);t(d,(72,952),'THE SOFT NEST EDIT   /   ORIGINAL STYLING ILLUSTRATION',20,gray);return im,d
def save(im,name): im.convert('RGB').save(U/f'{slug}-{name}.webp','WEBP',quality=93,method=6)
def jpg(im,p):im.convert('RGB').save(p,'JPEG',quality=94,subsampling=0,optimize=True)
def ornament(col):
 im=Image.new('RGBA',(52,63));d=ImageDraw.Draw(im);circ(d,26,36,24,col,walnut);rr(d,(20,4,32,15),2,gold);d.arc((21,0,31,11),180,360,fill=walnut,width=2);d.arc((11,22,42,51),180,275,fill='#f1dfc0',width=2);return im
def book(col):
 im=Image.new('RGBA',(88,26));d=ImageDraw.Draw(im);rr(d,(0,1,87,25),4,col,walnut);box(d,(12,7,82,19),'#f7ecd7');d.line((13,13,78,13),fill=line,width=1);return im
def upright(col):
 im=Image.new('RGBA',(31,104));d=ImageDraw.Draw(im);rr(d,(0,0,30,103),4,col,walnut);d.line((6,9,24,9),fill=gold,width=2);d.line((6,94,24,94),fill=gold,width=2);return im
def vase():
 im=Image.new('RGBA',(114,170));d=ImageDraw.Draw(im);d.line((56,91,28,13),fill=pine,width=4);d.line((56,91,76,4),fill=pine,width=4);d.line((56,91,101,41),fill=pine,width=4)
 for x,y in [(24,22),(34,39),(49,53),(75,16),(71,34),(92,50),(84,65),(104,34)]:d.ellipse((x-10,y-6,x+10,y+6),fill=olive,outline=pine)
 d.polygon([(42,71),(72,71),(72,87),(94,113),(98,148),(84,168),(30,168),(16,148),(20,113),(42,87)],fill='#ded0b6',outline=walnut);d.ellipse((42,66,72,77),fill='#aa9779',outline=walnut);return im

def card():
 im=Image.new('RGBA',(104,110));d=ImageDraw.Draw(im);rr(d,(0,0,103,109),4,wood,walnut);box(d,(10,10,93,99),white);d.polygon([(52,20),(28,70),(76,70)],fill=pine);d.polygon([(52,40),(20,86),(84,86)],fill=olive);return im

def plate():
 im=Image.new('RGBA',(110,110));d=ImageDraw.Draw(im);circ(d,55,55,54,white,gray);circ(d,55,55,40,'#f4ede1',line);return im

def napkin():
 im=Image.new('RGBA',(65,90));d=ImageDraw.Draw(im);rr(d,(0,0,64,89),5,'#d9cbb1',gray);d.line((7,7,7,82),fill=white,width=3);return im

def bowl():
 im=Image.new('RGBA',(142,142));d=ImageDraw.Draw(im);circ(d,71,71,70,'#d9c8a9',walnut);circ(d,71,71,58,'#f5ead7',line);return im

def runner():
 im=Image.new('RGBA',(104,226));d=ImageDraw.Draw(im);box(d,(0,0,103,225),red,walnut);d.line((7,0,7,225),fill='#b56b6d',width=2);d.line((96,0,96,225),fill='#b56b6d',width=2);return im

def stamp(im,obj,x,y): im.paste(obj,(int(x),int(y)),obj)
# Controlled scenes: same sprites, same geometry, only positions differ. Native scene geometry 640 x 300.
console_items=[vase(),book('#7b896b'),book('#a99470'),ornament(red),ornament(gold),ornament(pine)]
console_positions=[[(255,67),(40,211),(455,211),(153,174),(365,174),(553,174)],[(110,67),(234,211),(243,185),(331,174),(56,174),(515,174)]]
def console(i):
 im=Image.new('RGB',(640,300),'#e9dfce');d=ImageDraw.Draw(im);box(d,(0,250,640,299),'#d1b18e');box(d,(30,237,610,252),wood,walnut);box(d,(48,252,62,299),walnut);box(d,(578,252,592,299),walnut)
 for obj,(x,y) in zip(console_items,console_positions[i]):stamp(im,obj,x,y)
 return im
shelf_items=[upright('#6e805b'),upright('#b1a082'),upright('#914951'),upright('#8e816e'),card(),vase().resize((74,110)),ornament(red),ornament(gold)]
shelf_positions=[[(33,24),(170,24),(368,24),(537,24),(66,157),(266,157),(284,65),(498,204)],[(34,24),(66,24),(98,24),(130,24),(417,18),(350,157),(207,65),(442,204)]]
def shelf(i):
 im=Image.new('RGB',(640,300),'#e9dfce');d=ImageDraw.Draw(im);box(d,(10,0,630,294),wood,walnut);box(d,(22,14,618,129),paper);box(d,(22,150,618,270),paper);box(d,(22,129,618,150),wood);box(d,(22,270,618,288),wood)
 for obj,(x,y) in zip(shelf_items,shelf_positions[i]):stamp(im,obj,x,y)
 return im
table_items=[runner().rotate(90,expand=True).resize((584,90)),plate(),plate(),napkin(),napkin(),bowl(),ornament(red).resize((40,48)),ornament(gold).resize((40,48)),ornament(pine).resize((40,48))]
table_positions=[[(28,105),(45,83),(485,86),(169,164),(390,44),(230,18),(382,165),(425,205),(235,207)],[(28,105),(60,95),(470,95),(82,105),(492,105),(248,79),(270,115),(315,115),(292,155)]]
def table(i):
 im=Image.new('RGB',(640,300),'#e9dfce');d=ImageDraw.Draw(im);rr(d,(12,12,628,288),25,wood,walnut,3)
 for y in [70,150,230]:d.line((25,y,615,y),fill='#ad8057',width=2)
 for obj,(x,y) in zip(table_items,table_positions[i]):stamp(im,obj,x,y)
 return im

def controlled(key,title,sub,fn,labels,desc):
 im,d=panel(title,sub)
 for i,x in enumerate((70,830)):
  t(d,(x,218),labels[i],32,b=True);im.paste(fn(i).resize((700,328),Image.Resampling.LANCZOS),(x,275));t(d,(x,640),desc[i][0],29,olive if i else gray,b=True);t(d,(x,685),desc[i][1],25,gray)
 rr(d,(70,785,1530,895),20,pale);t(d,(100,805),'Same inventory. Same surface. Same scale.',32,b=True);t(d,(100,850),'Only object positions change; this is a drawn comparison, not an actual makeover.',25,gray);save(im,key)
controlled('console','Make one object the focus','Living room console • one vase, two books and three ornaments',console,('Before: equally spaced','After: a main group and an echo'),(('Objects compete for attention','Each item is given a separate spot.'),('A stronger visual hierarchy','A gap separates the small accent.')))
controlled('shelf','Balance without matching sets','Bookshelf • four books, one framed card, one vase and two ornaments',shelf,('Before: scattered','After: connected groups'),(('Busy shelf rhythm','Similar gaps repeat across the shelf.'),('Asymmetrical balance','Repeat a color and preserve open space.')))
controlled('table','Clear a place for everyday meals','Conceptual overhead view • identical runner, plates, napkins, bowl and ornaments',table,('Before: scattered accents','After: grouped centerpiece'),(('Decor spreads across the table','Small objects occupy separate spots.'),('One removable bowl','Two place settings remain distinct.')))
# Inventory drawing
im,d=panel('Shop your home first','Gather suitable objects already available; no new purchases required.')
items=[('Stored ornaments',ornament(red),'Holiday box'),('Favorite books',book(olive),'Bookshelf'),('Ordinary bowl',bowl(),'Kitchen'),('Saved card',card(),'Memory box'),('Ceramic vessel',vase(),'Everyday shelf'),('Folded textile',napkin(),'Linen storage')]
for j,(name,obj,place) in enumerate(items):
 x=70+(j%3)*500;y=230+(j//3)*340;rr(d,(x,y,x+460,y+300),24,paper,line);scale=min(160/obj.width,135/obj.height);o=obj.resize((round(obj.width*scale),round(obj.height*scale)),Image.Resampling.LANCZOS);stamp(im,o,x+230-o.width/2,y+83-o.height/2+18);t(d,(x+230,y+188),name,30,b=True,a='ma');t(d,(x+230,y+235),place,24,gray,a='ma')
save(im,'inventory')
palettes=[('Warm neutral',['#eee5d5','#b9aa91','#7b805d','#9a7650','#b6a078']),('Traditional',['#f1e7d7','#31513d','#8b343b','#a48650','#75543e']),('Vintage',['#e7dcc9','#536478','#753f4d','#9d7953','#c1b4a2']),('Quiet winter',['#f5f1e8','#d1c5b1','#9aa594','#727f70','#8b7765'])]
im,d=panel('Find a palette in your belongings','Four possible color relationships — no required color ratios.')
for i,(name,cols) in enumerate(palettes):
 y=235+i*160;t(d,(80,y+28),name,34,b=True)
 for j,col in enumerate(cols):rr(d,(510+j*198,y,686+j*198,y+116),12,col,line)
save(im,'palettes')
im,d=panel('The 60-minute holiday edit','Suggested timing, not a tested completion time. Target additional spending: $0.')
steps=[('Inventory',10),('Choose direction',5),('Reset surfaces',10),('Compose',15),('Connect the room',10),('Review and refine',10)]
for i,(name,m) in enumerate(steps):
 y=220+i*110;circ(d,105,y+35,33,olive);t(d,(105,y+35),str(i+1),30,white,True,'mm');t(d,(164,y+19),name,31,b=True);rr(d,(670,y+16,1420,y+52),15,'#e2d9c9');rr(d,(670,y+16,670+750*m/15,y+52),15,olive);t(d,(1515,y+34),f'{m} min',26,a='rm')
save(im,'routine')
hero=Image.open(C/'source/hero-original.png').convert('RGB');save(hero,'hero')
# Four intentionally distinct, text-free 2:3 illustrated Pins. All composition canvases are native 1000 x 1500.
def pbase():return Image.new('RGB',(1000,1500),cream)
# Pin 1: inventory flat lay. Larger reusable sprites arranged in a tactile editorial composition.
im=pbase();d=ImageDraw.Draw(im);rr(d,(60,60,940,1440),36,'#e5d5bc',line);rr(d,(120,130,880,1370),30,'#bd9671',walnut,3)
for obj,x,y,scale in [(vase(),315,190,3.1),(bowl(),180,760,2.35),(ornament(red),250,825,1.9),(ornament(gold),405,860,1.7),(book(olive),505,780,3.3),(book('#a99470'),525,875,3.1),(card(),570,1040,2.0),(napkin(),200,1100,2.1)]:stamp(im,obj.resize((round(obj.width*scale),round(obj.height*scale)),Image.Resampling.LANCZOS),x,y)
jpg(im,C/'pinterest/pin-01.jpg')
# Pin 2: before/after console with arrow, no text.
im=pbase();d=ImageDraw.Draw(im);rr(d,(38,120,962,1380),26,paper,line);im.paste(console(0).resize((880,413),Image.Resampling.LANCZOS),(60,230));im.paste(console(1).resize((880,413),Image.Resampling.LANCZOS),(60,850));d.line((500,680,500,802),fill=olive,width=14);d.polygon([(470,777),(530,777),(500,820)],fill=olive);jpg(im,C/'pinterest/pin-02.jpg')
# Pin 3: four color palettes and material motifs, no words.
im=pbase();d=ImageDraw.Draw(im)
for i,(_,cols) in enumerate(palettes):
 y=80+i*350;rr(d,(65,y,935,y+300),28,paper,line)
 for j,col in enumerate(cols):rr(d,(102+j*160,y+48,242+j*160,y+245),14,col,line)
jpg(im,C/'pinterest/pin-03.jpg')
# Pin 4: original portrait tabletop diagram with centered runner, two place settings and ornaments in a bowl.
im=pbase();d=ImageDraw.Draw(im);rr(d,(75,65,925,1435),70,wood,walnut,4)
for y in range(175,1430,125):d.line((95,y,905,y),fill='#a77e56',width=3)
rr(d,(395,85,605,1415),5,red,walnut);d.line((410,95,410,1400),fill='#b56b6d',width=4);d.line((590,95,590,1400),fill='#b56b6d',width=4)
for x,y in [(500,340),(500,1160)]:
 circ(d,x,y,170,white,gray,3);circ(d,x,y,126,'#f2e8d6',line,3);rr(d,(x-60,y-90,x+60,y+90),8,'#d9cbb1',gray);d.line((x-45,y-75,x-45,y+75),fill=white,width=4)
circ(d,500,750,155,'#dcc9a8',walnut,3);circ(d,500,750,125,'#f4e7d1',line,3)
for x,y,col in [(455,714,red),(553,735,gold),(490,811,pine)]:circ(d,x,y,44,col,walnut,3);rr(d,(x-11,y-55,x+11,y-40),3,gold)
jpg(im,C/'pinterest/pin-04.jpg')
# Social exports: re-use approved article graphics and hero, letterbox to preserve all content (no enlargement of photographic hero).
def social_fit(img,size):
 out=Image.new('RGB',size,cream);w,h=size; scale=min((w-64)/img.width,(h-64)/img.height,1 if img is hero else 99);nw,nh=round(img.width*scale),round(img.height*scale);out.paste(img.resize((nw,nh),Image.Resampling.LANCZOS),((w-nw)//2,(h-nh)//2));return out
for i,key in enumerate(['hero','inventory','console','palettes','table','routine'],1):
 img=hero if key=='hero' else Image.open(U/f'{slug}-{key}.webp');jpg(social_fit(img,(1080,1350)),C/f'instagram/carousel/{i:02d}-{key}.jpg')
for i,key in enumerate(['pin-01','pin-02','pin-04'],1):
 img=Image.open(C/f'pinterest/{key}.jpg');jpg(social_fit(img,(1080,1920)),C/f'instagram/stories/{i:02d}-{key}.jpg')
jpg(social_fit(hero,(1080,1350)),C/'facebook/post.jpg')
# Contact sheet for review, not a publication image.
thumbs=[('HERO',U/f'{slug}-hero.webp')]+[(k.upper(),U/f'{slug}-{k}.webp') for k in ['inventory','console','shelf','palettes','table','routine']]+[(f'PIN {i}',C/f'pinterest/pin-{i:02d}.jpg') for i in range(1,5)]
preview=Image.new('RGB',(1500,1400),cream);d=ImageDraw.Draw(preview)
for i,(label,p) in enumerate(thumbs):
 x=20+(i%3)*500;y=15+(i//3)*345;t(d,(x+8,y+5),label,24,b=True);img=Image.open(p);img.thumbnail((476,302),Image.Resampling.LANCZOS);preview.paste(img,(x+(476-img.width)//2,y+38))
jpg(preview,R.parent/'article03-visual-preview.jpg')
print('Created seven WebP assets and fourteen JPEG social assets.')
