"""Basic ground tiles (Hillwood grass, Factory, EXE) + dead bodies of character sprites."""
import sys, os
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from make_props import P, render
OUT = "game/assets/props"
G = {}
G['grass_top'] = """
llgllgll
gggggggg
gbggbgbg
bbbbbbbb
bbtbbbbb
bbbbbtbb
btbbbbbb
bbbbbbbb
"""
G['grass_top_left'] = """
.lgllgll
lggggggg
ggggbgbg
gbbbbbbb
gbtbbbbb
gbbbbtbb
gtbbbbbb
gbbbbbbb
"""
G['grass_top_right'] = "\n".join(r[::-1] for r in G['grass_top_left'].strip().split("\n"))
G['dirt'] = """
bbbbbbbb
bbtbbbbb
bbbbbtbb
bBbbbbbb
bbbbbbBb
btbbbbbb
bbbbtbbb
bbbbbbbb
"""
G['dirt_bottom'] = """
bbbbbbbb
bbtbbbbb
bbbbbtbb
bBbbbbbb
bbbbbbBb
BbBBBbBB
BBBBBBBB
kkkkkkkk
"""
G['grass_float'] = """
llgllgll
gggggggg
gbggbgbg
bbbbbbbb
.bbtbbb.
..bbbb..
"""
G['grass_wall'] = """
gbbbbbbb
gbtbbbbb
gbbbbtbb
gBbbbbbb
gbbbbbBb
gtbbbbbb
gbbbtbbb
gbbbbbbb
"""
G['water_top'] = """
wsswssws
ssssssss
uuuuuuuu
uuuuuuuu
"""
for k,v in list(G.items()): G['hillwood_'+k]=G.pop(k)
F = {}
F['floor_top'] = """
oykoykoy
LLLLLLLL
eeeeeeee
eEeeeeEe
eeeeeeee
EEEEEEEE
eEeeeeEe
dddddddd
"""
F['floor_plain'] = """
LLLLLLLL
eeeeeeee
eEeeeeEe
eeeeeeee
eeeeeeee
EEEEEEEE
eEeeeeEe
dddddddd
"""
F['metal_block'] = """
LLLLLLLE
LeeeeeEd
LeEeeEEd
LeeeeeEd
LeeeeeEd
LeEeeEEd
LEEEEEEd
Eddddddd
"""
F['girder'] = """
oooooooo
o.o..o.o
.o.oo.o.
o.o..o.o
oooooooo
"""
F['grate_platform'] = """
LLLLLLLL
dEdEdEdE
EdEdEdEd
.d....d.
"""
F['wall_panel'] = """
mmmmmmmd
mEmmmEmd
mmmmmmmd
mmmmmmmd
mmmmmmmd
mEmmmEmd
mmmmmmmd
dddddddd
"""
F['wall_window'] = """
mmmmmmmd
mddddddd
mdssssud
mdsussud
mdssuusd
mdusssud
mddddddd
dddddddd
"""
F['ladder'] = """
E....E
EeeeeE
E....E
E....E
EeeeeE
E....E
E....E
EeeeeE
"""
F['toxic_top'] = """
lgllglgl
gggggggg
GgGGgGGg
GGGGGGGG
"""
for k,v in list(F.items()): F['factory_'+k]=F.pop(k)
X = {}
X['ground_top'] = G['hillwood_grass_top'].replace('l','R').replace('g','D').replace('b','n').replace('t','x')
X['ground_left'] = G['hillwood_grass_top_left'].replace('l','R').replace('g','D').replace('b','n').replace('t','x')
X['ground_right'] = G['hillwood_grass_top_right'].replace('l','R').replace('g','D').replace('b','n').replace('t','x')
X['ground_float'] = G['hillwood_grass_float'].replace('l','R').replace('g','D').replace('b','n').replace('t','x')
X['blood_top'] = G['hillwood_water_top'].replace('w','R').replace('s','R').replace('u','D')
X['metal_rusted'] = F['factory_metal_block'].replace('L','e').replace('E','D')
for k,v in list(X.items()): X['exe_'+k]=X.pop(k)

os.makedirs(f"{OUT}/ground", exist_ok=True)
for d in (G,F,X):
    for n,r in d.items(): render(r).save(f"{OUT}/ground/{n}.png")

# dead bodies: take standing frame, lay it down, X eyes not possible generically -> darken + blood pool
os.makedirs(f"{OUT}/dead", exist_ok=True)
chars = ['boxy-classic','bob','vicky-classic','al-classic','birdy','dr-maniac-classic','robo-boxy']
R=(170,20,20,255); D=(110,10,10,255)
for c in chars:
    f = Image.open(f"game/assets/sprites/{c}.png").convert('RGBA').crop((0,0,16,16))
    bb=f.getbbox(); f=f.crop(bb).rotate(90, expand=True)
    w,h=f.size
    im=Image.new('RGBA',(w+6,h+3),(0,0,0,0))
    # blood pool
    for x in range(0,w+6):
        for y in range(h-1,h+3):
            edge = x in (0,w+5) or y==h+2
            if not (edge and (x+y)%2): im.putpixel((x,y), D if y>=h+1 else R)
    im.alpha_composite(f,(3,0))
    # splatters
    for (x,y) in [(1,h-3),(w+4,h-4),(2,h-5)]:
        if 0<=y: im.putpixel((x,y),R)
    im.resize((im.width*2,im.height*2),Image.NEAREST).save(f"{OUT}/dead/{c}-dead.png")
print(len(G)+len(F)+len(X),"ground,",len(chars),"dead")
