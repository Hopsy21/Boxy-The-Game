"""Builds the EXE intro: normal intro (4 s) -> ERROR glitch (1.5 s) -> EXE intro."""
import sys, os, random, shutil
from PIL import Image, ImageDraw
sys.argv=[sys.argv[0],sys.argv[1],'normal']
S=sys.argv[1]
from importlib import util
spec=util.spec_from_file_location('tv',os.path.join(os.path.dirname(__file__),'make_title_video.py'))
tv=util.module_from_spec(spec); spec.loader.exec_module(tv)   # renders frames_normal + gives font
D=f"{S}/frames_combo"; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
n=0
def put(im):
    global n; im.save(f"{D}/{n:04d}.png"); n+=1
NORMAL=120
for i in range(NORMAL): put(Image.open(f"{S}/frames_normal/{i:04d}.png"))
last=Image.open(f"{S}/frames_normal/{NORMAL-1:04d}.png").convert('RGB')
W,H=last.size; random.seed(66)
err=tv.text("ERROR",(255,255,255),(0,0,0),(0,0,0),6)
for i in range(45):
    im=last.copy()
    if i>5:
        for _ in range(random.randint(3,12)):
            y=random.randrange(H-40); h=random.randint(8,60); off=random.randint(-120,120)
            im.paste(im.crop((0,y,W,y+h)),(off,y))
        if i%4<2: im=Image.eval(im,lambda v:255-v)
        r,g,b=im.split(); im=Image.merge('RGB',(r.transform(im.size,Image.AFFINE,(1,0,random.randint(-12,12),0,1,0)),g,b))
    if i>15:
        d=ImageDraw.Draw(im)
        bx,by=W//2-300,H//2-100
        d.rectangle((bx,by,bx+600,by+200),fill=(0,0,170),outline=(255,255,255),width=6)
        im.paste(err,(W//2-err.width//2,H//2-err.height//2),err)
    if i>38: im=Image.new('RGB',(W,H),(0,0,0)) if i%2 else Image.new('RGB',(W,H),(140,0,0))
    put(im)
for f in sorted(os.listdir(f"{S}/frames_exe")): put(Image.open(f"{S}/frames_exe/{f}"))
print(n,"frames")
