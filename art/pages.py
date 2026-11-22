# Builds every page the Oracle can say, wraps each to fit beside him (76 pixels by 7 lines in his lettering),
# and packs them for the FX chip: ../PastFuture/fxdata.h and ../PastFuture/fxdata/*.bin. Run: python3 pages.py
import os, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import speechfont as sf
from facts import *
from cny import cny

W, LINES = 76, 7
import fonts as bigfonts
def width(s): return sum(sf.WID.get(c, 4) + 1 for c in s) - 1 if s else 0
def fwidth(font, s):
    if font == 0: return width(s)
    g = bigfonts.FONTS[font - 1]; return sum(len(g.get(c, [0, 0, 0])) + 1 for c in s) - 1 if s else 0
LH = [8] + bigfonts.LINE                              # line spacing: small, medium, bold
def wrapf(text, font, w):                             # word-wrap a paragraph to a width in a font
    out, line = [], ''
    for wd in text.upper().split():
        t = (line + ' ' + wd) if line else wd
        if fwidth(font, t) <= w: line = t
        else:
            if line: out.append(line)
            line = wd
    if line: out.append(line)
    return out
def wrap(text): return wrapf(text, 0, W)
PROBLEMS = []
NPAGE = [0]
MAXH = [56]                                       # (pages with a line of their own under the words get less height)
def layout(paras, font, frame, gap=True):                       # the lines for these paragraphs in this font, or None if they don't fit
    w, h = 68, MAXH[0]                             # (inside the screen's border, a few pixels clear of it and of the picture)
    lines = []                                     # gap: True a blank line between paragraphs, 'half' half a line (marked \r), False none
    for p in paras:
        new = p if isinstance(p, list) else wrapf(p, font, w)
        if isinstance(p, list):
            for l in p:
                if fwidth(font, l) > w: return None
        if lines and gap == True: lines.append('')
        if lines and gap == 'half': new = ['\r' + new[0]] + new[1:]
        lines += new
    if any(fwidth(font, l.lstrip('\r')) > w for l in lines): return None   # (a word too long for the line)
    n = len(lines); tall = n * LH[font] - (LH[font] - (6 if font == 0 else LH[font] - 2)) + sum(LH[font] // 2 for l in lines if l.startswith('\r'))
    if tall > h: return None
    g = 6 if font == 0 else LH[font] - 2; top = 4 + (h - tall) // 2; y = 0
    for l in lines:                                  # (as the game does: a long line low enough to hit the B lifts the words up)
        if l.startswith('\r'): y += LH[font] // 2
        if fwidth(font, l.lstrip("\r")) > 55 and top + y + g > 47: top = 47 - y - g
        y += LH[font]
    if top < 4: return None                          # (no room to lift them: try another way)
    for l in lines:
        for c in l.lstrip('\r'):
            if c != ' ' and c not in sf.CHARS: PROBLEMS.append(('no letter for', c, l))
    return lines
def page(*paras, see=True):                           # paragraphs, a blank line between; * = his third eye opens
    k = NPAGE[0]; NPAGE[0] += 1
    big = [2, 1] if k % 2 else [1, 2]                 # (the fonts take turns, and so does the frame)
    frame = False                                    # (no frames round the words: the whole screen has a border instead)
    for font in big + [0]:
        for fr in [False]:
            lines = layout(paras, font, fr)
            if lines is not None: return ('*' if see else '') + chr(1 + font + 4 * fr) + '\n'.join(lines)
    for g in ('half', False):                          # (a long one: half a line between its parts, or none)
        lines = layout(paras, 0, False, gap=g)
        if lines is not None: break
    if os.environ.get('TIGHT'): print('tight', g, paras)
    if lines is not None: return ('*' if see else '') + chr(1) + '\n'.join(lines)
    PROBLEMS.append(('does not fit', paras)); return ''
P = []; NAMES = {}; PROBLEMS = []
def add(name, pages):
    NAMES[name] = len(P); P.extend(pages)

# fixed things he says
MAXH[0] = 38; add('P_HELLO', [page('Hello there!', 'Let\'s find out all about YOU. Ready?', see=False)]); MAXH[0] = 56
add('P_TODAY', [page('First, what\'s the date today?', 'Arrows to set it. B when it is right.', see=False)])
add('P_BIRTH', [page('Now, when is your birthday?', see=False)])
MAXH[0] = 38; add('P_OPEN', [page('Ooh, fun!', 'Let\'s see what makes you YOU!')]); MAXH[0] = 56
add('P_END', [page('And that\'s you!', 'Come back and play again any time.', see=False)])
add('P_BADDATE', [page('Hold on, that hasn\'t happened yet!', 'Try again.', see=False)])
# the day of the week
add('P_WEEK', [page('You were born on a ' + d + '.', RHYMES[i]) for i, d in enumerate(WEEKDAYS)])
# the month: birthstone and flower, then where its name comes from
add('P_MONTH', [q for m in range(12) for q in (page('Your flower is ' + FLOWERS[m] + '.', 'Your birthstone is ' + BIRTHSTONES[m] + '.'), page(MONTHNAMES[m]))])
# star signs: 6 pages each
def sign_pages(i):
    e, r, l1, l2, bw, d, n = ASTRO[i]
    return [page(['BORN UNDER', SIGNS[i] + ',', CREATURES[i] + '.'], SIGN_LINES[i]),
            page('Your element is ' + ELEMENTS4[e] + '.', 'Your ruler is ' + PLANETS[r] + '.'),
            page('You are ' + TRAITS[i] + '.'),
            page(['YOU GET ALONG', 'BEST WITH', SIGNS[l1] + ' AND', SIGNS[l2] + '.'], ['WATCH OUT FOR', SIGNS[bw] + '!']),
            page('Your lucky number is ' + str(n) + '.', 'Your lucky day is ' + DAYNAMES[d] + '.')]
add('P_SIGN', [q for i in range(12) for q in sign_pages(i)])
# the Chinese zodiac: element + animal, then the animal, the element, its friends
add('P_CHINA', [page(['IN THE CHINESE', 'CALENDAR, YOU', ('ARE AN ' if ELEMENTS5[e][0] in 'AEIOU' else 'ARE A ') + ELEMENTS5[e]] + wrap(ANIMALS[a] + '.'), 'The year of the ' + ANIMALS[a] + '.') for e in range(5) for a in range(12)])
add('P_ANIMAL', [page(ANIMAL_TRAITS[a]) for a in range(12)])
add('P_ELEM', [page(ELEMENT_TRAITS[e]) for e in range(5)])
add('P_FRIEND', [page('Your truest friends are born in the years of the ' + ANIMALS[f1] + ' and the ' + ANIMALS[f2] + '.') for f1, f2 in FRIENDS])
# life path numbers: 1-9, then 11, 22, 33
LP = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22, 33]
add('P_LIFE', [page('Your life path number is ' + str(n) + '.', LIFEPATH[n]) for n in LP])
# generations: who you are, then 3 facts
add('P_GEN', [q for g, (name, a, b, fs) in enumerate(GENS) for q in [page(['YOU ARE', ('AN ' if name[0] in 'AEIOU' else 'A ') + name + '.'], 'Born ' + str(a) + ' to ' + str(b) + '.')] + [page(f) for f in fs]])
# the year you were born: 3 facts each
add('P_YEAR', [page(['IN ' + str(y) + ','], f) for y in range(1946, 2027) for f in YEARS[y]])

