"""Print and screen layouts for the two visual reviews. Run after planes and Blender."""
from reportlab import rl_config
rl_config.useA85=0
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
from io import BytesIO
import subprocess, math, sys, csv
OUT=Path('/tmp/report')
CACHE=Path('/tmp/render')
BASE='https://github.com/n30nex/WCR-13'
REV='13e513dddd1d51447c1ed33db0ff0503085dfb38'
TREE=BASE+'/tree/'+REV
BLOB=BASE+'/blob/'+REV+'/'
CHECK=BASE+'/actions/runs/52427282036'
for style,fn in [('R','Regular'),('B','Bold'),('X','Heavy')]:
    pdfmetrics.registerFont(TTFont(style,'/usr/share/fonts/truetype/lato/Lato-'+fn+'.ttf'))
pdfmetrics.registerFont(TTFont('M','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'))
W,H=960,694
DARK='#102630'
BODY='#2d4752'
SUB='#536872'
DIM='#6a7b80'
BORDER='#cfdbdb'
PALE='#eef3f3'
WHITE='#ffffff'
AMBER='#8f490e'
def box(x,y,w,h,col):
    c.setFillColor(HexColor(col))
    c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def bar(x,y,w,col=BORDER,t=.8):box(x,y,w,t,col)
def tw(s,size,font):return pdfmetrics.stringWidth(s,font,size)
def txt(x,y,s,size=14,font='R',col=DARK,align='L',limit=None):
    width=tw(s,size,font)
    if limit and width>limit+.5:
        print('PDF text adjusted',s,width,limit)
        size*=limit/width
        width=tw(s,size,font)
    if align=='R':x-=width
    if align=='C':x-=width/2
    if x<0 or x+width>W+.2:raise ValueError((x,y,s))
    c.setFont(font,size)
    c.setFillColor(HexColor(col))
    c.drawString(x,H-y,s)
    return x+width
def par(x,y,w,s,size=14,lead=20,col=BODY,font='R',maxlines=0):
    lines=[]
    for sentence in s.split('\n'):
        line=''
        for word in sentence.split():
            plus=(line+' '+word).strip()
            if line and tw(plus,size,font)>w:
                lines.append(line)
                line=word
            else:line=plus
        lines.append(line)
    if maxlines and len(lines)>maxlines:
        print('PDF check wrap',tag,pageno,s,len(lines),maxlines,flush=True)
    for line in lines:
        txt(x,y,line,size,font,col,limit=w)
        y+=lead
    return y
def micro(x,y,s,ink=None,align='L'):
    txt(x,y,s,10,'M',ink or accent,align)
def link(x,y,s,url,right=False):
    t=tw(s,11.5,'B')
    if right:x-=t
    txt(x,y,s,11.5,'B',accent)
    bar(x,y+3,t,accent,.6)
    c.linkURL(url,(x,H-y-5,x+t,H-y+13),relative=0,thickness=0)
    return x+t
def pic(key,x,y,w,h,bg=None):
    path=OUT/(tag+'-'+key+('.jpg' if key in ['fitted','loaded'] else '.png'))
    with Image.open(path) as m:
        iw,ih=m.size
    size=min(w/iw,h/ih)
    a,b=iw*size,ih*size
    if bg:box(x,y,w,h,bg)
    c.drawImage(str(path),x+(w-a)/2,H-y-h+(h-b)/2,a,b,mask='auto')
def header(n,sect,title,deck):
    global pageno
    pageno=n
    c.setPageCompression(1)
    c.bookmarkPage(sect)
    c.addOutlineEntry(title,sect)
    box(0,0,W,H,WHITE)
    box(0,0,W,5,accent)
    box(38,24,12,12,accent)
    txt(59,35,'WCR–13',14,'X')
    txt(134,35,'/',13,'R',DIM)
    micro(151,34,variant.upper())
    micro(922,34,sect.upper(),SUB,'R')
    txt(38,92,title,39,'X',DARK,limit=875)
    txt(39,121,deck,15,'R',SUB,limit=884)
    bar(38,645,884)
    link(38,667,'Design files',srcurl)
    link(131,667,'KiCad checks',CHECK)
    link(233,667,'Cost model',BLOB+'COST.md')
    micro(500,667,'28 DEC 2026    /    REV 13e513d',DIM,'C')
    micro(922,667,'PROTOTYPE     /     0%d  OF  05'%n,accent,'R')
