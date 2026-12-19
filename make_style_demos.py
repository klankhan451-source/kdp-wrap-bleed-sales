import os, subprocess, asyncio, glob
from PIL import Image, ImageDraw, ImageFont
import edge_tts
W,H=1280,720
_b=glob.glob('/usr/**/DejaVuSans-Bold.ttf',recursive=True);FB=_b[0]
def frame(img,path):
 im=Image.open(img).convert('RGB').resize((W,H));ov=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov)
 cx,cy,r=1135,575,105
 d.ellipse([cx-r-7,cy-r-7,cx+r+7,cy+r+7],fill=(249,115,22,255))
 d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(30,41,59,255))
 d.ellipse([cx-38,cy-72,cx+38,cy+4],fill=(251,191,36,255))
 d.pieslice([cx-72,cy-8,cx+72,cy+118],180,360,fill=(14,165,233,255))
 d.text((cx,cy+62),'ABDUL',font=ImageFont.truetype(FB,25),fill=(255,255,255,255),anchor='mm')
 Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB').save(path)
async def tts(text,path):
 await edge_tts.Communicate(text,'en-US-GuyNeural',rate='+6%').save(path)
def dur(p):
 r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True);return float(r.stdout.strip())
def build(name,scenes):
 os.makedirs(name,exist_ok=True);parts=[]
 for i,(img,narr) in enumerate(scenes):
  sp=name+'/s%02d.png'%i;ap=name+'/s%02d.mp3'%i;vp=name+'/s%02d.mp4'%i
  frame(img,sp);asyncio.run(tts(narr,ap));d=dur(ap)+0.35;frames=int(d*30)
  vf="scale=2560:1440,zoompan=z='min(zoom+0.0009,1.09)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=%d:s=1280x720:fps=30,format=yuv420p"%frames
  subprocess.run(['ffmpeg','-y','-loop','1','-i',sp,'-i',ap,'-vf',vf,'-af','apad=pad_dur=0.35','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-t',str(d),vp],check=True,capture_output=True)
  parts.append(vp);print(name,i+1,round(d,1))
 open(name+'/list.txt','w').write('\n'.join("file '%s'"%os.path.basename(p) for p in parts))
 out=name+'.mp4';subprocess.run(['ffmpeg','-y','-f','concat','-safe','0','-i',name+'/list.txt','-c','copy',out],check=True,capture_output=True)
 print('FINAL',out,round(dur(out),1),os.path.getsize(out))
KDP=[
 ('shots_kdp/03.png',"Has KDP ever rejected your book cover? You upload your paperback and KDP tells you the spine is too wide, the bleed is wrong, or the back cover text sits outside the safe area. So you go back, guess the spine width again, and hope. For most self publishers, wrap cover math is a nightmare, and one wrong number can cost you days."),
 ('shots_kdp/00.png',"Welcome to Affiliate Launch Lab. This is KDP Wrap and Bleed Studio, and this is the landing page. Sixty cover styles, every cover type, paperback, hardcover, Kindle ebook and audiobook, with the price and guarantee shown clearly before you buy."),
 ('shots_kdp/02.png',"How do you get your licence? Buy through WarriorPlus, your access is delivered after purchase, you claim your licence once, and the studio is yours. I am not showing any password or code here, for security. Now watch how simple it is inside the tool."),
 ('shots_kdp/05.png',"I type in my book title, Large Print Sudoku. I choose my trim size, eight point five by eleven inches. I enter two hundred pages and pick white paper. The studio instantly works out the exact spine width and the full cover size, down to the fraction of an inch, including bleed, exactly the way KDP wants it. No spreadsheets, no guessing, no rejected uploads."),
 ('shots_kdp/06.png',"Now the fun part. The studio comes with sixty ready made cover styles based on the designs that sell best on KDP. Bold large print covers for seniors, bright activity covers for kids, elegant gift book designs, cozy coloring styles and more. Pick any style, change the colors, try a different picture, and press the big generate button."),
 ('shots_kdp/07.png',"There it is, your complete wrap cover. Front, spine and back, all designed and measured perfectly. Change the style and the whole book changes with it: Sudoku, kids activity, mandala coloring, Christmas, workbooks and journals, all from the same screen, top to bottom, with nothing hidden."),
 ('shots_kdp/10.png',"Then download your print ready PDF at the exact size KDP requires, plus P N G and J P G files, and check the Amazon thumbnail preview before you upload. One tool, one licence, every cover your books will ever need, for paperback, hardcover and Kindle."),
 ('shots_kdp/02.png',"KDP Wrap and Bleed Studio is just seventeen dollars one time on WarriorPlus, with a fourteen day money back guarantee. The link is in the description below. If you need help, support is at klankhan451 at gmail dot com with your sale ID. Stop fighting the spine math, and start publishing. This is Abdul.")]
PIN=[
 ('shots_pin/03.png',"Has Pinterest ever sent you zero clicks? You pin every day, you guess the title, you guess the image, and nothing happens. No saves, no outbound clicks, no sales. For most beginners, random pinning is a nightmare, and one wrong niche can cost you months."),
 ('shots_pin/00.png',"Welcome to Affiliate Launch Lab. This is Pinterest Affiliate Cash Machine, and this is the landing page. A ninety day daily plan, Pin, Reel and Idea packs, title studio, sized pin images and copy ready posts, with the price and guarantee shown clearly before you buy."),
 ('shots_pin/02.png',"How do you get your licence? Buy through WarriorPlus, your licence code is delivered after purchase, you enter it once to claim the studio, and it stays licensed to you. I am not showing any password or code here, for security. Now watch how simple it is inside the tool."),
 ('shots_pin/04.png',"I pick my category, type my topic, small apartment decor, add my affiliate offer, and press Generate plan. The studio instantly builds my ninety day plan around that one niche and one offer, with today's mission, boards, keywords and content packs, exactly the way Pinterest wants it. No spreadsheets, no guessing, no blank page."),
 ('shots_pin/06.png',"Now the fun part. The Title Studio suggests proven headlines for my topic. I pick one, press Generate full post, and watch: the pin image appears, sized one thousand by fifteen hundred, with my headline on it, ready to download and publish."),
 ('shots_pin/07.png',"There it is, your complete pin. Image, description, hashtags, keywords, board and first comment, all written and ready to copy. Change the image, try a different title, generate again. One studio, top to bottom, with the calendar and weekly numbers check built in."),
 ('shots_pin/10.png',"Then follow the daily mission for ninety days. Log your impressions, saves, clicks and earnings every week, remake your winners, and drop the losers. One tool, one licence, every pin your affiliate business will ever need. No income is promised, results depend on your consistency."),
 ('shots_pin/02.png',"Pinterest Affiliate Cash Machine is just seventeen dollars one time on WarriorPlus, with a seven day money back guarantee. The link is in the description below. If you need help, support is at mdovkhan01 at gmail dot com with your sale ID. Stop guessing, and start pinning with a plan. This is Abdul.")]
build('kdp-wrap-bleed-studio-demo',KDP)
build('pinterest-affiliate-cash-machine-demo',PIN)
print('ALL DONE')
