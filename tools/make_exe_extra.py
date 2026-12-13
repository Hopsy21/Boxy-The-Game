"""EXE soul corpses, EXE (bloody/rusty/destroyed) factory parts, cables and fire."""
import sys, os, random
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from make_props import P, render, ART
from make_ground import F
OUT="game/assets/props"
random.seed(7)

# ---- soul corpses ----
os.makedirs(f"{OUT}/dead_exe", exist_ok=True)
chars=['boxy-classic','bob','vicky-classic','al-classic','birdy','dr-maniac-classic','robo-boxy']
R=(110,0,0,255); D=(60,0,0,255)
def soulify(c):
    r,g,b,a=c
    if a==0: return c
    if (r,g,b)==(0,0,0) or r+g+b<60: return (10,0,20,255)
    v=(r+g+b)//3
    return (min(255,v//2+60), min(255,v//2+80), min(255,v//2+120), 255)
for c in chars:
    f=Image.open(f"game/assets/sprites/{c}.png").convert('RGBA').crop((0,0,16,16))
    f=f.crop(f.getbbox()).rotate(90,expand=True)
    f.putdata([soulify(p) for p in f.getdata()])
    w,h=f.size
    im=Image.new('RGBA',(w+6,h+10),(0,0,0,0))
    # ghostly soul wisp rising
    for i,y in enumerate(range(0,8)):
        x=w//2+3+(1 if y%3==0 else -1 if y%3==1 else 0)
        col=(170,220,255,120+i*15)
        im.putpixel((x,y),col); 
        if y>3: im.putpixel((x+1,y),col)
    # dark blood pool
    for x in range(w+6):
        for y in range(h+7,h+10):
            if not ((x in (0,w+5) or y==h+9) and (x+y)%2): im.putpixel((x,y), D if y>=h+8 else R)
    im.alpha_composite(f,(3,9))
    # red eye glint
    im.resize((im.width*2,im.height*2),Image.NEAREST).save(f"{OUT}/dead_exe/{c}-soul-dead.png")

# ---- EXE factory: rusty / bloody / destroyed ----
rust={'e':'B','L':'b','E':'n','m':'n','o':'B','y':'b','s':'D','u':'x','l':'R','g':'D','G':'x'}
def rusty(rows):
    out=[]
    for r in rows.strip('\n').split('\n'):
        s=''
        for ch in r:
            if ch=='.': s+='.'; continue
            n=random.random()
            if n<0.10: s+='.'          # hole / destroyed
            elif n<0.22: s+='R'        # blood
            elif n<0.30: s+='o'        # rust orange spot
            else: s+=rust.get(ch,ch)
        out.append(s)
    return "\n".join(out)
os.makedirs(f"{OUT}/factory_exe", exist_ok=True)
src={k:v for k,v in ART.items() if k.startswith('factory_')}
src.update(F)
for k,v in src.items():
    render(rusty(v)).save(f"{OUT}/factory_exe/{k.replace('factory_','factory_exe_')}.png")

# cables + fire (normal and exe)
X={}
X['cable_hanging']="""
dd......dd
.d......d.
.d......d.
..d....d..
...dddd...
"""
X['cable_vertical']="""
.dk.
.dk.
.kd.
.dk.
.dk.
.kd.
.dk.
.dk.
"""
X['cable_spark_1']="""
.dk.....
.dk.....
.dk.y...
.dkyw...
..y.wy..
...y..y.
"""
X['cable_spark_2']="""
.dk.....
.dk..y..
.dk.w...
.dkwy.y.
.y..y...
........
"""
X['cable_broken_bloody']="""
.dR.
.dk.
.dR.
.d..
..d.
..dR
..R.
...R
"""
X['fire_1']="""
...r....
..rr..r.
.ryr.rr.
.ryyrry.
ryywyyyr
ryywwyyr
.ryyyyr.
"""
X['fire_2']="""
.r......
.rr..r..
.ryr.rr.
rryyryr.
ryyyywyr
rywwwyyr
.ryyyyr.
"""
X['fire_3']="""
.....r..
..r..rr.
.rr.ryr.
.ryrryyr
ryywyyyr
ryywwwyr
.ryyyyr.
"""
X['fire_exe_1']=X['fire_1'].replace('y','R').replace('w','r').replace('r','D')
X['fire_exe_2']=X['fire_2'].replace('y','R').replace('w','r').replace('r','D')
X['fire_exe_3']=X['fire_3'].replace('y','R').replace('w','r').replace('r','D')
os.makedirs(f"{OUT}/cables_fire", exist_ok=True)
for k,v in X.items(): render(v).save(f"{OUT}/cables_fire/{k}.png")
print("ok", len(src), "factory_exe,", len(X), "cables/fire")
