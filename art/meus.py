# ME and US for the title screen: small hand-drawn pixel letters (crisp even white-on-black in the box)
from PIL import Image
G = {    # 2-pixel strokes, 6 tall
 'M': ["##....##", "###..###", "########", "##.##.##", "##....##", "##....##"],
 'E': ["#####", "##...", "####.", "##...", "##...", "#####"],
 'U': ["##..##", "##..##", "##..##", "##..##", "##..##", "######"],   # (square bottom, so it can't be read as a V)
 'S': [".####", "##...", ".###.", "...##", "...##", "####."],
}
def word(s, gap=1):
    w = sum(len(G[c][0]) for c in s) + gap * (len(s) - 1); im = Image.new('1', (w, 6)); x = 0
    for c in s:
        for y, row in enumerate(G[c]):
            for i, v in enumerate(row):
                if v == '#': im.putpixel((x + i, y), 1)
        x += len(G[c][0]) + gap
    return im
def frames():
    a, b = word('ME'), word('US'); w = max(a.width, b.width)
    out = []
    for im in (a, b):
        f = Image.new('1', (w, 6)); f.paste(im, ((w - im.width) // 2, 0)); out.append(f)
    return out
if __name__ == '__main__':
    for f in frames(): print(f.size)
