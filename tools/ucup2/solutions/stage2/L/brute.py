#!/usr/bin/env python3
"""Referentna (spora, izravna) implementacija istog protokola u Pythonu.

prepare: za svaki raspored izravno izgradi popis 9 parova i zapiše ga u mješovitoj bazi
         (49, 47, ..., 33) kao 50 bitova. Izlaz mora biti jednak izlazu sol.cpp.
play:    ista strategija kao sol.cpp, napisana neovisno (skupovi i rječnici umjesto polja);
         run_interactive.py uspoređuje broj promašaja s onim iz sol.cpp.
"""
import sys

RADICES = [49, 47, 45, 43, 41, 39, 37, 35, 33]


def encode(s):
    free = list(range(50))
    code = 0
    for radix in RADICES:
        a = free[0]
        b = next(p for p in free[1:] if s[p] == s[a])
        code = code * radix + (free.index(b) - 1)
        free.remove(a)
        free.remove(b)
    return format(code, '050b')


def ask(p):
    print(p + 1, flush=True)
    r = sys.stdin.readline().strip()
    if not r or r == '##':
        sys.exit(0)
    return r


def play(bits):
    code = int(bits, 2)
    digits = []
    for radix in reversed(RADICES):
        digits.append(code % radix)
        code //= radix
    digits.reverse()
    free = list(range(50))
    for d in digits:
        a, b = free[0], free[d + 1]
        ask(a)
        ask(b)
        free.remove(a)
        free.remove(b)
    unknown = list(free)          # karte koje još nismo vidjeli
    single = {}                   # slika -> pozicija viđene karte bez poznatog para
    ready = []                    # poznati parovi licem prema dolje
    pairs_left = len(free) // 2
    while pairs_left:
        if ready:
            a, b = ready.pop()
            ask(a)
            ask(b)
            pairs_left -= 1
            continue
        x = unknown.pop(0)
        cx = ask(x)[0]
        if cx in single:
            ask(single.pop(cx))
            pairs_left -= 1
            continue
        z = unknown.pop(0)
        cz = ask(z)[0]
        if cz == cx:
            pairs_left -= 1
            continue
        single[cx] = x
        if cz in single:
            ready.append((single.pop(cz), z))
        else:
            single[cz] = z


def main():
    mode = sys.stdin.readline().strip()
    t = int(sys.stdin.readline())
    for _ in range(t):
        line = sys.stdin.readline().strip()
        if mode == 'prepare':
            print(encode(line))
        else:
            play(line)


main()
