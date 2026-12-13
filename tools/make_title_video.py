"""Retro title intro (normal + EXE variant). Boxy rises out of a ring emblem,
a ribbon with a chunky pixel-font title drops in, PRESS START blinks.
usage: python3 tools/make_title_video.py OUTDIR [normal|exe]"""
import math, os, sys, random
from PIL import Image, ImageDraw
OUT = sys.argv[1]; VAR = sys.argv[2] if len(sys.argv) > 2 else "normal"
EXE = VAR == "exe"
FR = f"{OUT}/frames_{VAR}"; os.makedirs(FR, exist_ok=True)
W,H,FPS,SECS = 320,180,30,12
A = "game/assets/"

# ---- chunky 5x7 pixel font (own design) ----
FONT = {
'A':["01110","11011","11011","11111","11011","11011","11011"],
'B':["11110","11011","11011","11110","11011","11011","11110"],
'D':["11110","11011","11011","11011","11011","11011","11110"],
'E':["11111","11000","11000","11110","11000","11000","11111"],
'H':["11011","11011","11011","11111","11011","11011","11011"],
'N':["11011","11111","11111","11111","11011","11011","11011"],
'O':["01110","11011","11011","11011","11011","11011","01110"],
'P':["11110","11011","11011","11110","11000","11000","11000"],
'R':["11110","11011","11011","11110","11110","11011","11011"],
'S':["01111","11000","11000","01110","00011","00011","11110"],
'T':["11111","01110","01110","01110","01110","01110","01110"],
'U':["11011","11011","11011","11011","11011","11011","01110"],
'V':["11011","11011","11011","11011","11011","01110","00100"],
'X':["11011","11011","01110","00100","01110","11011","11011"],
'Y':["11011","11011","11011","01110","00100","00100","00100"],
'1':["01100","11100","01100","01100","01100","01100","11110"],
'5':["11111","11000","11110","00011","00011","11011","01110"],
'6':["01110","11000","11000","11110","11011","11011","01110"],
'7':["11111","00011","00110","01100","01100","01100","01100"],
'9':["01110","11011","11011","01111","00011","00011","01110"],
'!':["01100","01100","01100","01100","01100","00000","01100"],
'R':["11110","11011","11011","11110","11110","11011","11011"],
'.':["00000","00000","00000","00000","00000","01100","01100"],
' ':["000","000","000","000","000","000","000"],
}
def text(s, fill, outline, shadow, scale=1, top=None):
    w = sum(len(FONT[c][0])+1 for c in s)+3; h = 7+4
    im = Image.new('RGBA',(w,h),(0,0,0,0)); x=1
    for c in s:
        g=FONT[c]
        for yy,row in enumerate(g):
            for xx,b in enumerate(row):
                if b=='1':
                    for dx in (-1,0,1):
                        for dy in (-1,0,1,2):
                            px,py=x+xx+dx,1+yy+dy
                            if im.getpixel((px,py))[3]==0: im.putpixel((px,py), shadow if dy==2 else outline)
        x+=len(g[0])+1
    x=1
    for c in s:
        g=FONT[c]
        for yy,row in enumerate(g):
            for xx,b in enumerate(row):
                if b=='1':
                    col = top if (top and yy<3) else fill
                    im.putpixel((x+xx,1+yy),col)
        x+=len(g[0])+1
    return im.resize((w*scale,h*scale),Image.NEAREST)

random.seed(3)
if EXE:
    SKYC=[(40,0,0),(5,0,0)]; GROUND=(30,10,10); GRASS=(150,20,20)
    RING=[(20,0,0),(120,20,20),(60,10,10),(10,0,0)]
    boxy=Image.open(A+"sprites/boxy-exe.png").convert('RGBA')
    t1=text("BOXY.EXE",(230,30,30),(10,0,0),(80,0,0),2,(255,90,90))
    t2=None
    RIBC=(40,0,0); RIBD=(90,0,0)
    st=text("PRESS START",(200,0,0),(10,0,0),(60,0,0),1)
    yr=text("666",(200,0,0),(10,0,0),(60,0,0),1)
else:
    SKYC=[(20,24,70),(70,60,150)]; GROUND=(41,179,79); GRASS=(175,214,94)
    RING=[(28,23,23),(250,215,70),(168,105,30),(110,192,204)]
    boxy=Image.open(A+"sprites/boxy-classic.png").convert('RGBA')
    t1=text("BOXY THE",(255,255,255),(28,23,23),(28,23,23),2,(250,215,70))
    t2=text("ADVENTURES",(255,255,255),(28,23,23),(28,23,23),1,(250,215,70))
    RIBC=(220,40,40); RIBD=(150,20,20)
    st=text("PRESS START",(255,255,255),(28,23,23),(28,23,23),1)
    yr=text("1975",(255,255,255),(28,23,23),(28,23,23),1)
fr=[boxy.crop((i*16,0,i*16+16,16)) for i in range(4)]
BIG=5; cx,cy=W//2,60

SKY=Image.new('RGBA',(W,H)); sd=ImageDraw.Draw(SKY)
for y in range(H):
    k=y/H; sd.line((0,y,W,y),fill=tuple(int(SKYC[0][i]*(1-k)+SKYC[1][i]*k) for i in range(3)))
if not EXE:
    for i in range(60): sd.point((random.randrange(W),random.randrange(H)),fill=(255,255,220))
for x in range(W):
    h=int(150+math.sin(x/18)*6); sd.line((x,h,x,H),fill=GROUND); sd.point((x,h),fill=GRASS)
    if EXE and x%23==0: sd.line((x,h,x,h+random.randint(3,9)),fill=(110,0,0))  # drips
