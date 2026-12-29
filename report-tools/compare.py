"""Single-page comparison for the reports directory."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
base=Path('/tmp/report')
im=Image.new('RGB',(1824,1820),'white')
g=ImageDraw.Draw(im)
navy='#102630'
grey='#445c68'
fontpath='/usr/share/fonts/truetype/lato/Lato-'
def txt(x,y,s,size=26,c=navy,f='Regular',right=False):
    face=ImageFont.truetype(fontpath+f+'.ttf',size)
    g.text((x,y),s,fill=c,font=face,anchor='ra' if right else 'la')
def place(key,x,y,w,h,tone=None):
    a=Image.open(base/key).convert('RGB')
    a.thumbnail((w,h),Image.Resampling.LANCZOS)
    if tone:g.rectangle((x,y,x+w,y+h),fill=tone)
    im.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2))
g.rectangle((0,0,1824,131),fill=navy)
txt(55,30,'WCR–13',52,'white','Heavy')
txt(305,45,'Two carriers for ten ESP32-C5 DevKits',34,'#ccddde','Bold')
txt(1768,50,'PROTOTYPE REVIEW',25,'#a4c6ce','Heavy',True)
g.line((912,171,912,1656),fill='#dae3e5',width=2)
for p in [True,False]:
    col='#006d58' if p else '#2356a6'
    x=56 if p else 958
    tag='P1' if p else 'A4'
    txt(x,167,'P1   /   C5 Power' if p else 'A4   /   Full',48,col,'Heavy')
    txt(x+810,175,'CA$35.19' if p else 'CA$113.12',38,col,'Heavy',True)
    txt(x,238,'Regulated 5 V DC   ·   170 × 122 mm   ·   2 layers' if p else 'USB-C PD 15 V, 3 A   ·   202 × 160 mm   ·   4 layers',28,grey)
    g.line((x,299,x+810,299),fill=col,width=3)
    txt(x,325,'01     POPULATED EXAMPLE',23,col,'Heavy')
    place(tag+'-loaded.jpg',x,375,810,596)
    txt(x,991,'10 C5s  /  No USB data' if p else '10 C5s  /  2 XIAOs  /  1 upright SDR',28,navy,'Bold')
    txt(x,1070,'02     FRONT PCB',23,col,'Heavy')
    place(tag+'-front.png',x,1120,810,530)
g.rectangle((0,1690,1824,1820),fill='#edf3f4')
txt(56,1713,'Estimated price per fitted carrier in a batch of five. Includes modelled shipping and tax. Modules and power supply are extra.',25,navy,'Bold')
txt(56,1757,'Illustrative component models and colourized KiCad plots. Physical fit and operation still need testing.',24,grey)
im.save(base/'WCR-13-comparison.jpg',quality=92,subsampling=0,optimize=True)
