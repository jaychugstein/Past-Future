# Chinese New Year for each year: the second new moon after the winter solstice, counted in China's time (UTC+8).
# New moons by Jean Meeus' method (Astronomical Algorithms, ch. 49), the solstice by his ch. 27.
import math, datetime

def new_moon(k):                                   # Julian Ephemeris Day of new moon number k (k=0 is Jan 6 2000)
    T = k / 1236.85
    jde = 2451550.09766 + 29.530588861 * k + 0.00015437 * T**2 - 0.00000015 * T**3 + 0.00000000073 * T**4
    E = 1 - 0.002516 * T - 0.0000074 * T**2
    r = math.radians
    M = r(2.5534 + 29.10535670 * k - 0.0000014 * T**2 - 0.00000011 * T**3)
    Mp = r(201.5643 + 385.81693528 * k + 0.0107582 * T**2 + 0.00001238 * T**3 - 0.000000058 * T**4)
    F = r(160.7108 + 390.67050284 * k - 0.0016118 * T**2 - 0.00000227 * T**3 + 0.000000011 * T**4)
    O = r(124.7746 - 1.56375588 * k + 0.0020672 * T**2 + 0.00000215 * T**3)
    s = math.sin
    c = (-0.40720 * s(Mp) + 0.17241 * E * s(M) + 0.01608 * s(2 * Mp) + 0.01039 * s(2 * F) + 0.00739 * E * s(Mp - M)
         - 0.00514 * E * s(Mp + M) + 0.00208 * E * E * s(2 * M) - 0.00111 * s(Mp - 2 * F) - 0.00057 * s(Mp + 2 * F)
         + 0.00056 * E * s(2 * Mp + M) - 0.00042 * s(3 * Mp) + 0.00042 * E * s(M + 2 * F) + 0.00038 * E * s(M - 2 * F)
         - 0.00024 * E * s(2 * Mp - M) - 0.00017 * s(O) - 0.00007 * s(Mp + 2 * M) + 0.00004 * s(2 * Mp - 2 * F)
         + 0.00004 * s(3 * M) + 0.00003 * s(Mp + M - 2 * F) + 0.00003 * s(2 * Mp + 2 * F) - 0.00003 * s(Mp + M + 2 * F)
         + 0.00003 * s(Mp - M + 2 * F) - 0.00002 * s(Mp - M - 2 * F) - 0.00002 * s(3 * Mp + M) + 0.00002 * s(4 * Mp))
    return jde + c

def solstice_dec(year):                            # Julian Ephemeris Day of the December solstice (Meeus ch. 27, with the periodic terms)
    Y = (year - 2000) / 1000
    j0 = 2451900.05952 + 365242.74049 * Y - 0.06223 * Y**2 - 0.00823 * Y**3 + 0.00032 * Y**4
    T = (j0 - 2451545.0) / 36525
    W = math.radians(35999.373 * T - 2.47)
    dl = 1 + 0.0334 * math.cos(W) + 0.0007 * math.cos(2 * W)
    A = [485, 203, 199, 182, 156, 136, 77, 74, 70, 58, 52, 50, 45, 44, 29, 18, 17, 16, 14, 12, 12, 12, 9, 8]
    B = [324.96, 337.23, 342.08, 27.85, 73.14, 171.52, 222.54, 296.72, 243.58, 119.81, 297.17, 21.02, 247.54, 325.15, 60.93, 155.12, 288.79, 198.04, 199.76, 95.39, 287.11, 320.81, 227.73, 15.45]
    C = [1934.136, 32964.467, 20.186, 445267.112, 45036.886, 22518.443, 65928.934, 3034.906, 9037.513, 33718.147, 150.678, 2281.226,
         29929.562, 31555.956, 4443.417, 67555.328, 4562.452, 62894.029, 31436.921, 14577.848, 31931.756, 34777.259, 1222.114, 16859.074]
    S = sum(a * math.cos(math.radians(b + c * T)) for a, b, c in zip(A, B, C))
    return j0 + 0.00001 * S / dl

def china_date(jde):                               # the calendar date in China (UTC+8) of a moment (ignoring the ~1 minute of delta T)
    return (datetime.datetime(2000, 1, 1, 12) + datetime.timedelta(days=jde - 2451545.0, hours=8)).date()

def cny(year):
    sol = solstice_dec(year - 1)
    k = math.floor((sol - 2451550.09766) / 29.530588861) - 1
    moons = []
    while len(moons) < 2:
        jd = new_moon(k); k += 1
        if china_date(jd) > china_date(sol): moons.append(jd)
    return china_date(moons[1])

KNOWN = {1946: (2, 2), 1950: (2, 17), 1960: (1, 28), 1970: (2, 6), 1980: (2, 16), 1985: (2, 20), 1990: (1, 27), 1995: (1, 31), 2000: (2, 5),
         2005: (2, 9), 2010: (2, 14), 2015: (2, 19), 2020: (1, 25), 2021: (2, 12), 2022: (2, 1), 2023: (1, 22), 2024: (2, 10), 2025: (1, 29), 2026: (2, 17)}
if __name__ == '__main__':
    bad = 0
    for y, (m, d) in KNOWN.items():
        c = cny(y)
        if (c.month, c.day) != (m, d): print('MISMATCH', y, c, 'should be', m, d); bad += 1
    print('checked', len(KNOWN), 'known years, mismatches:', bad)
    print([str(cny(y)) for y in range(1946, 1956)])
