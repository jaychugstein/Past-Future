# The 12 zodiac constellations from real star positions (right ascension in hours, declination in degrees),
# projected and scaled to fit his panel. Each: stars, then the lines that join them (drawn in that order).
import math
C = {
 'CAPRICORN': ([('alpha',20.30,-12.5),('beta',20.35,-14.8),('psi',20.77,-25.3),('omega',20.87,-26.9),('zeta',21.45,-22.4),('delta',21.78,-16.1),('gamma',21.67,-16.7),('iota',21.37,-16.8),('theta',21.10,-17.2)],
               [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,1)]),
 'AQUARIUS': ([('eps',20.80,-9.5),('beta',21.53,-5.6),('alpha',22.10,-0.3),('gamma',22.36,-1.4),('zeta',22.48,0.0),('eta',22.58,-0.1),('theta',22.28,-7.8),('lambda',22.88,-7.6),('delta',22.91,-15.8),('phi',23.24,-6.0),('psi',23.27,-9.1)],
              [(0,1),(1,2),(2,3),(3,4),(4,5),(2,6),(6,7),(7,8),(7,9),(9,10)]),
 'PISCES': ([('alpha',2.03,2.8),('nu',1.69,5.5),('mu',1.50,6.1),('zeta',1.23,7.6),('eps',1.05,7.9),('delta',0.81,7.6),('omega',-0.02,6.9),('iota',-0.33,5.6),('theta',-0.53,6.4),('gamma',-0.72,3.3),('kappa',-0.55,1.3),('lambda',-0.30,1.8),
             ('omicron',1.76,9.2),('eta',1.52,15.3),('rho',1.43,19.2),('phi',1.23,24.6),('tau',1.19,30.1),('ups',1.33,27.3)],
            [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,9),(9,10),(10,11),(11,7),(0,12),(12,13),(13,14),(14,15),(15,16),(16,17),(17,15)]),
 'ARIES': ([('41',2.83,27.3),('hamal',2.12,23.5),('sheratan',1.91,20.8),('mesarthim',1.89,19.3)], [(0,1),(1,2),(2,3)]),
 'TAURUS': ([('aldebaran',4.60,16.5),('zeta',5.63,21.1),('elnath',5.44,28.6),('eps',4.48,19.2),('delta',4.38,17.5),('gamma',4.33,15.6),('lambda',4.01,12.5),('omicron',3.41,9.0),('pleiad1',3.79,24.1),('pleiad2',3.75,24.4),('pleiad3',3.77,23.9)],
            [(1,0),(0,5),(5,6),(6,7),(2,3),(3,4),(4,5)]),
 'GEMINI': ([('castor',7.58,31.9),('pollux',7.75,28.0),('tau',7.19,30.2),('eps',6.73,25.1),('mu',6.38,22.5),('eta',6.25,22.5),('ups',7.60,26.9),('delta',7.34,22.0),('zeta',7.07,20.6),('gamma',6.63,16.4),('lambda',7.30,16.5),('xi',6.75,12.9)],
            [(0,2),(2,3),(3,4),(4,5),(1,6),(6,7),(7,8),(8,9),(7,10),(9,11),(0,1)]),
 'CANCER': ([('iota',8.78,28.8),('gamma',8.72,21.5),('delta',8.75,18.2),('alpha',8.97,11.9),('beta',8.28,9.2)], [(0,1),(1,2),(2,3),(2,4)]),
 'LEO': ([('regulus',10.14,12.0),('eta',10.12,16.8),('algieba',10.33,19.8),('zeta',10.28,23.4),('mu',9.88,26.0),('eps',9.76,23.8),('zosma',11.24,20.5),('denebola',11.82,14.6),('chertan',11.24,15.4)],
         [(0,1),(1,2),(2,3),(3,4),(4,5),(2,6),(6,7),(7,8),(8,0)]),
 'VIRGO': ([('spica',13.42,-11.2),('beta',11.85,1.8),('eta',12.33,-0.7),('porrima',12.69,-1.4),('delta',12.93,3.4),('vindemiatrix',13.04,11.0),('zeta',13.58,-0.6),('iota',14.27,-6.0),('mu',14.72,-5.7)],
           [(1,2),(2,3),(3,0),(3,4),(4,5),(4,6),(6,0),(6,7),(7,8)]),
 'LIBRA': ([('alpha',14.85,-16.0),('beta',15.28,-9.4),('gamma',15.59,-14.8),('sigma',15.07,-25.3),('ups',15.62,-28.1)], [(0,1),(1,2),(2,0),(0,3),(2,4)]),
 'SCORPIO': ([('antares',16.49,-26.4),('beta',16.09,-19.8),('delta',16.01,-22.6),('pi',15.98,-26.1),('sigma',16.35,-25.6),('tau',16.60,-28.2),('eps',16.84,-34.3),('mu',16.86,-38.0),('zeta',16.90,-42.4),('eta',17.20,-43.2),('theta',17.62,-43.0),('iota',17.79,-40.1),('kappa',17.71,-39.0),('lambda',17.56,-37.1)],
             [(1,2),(2,3),(2,4),(4,0),(0,5),(5,6),(6,7),(7,8),(8,9),(9,10),(10,11),(11,12),(12,13)]),
 'SAGITTARIUS': ([('nunki',18.92,-26.3),('kausaus',18.40,-34.4),('kausmed',18.35,-29.8),('kausbor',18.47,-25.4),('ascella',19.04,-29.9),('tau',19.12,-27.7),('phi',18.76,-27.0),('alnasl',18.10,-30.4),('eta',18.29,-36.8)],
                 [(7,2),(2,1),(1,7),(2,3),(3,6),(6,2),(1,4),(4,6),(6,0),(0,5),(5,4),(1,8)]),
}
ORDER = ['CAPRICORN','AQUARIUS','PISCES','ARIES','TAURUS','GEMINI','CANCER','LEO','VIRGO','LIBRA','SCORPIO','SAGITTARIUS']
def fit(name, W=42, H=54, ox=3, oy=5):
    st, ln = C[name]
    dec0 = sum(s[2] for s in st) / len(st); k = math.cos(math.radians(dec0))
    pts = [(-s[1] * 15 * k, -s[2]) for s in st]
    x0 = min(p[0] for p in pts); x1 = max(p[0] for p in pts); y0 = min(p[1] for p in pts); y1 = max(p[1] for p in pts)
    sc = min(W / max(x1 - x0, 1), H / max(y1 - y0, 1))
    cx, cy = ox + W / 2, oy + H / 2
    return [(round(cx + (p[0] - (x0 + x1) / 2) * sc), round(cy + (p[1] - (y0 + y1) / 2) * sc)) for p in pts], ln
if __name__ == '__main__':
    from PIL import Image, ImageDraw
    sheet = Image.new('1', (52 * 12, 64))
    for i, n in enumerate(ORDER):
        pts, ln = fit(n); d = ImageDraw.Draw(sheet)
        for a, b in ln: d.line([(pts[a][0] + 52 * i, pts[a][1]), (pts[b][0] + 52 * i, pts[b][1])], fill=1)
        for x, y in pts: d.rectangle([x + 52 * i - 1, y - 1, x + 52 * i + 1, y + 1], fill=1)
    sheet.resize((sheet.width * 3, 192), Image.NEAREST).save('/tmp/claude-0/-home-claude/49fb13ae-6b6b-5afd-b74e-937abad25348/scratchpad/em/const.png')
