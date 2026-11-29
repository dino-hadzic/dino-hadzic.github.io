# Checker: python3 check.py <ulaz> <ocekivano|-> <dobiveno>
# Provjerava: k <= 6n, svaki dodani brid a -> c ima vec postojece a -> b i b -> c,
# svaki odgovor je put l -> r s najvise tri postojeca brida. Za n <= 400 dodatno provjerava
# da SVAKI par v < u ima put s najvise tri brida (neovisno o postavljenim upitima).
import sys
def fail(msg):
    print(msg); sys.exit(1)
def main():
    inp = open(sys.argv[1]).read().split()
    out = open(sys.argv[3]).read().split('\n')
    n = int(inp[0]); q = int(inp[1])
    qs = [(int(inp[2 + 2 * i]), int(inp[3 + 2 * i])) for i in range(q)]
    pos = 0
    try:
        k = int(out[pos]); pos += 1
    except Exception:
        fail('nema k')
    if k < 0 or k > 6 * n: fail('k = %d izvan [0, 6n]' % k)
    W = n + 1
    E = set(v * W + v + 1 for v in range(n))
    for i in range(k):
        try:
            a, b, c = map(int, out[pos].split()); pos += 1
        except Exception:
            fail('los brid u retku %d' % (pos + 1))
        if not (0 <= a <= n and 0 <= b <= n and 0 <= c <= n): fail('vrh izvan raspona')
        if a * W + b not in E or b * W + c not in E: fail('brid %d %d %d: nedostaje a->b ili b->c' % (a, b, c))
        E.add(a * W + c)
    for (l, r) in qs:
        try:
            p = list(map(int, out[pos].split())); pos += 1
        except Exception:
            fail('los put')
        if len(p) < 2 or len(p) > 4: fail('put %s ima krivi broj vrhova' % p)
        if p[0] != l or p[-1] != r: fail('put %s ne spaja %d i %d' % (p, l, r))
        for x, y in zip(p, p[1:]):
            if not (0 <= x <= n and 0 <= y <= n) or x * W + y not in E: fail('brid %d->%d ne postoji' % (x, y))
    if any(s.strip() for s in out[pos:]): fail('visak ispisa')
    if n <= 400:
        adj = [0] * W     # bitmaske susjeda
        for code in E:
            adj[code // W] |= 1 << (code % W)
        for v in range(n + 1):
            r1 = adj[v]; r2 = r1; x = r1
            while x:
                low = x & -x; r2 |= adj[low.bit_length() - 1]; x ^= low
            r3 = r2; x = r2 & ~r1
            # dovoljno je prosiriti sve vrhove na udaljenosti <= 2
            x = r2
            while x:
                low = x & -x; r3 |= adj[low.bit_length() - 1]; x ^= low
            need = ((1 << W) - 1) >> (v + 1) << (v + 1)
            if r3 & need != need: fail('iz vrha %d nisu svi veci vrhovi dostizni u <= 3 brida' % v)
    sys.exit(0)
main()
