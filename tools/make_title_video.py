"""Retro title-screen intro: Boxy rises out of a ring emblem, banner drops, PRESS START blinks."""
import math, os, subprocess, sys
from PIL import Image, ImageDraw
S = sys.argv[1]; FR = S + "/frames"; os.makedirs(FR, exist_ok=True)
W,H,FPS,SECS = 320,180,30,12
A="game/assets/"
bg=Image.open(A+"menu_bg_clean.png").convert('RGBA')
bg=bg.resize((W, int(bg.height*W/bg.width)),Image.NEAREST).crop((0,0,W,H)) if bg.width<W else bg
title=Image.open(A+"menu_title.png").convert('RGBA')
start=Image.open(A+"menu_start.png").convert('RGBA')
boxy=Image.open(A+"sprites/boxy-classic.png").convert('RGBA')
fr=[boxy.crop((i*16,0,i*16+16,16)) for i in range(4)]
BIG=5
cx,cy=W//2,60
# emblem: ring + inner sky disc
emb=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(emb)
d.ellipse((cx-46,cy-46,cx+46,cy+46),fill=(28,23,23,255))
d.ellipse((cx-44,cy-44,cx+44,cy+44),fill=(250,215,70,255))
d.ellipse((cx-39,cy-39,cx+39,cy+39),fill=(168,105,30,255))
d.ellipse((cx-36,cy-36,cx+36,cy+36),fill=(110,192,204,255))
for i in range(8):  # rays
    a=i*math.pi/4; d.line((cx+math.cos(a)*44,cy+math.sin(a)*44,cx+math.cos(a)*52,cy+math.sin(a)*52),fill=(250,215,70,255),width=3)
mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).ellipse((cx-36,cy-36,cx+36,cy+36),fill=255)
mask.paste(255,(0,0,W,cy))  # Boxy can stick out above the ring
import random
random.seed(3)
SKY=Image.new('RGBA',(W,H),(20,24,70,255)); sd=ImageDraw.Draw(SKY)
for y in range(H): sd.line((0,y,W,y),fill=(20+y//6,24+y//8,70+y//3,255))
for i in range(60): sd.point((random.randrange(W),random.randrange(H)),fill=(255,255,220,255))
# hill strip at bottom (Hillwood)
for x in range(W):
    h=int(150+math.sin(x/18)*6)
    sd.line((x,h,x,H),fill=(41,179,79,255)); sd.point((x,h),fill=(175,214,94,255))
# white title with outline on a red ribbon
tw=Image.new('RGBA',title.size,(0,0,0,0))
tw.putdata([(255,255,255,255) if p[3] else (0,0,0,0) for p in title.getdata()])
out=Image.new('RGBA',(title.width+2,title.height+2),(0,0,0,0))
for dx in (0,1,2):
    for dy in (0,1,2):
        sh=Image.new('RGBA',title.size,(28,23,23,255)); out.paste(sh,(dx,dy),tw)
out.alpha_composite(tw,(1,1))
RIB=Image.new('RGBA',(out.width+30,46),(0,0,0,0)); rd=ImageDraw.Draw(RIB)
rd.polygon([(0,6),(14,6),(14,40),(0,40),(7,23)],fill=(150,20,20,255))
rd.polygon([(RIB.width,6),(RIB.width-14,6),(RIB.width-14,40),(RIB.width,40),(RIB.width-7,23)],fill=(150,20,20,255))
rd.rectangle((10,0,RIB.width-10,44),fill=(220,40,40,255),outline=(28,23,23,255))
title=RIB; title.alpha_composite(out.resize((out.width,40),Image.NEAREST),(15,3))
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
for n in range(FPS*SECS):
    t=n/FPS
    im=SKY.copy()
    # emblem pops in 0-0.6s
    s=ease(t/0.6)
    if s>0:
        e=emb.resize((max(1,int(W*s)),max(1,int(H*s))),Image.NEAREST)
        im.alpha_composite(e,(int(cx-cx*s),int(cy-cy*s)))
    # Boxy rises 0.8-1.8s, then idles / blinks, waves (walk frames) at 3s+
    if t>0.8:
        rise=ease((t-0.8)/1.0)
        f=fr[2+int(t*6)%2] if 3<t%6<4.2 else fr[int(t*2)%2]
        b=f.resize((16*BIG,16*BIG),Image.NEAREST)
        y=int(cy+40-(rise*72))+int(math.sin(t*3)*2*(rise>=1))
        layer=Image.new('RGBA',(W,H),(0,0,0,0)); layer.alpha_composite(b,(cx-8*BIG,y))
        clip=Image.new('RGBA',(W,H),(0,0,0,0)); clip.paste(layer,(0,0),Image.composite(layer.getchannel('A'),Image.new('L',(W,H),0),mask))
        im.alpha_composite(clip)
    # banner drops 1.8-2.4s
    if t>1.8:
        k=ease((t-1.8)/0.6); ty=int(-60+(k*(cy+34+60)))
        if k>=1: ty+=int(math.sin(t*2)*1.5)
        im.alpha_composite(title,(cx-title.width//2,ty))
    # sparkles
    if t>2.4:
        dd=ImageDraw.Draw(im)
        for i in range(6):
            ph=(t*1.3+i*0.37)%1
            if ph<0.3:
                a=i*1.1; x=int(cx+math.cos(a)*58); y=int(cy+math.sin(a)*50)
                dd.point([(x,y)],fill=(255,255,255)); dd.point([(x-1,y),(x+1,y),(x,y-1),(x,y+1)],fill=(255,255,200))
    # PRESS START blink
    if t>3 and int(t*2)%2==0:
        im.alpha_composite(start,(cx-start.width//2,H-26))
    # fade in from white
    if t<0.3:
        im=Image.blend(im,Image.new('RGBA',(W,H),(0,0,0,255)),1-t/0.3)
    im.convert('RGB').resize((W*4,H*4),Image.NEAREST).save(f"{FR}/{n:04d}.png")
