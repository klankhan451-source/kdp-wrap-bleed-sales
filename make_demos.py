import os, subprocess, asyncio, textwrap, io, requests
from PIL import Image, ImageDraw, ImageFont
import edge_tts
W,H=1280,720
import glob; _b=glob.glob('/usr/**/DejaVuSans-Bold.ttf',recursive=True); FB=_b[0] if _b else 'DejaVuSans-Bold.ttf'
_r=glob.glob('/usr/**/DejaVuSans.ttf',recursive=True); FR=_r[0] if _r else FB
def F(s,b=True):
 return ImageFont.truetype(FB if b else FR,s)
def wrap(d,t,f,mw):
 lines=[]
 for p in t.split('\n'):
  cur=''
  for w in p.split():
   x=(cur+' '+w).strip()
   if d.textlength(x,font=f)<=mw: cur=x
   else: lines.append(cur);cur=w
  if cur: lines.append(cur)
 return lines
def grad(c1,c2):
 im=Image.new('RGB',(W,H),c1);d=ImageDraw.Draw(im)
 for y in range(H):
  r=int(c1[0]+(c2[0]-c1[0])*y/H);g=int(c1[1]+(c2[1]-c1[1])*y/H);b=int(c1[2]+(c2[2]-c1[2])*y/H)
  d.line([(0,y),(W,y)],fill=(r,g,b))
 return im
def fetch(url):
 try:
  r=requests.get(url,timeout=20);r.raise_for_status();return Image.open(io.BytesIO(r.content)).convert('RGB')
 except Exception as e:
  print('img fail',url,e);return None
def cover(im,w,h):
 s=max(w/im.width,h/im.height);im=im.resize((int(im.width*s),int(im.height*s)))
 x=(im.width-w)//2;y=(im.height-h)//2;return im.crop((x,y,x+w,y+h))
