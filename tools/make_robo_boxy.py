"""Vytvoří Robo-Boxyho: Boxy přebarvený na šedého robota (oči zůstávají modré)."""
from PIL import Image

MAP = {
    (246, 146, 30): (150, 150, 155), (246, 147, 33): (150, 150, 155),  # srst -> kov
    (241, 91, 42): (120, 120, 128),                                     # tmavší oranžová
    (235, 34, 39): (95, 95, 105), (236, 28, 36): (95, 95, 105),         # uši a pusa
    (255, 255, 255): (205, 205, 210),                                   # bílá -> světle šedá
    (0, 104, 56): (110, 110, 118),                                      # bunda
    (139, 197, 63): (175, 175, 180), (249, 236, 49): (190, 190, 195),   # pruh na bundě
    (27, 117, 187): (125, 125, 135),                                    # kalhoty
}

im = Image.open('game/assets/sprites/boxy-classic.png').convert('RGBA')
px = im.load()
for x in range(im.width):
    for y in range(im.height):
        r, g, b, a = px[x, y]
        if a and (r, g, b) in MAP:
            px[x, y] = MAP[(r, g, b)] + (255,)
im.save('game/assets/sprites/robo-boxy.png')
