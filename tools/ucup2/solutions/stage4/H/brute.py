#!/usr/bin/env python3
"""Brute force za H: zna skrivenu permutaciju (redak "key K" ili "map ..." na kraju testa), za svaki upit
tipa 2 doslovno izgradi svih 2n prefiksnih zbrojeva, sortira ih i ispise p^{-1}(c_k)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from perm import Perm


def main():
    tok = sys.stdin.read().split()
    P, tok = Perm.from_tokens(tok)
    it = iter(tok)
    n, q, B = int(next(it)), int(next(it)), int(next(it))
    a = [P.p(int(next(it))) for _ in range(n)]
    b = [P.p(int(next(it))) for _ in range(n)]
    out = []
    for _ in range(q):
        if next(it) == '1':
            t, pos, x = int(next(it)), int(next(it)), int(next(it))
            (a if t == 1 else b)[pos - 1] = P.p(x)
        else:
            k = int(next(it))
            c = []
            for arr in (a, b):
                s = 0
                for v in arr:
                    s += v
                    c.append(s)
            assert s < 1 << 64
            c.sort()
            out.append(P.pinv(c[k - 1]))
    print(' '.join(map(str, out)))


main()