def info(x,y,w,head,body,maxl=3):
    txt(x,y,head,16,'X',DARK,limit=w)
    return par(x,y+22,w,body,13.35,18,BODY,maxlines=maxl)
def number(x,y,idx,name,body):
    txt(x,y,'%02d'%idx,11,'M',accent)
    info(x+31,y,241,name,body,4)
def render():
    header(1,'01   /   Fitted carrier', 'C5 Power P1' if p else 'WCR–13 A4 Full',
           'Ten power-only sockets on a two-layer board with a single regulated DC input.' if p else
           'Ten C5 power sockets, two XIAO interfaces and an upright USB receiver port on one carrier.')
    pic('fitted',38,149,558,410)
    micro(38,579,'FIG. 01    /    FITTED ASSEMBLY')
    par(38,601,554,'The factory-fitted option includes the socket strips. Plug-in boards and the external supply are separate purchases.' if p else 'The fitted assembly includes all 24 socket strips. The ten C5s, both mesh stacks, receiver and supply are owner-supplied.',13,17,SUB,maxlines=2)
    x=625
    bar(x,149,297,accent,2.1)
    micro(x,176,'FIVE-BOARD ESTIMATE   /   EACH')
    txt(x,228,'CA$35.19' if p else 'CA$113.12',43,'X',accent)
    txt(x,252,'With modelled shipping and tax',13,'R',SUB)
    arr=[('Board size','170 × 122 mm' if p else '202 × 160 mm'),('Construction',('2' if p else '4')+' layers, 1.6 mm'),('Power input','Regulated 5 V DC' if p else 'USB-C PD, 15 V / 3 A'),('Fitted parts','31' if p else '202'),('Socket contacts','320' if p else '348')]
    for j,(k,v) in enumerate(arr):
        y=276+j*36
        bar(x,y,297)
        txt(x,y+23,k,13.4,'R',SUB)
        txt(922,y+23,v,13.4,'B',DARK,'R')
    bar(x,456,297)
    info(x,486,297,'Best fit', 'Use P1 when only the ten C5s need power and a suitable regulated supply is available.' if p else 'Use A4 when the phone also needs wired access to the two mesh interfaces and the SDR.',3)
    box(x,567,297,62,shade)
    par(x+14,589,267,'Illustrative 3D models at PCB coordinates. Physical fit remains unverified.',12.45,17,accent,'B',2)
    c.showPage()
def populate():
    header(2,'02   /   Module fit','With the modules installed',
           'The C5s face outward in two rows of five. The lower row is rotated 180° on both carriers.')
    pic('loaded',38,149,557,413)
    micro(38,579,'FIG. 02    /    ILLUSTRATIVE POPULATED ASSEMBLY')
    par(38,600,546,'Ten ESP32-C5-DevKitC-1 v1.2 boards shown. Component shapes, finish and markings are approximate. The power leads are omitted.' if p else 'Ten ESP32-C5-DevKitC-1 v1.2 boards, two XIAO stacks and an example receiver. The case, external controller, mesh antennas and cables are omitted.',12.9,17,SUB,maxlines=2)
    rows=[
      ('C01–C10   /   DevKits','Use two 16-pin male rows per DevKit. The sockets are unkeyed. Check orientation and underside clearance before insertion.'),
      ('J1   /   Wire terminal','The left-side connector takes regulated 5 V DC. The design allows 0.50 A per slot, or 5 A total. Budget a protected 6 A supply.'),
      ('F1–F10   /   Slot protection','Each feed has a resettable fuse. Trip time and voltage drop depend on load and temperature. There is no main input protection.'),
      ('Power only','USB and GPIO pins remain isolated. Never connect a second power source to a seated module. Disconnect power before changes.')
    ] if p else [
      ('M01–M10   /   DevKits','Each C5 gets a separate switched 5 V feed. No C5 USB data passes through the carrier. The optional Pro stays external.'),
      ('X1 and X2   /   Mesh stacks','Two XIAO nRF52840 and Wio-SX1262 stacks need accessible header tails and compatible UART firmware. Check one stack first.'),
      ('J3   /   Upright receiver','The USB-A port sits left of centre. The model shows a sample SDR and antenna. Check the 24 × 38 mm lid opening and add support.'),
      ('J1 and J2   /   USB-C','J1 is for phone data. J2 needs a fixed 15 V, 3 A PD profile. The phone is not charged by J1. SW1 controls the main load.')
    ]
    for j,(k,v) in enumerate(rows):
        y=151+j*121
        bar(619,y,303,accent if j==0 else BORDER,1.7 if j==0 else .75)
        micro(619,y+25,'%02d'%(j+1))
        info(648,y+26,274,k,v,4)
    c.showPage()

