# The pictures he shows instead of himself on some pages (1 = white). Each is a list of frames.
from PIL import Image, ImageDraw
import math
def hourglass():                                     # 4 frames, the sand running down (32x44)
    out = []
    for f in range(4):
        im = Image.new('1', (32, 44)); d = ImageDraw.Draw(im)
        d.rectangle([2, 0, 29, 3], fill=1); d.rectangle([2, 40, 29, 43], fill=1)           # top and bottom
        d.line([(5, 4), (5, 39)], fill=1); d.line([(26, 4), (26, 39)], fill=1)             # posts
        d.polygon([(8, 5), (23, 5), (17, 21), (14, 21)], outline=1); d.polygon([(14, 22), (17, 22), (23, 38), (8, 38)], outline=1)   # the glass
        top = 15 - f * 3; d.polygon([(10 + (15 - top) // 3, 5 + (15 - top)), (21 - (15 - top) // 3, 5 + (15 - top)), (16, 20), (15, 20)], fill=1)   # sand left
        h = 3 + f * 3; d.polygon([(9, 37), (22, 37), (16, 37 - h), (15, 37 - h)], fill=1)  # the pile below
        for y in range(22, 37 - h, 2): d.point([(15 + (y // 2 + f) % 2, y)], fill=1)    # the falling grains
        out.append(im)
    return out
def heart():                                         # 2 frames: beat (28x26)
    out = []
    for s in (1.0, 0.8):
        im = Image.new('1', (28, 26)); d = ImageDraw.Draw(im)
        pts = [(14 + 13 * s * 16 * math.sin(t) ** 3 / 16, 12 - 12 * s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16) for t in [k * math.pi / 30 for k in range(60)]]
        d.polygon(pts, fill=1)
        d.line([(8 + (1 - s) * 6, 8), (10, 6)], fill=0)                                   # a shine
        out.append(im)
    return out
def moons():                                         # 8 phases, new to full and back (30x30)
    out = []; r = 13.5
    for k in range(8):
        p = k / 8; c = math.cos(2 * math.pi * p)
        im = Image.new('1', (30, 30)); px = im.load()
        for y in range(30):
            for x in range(30):
                dx, dy = x - 14.5, y - 14.5
                if dx * dx + dy * dy > r * r: continue
                w = math.sqrt(max(0, r * r - dy * dy))
                lit = dx >= c * w if p <= 0.5 else dx <= -c * w
                edge = dx * dx + dy * dy > (r - 1.2) ** 2
                if lit or edge: px[x, y] = 1
        d = ImageDraw.Draw(im)
        for cx, cy, cr in ((10, 10, 2), (19, 17, 3), (12, 20, 1)):                         # craters
            if px[cx, cy]: d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], outline=0)
        out.append(im)
    return out
def cake():                                          # a dark cake with dripping icing and one candle (36x30)
    im = Image.new('1', (36, 30)); d = ImageDraw.Draw(im)
    d.rectangle([3, 12, 32, 27], outline=1); d.rectangle([0, 27, 35, 29], fill=1)        # cake, plate
    d.rectangle([3, 12, 32, 15], fill=1)
    for x, n in ((6, 4), (11, 7), (17, 3), (22, 6), (28, 4)): d.line([(x, 15), (x, 15 + n)], fill=1); d.point([(x + 1, 15 + n - 1)], fill=1)   # icing drips
    d.rectangle([16, 2, 19, 11], fill=1); d.line([(17, 3), (17, 10)], fill=0)            # the candle (the game draws its flame)
    return [im]
def paper():                                         # an old newspaper (46x50): masthead, columns; the game prints the year on it
    im = Image.new('1', (46, 50)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 45, 49], fill=1); d.line([(44, 0), (45, 1)], fill=0)
    d.rectangle([3, 3, 42, 4], fill=0); d.rectangle([3, 11, 42, 11], fill=0)              # masthead rules
    for x in range(5, 41, 4): d.line([(x, 6), (x + 2, 6), (x + 1, 9)], fill=0)           # a squiggle of old lettering
    d.rectangle([3, 30, 42, 30], fill=0)
    for col in (3, 24):
        for y in range(33, 47, 2): d.line([(col, y), (col + 18 - (y * 7 % 5), y)], fill=0)   # columns of print
    return [im]
if __name__ == '__main__':
    things = [hourglass(), heart(), moons(), cake(), paper()]
    sh = Image.new('L', (900, 330), 40); x = y = 10
    for fr in things:
        for im in fr:
            big = im.convert('L').resize((im.width * 3, im.height * 3), Image.NEAREST)
            if x + big.width > 890: x = 10; y += 160
            sh.paste(big, (x, y)); x += big.width + 8
    sh.save('visions_preview.png')

# ---- star signs, the Chinese zodiac, flowers, elements
from PIL import ImageFont
SERIF = '/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf'
CJK = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc'
EMOJI = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
def glyphs():                                        # the 12 sign symbols, Capricorn first (36x36)
    f = ImageFont.truetype(SERIF, 34); out = []
    for i in range(12):
        ch = chr(0x2651 + i) if i < 3 else chr(0x2648 + i - 3)    # Capricorn, Aquarius, Pisces, then Aries...
        ch = [chr(0x2651), chr(0x2652), chr(0x2653)][i] if i < 3 else chr(0x2648 + i - 3)
        g = Image.new('L', (60, 60)); ImageDraw.Draw(g).text((10, 5), ch, font=f, fill=255); g = g.crop(g.getbbox())
        im = Image.new('1', (36, 36)); d = ImageDraw.Draw(im); d.ellipse([0, 0, 35, 35], outline=1); d.ellipse([2, 2, 33, 33], outline=1)
        k = 22 / max(g.size); g = g.resize((max(1, round(g.width * k)), max(1, round(g.height * k))), Image.LANCZOS).point(lambda v: 255 if v > 100 else 0).convert('1')
        im.paste(g, ((36 - g.width) // 2, (36 - g.height) // 2)); out.append(im)
    return out
CHARS = '鼠牛虎兔龙蛇马羊猴鸡狗猪'
def lanterns():                                      # a paper lantern with the animal's character (28x34), one per animal
    f = ImageFont.truetype(CJK, 17); out = []
    for ch in CHARS:
        im = Image.new('1', (28, 34)); d = ImageDraw.Draw(im)
        d.rectangle([9, 0, 18, 2], fill=1); d.rectangle([9, 31, 18, 33], fill=1)   # caps
        d.ellipse([0, 2, 27, 31], fill=1)
        for x in (6, 21): d.arc([x - 8, 3, x + 8, 30], 90 if x < 14 else 270, 270 if x < 14 else 90, fill=0)   # the ribs
        g = Image.new('L', (30, 30)); ImageDraw.Draw(g).text((3, -3), ch, font=f, fill=255); g = g.crop(g.getbbox()).point(lambda v: 255 if v > 110 else 0).convert('1')
        d.rectangle([14 - g.width // 2 - 1, 17 - g.height // 2 - 1, 14 - g.width // 2 + g.width, 17 - g.height // 2 + g.height], fill=1)
        im.paste(0, (14 - g.width // 2, 17 - g.height // 2), g)
        out.append(im)
    return out
def _emoji(ch, S):
    F = ImageFont.truetype(EMOJI, 109)
    im = Image.new('RGBA', (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=F, embedded_color=True)
    im = im.crop(im.getbbox()); w, h = im.size; k = S / max(w, h); im = im.resize((max(1, round(w * k)), max(1, round(h * k))), Image.LANCZOS)
    a = im.split()[3].load(); g = im.convert('L').load(); W, H = im.size
    out = Image.new('1', (W, H)); po = out.load()
    for y in range(H):
        for x in range(W):
            if a[x, y] < 128: continue
            edge = any(not (0 <= x + dx < W and 0 <= y + dy < H) or a[x + dx, y + dy] < 128 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            v = g[x, y]; po[x, y] = 1 if edge or v > 150 or (v > 90 and (x + y) % 2 == 0) else 0
    return out
def snake(S=40):                                     # the emoji snake looks like a duck: a coiled snake, rearing
    im = Image.new('1', (S, S)); d = ImageDraw.Draw(im)
    pts = [(20 + 13 * math.cos(t) * (1 - t / 30), 30 + 6 * math.sin(t) * (1 - t / 30)) for t in [k / 6 for k in range(0, 76)]]
    for i in range(len(pts) - 1): d.line([pts[i], pts[i + 1]], fill=1, width=4 if i < 50 else 3)
    neck = [(26 + 6 * math.sin(k / 4), 27 - k) for k in range(0, 19)]
    for i in range(len(neck) - 1): d.line([neck[i], neck[i + 1]], fill=1, width=4)
    d.ellipse([22, 3, 33, 11], fill=1); d.point([(30, 6)], fill=0); d.line([(22, 8), (18, 9), (16, 8)], fill=1); d.point([(17, 10)], fill=1)   # head, eye, tongue
    for i in range(0, len(pts) - 1, 4): d.point([pts[i]], fill=0)
    return im.crop(im.getbbox())
def beasts():                                        # the 12 Chinese animals (40x40)
    out = []
    for i, ch in enumerate('🐀🐂🐅🐇🐉🐍🐎🐐🐒🐓🐕🐖'):
        e = snake() if i == 5 else _emoji(ch, 38)
        im = Image.new('1', (40, 40)); im.paste(e, ((40 - e.width) // 2, 39 - e.height)); out.append(im)
    return out
def _oval(cx, cy, a, L, w, off=0):                   # points of an oval of length L and width w pointing at angle a
    ca, sa = math.cos(a), math.sin(a); mx, my = cx + (off + L / 2) * ca, cy + (off + L / 2) * sa
    return [(mx + L / 2 * math.cos(t) * ca - w / 2 * math.sin(t) * sa, my + L / 2 * math.cos(t) * sa + w / 2 * math.sin(t) * ca) for t in [j * math.pi / 10 for j in range(20)]]
def _petals(d, cx, cy, n, r, w, s, rot=0, fill=1, outline=0):     # n oval petals around a centre
    for k in range(n): d.polygon(_oval(cx, cy, rot + 2 * math.pi * k / n, r * s, w * s), fill=fill, outline=outline)
def _stem(d, top, leaves=((40, -1), (47, 1)), bend=0):
    d.line([(20, 63), (20 + bend, top)], fill=1, width=2)
    for y, side in leaves: d.polygon(_oval(20, y, -math.pi / 2 + side * 0.95, 14, 6), fill=1)
def flower(i, s):                                    # flower i at bloom s (0.2 bud .. 1 open), 40x64
    im = Image.new('1', (40, 64)); d = ImageDraw.Draw(im); cx, cy = 20, 20
    if i in (4, 6, 7):                                 # spikes of little flowers: lily of the valley, larkspur, gladiolus
        if i == 4:
            d.line([(14, 63), (14, 20)], fill=1, width=2); d.arc([14, 8, 40, 36], 180, 320, fill=1, width=2)   # the arching stem
            d.polygon(_oval(12, 62, -math.pi / 2 - 0.12, 40, 11), fill=1); d.line([(12, 61), (8, 26)], fill=0)   # the broad leaf
            for k, (x, y) in enumerate(((17, 13), (24, 9), (31, 10), (37, 15))):
                if k / 4 < s * 1.1:
                    r = round(1 + 2 * s); y += 6; d.line([(x, y - 5), (x, y)], fill=1)
                    d.chord([x - r, y, x + r, y + 2 * r + 2], 180, 360, fill=1); d.rectangle([x - r, y + r + 1, x + r, y + r + 2], fill=1)
                    d.point([(x - r - 1, y + r + 3), (x + r + 1, y + r + 3)], fill=1)
                else: d.ellipse([x - 1, y + 2, x + 1, y + 5], fill=1)
            return im
        _stem(d, 4, ((54, -1), (50, 1)))
        n = 5 if i == 7 else 6
        for k in range(n):
            y = 44 - k * (8 if i == 7 else 7); open_ = s * 1.5 - k / n          # blooms open from the bottom up
            side = 1 if k % 2 else -1; x = 20 + side * (4 if i == 7 else 3)
            if open_ <= 0.15: d.ellipse([x - 1 - side, y - 3, x + 2 - side, y + 2], fill=1); continue
            o = min(1, open_)
            if i == 7:                                   # gladiolus: a ruffled trumpet
                r = 3 + 3 * o; d.ellipse([x - r, y - r, x + r, y + r], fill=1); d.ellipse([x - r + 3, y - r + 3, x + r - 3, y + r - 3], fill=0)
                d.point([(x, y)], fill=1); d.line([(x - side * r, y - 1), (x - side * (r - 2), y + 1)], fill=0)
            else:                                        # larkspur: a little open star with a spur behind
                _petals(d, x, y, 5, 4 + 2 * o, 3.5 + o, 1, rot=-math.pi / 2); d.point([(x, y)], fill=0)
                d.line([(x - side * 3, y - 2), (x - side * 7, y - 5)], fill=1)
        d.line([(20, 0), (20, 6)], fill=1)
        return im
    if i == 11:                                        # narcissus: several small star flowers on one stem
        _stem(d, 22)
        for (x, y) in ((20, 24), (10, 13), (30, 12)):
            d.line([(20, 24), (x, y)], fill=1)
            _petals(d, x, y, 6, 9, 6, s, rot=0.2); d.ellipse([x - 2 * s, y - 2 * s, x + 2 * s, y + 2 * s], fill=0, outline=1)
        return im
    if i == 2:                                         # daffodil: six petals and a trumpet, nodding
        _stem(d, 26, ((46, -1), (40, 1)))
        d.line([(20, 26), (22, 20)], fill=1, width=2)
        _petals(d, 22, 18, 6, 16, 10, s)
        r = 2 + 4 * s; d.ellipse([22 - r, 18 - r, 22 + r, 18 + r], fill=0, outline=1); d.ellipse([22 - r + 2, 18 - r + 2, 22 + r - 2, 18 + r - 2], outline=1)
        return im
    _stem(d, cy + 4)
    if s < 0.3:                                        # a closed bud with its sepals
        d.ellipse([cx - 4, cy - 6, cx + 4, cy + 5], fill=1); d.polygon([(cx - 5, cy + 5), (cx, cy - 1), (cx + 5, cy + 5)], fill=0, outline=1); return im
    if i == 0:                                         # carnation: a frilly ruffled pom
        for k in range(3):
            r = (14 - k * 4) * s
            pts = [(cx + (r + 2 * (j % 2)) * math.cos(2 * math.pi * j / 28), cy + (r + 2 * (j % 2)) * math.sin(2 * math.pi * j / 28) * 0.85) for j in range(28)]
            d.polygon(pts, fill=1 if k % 2 == 0 else 0, outline=1)
        d.polygon([(cx - 5, cy + 10), (cx, cy + 16), (cx + 5, cy + 10)], fill=1)
    elif i == 1:                                       # violet: five rounded petals, two up, three down
        for a, r in ((-120, 10), (-60, 10), (180, 9), (0, 9), (90, 10)):
            x = cx + r * 0.6 * s * math.cos(math.radians(a)); y = cy + r * 0.6 * s * math.sin(math.radians(a)); rr = 6 * s
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=1, outline=0)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=0); d.point([(cx, cy)], fill=1)
    elif i in (3, 8):                                  # daisy, aster: many thin petals, a big middle
        _petals(d, cx, cy, 14 if i == 3 else 22, 17, 4.5 if i == 3 else 3, s, rot=0.1)
        r = 5 * s; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=0, outline=1); d.ellipse([cx - r + 2, cy - r + 2, cx + r - 2, cy + r - 2], fill=1 if i == 8 else 0)
        if i == 3: d.point([(cx - 1, cy - 1), (cx + 1, cy + 1), (cx + 1, cy - 1)], fill=1)
    elif i == 5:                                       # rose: a spiral of petals in a cup
        r = 14 * s; d.ellipse([cx - r, cy - r * 0.9, cx + r, cy + r * 0.9], fill=1)
        for k in range(1, 4):
            rr = r * (1 - k * 0.25); d.arc([cx - rr, cy - rr * 0.9 - k, cx + rr, cy + rr * 0.9 - k], 200 + k * 40, 520 - k * 30, fill=0)
        d.line([(cx - r * 0.8, cy + 3), (cx - 2, cy + r * 0.6)], fill=0); d.line([(cx + r * 0.8, cy + 3), (cx + 2, cy + r * 0.6)], fill=0)
    elif i in (9, 10):                                 # marigold, chrysanthemum: layer on layer
        for k in range(4):
            _petals(d, cx, cy, 12 if i == 9 else 16, (17 - k * 4), 5.5 if i == 9 else 4, s, rot=k * 0.3)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=0)
    return im
def flowers():                                       # 12 flowers x 4 frames, blooming (40x56: the stem's foot trimmed, clear of the border)
    return [flower(i, s).crop((0, 0, 40, 56)) for i in range(12) for s in (0.2, 0.55, 0.8, 1.0)]
def elements():                                      # wood, fire, earth, metal, water: 4 frames each (40x40)
    out = []
    for e in range(5):
        for f in range(4):
            im = Image.new('1', (40, 40)); d = ImageDraw.Draw(im)
            if e == 0:                                 # a tree, its crown swaying
                d.polygon([(17, 39), (23, 39), (21, 20), (19, 20)], fill=1); d.line([(20, 28), (13, 20)], fill=1, width=2); d.line([(20, 25), (27, 17)], fill=1, width=2)
                sw = [0, 1, 0, -1][f]
                for x, y, r in ((20, 12, 9), (11, 17, 7), (29, 16, 7), (15, 8, 6), (26, 7, 6)): d.ellipse([x + sw - r, y - r, x + sw + r, y + r], fill=1, outline=0)
                for x, y in ((18, 10), (24, 14), (12, 16), (28, 9)): d.point([(x + sw, y)], fill=0)
            elif e == 1:                               # fire, flickering
                for k, (x, h, w) in enumerate(((20, 34, 9), (11, 22, 6), (29, 24, 6))):
                    hh = h + [0, 3, -2, 2][(f + k) % 4]; lean = [0, 1, -1, 0][(f + 2 * k) % 4] * 3
                    pts = [(x - w, 39), (x - w - 1, 39 - hh * 0.4), (x - w // 2 + lean, 39 - hh * 0.75), (x + lean * 1.5, 39 - hh), (x + w // 2 + lean, 39 - hh * 0.7), (x + w + 1, 39 - hh * 0.4), (x + w, 39)]
                    d.polygon(pts, fill=1)
                d.polygon([(16, 39), (17, 32), (20 + [0, 1, -1, 0][f], 22), (23, 32), (24, 39)], fill=0)   # the dark heart of the flame
            elif e == 2:                               # mountains, the sun climbing behind them
                y = 24 - f * 7; d.ellipse([16, y, 28, y + 12], fill=1); d.ellipse([18, y + 2, 26, y + 10], fill=0)
                d.polygon([(0, 39), (14, 12), (22, 24), (28, 18), (39, 34), (39, 39)], fill=1)
                d.line([(14, 12), (10, 20)], fill=0); d.line([(14, 12), (17, 19)], fill=0); d.line([(28, 18), (25, 24)], fill=0)   # snow lines
            elif e == 3:                               # a coin with a square hole, spinning
                w = [17, 11, 3, 11][f]
                d.ellipse([20 - w, 3, 20 + w, 37], fill=1); d.ellipse([20 - w + 2, 5, 20 + w - 2, 35], outline=0) if w > 4 else None
                hw = max(1, w * 5 // 17); d.rectangle([20 - hw, 15, 20 + hw, 25], fill=0)
                if f == 0: d.line([(8, 10), (12, 8)], fill=0)
            else:                                      # waves rolling
                for row, y in enumerate((10, 20, 30)):
                    ph = f * math.pi / 2 + row * 1.3
                    pts = [(x, y + 3 * math.sin(x / 5 + ph)) for x in range(40)]
                    d.line(pts, fill=1, width=2)
                    cx = int((-ph * 5) % 31) + 4; d.arc([cx - 3, y - 5 + 3 * math.sin(cx / 5 + ph), cx + 3, y + 1 + 3 * math.sin(cx / 5 + ph)], 180, 300, fill=1)
            out.append(im)
    return out

# ---- more pictures, so every page has its own (drawn white: the game flips the screen to black on white)
def mirror():                                       # a hand mirror, a glint running across it (30x46, 4 frames)
    out = []
    for f in range(4):
        im = Image.new('1', (30, 46)); d = ImageDraw.Draw(im)
        d.ellipse([0, 0, 29, 33], fill=1); d.ellipse([3, 3, 26, 30], fill=0)
        d.rectangle([12, 32, 17, 45], fill=1); d.rectangle([14, 34, 15, 43], fill=0)
        x = 4 + f * 6
        d.line([(x, 24), (x + 8, 8)], fill=1); d.line([(x + 3, 26), (x + 11, 10)], fill=1)   # the glint
        for (sx, sy) in ((21, 7), (8, 22)): d.point([(sx, sy), (sx - 1, sy), (sx + 1, sy), (sx, sy - 1), (sx, sy + 1)], fill=1) if f % 2 else None
        out.append(im)
    return out
def clover():                                       # a four-leaf clover, turning (44x44, 4 frames); the lucky number goes in the middle
    out = []
    for f in range(4):
        im = Image.new('L', (176, 176)); d = ImageDraw.Draw(im); a0 = f * math.pi / 8
        for k in range(4):
            a = a0 + k * math.pi / 2; cx, cy = 88 + 44 * math.cos(a), 88 + 44 * math.sin(a)
            for s_ in (-1, 1):
                b = a + s_ * 0.55; d.ellipse([cx + 14 * math.cos(b) - 34, cy + 14 * math.sin(b) - 34, cx + 14 * math.cos(b) + 34, cy + 14 * math.sin(b) + 34], fill=255)
        for k in range(4): a = a0 + k * math.pi / 2 + math.pi / 4; d.line([(88, 88), (88 + 90 * math.cos(a), 88 + 90 * math.sin(a))], fill=0, width=10)   # (gaps between the leaves)
        for k in range(4): a = a0 + k * math.pi / 2; d.line([(88 + 30 * math.cos(a), 88 + 30 * math.sin(a)), (88 + 70 * math.cos(a), 88 + 70 * math.sin(a))], fill=0, width=5)   # (each leaf's middle vein)
        d.ellipse([58, 58, 118, 118], fill=0)                                     # a hole in the middle for the number
        d.line([(88, 118), (100, 172)], fill=255, width=10)
        im = im.resize((44, 44), Image.LANCZOS).point(lambda v: 255 if v > 120 else 0).convert('1'); out.append(im)
    return out
GENICON = ['record', 'cassette', 'flipphone', 'smartphone', 'tablet', 'robot']
def genicons():                                     # one for each generation, 4 frames each (32x32)
    out = []
    for g in range(6):
        for f in range(4):
            im = Image.new('1', (32, 32)); d = ImageDraw.Draw(im)
            if g == 0:                                # a vinyl record, spinning
                d.ellipse([1, 1, 30, 30], fill=1); d.ellipse([11, 11, 20, 20], fill=0); d.ellipse([14, 14, 17, 17], fill=1)
                for r in (8, 11): d.arc([16 - r - 3, 16 - r - 3, 16 + r + 3, 16 + r + 3], f * 90, f * 90 + 60, fill=0)
            elif g == 1:                              # a cassette tape, its reels turning
                d.rounded_rectangle([0, 5, 31, 26], 2, fill=1); d.rectangle([5, 9, 26, 18], fill=0)
                for cx in (11, 20):
                    d.ellipse([cx - 3, 11, cx + 3, 17], fill=1)
                    a = f * math.pi / 4; d.line([(cx - 2 * math.cos(a), 14 - 2 * math.sin(a)), (cx + 2 * math.cos(a), 14 + 2 * math.sin(a))], fill=0)
                d.polygon([(8, 26), (10, 21), (21, 21), (23, 26)], fill=0)
            elif g == 2:                              # a flip phone, flipping open
                o = [0, 1, 2, 2][f]
                d.rounded_rectangle([9, 16, 22, 31], 2, fill=1)
                for r in range(3):
                    for c in range(3): d.rectangle([11 + c * 4, 18 + r * 4, 12 + c * 4, 19 + r * 4], fill=0)
                top = [14, 9, 2][o]; d.rounded_rectangle([9, top, 22, 15], 2, fill=1); d.rectangle([11, top + 2, 20, 13], fill=0) if o == 2 else None
                if o == 2: d.line([(22, 3), (24, 1)], fill=1)
            elif g == 3:                              # a smartphone, its apps lighting up one by one
                d.rounded_rectangle([7, 0, 24, 31], 3, fill=1); d.rectangle([9, 3, 22, 27], fill=0)
                for k in range(9):
                    r, c = divmod(k, 3)
                    if k <= f * 3: d.rounded_rectangle([10 + c * 4, 5 + r * 5, 12 + c * 4, 7 + r * 5], 1, fill=1)
                d.ellipse([15, 28, 16, 29], fill=0)
            elif g == 4:                              # a tablet playing a video
                d.rounded_rectangle([0, 4, 31, 27], 3, fill=1); d.rectangle([3, 7, 28, 24], fill=0)
                s_ = [5, 6, 7, 6][f]; d.polygon([(13, 16 - s_), (13, 16 + s_), (13 + s_ * 1.6, 16)], fill=1)
            else:                                     # a little robot, waving
                d.rounded_rectangle([8, 3, 23, 15], 2, fill=1); d.rectangle([11, 7, 13, 9], fill=0); d.rectangle([18, 7, 20, 9], fill=0); d.line([(13, 12), (18, 12)], fill=0)
                d.line([(15, 0), (15, 3)], fill=1); d.point([(15, 0)], fill=1)
                d.rectangle([10, 17, 21, 28], fill=1); d.rectangle([13, 20, 18, 24], fill=0)
                d.line([(10, 19), (5, 25)], fill=1, width=2)
                wa = [-0.6, -0.2, 0.2, -0.2][f]; d.line([(21, 19), (21 + 7 * math.cos(-1.2 + wa), 19 + 7 * math.sin(-1.2 + wa))], fill=1, width=2)
                d.rectangle([11, 29, 13, 31], fill=1); d.rectangle([18, 29, 20, 31], fill=1)
            out.append(im)
    return out
def zodiac_chars():                                 # the 12 Chinese zodiac animals' characters, small (12x12)
    f = ImageFont.truetype(CJK, 12); out = []
    for ch in CHARS:
        g = Image.new('L', (20, 20)); ImageDraw.Draw(g).text((2, -3), ch, font=f, fill=255); g = g.crop(g.getbbox())
        im = Image.new('1', (12, 12)); im.paste(g.point(lambda v: 255 if v > 100 else 0).convert('1').crop((0, 0, 12, 12)), ((12 - min(12, g.width)) // 2, (12 - min(12, g.height)) // 2)); out.append(im)
    return out