K='https://klankhan451-source.github.io/kdp-wrap-bleed-sales/'
KDP_IMGS=[K+x for x in ['cover-sample.png','style-boldbig.jpg','style-kidspop.jpg','style-premium.jpg','style-rainbow.jpg','style-mystery.jpg','style-modernedu.jpg','style-cozy.jpg','style-retro.jpg','style-jewel.jpg']]
VIDEOS=[
 dict(name='kdp-wrap-bleed-studio-demo',voice='en-US-AriaNeural',title='KDP Wrap & Bleed Studio',url='klankhan451-source.github.io/kdp-wrap-bleed-sales',c1=(18,10,48),c2=(88,28,135),accent=(255,209,102),imgs=KDP_IMGS,scenes=[
 ('Print-ready KDP covers in minutes',['60 cover styles','Paperback - Hardcover - Kindle ebook','No designer needed'],'Welcome to Affiliate Launch Lab. In this five minute, no face demo, I will show you exactly what KDP Wrap and Bleed Studio is, how the tool works step by step, what you get as a buyer, the benefits, and how support works. If you publish on Amazon KDP, this can save you hours on every single book.',0),
 ('The cover problem',['Exact size changes with pages + paper','Wrong spine = KDP rejection','Title sliding off the spine'],'Here is the problem. Every paperback and hardcover needs a full wrap cover: back, spine and front, at one exact size. That size changes with your page count and paper type. Get the spine wrong by a hair and KDP rejects the file, or your printed book looks broken.',1),
 ('The landing page',['What it does, in plain English','Real cover examples','Price + guarantee up front'],'Start on the landing page, linked in the description. It explains the tool in plain English, shows real covers the studio makes, lists the features, answers common questions, and shows the price and guarantee up front. There are no surprises: you can see exactly what you are buying before you pay.',2),
 ('60 styles, all cover types',['Paperback full wrap','Hardcover full wrap','Kindle ebook front cover'],'The big update: there are now sixty professionally designed cover styles, and the studio works for all KDP cover types. Paperback full wrap, hardcover full wrap, and Kindle ebook front cover. Activity books, coloring books, puzzles, log books, journals, kids books and more, all in one studio.',3),
 ('Step 1: Pick type + style',['Choose paperback, hardcover or ebook','One click on Cover style','Pick from 60 styles'],'Step one of five easy steps: pick your cover type and style. Choose paperback, hardcover or Kindle ebook, then click the Cover style button and pick one of the sixty styles. Bold Big Title, Kids Pop, Premium Gold, Rainbow Burst, Mystery Noir, Cozy Cottage and dozens more are built in.',4),
 ('Step 2: Type your words',['Title, subtitle, author','Back-cover text + spine text','Your words, your book'],'Step two: type your words. Add your title, subtitle and author name for the front, your blurb for the back cover, and the spine text. Everything updates live as you type, so you can see the finished cover taking shape. No design software, and no design skills required.',5),
 ('Step 3: Set your book',['Trim size + page count + paper','Exact spine calculated instantly','Inches, mm and pixels'],'Step three: set your book. Choose the trim size, and for print add your page count and paper type. The exact spine width and full cover size are calculated instantly, in inches, millimetres and pixels, using Amazon KDP published specifications, including the eighty page spine text rule.',6),
 ('Step 4: Preview + polish',['Amazon search-size preview','Colors, lettering, badge, ribbon','Add your own picture'],'Step four: preview and polish. Check how the front cover looks at Amazon search size, because that tiny thumbnail is what sells the click. Then tweak the colors, lettering, badge and ribbon, and add your own picture if you like, until the cover really pops.',7),
 ('Step 5: Download + upload',['Print-ready PDF at 300 DPI','PNG + JPG included','Upload straight into KDP'],'Step five: download and upload. Export a print ready PDF at three hundred D P I for paperback or hardcover, with bleed and barcode space included, or download your Kindle ebook cover. PNG and JPG files are included too. Then upload straight into KDP. Done.',8),
 ('What you get',['The full studio in your browser','All 60 styles, all cover types','Free updates for this version'],'So what do you get as a buyer? The full studio, running in your browser on any computer, with all sixty styles for every cover type, the exact spine calculator, the Amazon size preview, and PDF, PNG and JPG downloads. Free updates for this version are included.',9),
 ('The benefits',['Minutes, not hours','No Canva or Photoshop needed','Exact KDP specs, every time'],'The benefits are simple. A cover in minutes, not hours. No Canva, no Photoshop, and no hiring a designer for every title. The size, spine, bleed and barcode space are calculated for you every time, so you avoid the most common KDP cover rejection reasons.',0),
 ('Who is it for?',['Activity, coloring + puzzle books','Log books, journals, workbooks','New and experienced publishers'],'Who is it for? Low content and medium content publishers making activity books, coloring books, puzzle books, log books, journals and workbooks. It works for beginners publishing a first book, and for experienced publishers who release many titles and need covers fast, at a consistent quality.',3),
 ('Price + guarantee',['One-time $17 launch price','Regular price $37','14-day money-back guarantee'],'The launch price is a one time seventeen dollars, instead of the regular thirty seven, through WarriorPlus with instant access. It is covered by a fourteen day money back guarantee: if it is not for you, email within fourteen days for a full refund. One license covers your own books.',1),
 ('Support + next step',['Email: klankhan451@gmail.com','Include your WarriorPlus sale ID','Link in the description'],'Support is by email at klankhan451 at gmail dot com. Include your WarriorPlus sale ID and a screenshot if something looks wrong, and you will get help. The link is in the description and the pinned comment. Thanks for watching Affiliate Launch Lab. Subscribe for more honest tool demos.',2)]),
 dict(name='pinterest-affiliate-cash-machine-demo',voice='en-US-GuyNeural',title='Pinterest Affiliate Cash Machine',url='klankhan451-source.github.io/pinterest-affiliate-cash-machine-sales',c1=(70,8,20),c2=(160,20,45),accent=(255,220,120),imgs=[],scenes=[
 ('A 90-day Pinterest plan, done for you',['One niche, one offer','Daily Pin + Reel + Idea plan','No face, no paid tools'],'Welcome to Affiliate Launch Lab. In this five minute, no face demo, I will show you Pinterest Affiliate Cash Machine: what the landing page promises, how the tool works step by step, exactly what you get, the benefits, and how support works. This is a ninety day plan studio for affiliate marketing on Pinterest.',None),
 ('The Pinterest problem',['Random pinning rarely works','Blank page every morning','No system, no clicks'],'Here is the problem most beginners hit. Random pinning rarely works. Every morning starts with a blank page: what niche, what pin, what title, what description? Without a system, most people quit before Pinterest ever sends them clicks. This tool turns that chaos into a daily mission.',None),
 ('The landing page',['Exactly what you get','How the 90 days work','Price + guarantee up front'],'Start on the landing page, linked in the description. It shows exactly what you get, how the ninety days are structured, honest expectations, the price, and the guarantee, all up front. Read it carefully: it does not promise income. It gives you a plan, a studio, and copy ready assets.',None),
 ('What you get',['90-day daily mission plan','Pin, Reel + Idea packs','Titles, prompts, checklists'],'What do you get as a buyer? A ninety day, day by day mission plan. Daily Pin, Reel and Idea packs. A title studio with sized pin images. Copy ready descriptions, board ideas, hashtags, keywords and first comments. A step by step setup guide, and a weekly numbers check.',None),
 ('Step 1: Unlock the studio',['Buy on WarriorPlus','Claim your personal licence','Runs in your browser'],'Step one: buy on WarriorPlus and claim your personal licence inside the studio. It runs entirely in your browser, on phone, tablet or computer. There is nothing to install, no paid tools required, and your plan and progress are saved on your own device, ready when you come back.',None),
 ('Step 2: Pick niche + offer',['12 ready-made categories','Add your topic + affiliate link','The whole plan rebuilds'],'Step two: pick your niche and offer. Choose from twelve ready made categories, like home organization, beauty, pets, recipes, fitness and finance. Add your topic and your affiliate link, and the entire ninety day plan rebuilds around your offer, with your keywords in every title and description.',None),
 ('Step 3: Follow the daily mission',['One clear mission per day','Pin pack + Reel pack + Idea pack','Tick it off, keep the streak'],'Step three: follow the daily mission. Each day gives you one clear mission, with a Pin pack, a Reel pack and an Idea pack, so you always know what to post. Tick off the day, keep your streak going, and let consistency do the heavy lifting over ninety days.',None),
 ('Step 4: Make the pin',['Title Studio headlines','Sized images: 1000x1500 + more','Search-ready descriptions'],'Step four: make the pin. The Title Studio gives you proven headline angles. Create sized images, including the classic one thousand by fifteen hundred pin, plus square and story sizes. Then copy a search ready description written around your keywords, so Pinterest understands exactly who to show it to.',None),
 ('Step 5: Post + copy the extras',['Boards, hashtags, keywords','First comment included','Free AI image prompts'],'Step five: post it, and copy the extras. You get board ideas, hashtags, keywords and a ready made first comment. There are also copy ready prompts for free AI image tools, so you can create fresh pin images without a camera, without showing your face, and without paid software.',None),
 ('The built-in guide',['Day 1 account + board setup','Pinterest SEO basics','A 15-minute daily routine'],'The built in guide walks you through day one account and board setup, Pinterest search basics, and a simple fifteen minute daily routine. It explains the why behind each step, in beginner friendly language, so you are not just copying tasks, you are learning a repeatable system.',None),
 ('Weekly numbers check',['Impressions, saves, clicks','See what is working','Remake winners, drop losers'],'Once a week, do the numbers check. Log impressions, saves, outbound clicks and earnings. The studio helps you see what is working, so you remake more of your winners and quietly drop the losers. That weekly feedback loop is where a plan becomes a real affiliate system.',None),
 ('The benefits',['Faceless + beginner friendly','No paid tools needed','Consistency without burnout'],'The benefits: completely faceless, beginner friendly, and no paid tools needed. You never wonder what to post. One niche, one offer, one daily mission, for ninety days. That focus and consistency is exactly what Pinterest rewards, and it fits around a job or family in minutes a day.',None),
 ('Price, guarantee + honesty',['One-time $17 launch price','7-day money-back guarantee','No income is promised'],'The launch price is a one time seventeen dollars, with a seven day money back guarantee. Be honest with yourself: no income is promised or guaranteed. Results depend on your niche, your offer and your consistency. Always disclose affiliate links, for example with the hashtag ad.',None),
 ('Support + next step',['Email: mdovkhan01@gmail.com','Include your WarriorPlus sale ID','Link in the description'],'Support is by email at mdovkhan01 at gmail dot com. Include your WarriorPlus sale ID, and describe where you are stuck. The link is in the description and the pinned comment. Thanks for watching Affiliate Launch Lab. Subscribe for more honest, no face tool demos every week.',None)])]
