# The Oracle's lettering: 4x6, sharp and angular (pointed tops, cut corners), with a few spiky tails.
from PIL import Image
F = {
'A': [".XX.", "X..X", "X..X", "XXXX", "X..X", "X..X"],
'B': ["XXX.", "X..X", "XXX.", "X..X", "X..X", "XXX."],
'C': [".XXX", "X...", "X...", "X...", "X...", ".XXX"],
'D': ["XXX.", "X..X", "X..X", "X..X", "X..X", "XXX."],
'E': ["XXXX", "X...", "XXX.", "X...", "X...", "XXXX"],
'F': ["XXXX", "X...", "XXX.", "X...", "X...", "X..."],
'G': [".XXX", "X...", "X...", "X.XX", "X..X", ".XXX"],
'H': ["X..X", "X..X", "XXXX", "X..X", "X..X", "X..X"],
'I': ["XXX.", ".X..", ".X..", ".X..", ".X..", "XXX."],
'J': ["..XX", "...X", "...X", "...X", "X..X", ".XX."],
'K': ["X..X", "X.X.", "XX..", "X.X.", "X..X", "X..X"],
'L': ["X...", "X...", "X...", "X...", "X...", "XXXX"],
'M': ["X...X", "XX.XX", "X.X.X", "X...X", "X...X", "X...X"],
'N': ["X...X", "XX..X", "X.X.X", "X..XX", "X...X", "X...X"],
'O': [".XX.", "X..X", "X..X", "X..X", "X..X", ".XX."],
'P': ["XXX.", "X..X", "X..X", "XXX.", "X...", "X..."],
'Q': [".XX.", "X..X", "X..X", "X..X", "X.X.", ".X.X"],
'R': ["XXX.", "X..X", "X..X", "XXX.", "X.X.", "X..X"],
'S': [".XXX", "X...", ".XX.", "...X", "...X", "XXX."],
'T': ["XXX.", ".X..", ".X..", ".X..", ".X..", ".X.."],
'U': ["X..X", "X..X", "X..X", "X..X", "X..X", ".XX."],
'V': ["X..X", "X..X", "X..X", "X..X", ".XX.", ".XX."],
'W': ["X...X", "X...X", "X...X", "X.X.X", "XX.XX", "X...X"],
'X': ["X..X", "X..X", ".XX.", ".XX.", "X..X", "X..X"],
'Y': ["X.X.", "X.X.", "X.X.", ".X..", ".X..", ".X.."],
'Z': ["XXXX", "...X", "..X.", ".X..", "X...", "XXXX"],
'0': [".XX.", "X..X", "X.XX", "XX.X", "X..X", ".XX."],
'1': [".X..", "XX..", ".X..", ".X..", ".X..", "XXX."],
'2': [".XX.", "X..X", "..X.", ".X..", "X...", "XXXX"],
'3': ["XXX.", "...X", ".XX.", "...X", "...X", "XXX."],
'4': ["X.X.", "X.X.", "X.X.", "XXXX", "..X.", "..X."],
'5': ["XXXX", "X...", "XXX.", "...X", "...X", "XXX."],
'6': [".XX.", "X...", "XXX.", "X..X", "X..X", ".XX."],
'7': ["XXXX", "...X", "..X.", ".X..", ".X..", ".X.."],
'8': [".XX.", "X..X", ".XX.", "X..X", "X..X", ".XX."],
'9': [".XX.", "X..X", "X..X", ".XXX", "...X", ".XX."],
'.': ["....", "....", "....", "....", "....", ".X.."],
',': ["....", "....", "....", "....", ".X..", "X..."],
"'": [".X..", ".X..", "....", "....", "....", "...."],
'!': [".X..", ".X..", ".X..", ".X..", "....", ".X.."],
'?': [".XX.", "X..X", "..X.", ".X..", "....", ".X.."],
'-': ["....", "....", "XXX.", "....", "....", "...."],
':': ["....", ".X..", "....", "....", ".X..", "...."],
' ': ["....", "....", "....", "....", "....", "...."],
}
WID = {'M': 5, 'N': 5, 'W': 5, 'I': 3, 'T': 3, 'Y': 3, '1': 3, '.': 2, ',': 2, "'": 2, '!': 2, ':': 2, '-': 3, ' ': 3}   # narrow ones
CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,'!?-: "
def columns(c):
    g = F[c]; return [sum(1 << y for y in range(6) if g[y][x] == 'X') for x in range(len(g[0]))]
def render(lines, w=80, jitter=True):
    im = Image.new('1', (w, len(lines) * 8 + 2), 0); p = im.load()
    for ln, s in enumerate(lines):
        x = 0
        for i, c in enumerate(s):
            j = (1 if (i * 7 + ln * 3) % 5 == 0 else 0) if jitter else 0
            for cx, col in enumerate(columns(c)):
                for y in range(6):
                    if col >> y & 1 and x + cx < w: p[x + cx, ln * 8 + y + j] = 1
            x += WID.get(c, 4) + 1
    return im
if __name__ == '__main__':
    im = render(["SO. YOU HAVE FOUND", "ME AT LAST. I AM THE", "ORACLE. I SEE WHAT", "HIDES INSIDE YOU.", "MONTH NUMBER WOMAN", "MINE NINE MEMENTO"], 100)
    im.convert('L').resize((im.width * 6, im.height * 6), Image.NEAREST).save('speech_preview.png')
