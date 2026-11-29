# Checker: prvi broj mora biti jednak optimalnom broju lovaca (iz očekivanog izlaza, a uvijek
# i iz zatvorene formule koja je brute forceom provjerena na svim malim pločama), a ispisana
# polja moraju biti unutar ploče i nikoja dva ne smiju dijeliti dijagonalu.
import sys

inp, exp, got = sys.argv[1], sys.argv[2], sys.argv[3]
n, m = map(int, open(inp).read().split())

def formula(n, m):
    if n > m:
        n, m = m, n
    if n == 1:
        return m
    if n == m:
        return 2 * n - 2
    return n + m - 1 if n % 2 == 1 or m % 2 == 1 else n + m - 2

g = open(got).read().split()
try:
    g = list(map(int, g))
except ValueError:
    print("izlaz nije cjelobrojan"); sys.exit(1)
if not g or len(g) != 1 + 2 * g[0]:
    print("pogrešan broj tokena u izlazu"); sys.exit(1)
k = g[0]
if exp != '-':
    ke = int(open(exp).read().split()[0])
    if k != ke:
        print("ispisano %d lovaca, optimalno %d" % (k, ke)); sys.exit(1)
if k != formula(n, m):
    print("ispisano %d lovaca, formula daje %d" % (k, formula(n, m))); sys.exit(1)
zbroj, razlika = set(), set()
for t in range(k):
    i, j = g[1 + 2 * t], g[2 + 2 * t]
    if not (1 <= i <= n and 1 <= j <= m):
        print("polje (%d, %d) izvan ploče" % (i, j)); sys.exit(1)
    if i + j in zbroj or i - j in razlika:
        print("lovac na (%d, %d) napada drugog lovca" % (i, j)); sys.exit(1)
    zbroj.add(i + j); razlika.add(i - j)
sys.exit(0)
