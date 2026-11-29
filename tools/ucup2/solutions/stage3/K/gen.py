"""Generator: python3 gen.py <seed> [small|big]

Ulaz je sifriran (v XOR prethodni odgovor), pa generator mora sam znati odgovore.
small: odgovori se racunaju izravno. big: neovisna numpy implementacija s pragom.
"""
import random
import sys

seed = int(sys.argv[1])
mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)


def small():
    r = random.random()
    if r < 0.5:                      # pravi raspon vrijednosti, mali n i q
        n, q, hi = random.randint(1, 12), random.randint(0, 15), 10**9
    elif r < 0.75:                   # male vrijednosti: puno izjednacenja
        n, q, hi = random.randint(1, 8), random.randint(0, 12), random.choice([1, 2, 5, 20])
    else:                            # vece: prag se stvarno koristi (i teski parovi i gruba sila)
        n, q, hi = random.randint(50, 400), random.randint(0, 600), 10**9
    kind = random.random()

    def val():
        if kind < 0.1:               # nije slucajno: sve vrijednosti vrlo male / vrlo velike
            return random.choice([1, hi])
        if kind < 0.2:
            return random.randint(max(1, hi - 3), hi)
        return random.randint(1, hi)

    a = [val() for _ in range(n)]
    b = [val() for _ in range(n)]
    out = ['%d %d' % (n, q), ' '.join(map(str, a)), ' '.join(map(str, b))]
    last = max(x + y for x, y in zip(a, b))
    for _ in range(q):
        v = val()
        out.append(str(v ^ last))
        b = b[1:] + [v]
        last = max(x + y for x, y in zip(a, b))
    print('\n'.join(out))


def big():
    import numpy as np
    rng = np.random.default_rng(seed)
    shapes = [(10**6, 10**6), (10**6, 10**6), (500000, 10**6), (10**6, 1000),
              (1000, 10**6), (10, 10**6), (10**6, 0), (1, 10**6), (30000, 10**6)]
    n, q = shapes[(seed - 1) % len(shapes)]
    m = n + q
    a = rng.integers(1, 10**9 + 1, size=n, dtype=np.int64)
    B = rng.integers(1, 10**9 + 1, size=m, dtype=np.int64)
    # svi parovi (i, j) s a_i + B_j >= lim; lim odabran tako da ih je ~ 20 m
    frac = min(1.0, (2.0 * 20.0 / n) ** 0.5)
    lim = int(2e9 - frac * 1e9) if frac < 1.0 else 0
    order = np.argsort(-a, kind='stable')
    asorted = a[order]
    cnt = np.searchsorted(-asorted, -(lim - B), side='right')   # broj a_i >= lim - B_j
    ans = np.zeros(q + 1, dtype=np.int64)
    step = 200000
    for lo in range(0, m, step):
        c = cnt[lo:lo + step]
        tot = int(c.sum())
        if tot == 0:
            continue
        j = np.repeat(np.arange(lo, min(m, lo + step)), c)
        start = np.repeat(np.cumsum(c) - c, c)
        p = np.arange(tot) - start
        i = order[p]
        t = j - i
        ok = (t >= 0) & (t <= q)
        np.maximum.at(ans, t[ok], asorted[p[ok]] + B[j[ok]])
    for t in np.nonzero(ans == 0)[0]:
        ans[t] = int((a + B[t:t + n]).max())
    enc = B[n:] ^ ans[:q]
    w = sys.stdout.write
    w('%d %d\n' % (n, q))
    w(' '.join(map(str, a.tolist())) + '\n')
    w(' '.join(map(str, B[:n].tolist())) + '\n')
    w('\n'.join(map(str, enc.tolist())) + '\n')


if mode == 'big':
    big()
else:
    small()
