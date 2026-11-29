# Brute force za K. Keychain (mali n). Ispisuje samo optimalni R.
# Kandidati za središte: sjecišta SVIH parova simetrala (to uključuje sva središta opisanih
# kružnica); za svaki se egzaktno (razlomci) nađu najdalja i najbliža točka. Pravac: polovica
# najmanje širine po svim smjerovima određenima parom točaka.
import sys
from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec = 60

def dsqrt(fr):
    return (Decimal(fr.numerator) / Decimal(fr.denominator)).sqrt()

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    P = [(int(data[1 + 2 * i]), int(data[2 + 2 * i])) for i in range(n)]
    best = None
    # pravac
    if n <= 2:
        best = Decimal(0)
    for i in range(n):
        for j in range(i + 1, n):
            dx, dy = P[j][0] - P[i][0], P[j][1] - P[i][1]
            s = [-dy * x + dx * y for x, y in P]
            w = (Decimal(max(s) - min(s)) / Decimal(dx * dx + dy * dy).sqrt()) / 2
            if best is None or w < best:
                best = w
    # kružnica
    lines = []
    for i in range(n):
        for j in range(i + 1, n):
            a, b = 2 * (P[j][0] - P[i][0]), 2 * (P[j][1] - P[i][1])
            c = P[j][0] ** 2 + P[j][1] ** 2 - P[i][0] ** 2 - P[i][1] ** 2
            lines.append((a, b, c))
    seen = set()
    for u in range(len(lines)):
        a1, b1, c1 = lines[u]
        for v in range(u + 1, len(lines)):
            a2, b2, c2 = lines[v]
            Z = a1 * b2 - a2 * b1
            if Z == 0:
                continue
            O = (F(c1 * b2 - c2 * b1, Z), F(a1 * c2 - a2 * c1, Z))
            if O in seen:
                continue
            seen.add(O)
            d2 = [(O[0] - x) ** 2 + (O[1] - y) ** 2 for x, y in P]
            mx, mn = max(d2), min(d2)
            if mx == mn:
                r = Decimal(0)
            else:
                r = dsqrt(mx - mn) ** 2 / (dsqrt(mx) + dsqrt(mn)) / 2
            if r < best:
                best = r
    print('%.15f' % best)

main()
