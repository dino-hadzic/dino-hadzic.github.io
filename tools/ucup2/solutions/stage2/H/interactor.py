# Lokalni interaktor: python3 interactor.py <n> <q> <seed>
# stdin = izlaz rjesenja, stdout = ulaz rjesenja. Upiti su ADAPTIVNI: biraju se tek nakon sto
# su procitani bridovi, i to ponajprije parovi (l, r) izmedu kojih nema izravnog brida.
# Izlazni kod 0 = sve tocno; poruka o gresci ide na stderr.
import random, sys
def fail(msg):
    sys.stderr.write('INTERAKTOR: ' + msg + '\n'); sys.exit(1)
def main():
    n, q, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    random.seed(seed)
    print(n, flush=True)
    k = int(sys.stdin.readline())
    if k < 0 or k > 6 * n: fail('k = %d izvan [0, 6n]' % k)
    W = n + 1
    E = set(v * W + v + 1 for v in range(n))
    for _ in range(k):
        a, b, c = map(int, sys.stdin.readline().split())
        if not (0 <= a <= n and 0 <= b <= n and 0 <= c <= n): fail('vrh izvan raspona')
        if a * W + b not in E or b * W + c not in E: fail('brid %d %d %d nije dopusten' % (a, b, c))
        E.add(a * W + c)
    if n == 0: q = 0
    if n * (n + 1) // 2 <= q:
        qs = [(l, r) for l in range(n) for r in range(l + 1, n + 1)]   # svi parovi
        random.shuffle(qs)
    else:
        qs = []
        while len(qs) < q:
            l = random.randint(0, n - 1)
            r = random.randint(l + 1, n) if random.random() < 0.5 else min(n, l + random.randint(1, 50))
            if l * W + r in E and random.random() < 0.9: continue   # izbjegavaj izravne bridove
            qs.append((l, r))
    print(len(qs), flush=True)
    for l, r in qs:
        print(l, r, flush=True)
        line = sys.stdin.readline()
        if not line: fail('rjesenje je prestalo ispisivati')
        p = list(map(int, line.split()))
        if len(p) < 2 or len(p) > 4 or p[0] != l or p[-1] != r: fail('los put %s za upit %d %d' % (p, l, r))
        for x, y in zip(p, p[1:]):
            if not (0 <= x <= n and 0 <= y <= n) or x * W + y not in E: fail('brid %d->%d ne postoji' % (x, y))
    sys.stderr.write('OK n=%d k=%d (%.3f n) upita=%d\n' % (n, k, k / max(n, 1), len(qs)))
main()
