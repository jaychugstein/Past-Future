# The Oracle: a tall hooded figure, his face lost in the dark of the hood. Only his eyes glow, and a third eye on his
# brow opens when he sees. A single candle burns on the altar in front of him. 48x64, 1 = white.
# (the game draws his eyes, the third eye and the candle's flame on top, so they can blink and flicker)
from PIL import Image, ImageDraw
W, H = 48, 64
EYE_Y, EYE_L, EYE_R = 29, 19, 27        # his two eyes: 3 pixels wide each, at x..x+2
THIRD = (24, 20)                        # the third eye's middle
FLAME = (24, 45)                        # the flame's base (the wick)
def oracle():
    im = Image.new('1', (W, H), 0); d = ImageDraw.Draw(im)
    Y = lambda pts: [(x, y + 4) for x, y in pts]         # (he sits 4 pixels down, clear of the screen's border)
    # the robe: dark, edged in white, falling from the shoulders
    d.polygon(Y([(9, 36), (1, 44), (0, 48), (0, 55), (47, 55), (47, 48), (46, 44), (38, 36)]), fill=1)   # (down to the bottom: all of him, no altar)   # (solid: in the game's flipped colours, a black robe)
    # a pale rim between his robe and the hood, so they don't run together
    d.polygon(Y([(24, 0), (31, 4), (36, 11), (39, 21), (40, 31), (43, 38), (33, 42), (24, 43), (15, 42), (4, 38), (7, 31), (8, 21), (11, 11), (17, 4)]), fill=0)
    # the hood: solid white, pointed, draped over the shoulders
    d.polygon(Y([(24, 0), (30, 4), (35, 11), (38, 21), (39, 31), (41, 37), (33, 40), (24, 41), (15, 40), (6, 37), (8, 31), (9, 21), (12, 11), (18, 4)]), fill=1)
    # the dark inside the hood
    d.polygon(Y([(24, 7), (29, 10), (32, 17), (33, 27), (31, 35), (24, 39), (17, 35), (15, 27), (16, 17), (19, 10)]), fill=0)
    # a beaded necklace on his robe below the hood
    for x in range(10, 39, 3):
        if abs(x - 24) > 3: d.point((x, 48 + (abs(x - 24) < 10)), fill=0)   # (it dips behind the candle's flame)
    # a fold each side of the hood
    d.line(Y([(11, 22), (9, 34), (10, 38)]), fill=0); d.line(Y([(36, 22), (38, 34), (37, 38)]), fill=0)
    # a tall white candle held in front of him, on a little white dish
    d.rectangle([22, 46, 26, 56], fill=0); d.point((22, 46), fill=1); d.point((26, 46), fill=1)   # (soft, melted shoulders)
    d.line([(24, 47), (24, 50)], fill=1)                 # (a drip of wax running down its front)
    d.line([(18, 57), (30, 57)], fill=0); d.line([(19, 58), (29, 58)], fill=0)   # (the dish)
    return im
if __name__ == '__main__':
    oracle().save('oracle.png')
    im = oracle().convert('L'); p = ImageDraw.Draw(im)
    p.line([(EYE_L, EYE_Y), (EYE_L + 2, EYE_Y)], fill=255); p.line([(EYE_R, EYE_Y), (EYE_R + 2, EYE_Y)], fill=255)
    x, y = THIRD; p.polygon([(x, y - 3), (x + 3, y), (x, y + 3), (x - 3, y)], fill=255); p.point([(x, y)], fill=0)
    x, y = FLAME; p.polygon([(x - 1, y - 7), (x + 1, y - 4), (x + 1, y - 1), (x - 2, y - 1), (x - 2, y - 4)], fill=255); p.line([(x - 1, y), (x - 1, y)], fill=255)
    im.resize((W * 6, H * 6), Image.NEAREST).save('oracle_preview.png')
