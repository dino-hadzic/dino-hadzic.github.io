#!/usr/bin/env python3
"""Generator testova za H:  python3 gen.py <seed> [small|big]
Ispisuje javni ulaz zadatka i na kraju redak "key K" (kljuc skrivene permutacije za
interactor.cpp / brute.py). Vrijednosti p(a_i) biramo izravno, a u test pisemo a_i = p^{-1}(...)."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from perm import Perm


def cute_numbers(B, limit):
    """Svi dragi k <= limit za zadani B."""
    res = []
    for k in range(1, min((1 << B) - 1, limit) + 1):
        bits = [(k >> i) & 1 for i in range(B)]
        if bits != bits[::-1]:
            continue
        if any(bits[i] and not (i < 6 or i >= B - 6) for i in range(B)):
            continue
        res.append(k)
    return res


def main():
    seed = int(sys.argv[1])
    mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
    rnd = random.Random(seed * 1000003 + (mode == 'big'))
    key = rnd.getrandbits(64) | 1
    P = Perm(key)
    if mode == 'big':
        n = 16384
        q = 20000
        B = [15, 16, 14, 12, 13, 11][seed % 6]
        upd = 5000
        hi = rnd.choice([10, 10 ** 9, (1 << 64) // (n + 1) - 1])
    else:
        r = rnd.random()
        if r < 0.75:
            n = rnd.randint(1, 12)
            q = rnd.randint(1, 30)
        elif r < 0.95:
            n = rnd.randint(13, 1500)
            q = rnd.randint(1, 40)
        else:
            n = rnd.randint(8193, 16384)
            q = rnd.randint(1, 12)
        while True:
            B = rnd.randint(1, 16)
            if cute_numbers(B, 2 * n):
                break
        upd = None
        hi = rnd.choice([1, 3, 10, 10 ** 6, (1 << 64) // (n + 1) - 1])
    ks = cute_numbers(B, 2 * n)

    # veliki testovi s parnim sjemenom nemaju nula (zbrajanje s nulom ne trosi poziv),
    # pa su najskuplji po broju poziva
    zero_p = 0.0 if mode == 'big' and seed % 2 == 0 else 0.15

    def val():
        return 0 if rnd.random() < zero_p else rnd.randint(1 if zero_p == 0 else 0, hi)

    a = [val() for _ in range(n)]
    b = [val() for _ in range(n)]
    lines = ['%d %d %d' % (n, q, B),
             ' '.join(str(P.pinv(v)) for v in a), ' '.join(str(P.pinv(v)) for v in b)]
    if upd is None:
        types = [rnd.randint(1, 2) for _ in range(q)]
        types[rnd.randrange(q)] = 1  # barem jedan upit tipa 1
    else:
        types = [1] * upd + [2] * (q - upd)
        rnd.shuffle(types)
    for t in types:
        if t == 1:
            lines.append('1 %d %d %d' % (rnd.randint(1, 2), rnd.randint(1, n), P.pinv(val())))
        else:
            # rubni k (najmanji/najveci) cesce
            k = rnd.choice(ks) if rnd.random() < 0.8 else rnd.choice([ks[0], ks[-1]])
            lines.append('2 %d' % k)
    lines.append('key %d' % key)
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
