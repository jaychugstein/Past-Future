# The twelve birthstones, each in its own cut, 32x32 (1 = white). Frame 0, and frame 1 where a facet catches the light.
from PIL import Image, ImageDraw
import math
S = 32
def new(): im = Image.new('1', (S, S)); return im, ImageDraw.Draw(im)
def poly_ring(cx, cy, r, n, rot=0, sq=1.0): return [(cx + r * math.cos(rot + 2 * math.pi * k / n), cy + r * sq * math.sin(rot + 2 * math.pi * k / n)) for k in range(n)]
def brilliant(lit, r=13, cy=16, sq=1.0):            # a round brilliant from above: girdle, table, star facets
    im, d = new(); cx = 16
    out = poly_ring(cx, cy, r, 16, 0, sq); tab = poly_ring(cx, cy, r * 0.48, 8, math.pi / 8, sq)
    d.polygon(out, fill=1); d.polygon(poly_ring(cx, cy, r - 1.3, 16, 0, sq), fill=0)
    d.polygon(tab, outline=1)
    for k in range(8): d.line([tab[k], out[2 * k + 1]], fill=1)    # star facets
    for k in range(8): d.line([tab[k], out[(2 * k + 3) % 16]], fill=1)
    if lit: d.polygon([tab[5], tab[6], out[13]], fill=1)
    return im
def diamond(lit):                                     # the classic diamond, side on: crown and pavilion
    im, d = new()
    d.polygon([(3, 11), (9, 4), (23, 4), (29, 11), (16, 30)], outline=1); d.line([(3, 11), (29, 11)], fill=1)
    d.line([(9, 4), (12, 11)], fill=1); d.line([(16, 4), (12, 11)], fill=1); d.line([(16, 4), (20, 11)], fill=1); d.line([(23, 4), (20, 11)], fill=1)
    for x in (3, 12, 20, 29): d.line([(x, 11), (16, 30)], fill=1)
    if lit: d.polygon([(9, 4), (16, 4), (12, 11)], fill=1)
    return im
def stepcut(lit, w=22, h=28, cut=5):                  # an emerald cut: an octagon with steps
    im, d = new(); x0, y0 = 16 - w // 2, 16 - h // 2
    def oct_(i): return [(x0 + cut + i, y0 + i), (x0 + w - cut - i, y0 + i), (x0 + w - i, y0 + cut + i), (x0 + w - i, y0 + h - cut - i), (x0 + w - cut - i, y0 + h - i), (x0 + cut + i, y0 + h - i), (x0 + i, y0 + h - cut - i), (x0 + i, y0 + cut + i)]
    d.polygon(oct_(0), outline=1); d.polygon(oct_(3), outline=1); d.polygon(oct_(6), outline=1)
    for a, b in zip(oct_(0), oct_(6)): d.line([a, b], fill=1)
    if lit: d.polygon(oct_(0)[:2] + oct_(3)[1::-1], fill=1)
    return im
def pearl(lit):                                       # a pearl: round, a soft sheen
    im, d = new(); d.ellipse([4, 4, 28, 28], fill=1); d.ellipse([5, 5, 27, 27], fill=0)
    d.arc([8, 8, 24, 24], 200, 250, fill=1); d.arc([9, 9, 23, 23], 200, 250, fill=1)
    d.ellipse([10, 9, 13, 12], fill=1)
    if lit: d.ellipse([9, 8, 14, 13], fill=1); d.arc([7, 7, 25, 25], 180, 270, fill=1)
    d.arc([10, 10, 26, 26], 20, 70, fill=1)
    return im
def pear(lit):                                        # a pear cut (a teardrop)
    im, d = new()
    out = [(16, 2), (21, 9), (26, 17), (25, 24), (20, 29), (12, 29), (7, 24), (6, 17), (11, 9)]
    d.polygon(out, outline=1); tab = [(16, 10), (20, 16), (19, 22), (13, 22), (12, 16)]
    d.polygon(tab, outline=1)
    for a, b in zip(tab, [(16, 2), (26, 17), (20, 29), (12, 29), (6, 17)]): d.line([a, b], fill=1)
    if lit: d.polygon([(16, 2), (16, 10), (12, 16), (6, 17), (11, 9)], fill=1)
    return im