def slide(v,idx,total,scene,img):
 head,bullets,narr=scene[:3]
 im=grad(v['c1'],v['c2']);d=ImageDraw.Draw(im)
 d.rectangle([0,0,W,14],fill=v['accent'])
 d.text((60,42),v['title'].upper(),font=F(26),fill=v['accent'])
 y=92
 for ln in wrap(d,head,F(52),680):
  d.text((60,y),ln,font=F(52),fill=(255,255,255));y+=62
 y+=16
 for b in bullets:
  d.ellipse([62,y+12,80,y+30],fill=v['accent'])
  for ln in wrap(d,b,F(32,False),640):
   d.text((100,y),ln,font=F(32,False),fill=(240,240,255));y+=42
  y+=14
 if img:
  p=cover(img,400,430);im.paste(p,(820,92));d=ImageDraw.Draw(im);d.rectangle([820,92,1220,522],outline=v['accent'],width=5)
 else:
  d.rounded_rectangle([820,92,1220,522],radius=28,fill=(255,255,255))
  yy=150
  for ln in wrap(d,head,F(40),340):
   d.text((860,yy),ln,font=F(40),fill=v['c1']);yy+=50
  yy+=20
  for b in bullets:
   d.text((860,yy),'OK  '+b[:34],font=F(24),fill=(40,40,60));yy+=44
 d.rectangle([0,566,W,676],fill=(0,0,0))
 yy=578
 for ln in wrap(d,narr,F(25,False),1160)[:3]:
  d.text((60,yy),ln,font=F(25,False),fill=(255,255,220));yy+=32
 d.rectangle([0,700,int(W*(idx+1)/total),720],fill=v['accent'])
 d.text((60,678),v['url'],font=F(20),fill=(255,255,255))
 d.text((1120,678),str(idx+1)+'/'+str(total),font=F(20),fill=(255,255,255))
 return im