# how common your birthday is, then a special day on it (or your half birthday), for each of the 366
import special
ML = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
DATES = [(m + 1, d + 1) for m in range(12) for d in range(ML[m])]
def ordinal(n): return str(n) + ('th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th'))
def rank_page(m, d):
    r = special.RANK[(m, d)]                          # 1 = the most common of the 366
    if r == 1: return page(['SUPER COMMON!'], 'Yours is the MOST common birthday of all 366.')
    if r == 366: return page(['SUPER RARE!'], 'Yours is the RAREST birthday of all 366.')
    k, word = (r, 'COMMON') if r <= 183 else (367 - r, 'RARE')
    if 140 < k: return page(['RIGHT IN THE', 'MIDDLE!'], 'About half of all birthdays are rarer than yours.')
    how = ['SUPER ' + word + '!'] if k <= 20 else ['VERY ' + word + '!'] if k <= 80 else ['FAIRLY ' + word + '!']
    return page(how, 'Out of 366 days, yours is the ' + ordinal(k) + ' ' + ('most common' if word == 'COMMON' else 'rarest') + ' birthday.')
ITS = ('Independence', 'National', 'Republic', 'Constitution', 'Statehood', 'Union', 'Unity', 'Liberation', 'Foundation', 'Freedom', 'Flag', 'Great')
def special_page(m, d):                               # something special on every birthday: a world day, a country's big day, or someone famous
    if (m, d) in special.WORLD:
        name, why = special.WORLD[(m, d)]
        return page('Your birthday is ' + name + '!', why)
    if (m, d) in special.NATIONAL:
        c, n = special.NATIONAL[(m, d)][0]
        C = c.upper(); C = C[4:] if C.startswith('THE ') and C[4:] not in ('BAHAMAS', 'GAMBIA') else C
        if n.split()[0] in ITS: return page('Your birthday is ' + C + ("'" if C.endswith('S') else "'S") + ' ' + n.upper() + '!', 'Party time!')
        return page('Your birthday is ' + n.upper() + ' in ' + c.upper() + '!', 'Party time!')
    who, why = special.PEOPLE[(m, d)]
    if who == 'E': return page(why)
    return page(['BIRTHDAY TWIN!'], who + '. ' + why)
