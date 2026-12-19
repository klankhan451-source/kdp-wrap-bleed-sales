import os, subprocess, asyncio, glob
from PIL import Image, ImageDraw, ImageFont
import edge_tts
from playwright.sync_api import sync_playwright
W,H=1280,720
_b=glob.glob('/usr/**/DejaVuSans-Bold.ttf',recursive=True);FB=_b[0]
_r=glob.glob('/usr/**/DejaVuSans.ttf',recursive=True);FR=_r[0] if _r else FB
def F(s,b=True): return ImageFont.truetype(FB if b else FR,s)
def wrap(d,t,f,mw):
 lines=[];cur=''
 for w in t.split():
  x=(cur+' '+w).strip()
  if d.textlength(x,font=f)<=mw: cur=x
  else: lines.append(cur);cur=w
 if cur: lines.append(cur)
 return lines
def hide(page):
 page.evaluate("""()=>{document.querySelectorAll('*').forEach(e=>{const t=(e.innerText||'');const s=getComputedStyle(e);if((s.position==='fixed'||s.position==='sticky')&&(t.includes('Telegram')||t.includes('Licensed')||t.includes('Support')))e.style.display='none';if(e.children.length===0&&(t.includes('Licensed to')||t.trim()==='Support')){let p=e;for(let i=0;i<4&&p;i++){p.style.display='none';p=p.parentElement;}}});}""")
def shot(page,path,scroll=None,text=None):
 if text: page.evaluate("t=>{const e=[...document.querySelectorAll('h1,h2,h3,button,a,div,p')].find(x=>(x.innerText||'').includes(t));if(e)e.scrollIntoView({block:'center'});}",text)
 elif scroll is not None: page.evaluate("y=>window.scrollTo(0,y)",scroll)
 page.wait_for_timeout(900);hide(page);page.screenshot(path=path);print('SHOT',path)
def click_text(page,text):
 page.evaluate("t=>{const e=[...document.querySelectorAll('button,a,[role=button]')].find(x=>(x.innerText||'').trim().includes(t));if(e)e.click();}",text);page.wait_for_timeout(900)
def set_val(page,old,new):
 page.evaluate("""([o,n])=>{const e=[...document.querySelectorAll('input,textarea')].find(x=>(x.value||'').includes(o));if(e){e.focus();e.value=n;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}}""",[old,new]);page.wait_for_timeout(500)
def set_nth_input(page,idx,new):
 page.evaluate("""([i,n])=>{const e=document.querySelectorAll('input')[i];if(e){e.focus();e.value=n;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}}""",[idx,new]);page.wait_for_timeout(400)
def select_contains(page,text):
 page.evaluate("""t=>{for(const s of document.querySelectorAll('select')){const o=[...s.options].find(x=>x.text.includes(t));if(o){s.value=o.value;s.dispatchEvent(new Event('input',{bubbles:true}));s.dispatchEvent(new Event('change',{bubbles:true}));break;}}}""",text);page.wait_for_timeout(700)
def open_page(ctx,url):
 p=ctx.new_page();p.goto(url,wait_until='networkidle',timeout=60000);p.wait_for_timeout(1500);hide(p);return p