def opal(lit):                                        # an opal: a smooth oval, its colours flashing inside
    im, d = new(); d.ellipse([3, 7, 29, 25], fill=1); d.ellipse([4, 8, 28, 24], fill=0)
    spots = [(9, 13), (14, 18), (20, 12), (23, 19), (12, 21), (17, 15), (25, 15), (8, 18)]
    for i, (x, y) in enumerate(spots):
        if (i + lit) % 2: d.point([(x, y), (x + 1, y), (x, y + 1)], fill=1)
    d.arc([6, 9, 22, 21], 190, 240, fill=1)
    return im
def trillion(lit):                                    # a trillion (triangle) cut
    im, d = new(); out = [(16, 3), (29, 27), (3, 27)]; tab = [(16, 11), (23, 23), (9, 23)]
    d.polygon(out, outline=1); d.polygon(tab, outline=1)
    for a, b in zip(tab, out): d.line([a, b], fill=1)
    d.line([(16, 11), (9, 15)], fill=1); d.line([(16, 11), (23, 15)], fill=1)
    if lit: d.polygon([(16, 3), (16, 11), (9, 15), (8, 13)], fill=1)
    return im
def nugget(lit):                                      # turquoise: a rough stone, dark veins through it
    im, d = new(); out = [(6, 10), (12, 4), (22, 5), (28, 11), (27, 21), (20, 28), (9, 27), (4, 19)]
    d.polygon(out, fill=1)
    for line in ([(7, 13), (12, 15), (15, 12), (20, 14)], [(10, 22), (14, 19), (19, 21), (24, 18)], [(16, 6), (17, 10)], [(22, 24), (24, 26)]): d.line(line, fill=0)
    if lit: d.polygon([(12, 6), (20, 6), (16, 9)], fill=0); d.point([(14, 7), (16, 7)], fill=1)
    return im
def crystal(lit):                                     # amethyst: a crystal point
    im, d = new(); out = [(16, 2), (24, 10), (24, 29), (8, 29), (8, 10)]
    d.polygon(out, outline=1); d.line([(16, 2), (16, 29)], fill=1); d.line([(8, 10), (16, 14), (24, 10)], fill=1)
    d.line([(16, 14), (16, 2)], fill=1)
    d.polygon([(4, 18), (7, 14), (8, 29), (4, 29)], outline=1); d.polygon([(28, 16), (25, 12), (24, 29), (28, 29)], outline=1)
    if lit: d.polygon([(16, 2), (8, 10), (16, 14)], fill=1)
    return im
def cushion(lit):                                     # sapphire: a cushion cut (a rounded square)
    im, d = new(); d.rounded_rectangle([3, 3, 28, 28], 8, outline=1); d.rounded_rectangle([4, 4, 27, 27], 7, outline=1)
    tab = [(12, 9), (20, 9), (23, 12), (23, 20), (20, 23), (12, 23), (9, 20), (9, 12)]
    d.polygon(tab, outline=1)
    for a, b in zip(tab, [(10, 4), (21, 4), (27, 10), (27, 21), (21, 27), (10, 27), (4, 21), (4, 10)]): d.line([a, b], fill=1)
    if lit: d.polygon([(12, 9), (20, 9), (21, 4), (10, 4)], fill=1)
    return im
GEMS = [lambda l: brilliant(l, 12), crystal, lambda l: stepcut(l, 18, 28, 4), diamond, lambda l: stepcut(l, 24, 20, 5), pearl,
        lambda l: brilliant(l, 13, 16, 0.75), pear, cushion, opal, trillion, nugget]
NAMES = ['GARNET', 'AMETHYST', 'AQUAMARINE', 'DIAMOND', 'EMERALD', 'PEARL', 'RUBY', 'PERIDOT', 'SAPPHIRE', 'OPAL', 'TOPAZ', 'TURQUOISE']
def frames(): return [[g(0), g(1)] for g in GEMS]
if __name__ == '__main__':
    sh = Image.new('L', (6 * 140 + 10, 2 * 150 + 10), 40)
    from PIL import ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 12); dd = ImageDraw.Draw(sh)
    for i, (a, b) in enumerate(frames()):
        x, y = 10 + (i % 6) * 140, 10 + (i // 6) * 150
        sh.paste(a.convert('L').resize((64, 64), Image.NEAREST), (x, y)); sh.paste(b.convert('L').resize((64, 64), Image.NEAREST), (x + 68, y))
        dd.text((x, y + 70), NAMES[i], fill=230, font=f)
    sh.save('gems_preview.png')