# playing as two: are you a match?
MAXH[0] = 38; add('P_HELLO2', [page('Hello, you two!', "Let's test your compatibility. Ready?", see=False)]); MAXH[0] = 56
add('P_BIRTH1', [page('Player 1, when is your birthday?', see=False)])
MAXH[0] = 38; add('P_BIRTH2', [page('Now player 2. When is your birthday?', see=False)]); MAXH[0] = 56
MAXH[0] = 38; add('P_MOPEN', [page('Ooh, a pair!', "Let's test your compatibility.")]); MAXH[0] = 56
# two of you: how each part matches, and why (a first byte 0x80 + part * 4 + rating: 0 GREAT, 1 GOOD, 2 OK, 3 POOR)
def rated(part, r, pg): return chr(0x80 + part * 4 + r) + pg
SIGN_EL = [a[0] for a in ASTRO]                       # each sign's element (FIRE, EARTH, AIR, WATER)
def sign_pair(a, b):                                  # Western astrology: the angle between the signs, and their elements
    d = (b - a) % 12; d = min(d, 12 - d); ea, eb = ELEMENTS4[SIGN_EL[a]], ELEMENTS4[SIGN_EL[b]]
    head = SIGNS[a] + ' and ' + SIGNS[b] + '.'
    kind = ['The same sign.', 'Next door signs.', 'Two signs apart: a sextile.', 'Three signs apart: a square.', 'Four signs apart: a trine.', 'Five signs apart: a quincunx.', 'Opposite signs.'][d]
    why = [(1, 'You understand each other, but share the same flaws.'),
           (2, ea + ' and ' + eb + ' see life differently. It takes work.'),
           (1, ea + ' and ' + eb + ' feed each other. Easy and friendly.'),
           (3, ea + ' and ' + eb + ' rub the wrong way. Expect friction.'),
           (0, 'Both ' + ea + ' signs, in natural harmony.'),
           (3, 'Little in common. You must keep adjusting.'),
           (2, 'A strong pull, but you want different things.')][d]
    return page(head, kind), rated(0, why[0], page(why[1]))
