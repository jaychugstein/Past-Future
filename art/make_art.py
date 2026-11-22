# Makes PastFuture/art.h: every picture and both fonts. Run: python3 make_art.py
import os, re
from PIL import Image, ImageDraw
from oracle import oracle, EYE_Y, EYE_L, EYE_R, THIRD, FLAME
from titlepastfuture import word
import speechfont as sf

def cols_bytes(im):                       # an image as Sprites wants it: 8 rows to a byte, a column at a time, row of bytes by row
    w, h = im.size; out = []
    for pg in range((h + 7) // 8):
        for x in range(w):
            out.append(sum(1 << k for k in range(8) if pg * 8 + k < h and im.getpixel((x, pg * 8 + k))))
    return out
def sprite(name, im, f, note=''):
    b = cols_bytes(im); f.write('const uint8_t %s[] PROGMEM = { %d, %d,%s\n  %s };\n' % (name, im.width, im.height, note, ', '.join('0x%02x' % v for v in b)))
def rle(im):                              # runs of all-black or all-white bytes stored as the byte and how many
    raw = cols_bytes(im); out = []; i = 0
    while i < len(raw):
        b = raw[i]
        if b in (0, 255):
            n = 1
            while i + n < len(raw) and raw[i + n] == b and n < 255: n += 1
            out += [b, n]; i += n
        else: out.append(b); i += 1
    return out
def rows(s): return [r for r in s.strip('\n').split('\n')]
def from_rows(rs):
    im = Image.new('1', (len(rs[0]), len(rs)), 0)
    for y, r in enumerate(rs):
        for x, c in enumerate(r):
            if c == 'X': im.putpixel((x, y), 1)
    return im

here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, '..', 'PastFuture', 'art.h')
with open(out, 'w') as f:
    f.write('// made by art/make_art.py: do not edit by hand\n#pragma once\n')
    # him (packed), and where his eyes, third eye and flame go
    r = rle(oracle())
    f.write('const uint8_t ORACLE[] PROGMEM = {   // 48x64, packed (%d bytes)\n  %s };\n' % (len(r), ', '.join('0x%02x' % v for v in r)))
    f.write('const uint8_t EYE_Y = %d, EYE_L = %d, EYE_R = %d, THIRD_X = %d, THIRD_Y = %d, FLAME_X = %d, FLAME_Y = %d;\n' % (EYE_Y, EYE_L, EYE_R, THIRD[0], THIRD[1], FLAME[0], FLAME[1]))
    # the title
    sprite('T_ORACLE', word(), f, '   // the title lettering')
    # the Oracle's lettering: for each letter its width and up to 5 columns (6 rows)
    f.write('const char FCHARS[] PROGMEM = "%s";\n' % sf.CHARS.replace("'", "\\'"))
    data = []
    for c in sf.CHARS:
        cs = sf.columns(c); w = sf.WID.get(c, 4)
        data += [w] + (cs + [0] * 5)[:5]
    f.write('const uint8_t FONT[] PROGMEM = {   // per letter: width, then 5 columns\n  %s };\n' % ', '.join('0x%02x' % v for v in data))
    # suits, small (5x5) and big (9x9): spade, heart, diamond, club
    SUITS = ["""
..X..
.XXX.
XXXXX
XXXXX
..X..""", """
XX.XX
XXXXX
XXXXX
.XXX.
..X..""", """
..X..
.XXX.
XXXXX
.XXX.
..X..""", """
.XXX.
.XXX.
XXXXX
XXXXX
..X.."""]
    for i, s in enumerate(SUITS): sprite('SUIT%d' % i, from_rows(rows(s)), f)
    BIG = ["""
....X....
...XXX...
..XXXXX..
.XXXXXXX.
XXXXXXXXX
XXXXXXXXX
.XX.X.XX.
....X....
...XXX...""", """
.XX...XX.
XXXX.XXXX
XXXXXXXXX
XXXXXXXXX
.XXXXXXX.
..XXXXX..
...XXX...
....X....
.........""", """
....X....
...XXX...
..XXXXX..
.XXXXXXX.
XXXXXXXXX
.XXXXXXX.
..XXXXX..
...XXX...
....X....""", """
...XXX...
..XXXXX..
..XXXXX..
XX.XXX.XX
XXXXXXXXX
XX.XXX.XX
....X....
...XXX...
........."""]
    for i, s in enumerate(BIG): sprite('BIGSUIT%d' % i, from_rows(rows(s)), f)
    # the sealed prophecy: small (on the altar) and big
    ENV = from_rows(rows("""
XXXXXXXXXXXX
XX........XX
X.X......X.X
X..X....X..X
X...XXXX...X
X....XX....X
X..........X
XXXXXXXXXXXX"""))
    sprite('ENVELOPE', ENV, f)
    big = Image.new('1', (60, 28), 0); d = ImageDraw.Draw(big)
    d.rectangle([0, 0, 59, 27], fill=1); d.rectangle([1, 1, 58, 26], fill=0)
    d.line([(1, 1), (29, 16)], fill=1); d.line([(58, 1), (30, 16)], fill=1)
    d.line([(1, 26), (22, 13)], fill=1); d.line([(58, 26), (37, 13)], fill=1)
    d.ellipse([24, 10, 35, 21], fill=1); d.ellipse([26, 12, 33, 19], fill=0); d.ellipse([28, 14, 31, 17], fill=1)   # the wax seal
    sprite('BIGENV', big, f)
    # buttons and the speaker, as in the other games
    f.write(open(os.path.join(here, 'icons.h')).read())
print('art.h written')
