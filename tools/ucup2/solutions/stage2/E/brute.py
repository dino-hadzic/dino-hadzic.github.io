#!/usr/bin/env python3
"""Referentna, izravna implementacija iste pohlepne strategije (bez tablice podudaranja).

Zadatak je interaktivan pa "brute force" ovdje znači: neovisno napisan, jednostavan igrač.
Radi i interaktivno (ispire izlaz nakon svakog pokušaja) i nad unaprijed zapisanim
odgovorima suca (tako ga koristi stress.py; takav ulaz stvara gen.py).
"""
import sys
from itertools import permutations

ABECEDA = 'KRBQN'  # redoslijed razrješavanja izjednačenja, isti kao u sol.cpp


def dopusten(p):
    """Je li niz od 8 znakova dopušten početni položaj Fischerova šaha?"""
    if sorted(p) != sorted('KQRRBBNN'):
        return False
    t1, t2, k = p.index('R'), p.rindex('R'), p.index('K')
    l1, l2 = p.index('B'), p.rindex('B')
    return t1 < k < t2 and (l1 + l2) % 2 == 1


def svi_polozaji():
    skup = {''.join(p) for p in permutations('KQRRBBNN')}
    return sorted((p for p in skup if dopusten(p)), key=lambda p: [ABECEDA.index(c) for c in p])


def podudaranja(a, b):
    return sum(x == y for x, y in zip(a, b))


POLOZAJI = svi_polozaji()
# položaj kao 40-bitni broj (5 bitova po polju, jedan postavljen): broj podudaranja = popcount(x & y)
MASKA = {p: sum(1 << (5 * i + ABECEDA.index(c)) for i, c in enumerate(p)) for p in POLOZAJI}
_prvi = []


def odaberi(kandidati):
    """Pokušaj s najmanjim najvećim pretincem; izjednačenja: prvo kandidat, zatim raniji u poretku."""
    if len(kandidati) == len(POLOZAJI) and _prvi:
        return _prvi[0]
    skup = set(kandidati)
    maske = [MASKA[h] for h in kandidati]
    najbolji, kljuc = None, None
    for g in POLOZAJI:
        mg = MASKA[g]
        pretinci = [0] * 9
        for mh in maske:
            pretinci[bin(mg & mh).count('1')] += 1
        k = (max(pretinci), 0 if g in skup else 1)
        if kljuc is None or k < kljuc:
            najbolji, kljuc = g, k
    if len(kandidati) == len(POLOZAJI):
        _prvi.append(najbolji)
    return najbolji


def main():
    ulaz = sys.stdin
    while True:
        red = ulaz.readline().split()
        if not red or red[0] == 'END':
            break
        kandidati = POLOZAJI
        while True:
            g = odaberi(kandidati)
            print(g)
            sys.stdout.flush()
            odgovor = int(ulaz.readline())
            if odgovor == 8:
                break
            kandidati = [h for h in kandidati if podudaranja(g, h) == odgovor]


if __name__ == '__main__':
    main()
