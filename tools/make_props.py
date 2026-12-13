"""Generate pixel-art props for Hillwood, Factory and EXE zones.
Drawn at Pi resolution (8 px per tile) and upscaled 2x (nearest)."""
import sys
from PIL import Image
OUT = sys.argv[1] if len(sys.argv) > 1 else "game/assets/props"

P = {  # palette
 '.': None,
 'k': (28,23,23), 'g': (41,179,79), 'l': (175,214,94), 'G': (20,110,50),
 'b': (168,105,30), 'B': (110,60,20), 't': (218,171,128), 'w': (255,255,255),
 'r': (243,103,75), 'y': (250,215,70), 'u': (82,158,194), 's': (110,192,204),
 'e': (150,150,150), 'E': (95,95,100), 'd': (55,55,60), 'L': (200,200,205),
 'o': (240,140,40), 'R': (170,20,20), 'D': (90,10,10), 'p': (130,40,150),
 'c': (0,255,220), 'n': (40,30,30), 'x': (20,0,0), 'm': (60,60,70),
}

ART = {}
# ---------------- HILLWOOD ----------------
ART['hillwood_tree'] = """
...gglgg...
..gglllgg..
.gglgggllg.
gglgglggglg
gggllgglggg
.gggggggggk
..kgbbbgk..
....bBb....
....bBb....
....bBb....
....bBb....
...bbBbb...
"""
ART['hillwood_bush'] = """
..gglg..
.glllgg.
gglggglg
ggggggGg
.GGGGGG.
"""
ART['hillwood_flower_red'] = """
.r.r.
rryrr
.rrr.
..g..
.lg..
..g..
"""
ART['hillwood_flower_yellow'] = """
.y.y.
yywyy
.yyy.
..g..
..gl.
..g..
"""
ART['hillwood_rock'] = """
..eLLe..
.eLLeee.
eeeeeEEe
EeeEEEEE
.EEEEEE.
"""
ART['hillwood_sign'] = """
tttttttt
tkktktkt
tttttttt
tktkkktt
tttttttt
...bb...
...bb...
...bb...
"""
ART['hillwood_mushroom'] = """
.rrrr.
rwrrwr
rrrrrr
..tt..
..tt..
"""
ART['hillwood_cloud'] = """
....wwww......
..wwwwwwww.ww.
.wwwwwwwwwwwww
wwwwwwwwwwwwww
.sswwwwwwwwss.
"""
ART['hillwood_log'] = """
.bbbbbbbbbt.
bBbbbbbbbtBt
bbbbBbbbbtbt
.bbbbbbbbbt.
"""
ART['hillwood_ring'] = """
.yyy.
y...y
y...y
y...y
.yyy.
"""
# ---------------- FACTORY ----------------
ART['factory_floor'] = """
LLLLLLLL
eeeeeeee
eEeeeeEe
eeeeeeee
EEEEEEEE
eeeeeeee
eEeeeeEe
dddddddd
"""
ART['factory_wall'] = """
mmmmmmmd
mEmmmEmd
mmmmmmmd
dddddddd
mmmdmmmm
mEmdmEmm
mmmdmmmm
dddddddd
"""
ART['factory_crate'] = """
bbbbbbbb
bBttttBb
btBttBtb
bttBBttb
bttBBttb
btBttBtb
bBttttBb
bbbbbbbb
"""
ART['factory_hazard'] = """
ykkyykky
kkyykkyy
kyykkyyk
yykkyykk
"""
ART['factory_pipe_h'] = """
EEEEEEEE
LLLLLLLL
eeeeeeee
eeeeeeee
EEEEEEEE
dddddddd
"""
ART['factory_pipe_v'] = """
ELeeEd
ELeeEd
ELeeEd
ELeeEd
ELeeEd
ELeeEd
ELeeEd
ELeeEd
"""
ART['factory_gear'] = """
...ee...
.e.ee.e.
..eeee..
eeeddeee
eeeddeee
..eeee..
.e.ee.e.
...ee...
"""
ART['factory_conveyor'] = """
kkkkkkkkkkkkkkkk
keEkeEkeEkeEkeEk
dEEdEEdEEdEEdEEd
.dd..dd..dd..dd.
"""
ART['factory_lamp'] = """
..dd..
..dd..
.dddd.
dyyyyd
.yyyy.
..yy..
"""
ART['factory_vent'] = """
dddddddd
deeeeeed
dddddddd
deeeeeed
dddddddd
deeeeeed
dddddddd
"""
ART['factory_barrel'] = """
.rrrr.
rRRRRr
rrrrrr
rkyykr
rrrrrr
rRRRRr
.rrrr.
"""
ART['factory_button'] = """
..rr..
.rrrr.
eeeeee
EEEEEE
"""
# ---------------- EXE ----------------
ART['exe_dead_tree'] = """
k.....n...k
.n...n...n.
..n.nn..n..
...nnn.n...
....nnn....
....nnn....
....nxn....
....nxn....
....nxn....
...nnxnn...
"""
ART['exe_grass'] = """
.D..D.D.
DRDDRDRD
nnnnnnnn
nxnnnnxn
nnnxnnnn
nnnnnnnn
nxnnnxnn
xxxxxxxx
"""
ART['exe_dirt'] = """
nnnnnnnn
nxnnnnxn
nnnxnnnn
nnnnnnnn
nxnnnxnn
nnnnnnnn
nnxnnnnx
nnnnnnnn
"""
ART['exe_blood_spikes'] = """
.R..R..R
.e..e..e
eLe.eLeeL
eLeeLeeLe
EEEEEEEE
"""
ART['exe_glitch_block'] = """
pcpkkcpk
kRpcpkkc
cpkkRpcp
pkcpkkRk
kpRkcpkc
cpkpkRpk
kcpkcpkp
pkkcpkcp
"""
ART['exe_eyes'] = """
xxxxxxxxxx
xRRxxxxRRx
xRwxxxxRwx
xxxxxxxxxx
"""
ART['exe_dead_flower'] = """
.n.n.
nnRnn
.nnn.
..n..
.nn..
..n..
"""
ART['exe_cross'] = """
..ee..
..ee..
eeeeee
..ee..
..ee..
..ee..
.EEEE.
"""
ART['exe_broken_sign'] = """
ttttt...
tRRkt.t.
ttttttt.
tRtRRtt.
.tttt...
...bb...
....b...
...bb...
"""
ART['exe_dead_bush'] = """
..n..n..
.nn.nn.n
n.nnn.n.
.nnRnnn.
.xxxxxx.
"""
ART['exe_blood_drip'] = """
RRRRRRRR
RDRRRDRR
.R.RR.R.
.R..R...
.D..R...
....D...
"""

def render(rows):
    rows = [r for r in rows.strip('\n').split('\n')]
    w = max(len(r) for r in rows); h = len(rows)
    im = Image.new('RGBA', (w, h), (0,0,0,0))
    for y,r in enumerate(rows):
        for x,ch in enumerate(r):
            c = P.get(ch)
            if c: im.putpixel((x,y), c+(255,))
    return im.resize((w*2,h*2), Image.NEAREST)

import os
def main():
    for zone in ('hillwood','factory','exe'): os.makedirs(f"{OUT}/{zone}", exist_ok=True)
    for name, rows in ART.items():
        zone = name.split('_')[0]
        render(rows).save(f"{OUT}/{zone}/{name}.png")
    print(len(ART), "props")
if __name__ == "__main__": main()