async def tts(text,voice,path):
 c=edge_tts.Communicate(text,voice,rate='-8%')
 await c.save(path)
def dur(p):
 r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True)
 return float(r.stdout.strip())
import sys; for v in [x for x in VIDEOS if len(sys.argv)<2 or sys.argv[1] in x['name']]:
 os.makedirs(v['name'],exist_ok=True)
 imgs=[fetch(u) for u in v['imgs']]
 parts=[]
 for i,sc in enumerate(v['scenes']):
  img=imgs[sc[3]] if len(sc)>3 and sc[3] is not None and imgs else None
  sp=v['name']+'/s%02d.png'%i;ap=v['name']+'/s%02d.mp3'%i;vp=v['name']+'/s%02d.mp4'%i
  slide(v,i,len(v['scenes']),sc,img).save(sp)
  asyncio.run(tts(sc[2],v['voice'],ap))
  d=dur(ap)+0.7
  subprocess.run(['ffmpeg','-y','-loop','1','-i',sp,'-i',ap,'-vf','fps=30,format=yuv420p','-af','apad=pad_dur=0.7','-c:v','libx264','-tune','stillimage','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-t',str(d),vp],check=True,capture_output=True)
  parts.append(vp);print(v['name'],i+1,'dur',round(d,1))
 open(v['name']+'/list.txt','w').write('\n'.join("file '%s'"%os.path.basename(p) for p in parts))
 out=v['name']+'.mp4'
 subprocess.run(['ffmpeg','-y','-f','concat','-safe','0','-i',v['name']+'/list.txt','-c','copy',out],check=True,capture_output=True)
 print('FINAL',out,round(dur(out),1),'seconds',os.path.getsize(out))
THUMBS=[('thumb-pinterest.jpg','PINTEREST','AFFILIATE PLAN','90 DAYS - NO FACE',(160,20,45),None),('thumb-kdp-cover.jpg','KDP COVER','IN MINUTES','60 STYLES - ALL TYPES',(88,28,135),K+'style-boldbig.jpg'),('thumb-reading.jpg','READING','WORKSHEETS','GRADES 1-6 READY',(20,90,160),None),('thumb-logbook.jpg','LOGBOOK','STUDIO','KDP INTERIORS FAST',(20,120,90),None),('thumb-printready.jpg','PRINT-READY','KDP TOOL','NO REJECTIONS',(30,30,90),None),('thumb-handwriting.jpg','HANDWRITING','WORKSHEETS','TRACE + PRACTICE',(180,90,20),None),('thumb-snapledger.jpg','SNAPLEDGER','AI ACCOUNTING','RECEIPTS TO BOOKS',(10,110,110),None),('thumb-kdp-wrap.jpg','KDP WRAP','60 STYLES','PAPERBACK + HARDCOVER',(60,20,120),K+'cover-sample.png')]
for fn,a,b,c,col,url in THUMBS:
 im=grad(col,(15,15,35));d=ImageDraw.Draw(im)
 if url:
  pic=fetch(url)
  if pic: im.paste(cover(pic,430,720),(850,0));d=ImageDraw.Draw(im)
 d.rectangle([0,0,1280,16],fill=(255,209,102))
 d.text((55,120),a,font=F(96),fill=(255,255,255))
 d.text((55,235),b,font=F(96),fill=(255,209,102))
 d.rounded_rectangle([55,390,760,490],radius=20,fill=(255,255,255))
 d.text((85,418),c,font=F(44),fill=(20,20,40))
 d.text((55,580),'Affiliate Launch Lab',font=F(40),fill=(255,255,255))
 im.save(fn,quality=90);print('THUMB',fn)
im=grad((40,10,90),(160,20,45)).resize((2048,1152)); d=ImageDraw.Draw(im); d.text((1024,500),'AFFILIATE LAUNCH LAB',font=F(118),fill=(255,255,255),anchor='mm'); d.text((1024,640),'KDP TOOLS | PINTEREST AFFILIATE | PRINTABLE DEMOS',font=F(52),fill=(255,209,102),anchor='mm'); im.save('channel-banner.jpg',quality=92); print('ALL DONE')