def kdp_scenes(ctx):
 os.makedirs('shots_kdp',exist_ok=True);S=[]
 land=open_page(ctx,'https://klankhan451-source.github.io/kdp-wrap-bleed-sales/')
 shot(land,'shots_kdp/00.png',0);S.append(('Welcome','shots_kdp/00.png',"Welcome to Affiliate Launch Lab. Today I am opening the KDP Wrap and Bleed Studio landing page first, then I will open the tool itself and make real covers in front of you, step by step, so you can see exactly how it works before you buy."))
 shot(land,'shots_kdp/01.png',text='Real covers');S.append(('Landing page benefits','shots_kdp/01.png',"Here on the landing page you can see the benefits: sixty cover styles, all KDP cover types including paperback, hardcover, Kindle ebook and audiobook, exact spine calculation, print ready PDF at three hundred D P I, and new professional category covers for Sudoku, coloring, kids, workbooks and puzzles."))
 shot(land,'shots_kdp/02.png',text='14-day');S.append(('Price and guarantee','shots_kdp/02.png',"The landing page also shows the price clearly: seventeen dollars one time instead of thirty seven, with a fourteen day money back guarantee and instant access through WarriorPlus. No monthly fees, no design software to buy, and one license covers your own books."))
 S.append(('How you get your licence','shots_kdp/02.png',"How do you get your licence? Buy through WarriorPlus, and your access and licence details are delivered to you after purchase. Open the studio, claim your licence once, and it stays licensed to you. I am not showing any password or code here, for security."));tool=open_page(ctx,os.environ['TOOL_KDP'])
 shot(tool,'shots_kdp/03.png',0);S.append(('Open the tool','shots_kdp/03.png',"Now I open the tool directly. This is the studio. On the left are your cover type, style, picture and words. In the middle is the live full wrap cover: back, spine and front. On the right, the exact cover size, spine width, and download buttons update automatically."))
 shot(tool,'shots_kdp/03b.png',1400);S.append(('Tool top to bottom','shots_kdp/03b.png',"Let me scroll the tool top to bottom: cover type and style at the top, your words and book settings in the middle, then preview, size panel and downloads below. Everything you need is on one screen."));shot(tool,'shots_kdp/03c.png',3000);S.append(('Tool bottom','shots_kdp/03c.png',"At the bottom you will find the Amazon thumbnail preview, download options and help. No hidden menus and no extra software. Now let us make some covers."));click_text(tool,'Hardcover wrap');shot(tool,'shots_kdp/04.png',0);S.append(('Step 1: cover type','shots_kdp/04.png',"Step one: pick your cover type. Watch me click Hardcover wrap. The cover and the size panel change instantly, because hardcover needs a different wrap and spine. Paperback, Kindle ebook and audiobook are one click away in the same studio, with the same sixty styles."))
 click_text(tool,'Paperback wrap');select_contains(tool,'Sudoku Pro');set_val(tool,'Word Search','Large Print Sudoku');set_val(tool,'Relaxing','300+ Puzzles from Easy to Expert');click_text(tool,'Make my cover');shot(tool,'shots_kdp/05.png',0);S.append(('Step 2: make a Sudoku cover','shots_kdp/05.png',"Step two: type your words and make the cover. I choose the Sudoku Pro style, type Large Print Sudoku, add the subtitle, and click Make my cover. There it is: a finished front, spine and back, with barcode space included, ready to check."))
 select_contains(tool,'Kids Fun Pop');set_val(tool,'Large Print Sudoku','Dot to Dot Fun');set_val(tool,'300+ Puzzles','100 Puzzles for Ages 4 to 8');select_contains(tool,'Dinosaur');click_text(tool,'Make my cover');shot(tool,'shots_kdp/06.png',0);S.append(('Make a kids cover','shots_kdp/06.png',"Now a completely different book in seconds. I switch to Kids Fun Pop, change the title to Dot to Dot Fun, pick the dinosaur picture, and make the cover again. Same studio, same exact sizing, but a bright kids cover that stands out in Amazon search."))
 select_contains(tool,'Mandala Zen');set_val(tool,'Dot to Dot Fun','Mandala Coloring Book');set_val(tool,'100 Puzzles','50 Relaxing Patterns for Adults');click_text(tool,'Make my cover');shot(tool,'shots_kdp/07.png',0);S.append(('Make a coloring cover','shots_kdp/07.png',"Next, a coloring book. Mandala Zen style, Mandala Coloring Book title, and the cover updates with an elegant jewel tone design. This is the benefit for low content publishers: activity, coloring, puzzle, journal and workbook covers, all from one simple screen."))
 select_contains(tool,'Christmas Gift');set_val(tool,'Mandala Coloring Book','Christmas Sudoku');set_val(tool,'50 Relaxing','Holiday Puzzles for the Whole Family');click_text(tool,'Make my cover');shot(tool,'shots_kdp/08.png',0);S.append(('Make a Christmas cover','shots_kdp/08.png',"One more: Christmas Gift style for a seasonal Sudoku book. Seasonal covers are where timing matters, and here you can create, check and download a new cover in minutes instead of waiting days for a designer or fighting with templates."))
 set_val(tool,'200','120');select_contains(tool,'6 x 9');click_text(tool,'Make my cover');shot(tool,'shots_kdp/09.png',text='YOUR COVER SIZE');S.append(('Step 3: exact spine','shots_kdp/09.png',"Step three: set your book. I change the page count to one hundred twenty and the trim size to six by nine. Look at the size panel: full cover size, spine width and page count are recalculated instantly from KDP specifications, including the eighty page spine text rule."))
 shot(tool,'shots_kdp/10.png',text='Download print PDF');S.append(('Step 4: download','shots_kdp/10.png',"Step four: preview the Amazon thumbnail, then download. Print ready PDF for paperback and hardcover, P N G and J P G included, all at three hundred D P I with bleed and barcode space. Upload that file straight into KDP and publish with confidence."))
 S.append(('Benefits and support','shots_kdp/02.png',"To recap the benefits: sixty styles, all cover types, exact spine math, and covers in minutes. Support is by email at klankhan451 at gmail dot com with your WarriorPlus sale ID. The link is in the description. Thanks for watching Affiliate Launch Lab, please subscribe."))
 return S