HARMONY = [1, 0, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2]       # the six harmonies (secret friends): Rat-Ox, Tiger-Pig, Rabbit-Dog, Dragon-Rooster, Snake-Monkey, Horse-Goat
HARM = [7, 6, 5, 4, 3, 2, 1, 0, 11, 10, 9, 8]          # the six harms: Rat-Goat, Ox-Horse, Tiger-Snake, Rabbit-Dragon, Monkey-Pig, Rooster-Dog
def animal_pair(a, b):                                # the Chinese zodiac: allies, secret friends, clashes and harms
    head = ANIMALS[a] + ' and ' + ANIMALS[b] + '.'
    if a == b: k, r, w = 'The same animal.', 2, 'You get each other, but can be too alike.'
    elif (b - a) % 4 == 0: k, r, w = 'Allies: the same trine of three animals.', 0, 'Allies think alike and lift each other up.'
    elif HARMONY[a] == b: k, r, w = 'Secret friends: a harmony pair.', 0, 'A quiet, deep bond that lasts.'
    elif (b - a) % 12 == 6: k, r, w = 'Opposites: a clash pair.', 3, 'The hardest match in the Chinese zodiac.'
    elif HARM[a] == b: k, r, w = 'A harm pair.', 3, 'Small hurts and quarrels build up.'
    else: k, r, w = 'No special bond.', 2, 'Nothing for or against you. It is up to you.'
    return page(head, k), rated(1, r, page(w))
FEEDS = ['feeds', 'makes', 'grows', 'carries', 'feeds']      # the cycle of creation: wood feeds fire, fire makes earth, earth grows metal, metal carries water, water feeds wood
BEATS = ['breaks', 'melts', 'blocks', 'cuts', 'puts out']    # the cycle of control: wood breaks earth, fire melts metal, earth blocks water, metal cuts wood, water puts out fire
def elem_pair(a, b):                                  # the five elements of your birth years
    if a == b: return rated(2, 1, page('Both ' + ELEMENTS5[a] + ' years.', 'The same element. Steady and familiar.'))
    for x, y in ((a, b), (b, a)):
        if (x + 1) % 5 == y: return rated(2, 0, page(ELEMENTS5[x] + ' ' + FEEDS[x] + ' ' + ELEMENTS5[y] + '.', 'The cycle of creation. You help each other grow.'))
        if (x + 2) % 5 == y: return rated(2, 3, page(ELEMENTS5[x] + ' ' + BEATS[x] + ' ' + ELEMENTS5[y] + '.', 'The cycle of control. One holds the other back.'))
def life_pair(a, b):                                  # numerology: 1 5 7 free thinkers, 2 4 8 builders, 3 6 9 creators
    na, nb = LP[a], LP[b]; ra, rb = [n if n < 10 else sum(map(int, str(n))) for n in (na, nb)]
    g = lambda n: 0 if n in (1, 5, 7) else 1 if n in (2, 4, 8) else 2
    T = ['FREE THINKER', 'BUILDER', 'CREATOR']
    head = 'Life paths ' + str(na) + ' and ' + str(nb) + '.'
    kind = 'Two ' + T[g(ra)] + 'S.' if g(ra) == g(rb) else 'A ' + T[g(ra)] + ' and a ' + T[g(rb)] + '.'
    if ra == rb: r, w = 1, 'The same path. You want the same things.'
    elif g(ra) == g(rb): r, w = 0, 'Numbers in the same group make a natural team.'
    elif {g(ra), g(rb)} == {0, 1}: r, w = 3, 'Freedom and order pull you different ways.'
    else: r, w = 2, 'Different groups, but they can meet halfway.'
    return page(head, kind), rated(3, r, page(w))
for tag, f, n in (('SIGN', sign_pair, 12), ('ANIMAL', animal_pair, 12), ('LIFE', life_pair, 12)):
    pairs = [f(a, b) for a in range(n) for b in range(n)]
    add('P_M' + tag, [q[0] for q in pairs]); add('P_M' + tag + 'WHY', [q[1] for q in pairs])
