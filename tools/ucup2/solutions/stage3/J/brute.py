# Brute force za "Find the Gap" (mali n, male koordinate).
# 1) Egzaktno (razlomci): normale biramo izravno iz tocaka - ravnina kroz tri
#    tocke (i, j, k) ili dva brida (i, j), (k, l) - i uzimamo najmanju sirinu.
# 2) Neovisna numericka provjera tvrdnje o kandidatima: lokalno pretrazivanje
#    po svim smjerovima na sferi ne smije naci uzi procjep, a mora se
#    pribliziti nadenom minimumu. Ako provjera padne, program zavrsava greskom.
import sys, math, random
from fractions import Fraction
from decimal import Decimal, getcontext
from itertools import combinations

getcontext().prec = 50


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    p = [tuple(int(t) for t in data[1 + 3 * i:4 + 3 * i]) for i in range(n)]

    def width2(c):  # kvadrat sirine u smjeru c, egzaktno
        pr = [dot(c, q) for q in p]
        return Fraction((max(pr) - min(pr)) ** 2, dot(c, c))

    best = None
    # ravnina kroz tri tocke
    for i, j, k in combinations(range(n), 3):
        c = cross(sub(p[j], p[i]), sub(p[k], p[i]))
        if c != (0, 0, 0):
            w = width2(c)
            if best is None or w < best:
                best = w
    # dva brida
    for (i, j), (k, l) in combinations(list(combinations(range(n), 2)), 2):
        c = cross(sub(p[j], p[i]), sub(p[l], p[k]))
        if c != (0, 0, 0):
            w = width2(c)
            if best is None or w < best:
                best = w
    if best is None:
        best = Fraction(0)
    ans = (Decimal(best.numerator) / Decimal(best.denominator)).sqrt()

    # numericka provjera po cijeloj sferi smjerova
    def width(u):
        l = math.sqrt(dot(u, u))
        pr = [dot(u, q) for q in p]
        return (max(pr) - min(pr)) / l

    rnd = random.Random(12345 + n + sum(map(sum, p)))
    a = float(ans)
    found = float('inf')
    for _ in range(40):
        u = [rnd.gauss(0, 1) for _ in range(3)]
        l = math.sqrt(dot(u, u))
        u = [t / l for t in u]
        cur = width(u)
        step = 0.5
        while step > 1e-7:
            improved = False
            for _ in range(12):
                w = [u[t] + step * rnd.gauss(0, 1) for t in range(3)]
                l = math.sqrt(dot(w, w))
                if l < 1e-9:
                    continue
                w = [t / l for t in w]
                cw = width(w)
                if cw < cur:
                    cur, u, improved = cw, w, True
            if not improved:
                step *= 0.5
        found = min(found, cur)
    if found < a - 1e-7:
        sys.exit('numericko pretrazivanje naslo uzi procjep: %.12f < %.12f' % (found, a))
    if found > a + 1e-3:
        sys.exit('numericko pretrazivanje nije doseglo minimum: %.12f > %.12f' % (found, a))

    print('%.15f' % ans)


main()
