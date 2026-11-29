# Checker: python3 check.py <ulaz> <očekivani izlaz> <dobiveni izlaz>
# Iz očekivanog izlaza čita samo prvi broj (najmanju energiju). Dobiveni put simulira:
# provjerava format, granice koordinata, da plus spaja obje točke i da put završava u (xe, ye);
# stvarna energija puta i ispisana energija smiju se od optimuma razlikovati najviše 1e-3.
import math, sys

def fail(msg):
    print(msg); sys.exit(1)

inp = open(sys.argv[1]).read().split()
n, t = int(inp[0]), int(inp[1])
ax, ay, bx, by = map(int, inp[2:6])
plus = [(int(inp[6 + 2 * i]), int(inp[7 + 2 * i])) for i in range(n)]
best = float(open(sys.argv[2]).read().split()[0])
g = open(sys.argv[3]).read().split()
EPS = 1e-6
try:
    claimed = float(g[0]); k = int(g[1])
    if not 0 <= k <= 10000: fail('k izvan granica')
    if len(g) != 2 + 3 * k: fail('krivi broj tokena')
    cx, cy, cost = float(ax), float(ay), 0.0
    for m in range(k):
        p = int(g[2 + 3 * m]); x = float(g[3 + 3 * m]); y = float(g[4 + 3 * m])
        if not (math.isfinite(x) and math.isfinite(y) and -EPS <= x <= 100 + EPS and -EPS <= y <= 100 + EPS):
            fail('koordinata izvan [0, 100]')
        if p == 0:
            cost += math.hypot(x - cx, y - cy)
        elif 1 <= p <= n:
            px, py = plus[p - 1]
            on_cur = abs(cx - px) <= EPS or abs(cy - py) <= EPS
            on_nxt = abs(x - px) <= EPS or abs(y - py) <= EPS
            if not (on_cur and on_nxt): fail('plus %d ne spaja točke u potezu %d' % (p, m + 1))
            cost += t
        else:
            fail('nepostojeći plus')
        cx, cy = x, y
    if abs(cx - bx) > EPS or abs(cy - by) > EPS: fail('put ne završava na izložbi')
except (ValueError, IndexError):
    fail('neispravan format')
if abs(cost - best) > 1e-3: fail('energija puta %.6f, optimum %.6f' % (cost, best))
if abs(claimed - best) > 1e-3: fail('ispisana energija %.6f, optimum %.6f' % (claimed, best))
sys.exit(0)
