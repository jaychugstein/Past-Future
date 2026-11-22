# Two more fonts for his words, from Poppins (medium and bold) at a small size, each letter cleaned up to 1 bit.
# Each glyph: columns, 8 rows to a byte (row 0 at the top). Run by pages.py.
from PIL import Image, ImageDraw, ImageFont
G = '/usr/share/fonts/truetype/google-fonts/'
CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,'!?-:"
def make(file, size, thr=110):
    f = ImageFont.truetype(G + file, size); glyphs = {}
    tops = []
    for c in CHARS:
        im = Image.new('L', (24, 20)); ImageDraw.Draw(im).text((2, 0), c, font=f, fill=255)
        im = im.point(lambda v: 255 if v > thr else 0); glyphs[c] = im
        bb = im.getbbox()
        if c.isalnum(): tops.append(bb[1])
    top = min(tops)
    out = {}
    for c, im in glyphs.items():
        bb = im.getbbox(); x0, x1 = bb[0], bb[2]
        cols = []
        for x in range(x0, x1):
            b = 0
            for r in range(16):
                y = top + r
                if y < 20 and im.getpixel((x, y)): b |= 1 << r
            cols.append(b)
        out[c] = cols
    out[' '] = [0, 0, 0]
    return out
FIX = [{   # hand-drawn fixes where the shrunken font came out lopsided or misleading (rows from the top)
  '8': [".###.", "##.##", "#...#", ".###.", "##.##", "#...#", "##.##", ".###."],
  'M': [".......", "##...##", "##...##", "###.###", "#.#.#.#", "#..#..#", "#.....#", "#.....#"],
  'V': [".......", "#.....#", "#.....#", ".#...#.", ".#...#.", "..#.#..", "..#.#..", "...#..."],
  'W': [".........", "#...#...#", "#...#...#", "#..#.#..#", ".#.#.#.#.", ".#.#.#.#.", "..#...#..", "..#...#.."],
  'X': [".....", "#...#", ".#.#.", ".#.#.", "..#..", ".#.#.", ".#.#.", "#...#"],
}, {
  '5': ["######", "######", "##....", "#####.", "######", "....##", "##..##", "######", ".####."],
  '9': [".####.", "######", "##..##", "##..##", "######", ".#####", "....##", "######", ".####."],
  'T': ["######", "######", "..##..", "..##..", "..##..", "..##..", "..##..", "..##..", "..##.."],
  'W': ["##...#...##", "##...#...##", "##..###..##", ".##.###.##.", ".##.#.#.##.", ".####.####.", "..###.###..", "..##...##..", "..##...##.."],
  'X': ["##...##", ".##.##.", ".#####.", "..###..", "..###..", ".#####.", ".##.##.", "##...##", "##...##"],
  'Y': ["##....##", ".##..##.", ".##..##.", "..####..", "...##...", "...##...", "...##...", "...##...", "...##..."],
  'V': ["##.....##", ".##...##.", ".##...##.", "..##.##..", "..##.##..", "..##.##..", "...###...", "...###...", "...###..."],
}]
def cols(rows): return [sum(1 << r for r, row in enumerate(rows) if row[x] == '#') for x in range(len(rows[0]))]
FONTS = [make('Poppins-Medium.ttf', 10), make('Poppins-Bold.ttf', 12)]
for f, fix in zip(FONTS, FIX):
    for c, rows in fix.items(): f[c] = cols(rows)
LINE = [10, 12]                                       # line spacing for each
def width(font, s): return sum(len(font[c]) + 1 for c in s) - 1 if s else 0
if __name__ == '__main__':
    for fi, font in enumerate(FONTS):
        txt = "YOU ARE 36 YEARS OLD! THAT'S 13,149 DAYS. JOLLY, JAZZY? Q-Z:"
        W = width(font, txt) + 4; im = Image.new('1', (W, 14))
        x = 2
        for c in txt:
            for col in font[c]:
                for r in range(13):
                    if col >> r & 1: im.putpixel((x, 1 + r), 1)
                x += 1
            x += 1
        im.resize((W * 4, 56)).save('font%d_preview.png' % fi)