def surfaces():
    header(3,'03   /   PCB artwork','Bare PCB, front and back',
           'Colourized KiCad plots after copper refill. Green represents solder mask, gold indicates exposed pads and white shows the legend.')
    for j,(layer,cap) in enumerate([('front','COMPONENT SIDE'),('back','UNDERSIDE')]):
        x=38+j*454
        micro(x,161,'0'+str(j+1)+'    /    '+cap)
        micro(x+430,161,'TOP VIEW' if not j else 'FLIPPED LEFT TO RIGHT',SUB,'R')
        pic(layer,x,176,430,342)
    bar(38,538,884)
    info(38,565,423,'Read the pin markers','The square end pad identifies contact 1. The two strips in each pair are 22.86 mm apart on 2.54 mm pitch. Check with a real module before buying ten.' if p else 'The ten long socket pairs flank the centre. The two shorter 1×7 pairs at the left take the XIAO stacks. Confirm their 15.24 mm spacing and pin engagement.',3)
    info(492,565,428,'Check the mechanical fit','There are four 3.2 mm mounting holes. The top and bottom rows share a 32 mm slot pitch. Check clearance for the left-side wire entry and fastening tool.' if p else 'Four 3.2 mm holes sit on 192 × 150 mm centres. Check the receiver support, antenna overhang, connector access and cover height with actual parts.',3)
    c.showPage()