def pin_scenes(ctx):
 os.makedirs('shots_pin',exist_ok=True);S=[]
 land=open_page(ctx,'https://klankhan451-source.github.io/pinterest-affiliate-cash-machine-sales/')
 shot(land,'shots_pin/00.png',0);S.append(('Welcome','shots_pin/00.png',"Welcome to Affiliate Launch Lab. Today I am opening the Pinterest Affiliate Cash Machine landing page first, then I will open the tool itself and build a real pin in front of you, step by step, so you can see exactly what you get before you buy."))
 shot(land,'shots_pin/01.png',900);S.append(('Landing page benefits','shots_pin/01.png',"Here on the landing page are the benefits: a ninety day daily mission plan, Pin, Reel and Idea packs, a title studio, sized pin images, copy ready descriptions, boards, hashtags, keywords, first comments, free A I image prompts, and a weekly numbers check."))
 shot(land,'shots_pin/02.png',text='7-day');S.append(('Price and guarantee','shots_pin/02.png',"The price is shown clearly too: seventeen dollars one time, with a seven day money back guarantee. It runs in your browser on phone, tablet or computer, with nothing to install and no paid tools required to follow the plan."))
 S.append(('How you get your licence','shots_pin/02.png',"How do you get your licence? Buy through WarriorPlus, and your licence code is delivered to you after purchase. Open the studio, enter your code once to claim it, and it stays licensed to you on this device. I am not showing any password or code here, for security."));tool=open_page(ctx,os.environ['TOOL_PIN'])
 code=os.environ.get('PACM_CODE','')
 if code and 'licence' in tool.inner_text('body').lower()[:2000]:
  set_nth_input(tool,0,code);click_text(tool,'Unlock');click_text(tool,'Activate');click_text(tool,'Claim');tool.wait_for_timeout(1500)
 shot(tool,'shots_pin/03.png',0);S.append(('Open the tool','shots_pin/03.png',"Now I open the tool directly. This is the studio dashboard: your ninety day progress at the top, your setup, today's mission, the title studio, and your content packs below. Everything for one niche and one offer is organized on one screen."))
 shot(tool,'shots_pin/03b.png',1600);S.append(('Tool top to bottom','shots_pin/03b.png',"Let me scroll the tool top to bottom: progress and setup at the top, today's mission and Title Studio in the middle, then content packs, calendar, keyword bank and weekly numbers below."));shot(tool,'shots_pin/03c.png',3400);S.append(('Tool bottom','shots_pin/03c.png',"At the bottom are your boards, keywords, numbers check and help. One organized studio for the whole ninety days. Now let us build today's pin."));shot(tool,'shots_pin/04.png',text='Set up your cash machine');S.append(('Step 1: niche and offer','shots_pin/04.png',"Step one: set up your cash machine. Choose one of twelve categories, add your topic and your affiliate link, and click Generate plan. The whole ninety day plan rebuilds around your offer, with your keywords flowing into titles, descriptions and boards."))
 click_text(tool,'Generate plan');shot(tool,'shots_pin/05.png',text='Title Studio');S.append(('Step 2: Title Studio','shots_pin/05.png',"Step two: the Title Studio. Click Suggest titles and the studio writes proven headline angles for your topic: list posts, mistakes to avoid, beginner guides and more. You never stare at a blank page wondering what to pin today."))
 click_text(tool,'Suggest titles');shot(tool,'shots_pin/06.png',text='Title Studio');S.append(('Pick a title','shots_pin/06.png',"I pick a title that matches my offer. One click selects it, and now the studio is ready to build the complete post around it: pin image, description, hashtags, keywords and a first comment, all copy ready."))
 click_text(tool,'Generate full post');tool.wait_for_timeout(3500);shot(tool,'shots_pin/07.png',text='Pin image');S.append(('Step 3: make the pin','shots_pin/07.png',"Step three: click Generate full post and watch the pin appear. A sized one thousand by fifteen hundred pin image with your headline on it, ready to download. Click New image any time for a fresh design, or pick a photo from the gallery."))
 shot(tool,'shots_pin/08.png',text='Full post');S.append(('Copy-ready post','shots_pin/08.png',"Below the pin is the full post: search ready description, hashtags, keywords, board suggestion and a first comment. Copy, paste into Pinterest, add your affiliate link with a clear disclosure, and publish. That is the daily routine, in minutes."))
 shot(tool,'shots_pin/09.png',text="Today's mission");S.append(('Daily mission','shots_pin/09.png',"Each day gives you one clear mission with a Pin pack, a Reel pack and an Idea pack. Tick off the day, keep your streak, and let consistency compound over ninety days instead of random pinning and hoping for clicks."))
 shot(tool,'shots_pin/10.png',text='90-day calendar');S.append(('90-day calendar','shots_pin/10.png',"The ninety day calendar shows the whole journey at a glance: setup week, content weeks, optimization weeks and scaling weeks. You always know what today is for, and what is coming next in your affiliate plan."))
 shot(tool,'shots_pin/11.png',text='Weekly numbers');S.append(('Weekly numbers check','shots_pin/11.png',"Once a week, log impressions, saves, outbound clicks and earnings in the numbers check. See what is working, remake more of your winners, and drop the losers. That feedback loop turns a plan into a real affiliate system."))
 S.append(('Benefits and support','shots_pin/02.png',"To recap the benefits: one niche, one offer, one daily mission for ninety days, with titles, pins and posts done for you. No income is promised; results depend on effort and consistency. Support: mdovkhan01 at gmail dot com with your sale ID. Link in the description. Subscribe to Affiliate Launch Lab."))
 return S
