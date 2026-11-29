#!/usr/bin/env python3
"""Pokretač interaktivne provjere (stress.py ne podržava interakciju).

    python3 run_interactive.py [-n 200] [--brute 20]

1. Prevede sol.cpp.
2. Službeni primjer i posebni rasporedi kroz interactor.judge().
3. -n testova s t = 100 slučajnih rasporeda: oba pokretanja, ukupno najviše 1350 promašaja.
4. Na prvih --brute testova isto odigra i brute.py; broj promašaja po partiji mora biti jednak.
5. Ispiše izmjereni prosjek i točno očekivanje osnovne strategije (DP po stanjima).
"""
import argparse
import os
import random
import subprocess
import sys
import tempfile
import time
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from interactor import judge, MAX_MISSES  # noqa: E402

L = 'ABCDEFGHIJKLMNOPQRSTUVWXY'


@lru_cache(None)
def expected(u, k):
    """Očekivani broj promašaja: u neviđenih karata, od kojih je k par neke viđene karte."""
    if u == k:
        return 0.0
    r = 0.0
    if k:
        r += k / u * expected(u - 1, k - 1)                 # prva karta je par poznate
    q = (u - k) / u                                         # prva karta je nova slika
    r += q / (u - 1) * expected(u - 2, k)                   # druga je baš njezin par
    if k:
        r += q * k / (u - 1) * (1 + expected(u - 2, k))     # druga je par neke poznate
    if u - k - 2 > 0:
        r += q * (u - k - 2) / (u - 1) * (1 + expected(u - 2, k + 2))   # dvije nove slike
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-n', type=int, default=200)
    ap.add_argument('--brute', type=int, default=20)
    a = ap.parse_args()

    tmp = tempfile.mkdtemp(prefix='memo_')
    exe = os.path.join(tmp, 'sol')
    subprocess.run(['g++', '-O2', '-std=c++17', '-Wall', '-Wno-unused-result',
                    os.path.join(HERE, 'sol.cpp'), '-o', exe], check=True)
    sol = [exe]
    brute = [sys.executable, os.path.join(HERE, 'brute.py')]

    sample = open(os.path.join(HERE, 'samples', '1.in')).read().split()[2:]
    special = sample + [L + L[::-1], L[::-1] + L, ''.join(c + c for c in L[::-1])]
    res = judge(sol, special)
    assert res == judge(brute, special)
    print('primjer + posebni rasporedi: OK, promašaji', res)

    rnd = random.Random(2023)
    games = 0
    total_all = 0
    worst_total = 0
    worst_game = 0
    worst_time = 0.0
    for i in range(a.n):
        decks = []
        for _ in range(100):
            d = list(L + L)
            rnd.shuffle(d)
            decks.append(''.join(d))
        t0 = time.time()
        res = judge(sol, decks)
        worst_time = max(worst_time, time.time() - t0)
        if i < a.brute and judge(brute, decks) != res:
            sys.exit('sol.cpp i brute.py daju različit broj promašaja')
        s = sum(res)
        assert s <= MAX_MISSES
        games += len(res)
        total_all += s
        worst_total = max(worst_total, s)
        worst_game = max(worst_game, max(res))
    print(f'{a.n} testova s t = 100: svi OK; najveći zbroj {worst_total} (dopušteno {MAX_MISSES}), '
          f'najviše promašaja u jednoj partiji {worst_game}, prosjek {total_all / games:.3f}, '
          f'oba pokretanja zajedno najviše {worst_time:.2f} s')
    print(f'točno očekivanje: bez savjeta {expected(50, 0):.4f}, s 9 zapisanih parova {expected(32, 0):.4f}')


main()