def copper():
    header(4,'04   /   Layer plots','Copper and return paths','All layers use the same component-side orientation. Colour distinguishes films. The plots are for review at screen scale.')
    if p:
        for j,(lay,cap) in enumerate([('front','F.Cu    /    5 V DISTRIBUTION'),('back','B.Cu    /    GROUND RETURN')]):
            x=38+454*j
            micro(x,161,cap)
            pic(lay+'-copper',x,175,430,310)
        bar(38,504,884)
        info(38,531,421,'Power runs through each fuse','The front copper distributes the input to ten resettable fuses. A short track carries each fused output to its own 5 V pin. The pours stop 10 mm short of the antenna edges.',4)
        info(492,531,421,'Ground reaches the outer contacts','The back plane carries ground. Separate traces connect the outer ground pads beyond the plane setback. Plated socket holes connect layers without separate vias.',4)
        micro(38,620,'40 TRACK SEGMENTS     /     0 VIAS     /     2 FILLED ZONES',SUB)
    else:
        films=[('front','01   F.Cu'),('inner1','02   In1.Cu'),('inner2','03   In2.Cu'),('back','04   B.Cu')]
        for j,(lay,cap) in enumerate(films):
            x=38+277*(j%2)
            y=157+244*(j//2)
            micro(x,y,cap)
            pic(lay+'-copper',x,y+11,260,206)
        labels=[
            ('01   Components and signals','Front routing includes the phone interface, hub and power electronics.'),
            ('02   Ground','The first inner layer is the main reference plane. Check return continuity at layer changes.'),
            ('03   Split power','The second inner layer carries the two 5 V banks and local supply and return regions.'),
            ('04   Back routing','Control traces share the back layer with 15 V and 3.3 V copper. Verify the USB stack with the fabricator.')]
        for j,(title,detail) in enumerate(labels):
            y=151+j*106
            bar(607,y,315)
            info(607,y+25,315,title,detail,3)
        micro(607,598,'1,068 TRACK SEGMENTS    /    293 VIAS',SUB)
        micro(607,619,'9 FILLED ZONES    /    4 COPPER FILMS',SUB)
    c.showPage()
def budget():
    header(5,'05   /   Prototype review','Cost and first-article checks',
           'Each row models one order for five identical boards. Factory totals exclude freight and tax. Delivered figures use the assumptions below.')
    micro(38,166,'ASSEMBLY OPTIONS')
    box(38,184,509,39,DARK)
    for x,s,align in [(52,'ORDER','L'),(393,'USD  /  FIVE','R'),(530,'CAD  /  EACH','R')]:micro(x,209,s,WHITE,align)
    rows=[('Blank PCB','14.06','15.85'),('All parts loose','30.95','21.32'),('Terminal and fuses only','33.88','22.26'),('Owner installs loose strips','47.64','26.71'),('Factory-fitted sockets','73.88','35.19')] if p else [('Full electronics, no strips','270.31','98.67'),('Full with factory-fitted sockets','315.01','113.12')]
    for j,row in enumerate(rows):
        y=223+39*j
        last=j==len(rows)-1
        if last:box(38,y,509,39,shade)
        for k,a in enumerate(row):
            txt([52,393,530][k],y+25,a,13.6,'B' if last else 'R',accent if last else BODY,'L' if not k else 'R')
        bar(38,y+39,509)
    y=223+39*len(rows)+30
    if not p:
        info(38,y,500,'What the difference covers','Both versions include 178 common parts. The fitted version adds 20 long and four short strips. The unfitted price excludes those parts and leaves 348 through-hole joints per board.',3)
        y+=99
    par(38,y,500,'Assumptions per batch include US$35 shipping, CA$1.43 per US dollar and 13% tax on goods and freight. These figures are planning estimates. Get a fresh parts and assembly quote before committing.',13.3,18,SUB,maxlines=4)
    par(38,y+76,504,'Excluded items include the plug-in boards, power supply, accessories, enclosure, second shipments and owner labour.',13.3,18,SUB,maxlines=3)
    link(38,603,'Fitted parts and placement',TREE+('/C5-Power/fitted' if p else '/quote/fitted'))
    link(218,603,'Unfitted option',TREE+('/C5-Power/unfitted' if p else '/quote/unfitted'))
    link(349,603,'Mechanical fit sheet',BLOB+('C5-Power/fit.svg' if p else 'socket-fit-A4.svg'))
    bar(573,149,1,BORDER,469)
    micro(599,166,'VERIFICATION STATUS')
    info(599,201,323,'KiCad checks passed','Zero ERC or DRC violations, unconnected pads or schematic parity issues. Both socket options were checked against the layout.',4)
    info(599,311,323,'Still to verify on the bench','Confirm polarity and inspect every socket. Test voltage drop and heating under dummy loads before fitting modules. Check the supply leads, fuse recovery and farthest socket at full load.' if p else 'Check PD negotiation, input protection, rail stability, temperatures and USB behaviour. Confirm both XIAOs seat fully and the receiver clears the cover.',5)
    info(599,445,323,'Limits of this review','These renders show approximate component bodies. No physical prototype, temperature measurements or ten-device software tests are represented.',4)
    box(598,558,324,60,'#fcf1e2')
    par(612,582,297,'Hold the batch order until one assembled sample passes the physical checks.',13.5,18,AMBER,'B',2)
    c.showPage()
for tag in ['P1','A4']:
    p=tag=='P1'
    variant='C5 POWER  /  P1' if p else 'A4 FULL'
    accent='#006d58' if p else '#2356a6'
    shade='#e2f4ed' if p else '#e8f0fc'
    srcurl=TREE+('/C5-Power' if p else '')
    path=OUT/('C5-Power-P1.pdf' if p else 'WCR-13-A4-Full.pdf')
    c=Canvas(str(path),pagesize=(W,H),pageCompression=1)
    c.setTitle(('C5 Power P1' if p else 'WCR-13 A4 Full')+' | Visual design report')
    c.setAuthor('WCR-13')
    for page in [render,populate,surfaces,copper,budget]:page()
    c.save()
    result=subprocess.check_output(['pdfinfo',str(path)],text=True)
    assert int(result.split('Pages:')[1].split()[0])==5
    montage=Image.new('RGB',(1240,1380),'#b9c4c9')
    for i in range(5):
        tmp=CACHE/(tag+str(i))
        subprocess.run(['pdftoppm','-f',str(i+1),'-l',str(i+1),'-scale-to','600','-png','-singlefile',str(path),str(tmp)],check=True)
        img=Image.open(str(tmp)+'.png')
        montage.paste(img,(10+(i%2)*620,12+(i//2)*460))
    montage.save(CACHE/(tag+'-check.jpg'),quality=86)
    print('PDF verified',path,path.stat().st_size)