add('P_MRARE', [page(['THE SAME', 'BIRTHDAY!'], 'What are the odds?'), page(['PLAYER 1 HAS', 'THE RARER', 'BIRTHDAY!']), page(['PLAYER 2 HAS', 'THE RARER', 'BIRTHDAY!'])])
add('P_MTRUTH', [page('And now, the moment of truth.', 'Your compatibility is...')])
# his last word on the two of you, for every mix of the four verdicts (index: stars*64 + chinese*16 + elements*4 + life paths)
GOODP = ['Your stars align.', 'Your animals get along.', 'Your elements help.', 'Your paths agree.']
BADP = ['your stars clash.', 'your animals clash.', 'your elements fight.', 'your paths split.']
MEHP = ['your stars are lukewarm.', 'your animals shrug.', 'your elements are lukewarm.', 'your paths shrug.']
def comment(v):
    s = sum([25, 19, 13, 5][r] for r in v); band = (s < 80) + (s < 62) + (s < 44)
    if len(set(v)) == 1:
        return page(['', "Good on every count. A rare pair.", "Nothing for you, nothing against you.", "Four out of four against you. I have rarely seen worse."][v[0]] if v[0] else 'Four out of four! I have rarely seen a pair like this.',
                    ['Hold on to each other.', 'A good pair.', 'It is up to you two.', 'Be careful.'][band])
    best = v.index(min(v)); worst = len(v) - 1 - v[::-1].index(max(v))
    bad = BADP[worst] if v[worst] == 3 else MEHP[worst]
    mid = GOODP[best] + ' But ' + bad if v[best] <= 1 else bad[0].upper() + bad[1:]
    return page(mid, ['Hold on to each other.', 'A good pair.', 'It could go either way.', 'Be careful, you two.'][band])
add('P_MWORD', [comment([a, b, c, d]) for a in range(4) for b in range(4) for c in range(4) for d in range(4)])
add('P_MELEM', [elem_pair(a, b) for a in range(5) for b in range(5)])
add('P_MEND', [page("And that's you two!", 'Come back and play again any time.', see=False)])
add('P_RANK', [rank_page(m, d) for m, d in DATES])
add('P_SPECIAL', [special_page(m, d) for m, d in DATES])

if PROBLEMS:
    for q in PROBLEMS: print(*q)
    sys.exit('%d pages do not fit' % len(PROBLEMS))
