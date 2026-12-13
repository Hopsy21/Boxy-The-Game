"""Map basics (gameplay pieces): loop, springs, slopes, boosters, platforms...
Drawn at Pi resolution and upscaled 2x like the other props."""
import sys, os, math
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from make_props import P, render
OUT = (sys.argv[1] if len(sys.argv) > 1 else "game/assets/props") + "/basics"
os.makedirs(OUT, exist_ok=True)
A = {}
A['spring_yellow'] = """
.yyyyyy.
yyyyyyyy
..e..e..
.e..e...
..e..e..
EEEEEEEE
dddddddd
"""
A['spring_yellow_pressed'] = """
.yyyyyy.
yyyyyyyy
.eeeeee.
EEEEEEEE
dddddddd
"""
A['spring_red'] = A['spring_yellow'].replace('y','r')
A['spring_red_pressed'] = A['spring_yellow_pressed'].replace('y','r')
A['slope_up'] = """
.......l
......lg
.....lgg
....lggg
...lgggb
..lgggbb
.lgggbbb
lgggbbbb
"""
A['slope_down'] = "\n".join(r[::-1] for r in A['slope_up'].strip().split("\n"))
A['booster_right'] = """
dddddddddddd
dy..y..y...d
d.y..y..y..d
d..y..y..y.d
d.y..y..y..d
dy..y..y...d
dddddddddddd
"""
A['booster_left'] = "\n".join(r[::-1] for r in A['booster_right'].strip().split("\n"))
A['platform_moving'] = """
LLLLLLLLLLLLLLLL
eEeeeEeeeeEeeeEe
EEEEEEEEEEEEEEEE
.d............d.
"""
A['platform_falling'] = """
tttttttttttttttt
bbtbbbbtbbbtbbbb
bBbbBbbbBbbbBbbB
..b....b...b....
"""
A['spikes'] = """
...e....e....e..
..eLe..eLe..eLe.
.eLLee.eLLe.eLLe
eLLeeeeLLeeeLLee
EEEEEEEEEEEEEEEE
"""
A['checkpoint_off'] = """
.ee.
eeee
.ee.
.EE.
.EE.
.EE.
.EE.
.EE.
.EE.
EEEE
"""
A['checkpoint_on'] = A['checkpoint_off'].replace('.ee.\neeee\n.ee.','.oo.\noyyo\n.oo.',1)
A['goal_sign'] = """
.kkkkkkk.
kyyyyyyyk
kyykkkyyk
kykyyykyk
kykyyykyk
kyykkkyyk
kyyyyyyyk
.kkkkkkk.
....E....
....E....
....E....
....E....
...EEE...
"""
A['bounce_pad'] = """
.pppppppppp.
pplplplplplp
.EEEEEEEEEE.
"""
A['breakable_wall'] = """
eeEeeeEe
eEeedeee
Eeedeeee
eeEeeEed
edeeEeee
eeeEeeEe
eEdeeeee
EEEEEEEE
"""
A['ledge_oneway'] = """
tttttttt
bbbbbbbb
.b....b.
"""
for n,r in A.items(): render(r).save(f"{OUT}/{n}.png")

# loop (otočka): ring 48x48 native, grass outside edge, dirt body
N=48; im=Image.new('RGBA',(N,N),(0,0,0,0)); c=(N-1)/2
for y in range(N):
    for x in range(N):
        d=math.hypot(x-c,y-c)
        if d<=c and d>=c-6:
            col = P['l'] if d>c-1.2 else (P['g'] if d>c-2.5 else (P['b'] if (x+y)%5 else P['B']))
            if d<c-5: col=P['g']; col=P['l'] if d<c-5.5 else col
            im.putpixel((x,y),col+(255,))
# open bottom gap entry/exit
for y in range(N-6,N):
    for x in range(18,30): im.putpixel((x,y),(0,0,0,0))
im.resize((N*2,N*2),Image.NEAREST).save(f"{OUT}/loop.png")
print(len(A)+1,"basics")