if EXE:  # dead trees silhouettes
    for tx in (30,80,250,295):
        b=int(150+math.sin(tx/18)*6); sd.line((tx,b,tx,b-28),fill=(10,0,0),width=3)
        sd.line((tx,b-18,tx-9,b-28),fill=(10,0,0),width=2); sd.line((tx,b-22,tx+8,b-32),fill=(10,0,0),width=2)

emb=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(emb)
d.ellipse((cx-46,cy-46,cx+46,cy+46),fill=RING[0]); d.ellipse((cx-44,cy-44,cx+44,cy+44),fill=RING[1])
d.ellipse((cx-39,cy-39,cx+39,cy+39),fill=RING[2]); d.ellipse((cx-36,cy-36,cx+36,cy+36),fill=RING[3])
for i in range(8):
    a=i*math.pi/4+(0.2 if EXE and i%3==0 else 0)
    d.line((cx+math.cos(a)*44,cy+math.sin(a)*44,cx+math.cos(a)*(52 if not EXE or i%2 else 48),cy+math.sin(a)*(52 if not EXE or i%2 else 48)),fill=RING[1],width=3)
if EXE:  # cracks in the ring
    d.line((cx-30,cy-30,cx-40,cy-42),fill=(0,0,0),width=2); d.line((cx+33,cy+20,cx+44,cy+28),fill=(0,0,0),width=2)
mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).ellipse((cx-36,cy-36,cx+36,cy+36),fill=255); mask.paste(255,(0,0,W,cy))

RW=max(t1.width,(t2.width if t2 else 0))+40; RH=(t1.height+(t2.height if t2 else 0))+8
RIB=Image.new('RGBA',(RW,RH+4),(0,0,0,0)); rd=ImageDraw.Draw(RIB)
rd.polygon([(0,6),(16,6),(16,RH),(0,RH),(8,RH//2+3)],fill=RIBD)
rd.polygon([(RW,6),(RW-16,6),(RW-16,RH),(RW,RH),(RW-8,RH//2+3)],fill=RIBD)
rd.rectangle((10,0,RW-10,RH-2),fill=RIBC,outline=(10,0,0))
if EXE:
    for x in range(14,RW-14,9): rd.line((x,RH-2,x,RH-2+random.randint(1,5)),fill=(140,0,0))
RIB.alpha_composite(t1,((RW-t1.width)//2,3))
if t2: RIB.alpha_composite(t2,((RW-t2.width)//2,3+t1.height))

def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
for n in range(FPS*SECS):
    t=n/FPS; im=SKY.copy()
    s=ease(t/0.6)
    if s>0:
        e=emb.resize((max(1,int(W*s)),max(1,int(H*s))),Image.NEAREST); im.alpha_composite(e,(int(cx-cx*s),int(cy-cy*s)))
    if t>0.8:
        rise=ease((t-0.8)/(1.0 if not EXE else 2.0))
        f=fr[2+int(t*6)%2] if 3<t%6<4.2 else fr[int(t*2)%2]
        b=f.resize((16*BIG,16*BIG),Image.NEAREST)
        y=int(cy+40-rise*72)+int(math.sin(t*3)*2*(rise>=1))
        layer=Image.new('RGBA',(W,H),(0,0,0,0)); layer.alpha_composite(b,(cx-8*BIG,y))
        clip=Image.new('RGBA',(W,H),(0,0,0,0)); clip.paste(layer,(0,0),Image.composite(layer.getchannel('A'),Image.new('L',(W,H),0),mask))
        im.alpha_composite(clip)
    if t>1.8:
        k=ease((t-1.8)/0.6); ty=int(-60+k*(cy+30+60))
        if k>=1: ty+=int(math.sin(t*2)*1.5)
        im.alpha_composite(RIB,(cx-RW//2,ty))
    dd=ImageDraw.Draw(im)
    if t>2.4 and not EXE:
        for i in range(6):
            ph=(t*1.3+i*0.37)%1
            if ph<0.3:
                a=i*1.1; x=int(cx+math.cos(a)*58); y=int(cy+math.sin(a)*50)
                dd.point([(x,y),(x-1,y),(x+1,y),(x,y-1),(x,y+1)],fill=(255,255,220))
    if t>1.8: im.alpha_composite(yr,(W-yr.width-4,H-yr.height-3))
    if t>3 and int(t*2)%2==0: im.alpha_composite(st,(cx-st.width//2,H-20))
    if EXE:
        # red eyes in the dark + glitch bands + static
        if int(t*3)%5!=0:
            for ex in (40,270):
                dd.point([(ex,120),(ex+1,120),(ex+6,120),(ex+7,120)],fill=(255,0,0))
        if random.random()<0.18:
            for _ in range(random.randint(1,4)):
                y0=random.randrange(H-8); hh=random.randint(2,8); off=random.randint(-14,14)
                band=im.crop((0,y0,W,y0+hh)); im.paste(band,(off,y0))
        if random.random()<0.06:
            im=Image.eval(im.convert('RGB'),lambda v:255-v).convert('RGBA')
        px=im.load()
        for _ in range(250):
            x,y=random.randrange(W),random.randrange(H); v=random.randint(0,90); px[x,y]=(v,v//4,v//4,255)
    if t<0.3: im=Image.blend(im,Image.new('RGBA',(W,H),(0,0,0,255)),1-t/0.3)
    im.convert('RGB').resize((W*4,H*4),Image.NEAREST).save(f"{FR}/{n:04d}.png")