async def tts(text,voice,path):
 await edge_tts.Communicate(text,voice,rate='-8%').save(path)
def dur(p):
 r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True);return float(r.stdout.strip())
def frame(img,label,narr,idx,total,path,accent):
 im=Image.open(img).convert('RGB').resize((W,H));ov=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov)
 d.rounded_rectangle([36,28,36+d.textlength(label,font=F(30))+44,92],radius=32,fill=(0,0,0,185))
 d.text((58,44),label,font=F(30),fill=accent)
 d.rectangle([0,566,W,700],fill=(0,0,0,205))
 yy=578
 for ln in wrap(d,narr,F(25,False),1160)[:3]: d.text((60,yy),ln,font=F(25,False),fill=(255,255,230));yy+=32
 d.rectangle([0,706,int(W*(idx+1)/total),720],fill=accent+(255,))
 im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB');im.save(path)
def build(name,voice,scenes,accent):
 os.makedirs(name,exist_ok=True);parts=[]
 for i,(label,img,narr) in enumerate(scenes):
  sp=name+'/s%02d.png'%i;ap=name+'/s%02d.mp3'%i;vp=name+'/s%02d.mp4'%i
  frame(img,label,narr,i,len(scenes),sp,accent);asyncio.run(tts(narr,voice,ap));d=dur(ap)+0.7;frames=int(d*30)
  vf="scale=2560:1440,zoompan=z='min(zoom+0.0007,1.07)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=%d:s=1280x720:fps=30,format=yuv420p"%frames
  subprocess.run(['ffmpeg','-y','-loop','1','-i',sp,'-i',ap,'-vf',vf,'-af','apad=pad_dur=0.7','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-t',str(d),vp],check=True,capture_output=True)
  parts.append(vp);print(name,i+1,round(d,1))
 open(name+'/list.txt','w').write('\n'.join("file '%s'"%os.path.basename(p) for p in parts))
 out=name+'.mp4';subprocess.run(['ffmpeg','-y','-f','concat','-safe','0','-i',name+'/list.txt','-c','copy',out],check=True,capture_output=True)
 print('FINAL',out,round(dur(out),1),os.path.getsize(out))
with sync_playwright() as pw:
 b=pw.chromium.launch();ctx=b.new_context(viewport={'width':1280,'height':720})
 ks=kdp_scenes(ctx);ps=pin_scenes(ctx);b.close()
build('kdp-wrap-bleed-studio-demo','en-US-AriaNeural',ks,(255,209,102))
build('pinterest-affiliate-cash-machine-demo','en-US-GuyNeural',ps,(255,220,120))
print('ALL DONE')
