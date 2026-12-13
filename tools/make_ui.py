"""UI kit for Godot: main menu, pause menu, character select, buttons, icons.
Classic and EXE themes. Pixel art drawn at 1x, saved at 2x (nearest)."""
import os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from pixfont import text
OUT = sys.argv[1] if len(sys.argv) > 1 else "game/assets/ui"
SC = 2
TH = {
 'classic': dict(bg=(110,192,204), face=(250,215,70), face2=(240,140,40), dark=(28,23,23), hi=(255,245,170),
                 panel=(30,40,110), panel2=(50,70,160), txt=(255,255,255), txttop=(250,215,70), accent=(220,40,40),
                 chars=[('boxy-classic','BOXY'),('al-classic','AL'),('bob','BOB')]),
 'exe':     dict(bg=(40,0,0), face=(140,20,20), face2=(90,10,10), dark=(8,0,0), hi=(220,60,60),
                 panel=(25,5,5), panel2=(60,10,10), txt=(230,30,30), txttop=(255,120,120), accent=(255,0,0),
                 chars=[('al-classic','AL'),('robo-boxy','ROBO-BOXY'),('dr-maniac-classic','DR. MANIAC')],
                 exe_of={'al-classic':'al-exe','robo-boxy':'robo-boxy-exe','dr-maniac-classic':'dr-maniac-exe'}),
}
def save(im, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.resize((im.width*SC, im.height*SC), Image.NEAREST).save(path)

def panel(w, h, t, exe):
    im = Image.new('RGBA', (w, h), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rectangle((1,0,w-2,h-1), fill=t['dark']); d.rectangle((0,1,w-1,h-2), fill=t['dark'])
    d.rectangle((2,2,w-3,h-3), fill=t['face2']); d.rectangle((3,3,w-4,h-4), fill=t['panel'])
    d.line((3,3,w-4,3), fill=t['panel2']); d.line((3,3,3,h-4), fill=t['panel2'])
    d.line((2,2,w-3,2), fill=t['face'])
    for (x,y) in ((4,4),(w-6,4),(4,h-6),(w-6,h-6)):  # rivets
        d.rectangle((x,y,x+1,y+1), fill=t['face'])
    if exe:
        random.seed(w*h)
        for x in range(4, w-4, 7):
            d.line((x,h-3,x,h-3+random.randint(0,3)), fill=(120,0,0))
        for _ in range(w*h//60):
            d.point((random.randrange(3,w-3), random.randrange(3,h-3)), fill=(70,0,0))
        d.line((w-20,3,w-14,12), fill=t['dark']); d.line((w-14,12,w-16,18), fill=t['dark'])
    return im

def button(w, h, t, state, exe, label=None):
    im = Image.new('RGBA', (w, h+2), (0,0,0,0)); d = ImageDraw.Draw(im)
    off = 2 if state == 'pressed' else 0
    face = {'normal':t['face'],'hover':t['hi'],'pressed':t['face2'],'disabled':(110,110,110)}[state]
    if state != 'pressed': d.rectangle((1,2,w-2,h+1), fill=t['dark'])  # drop edge
    d.rectangle((1,off,w-2,h-1+off), fill=t['dark']); d.rectangle((0,1+off,w-1,h-2+off), fill=t['dark'])
    d.rectangle((2,1+off,w-3,h-2+off), fill=face)
    d.line((2,1+off,w-3,1+off), fill=(255,255,255) if not exe else t['hi'])
    d.line((2,h-2+off,w-3,h-2+off), fill=t['face2'] if state!='pressed' else t['dark'])
    if exe and state != 'disabled':
        d.point([(w//3,h-2+off),(w//3,h-1+off),(2*w//3,h-2+off)], fill=(90,0,0))
    if label:
        tc = (28,23,23) if not exe else (255,200,200)
        lt = text(label, tc if not exe else t['txt'], (255,255,255) if not exe else t['dark'],
                  (255,255,255) if not exe else t['dark']) if False else text(label, (255,255,255), t['dark'], t['dark'])
        im.alpha_composite(lt, ((w-lt.width)//2, (h-lt.height)//2+off+1))
    return im

def icon(kind, t, exe):
    im = Image.new('RGBA', (16,16), (0,0,0,0))
    b = button(16, 14, t, 'normal', exe); im.alpha_composite(b, (0,0)); d = ImageDraw.Draw(im)
    c = t['dark']
    if kind=='pause': d.rectangle((5,4,6,9),fill=c); d.rectangle((9,4,10,9),fill=c)
    if kind=='play':  d.polygon([(6,3),(6,10),(11,6)],fill=c)
    if kind=='home':  d.polygon([(3,7),(8,2),(13,7)],fill=c); d.rectangle((5,7,11,11),fill=c); d.rectangle((7,9,8,11),fill=t['face'])
    if kind=='restart':
        d.arc((4,3,11,10),40,330,fill=c,width=2); d.polygon([(10,2),(13,5),(9,6)],fill=c)
    if kind=='back':  d.polygon([(4,6),(8,2),(8,10)],fill=c); d.rectangle((8,5,12,7),fill=c)
    if kind=='sound_on':
        d.rectangle((3,5,5,8),fill=c); d.polygon([(5,5),(8,2),(8,11),(5,8)],fill=c)
        d.arc((7,3,12,10),-60,60,fill=c)
    if kind=='sound_off':
        d.rectangle((3,5,5,8),fill=c); d.polygon([(5,5),(8,2),(8,11),(5,8)],fill=c)
        d.line((10,4,13,9),fill=t['accent'],width=1); d.line((13,4,10,9),fill=t['accent'],width=1)
    if kind=='settings':
        d.ellipse((4,3,11,10),fill=c); d.ellipse((6,5,9,8),fill=t['face'])
        for p in ((7,1),(7,11),(2,6),(12,6)): d.rectangle((p[0],p[1],p[0]+1,p[1]+1),fill=c)
    return im

def small(kind, t, exe):
    im = Image.new('RGBA', (12,12), (0,0,0,0)); d = ImageDraw.Draw(im); c=t['dark']
    if kind=='arrow_right':
        d.polygon([(2,0),(10,6),(2,11)],fill=c); d.polygon([(3,2),(8,6),(3,9)],fill=t['face'])
    if kind=='arrow_left':
        d.polygon([(9,0),(1,6),(9,11)],fill=c); d.polygon([(8,2),(3,6),(8,9)],fill=t['face'])
    if kind=='heart':
        col=(220,40,40) if not exe else (120,0,0)
        d.polygon([(1,4),(3,1),(6,3),(9,1),(11,4),(6,10)],fill=c); d.polygon([(2,4),(3,2),(6,4),(9,2),(10,4),(6,9)],fill=col)
        d.point((3,3),fill=(255,255,255))
    if kind=='ring':
        d.ellipse((1,1,10,10),fill=c); d.ellipse((2,2,9,9),fill=(250,215,70) if not exe else (150,20,20)); d.ellipse((4,4,7,7),fill=(0,0,0,0))
    if kind=='lock':
        d.arc((3,0,8,7),180,360,fill=c,width=2); d.rectangle((2,5,9,11),fill=c); d.rectangle((3,6,8,10),fill=t['face']); d.rectangle((5,7,6,9),fill=c)
    if kind=='cursor':
        d.polygon([(0,0),(0,10),(3,7),(5,11),(7,10),(5,6),(9,6)],fill=c); d.polygon([(1,2),(1,8),(3,6),(5,9),(5,8),(4,5),(7,5)],fill=(255,255,255) if not exe else t['txt'])
    if kind=='check':
        d.line((1,6,4,9),fill=c,width=3); d.line((4,9,10,2),fill=c,width=3); d.line((2,6,4,8),fill=(80,220,90)); d.line((4,8,9,3),fill=(80,220,90))
    return im

def char_card(sprite, name, t, exe, selected):
    W_,H_=56,72
    im = panel(W_, H_, t, exe); d=ImageDraw.Draw(im)
    d.rectangle((6,6,W_-7,46), fill=t['bg'] if not exe else (10,0,0))
    if exe:
        for y in range(6,47,3): d.line((6,y,W_-7,y), fill=(30,0,0))
    spr = Image.open(f"game/assets/sprites/{sprite}.png").convert('RGBA').crop((0,0,16,16)).resize((32,32), Image.NEAREST)
    if not selected: spr = Image.eval(spr, lambda v: v//2+30 if not exe else v//3) if False else spr
    im.alpha_composite(spr, ((W_-32)//2, 12))
    lt = text(name, t['txt'], t['dark'], t['dark'], 1, t['txttop'] if not exe else None)
    if lt.width > W_-4: lt = lt.resize((W_-6, lt.height), Image.NEAREST)
    im.alpha_composite(lt, ((W_-lt.width)//2, 52))
    if selected:
        sel = Image.new('RGBA',(W_+6,H_+6),(0,0,0,0)); sd=ImageDraw.Draw(sel)
        col = (255,255,255) if not exe else (255,0,0)
        sd.rectangle((0,0,W_+5,H_+5), outline=col, width=2)
        for (x,y) in ((0,0),(W_,0),(0,H_),(W_,H_)): sd.rectangle((x,y,x+5,y+5), fill=t['accent'] if not exe else (255,255,255))
        sel.alpha_composite(im,(3,3)); im = sel
    else:
        dim = Image.new('RGBA', im.size, (0,0,0,90 if not exe else 80)); im = Image.alpha_composite(im, dim)
    return im

def taken_card(sprite, name, t):
    im = char_card(sprite, name, t, True, False)
    lk = small('lock', t, True).resize((16,16), Image.NEAREST)
    im.alpha_composite(lk, (im.width-20, 32))
    tk = text("TAKEN", (255,255,255), (120,0,0), (60,0,0))
    im.alpha_composite(tk, ((im.width-tk.width)//2, 8))
    return im

for th, t in TH.items():
    exe = th=='exe'; R=f"{OUT}/{th}"
    save(panel(64,64,t,exe), f"{R}/panels/panel_9slice.png")      # 9-slice: margin 6 px (x2 = 12)
    save(panel(160,110,t,exe), f"{R}/panels/panel_large.png")
    save(panel(110,60,t,exe), f"{R}/panels/panel_small.png")
    # pause menu
    pm = panel(140,120,t,exe)
    tt = text("PAUSED" if not exe else "NO ESCAPE", t['txt'], t['dark'], t['dark'], 2, t['txttop'])
    pm.alpha_composite(tt, ((140-tt.width)//2, 6))
    for i,lab in enumerate(["RESUME","RESTART","MENU"]):
        pm.alpha_composite(button(90,18,t,'hover' if i==0 else 'normal',exe,lab),(25,38+i*24))
    save(pm, f"{R}/pause/pause_menu_preview.png")
    save(text("PAUSED" if not exe else "NO ESCAPE", t['txt'], t['dark'], t['dark'], 2, t['txttop']), f"{R}/pause/pause_title.png")
    save(Image.new('RGBA',(8,8),(0,0,0,150) if not exe else (60,0,0,170)), f"{R}/pause/dim_overlay.png")
    # buttons
    for st in ('normal','hover','pressed','disabled'):
        save(button(90,18,t,st,exe), f"{R}/buttons/button_{st}.png")
        save(button(40,18,t,st,exe), f"{R}/buttons/button_small_{st}.png")
    labels = ["PLAY","CONTINUE","OPTIONS","EXTRA","EXIT","RESUME","RESTART","MENU","BACK","SELECT","YES","NO"]
    for lab in labels:
        for st in ('normal','hover','pressed'):
            save(button(90,18,t,st,exe,lab), f"{R}/buttons/labeled/{lab.lower()}_{st}.png")
    for k in ('pause','play','home','restart','back','sound_on','sound_off','settings'):
        save(icon(k,t,exe), f"{R}/icons/{k}.png")
    for k in ('arrow_left','arrow_right','heart','ring','lock','cursor','check'):
        save(small(k,t,exe), f"{R}/icons/{k}.png")
    # main menu
    mm = Image.new('RGBA',(320,180),t['bg']+(255,))
    title = text("BOXY THE ADVENTURES" if not exe else "BOXY.EXE", t['txt'], t['dark'], t['dark'], 2 if exe else 1, t['txttop'])
    if not exe: title = title.resize((title.width*2, title.height*2), Image.NEAREST)
    mm.alpha_composite(title, ((320-title.width)//2, 14))
    mp = panel(120,104,t,exe); 
    for i,lab in enumerate(["PLAY","CONTINUE","OPTIONS","EXIT"]):
        mp.alpha_composite(button(90,18,t,'hover' if i==0 else 'normal',exe,lab),(15,10+i*23))
    mm.alpha_composite(mp,(100,56))
    mm.alpha_composite(small('cursor',t,exe),(102,72))
    save(mm, f"{R}/main_menu/main_menu_preview.png")
    save(title, f"{R}/main_menu/title.png")
    save(mp, f"{R}/main_menu/menu_panel.png")
    # character select
    cs = Image.new('RGBA',(320,180),t['bg']+(255,))
    ct = text("SELECT CHARACTER" if not exe else "CHOOSE YOUR VICTIM", t['txt'], t['dark'], t['dark'], 1, t['txttop'])
    ct = ct.resize((ct.width*2, ct.height*2), Image.NEAREST)
    cs.alpha_composite(ct, ((320-ct.width)//2, 6))
    for i,(spr,name) in enumerate(t['chars']):
        for sel in (True, False):
            save(char_card(spr,name,t,exe,sel), f"{R}/character_select/card_{spr}_{'selected' if sel else 'idle'}.png")
        if exe:
            save(taken_card(t['exe_of'][spr],name,t), f"{R}/character_select/card_{spr}_taken_exe.png")
        card = char_card(spr,name,t,exe,i==1) if exe else char_card(spr,name,t,exe,i==0)
        if exe and i==0: card = taken_card(t['exe_of'][spr],name,t)
        sh = 3 if card.width>56 else 0
        cs.alpha_composite(card, (40+i*90-sh, 40-sh))
    cs.alpha_composite(small('arrow_left',t,exe),(14,74)); cs.alpha_composite(small('arrow_right',t,exe),(294,74))
    cs.alpha_composite(button(60,18,t,'normal',exe,"BACK"),(40,152)); cs.alpha_composite(button(60,18,t,'hover',exe,"SELECT"),(220,152))
    save(cs, f"{R}/character_select/character_select_preview.png")
    save(ct, f"{R}/character_select/title.png")
    save(char_card('boxy-classic','???',t,exe,False) if not exe else char_card('mr-glitch','???',t,exe,False), f"{R}/character_select/card_locked.png")
print("done")
