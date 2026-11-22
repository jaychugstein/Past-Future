# PAST FUTURE: an old-style italic "Past" over a cyber "FUTURE" (hand-drawn pixel letters with cut corners and a scan line)
from PIL import Image, ImageDraw, ImageFont
TERMES = '/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyretermes-bolditalic.otf'
def touching(a, b):                                    # do two 1-bit images (same size) touch, even corner to corner?
    pa, pb = a.load(), b.load(); w, h = a.size
    for y in range(h):
        for x in range(w):
            if pa[x, y]:
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        X, Y = x + dx, y + dy
                        if 0 <= X < w and 0 <= Y < h and pb[X, Y]: return True
    return False
def past(size):                                        # the letters at their natural spacing, nudged apart only where they'd touch
    F = ImageFont.truetype(TERMES, size); W, H = 160, 80; placed = []; x = 4.0
    for c in 'Past':
        g = Image.new('L', (W, H)); ImageDraw.Draw(g).text((x, 4), c, font=F, fill=255); g = g.point(lambda v: 255 if v > 120 else 0).convert('1')
        while any(touching(g, p) for p in placed): g = g.transform(g.size, Image.AFFINE, (1, 0, -1, 0, 1, 0)); x += 1
        placed.append(g); x += F.getlength(c)
    out = Image.new('1', (W, H))
    for g in placed: out = Image.composite(g.convert('L'), out.convert('L'), g.convert('L')).convert('1')
    return out.crop(out.getbbox())
CY = {   # 2-pixel strokes, 11 tall, the top-left and bottom-right corners cut at an angle
 'F': [".#######", "########", "##......", "##......", "######..", "######..", "##......", "##......", "##......", "##......", "##......"],
 'U': ["##....##"] * 9 + ["#######.", "######.."],
 'T': [".#######", "########"] + ["...##..."] * 9,
 'R': [".######.", "########", "##....##", "##....##", "#######.", "######..", "##..##..", "##...##.", "##....##", "##....##", "##....##"],
 'E': [".#######", "########", "##......", "##......", "######..", "######..", "##......", "##......", "##......", "#######.", "######.."],
}
def future(gap=3, scan=5):
    im = Image.new('1', (6 * 8 + 5 * gap, 11)); x = 0
    for c in 'FUTURE':
        for y, row in enumerate(CY[c]):
            for k, v in enumerate(row):
                if v == '#' and y != scan: im.putpixel((x + k, y), 1)   # (a thin scan line cut through the middle)
        x += 8 + gap
    return im
def title(width=69, height=42):
    f = future()
    for size in range(40, 8, -1):
        p = past(size)
        if p.width <= width - 12 and p.height + 4 + f.height <= height - 6: break   # (Past a bit smaller than it could be)
    im = Image.new('1', (max(p.width, f.width), p.height + 4 + f.height))
    im.paste(p, ((im.width - p.width) // 2, 0)); im.paste(f, ((im.width - f.width) // 2, p.height + 4))
    return im
if __name__ == '__main__': print(title().size)
