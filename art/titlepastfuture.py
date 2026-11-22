# PAST FUTURE for the title screen: heavy rounded letters, each placed on its own so no two touch (white here: the game flips the screen)
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
def glyph(c, size):
    im = Image.new('L', (80, 80)); ImageDraw.Draw(im).text((10, 0), c, font=ImageFont.truetype(F, size), fill=255)
    im = im.point(lambda v: 255 if v > 110 else 0); box = im.getbbox()
    top = ImageFont.truetype(F, size).getbbox('H')[1]          # (every letter sits on the same line)
    return im.crop((box[0], top, box[2], box[3])).convert('1')
def line(s, size, gap=2):
    gs = [glyph(c, size) for c in s]; h = max(g.height for g in gs)
    im = Image.new('1', (sum(g.width for g in gs) + gap * (len(gs) - 1), h)); x = 0
    for g in gs: im.paste(g, (x, h - g.height)); x += g.width + gap
    return im
def word(width=70):
    for size in range(40, 10, -1):                               # the biggest that fits
        a, b = line('PAST', size + 6), line('FUTURE', size)
        if max(a.width, b.width) <= width and a.height + b.height + 4 <= 38: break
    im = Image.new('1', (max(a.width, b.width), a.height + 4 + b.height))
    im.paste(a, ((im.width - a.width) // 2, 0)); im.paste(b, ((im.width - b.width) // 2, a.height + 4))
    return im
if __name__ == '__main__':
    w = word(); print(w.size); w.convert('L').resize((w.width * 6, w.height * 6), Image.NEAREST).save('/tmp/claude-0/-home-claude/49fb13ae-6b6b-5afd-b74e-937abad25348/scratchpad/pf.png')