# the visions: pictures shown in his place (FX bitmaps: width, height, then each frame 8 rows to a byte, column by column)
import gems, visions
def fxbmp(frames):
    w, h = frames[0].size; out = bytearray([w >> 8, w & 255, h >> 8, h & 255])
    for im in frames:
        for pg in range((h + 7) // 8):
            for x in range(w): out.append(sum(1 << k for k in range(8) if pg * 8 + k < h and im.getpixel((x, pg * 8 + k))))
    return bytes(out)
PICS = [('FX_GEMS', [f for g in gems.frames() for f in g]), ('FX_HOURGLASS', visions.hourglass()), ('FX_HEART', visions.heart()),
        ('FX_MOON', visions.moons()), ('FX_CAKE', visions.cake()), ('FX_PAPER', visions.paper()),
        ('FX_GLYPHS', visions.glyphs()), ('FX_LANTERNS', visions.lanterns()), ('FX_BEASTS', visions.beasts()), ('FX_FLOWERS', visions.flowers()), ('FX_ELEMS', visions.elements()),
        ('FX_MIRROR', visions.mirror()), ('FX_CLOVER', visions.clover()), ('FX_GENICON', visions.genicons()), ('FX_ZCHARS', visions.zodiac_chars()), ('FX_MEUS', __import__('meus').frames()), ('FX_TITLE', [__import__('titlecyber').title()])]
# ---- pack: an index of where each page starts (3 bytes each), then the pages (each ends with a 0)
blob = bytearray(); offs = []
for p in P: offs.append(len(blob)); blob += p.encode('latin-1') + b'\0'
idx = bytearray()
for o in offs: o += 3 * len(P); idx += bytes([o & 255, o >> 8 & 255, o >> 16])
data = idx + blob
picdefs = ''
ranks = bytes(b for m, d in DATES for b in (special.RANK[(m, d)] & 255, special.RANK[(m, d)] >> 8))
picdefs += 'constexpr uint24_t FX_RANKS = 0x%06X;   // how common each birthday is (1 the most), 2 bytes each, Jan 1 first\n' % len(data); data += ranks
for name, frames in PICS: picdefs += 'constexpr uint24_t %s = 0x%06X;   // %dx%d, %d frames\n' % (name, len(data), frames[0].size[0], frames[0].size[1], len(frames)); data += fxbmp(frames)
while len(data) % 4096: data.append(0xFF)
OUT = os.path.join(here, '..', 'PastFuture')
os.makedirs(os.path.join(OUT, 'fxdata'), exist_ok=True)
open(os.path.join(OUT, 'fxdata', 'fxdata-data.bin'), 'wb').write(data)
open(os.path.join(OUT, 'fxdata', 'fxdata-save.bin'), 'wb').write(b'\xff' * 4096)
open(os.path.join(OUT, 'fxdata', 'fxdata.bin'), 'wb').write(data + b'\xff' * 4096)
dpage = 0x10000 - (len(data) + 4096) // 256; spage = 0x10000 - 16
h = '// generated by art/pages.py - do not edit\n#pragma once\n#include <ArduboyFX.h>\n'
h += 'constexpr uint16_t FX_DATA_PAGE = 0x%04X;   // %d pages, %d bytes\nconstexpr uint16_t FX_SAVE_PAGE = 0x%04X;   // (remembers today\'s date)\n' % (dpage, len(P), len(data), spage)
h += ''.join('constexpr uint16_t %s = %d;\n' % (k, v) for k, v in NAMES.items()) + picdefs
h += 'const uint8_t LIFEPATHS[] PROGMEM = { %s };\n' % ', '.join(map(str, LP))
c = [cny(y) for y in range(1946, 2027)]
h += 'const uint8_t CNY[] PROGMEM = {   // Chinese New Year 1946-2026, as the day of the year (32 = February 1st)\n  %s };\n' % ', '.join(str((d.month - 1) * 31 + d.day) for d in c)
h += 'const uint8_t LUCKY[] PROGMEM = { %s };   // each sign\'s lucky number\n' % ', '.join(str(a[6]) for a in ASTRO)
h += 'const uint8_t SIGN_START[] PROGMEM = { %s };   // the day in each month the next star sign begins\n' % ', '.join(map(str, SIGN_START))
h += 'const uint8_t GEN_FROM[] PROGMEM = { %s };   // the first year of each generation, less 1900\n' % ', '.join(str(g[1] - 1900) for g in GENS)
def names(arr, tag):
    global h
    h += ''.join('const char %s%d[] PROGMEM = "%s";\n' % (tag, i, n) for i, n in enumerate(arr))
    h += 'const char* const %sNAMES[] PROGMEM = { %s };\n' % (tag, ', '.join('%s%d' % (tag, i) for i in range(len(arr))))
import stars                                       # the constellations: for each sign, its stars then its lines
sx, so = [], []
for n in stars.ORDER:
    pts, ln = stars.fit(n); so.append(len(sx)); sx += [len(pts), len(ln)] + [v for q in pts for v in q] + [v for q in ln for v in q]
so.append(len(sx))
h += 'const uint8_t STARMAP[] PROGMEM = { %s };\nconst uint16_t STARAT[] PROGMEM = { %s };\n' % (', '.join(map(str, sx)), ', '.join(map(str, so)))
fc = sf.CHARS
for fi, g in enumerate(bigfonts.FONTS):              # the two bigger fonts: for each letter its width, then its columns (16 rows a column)
    cols, offs, wid = [], [], []
    for c in ' ' + fc: offs.append(len(cols)); wid.append(len(g.get(c, [0, 0, 0]))); cols += g.get(c, [0, 0, 0])
    h += 'const uint8_t BF%dW[] PROGMEM = { %s };\nconst uint16_t BF%dO[] PROGMEM = { %s };\nconst uint16_t BF%dC[] PROGMEM = { %s };\n' % (fi, ', '.join(map(str, wid)), fi, ', '.join(map(str, offs)), fi, ', '.join(map(str, cols)))
h += 'const char BFCH[] PROGMEM = " %s";   // the letters in the bigger fonts, in order\n' % fc.replace("'", "\\'")
names(SIGNS, 'SIGN'); names(ANIMALS, 'ANIMAL'); names(ELEMENTS5, 'ELEM'); names([g[0] for g in GENS], 'GEN')
open(os.path.join(OUT, 'fxdata.h'), 'w').write(h)
print(len(P), 'pages,', len(data), 'bytes on the FX chip')
if __name__ == '__main__' and '-v' in sys.argv:
    for name, i in NAMES.items(): print(name, '\n' + P[i] + '\n')
