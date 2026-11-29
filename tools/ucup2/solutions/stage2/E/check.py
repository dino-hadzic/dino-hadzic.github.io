#!/usr/bin/env python3
"""Checker zapisa igre: python3 check.py <ulaz> <očekivano|-> <dobiveno>

Ulaz je sučeva strana razgovora (GAME i, odgovori, END), dobiveno su pokušaji rješenja.
Provjerava se, neovisno o strategiji:
  * svaki pokušaj je dopušten početni položaj Fischerova šaha,
  * svaka igra ima najviše 6 pokušaja i završava odgovorom 8,
  * zapis je suglasan: posljednji pokušaj igre je skriveni položaj, pa svaki raniji pokušaj
    mora s njim imati točno onoliko podudaranja koliko je sudac odgovorio.
Očekivani izlaz se ne koristi (točnih strategija ima više).
"""
import sys


def dopusten(p):
    if len(p) != 8 or sorted(p) != sorted('KQRRBBNN'):
        return False
    t1, t2, k = p.index('R'), p.rindex('R'), p.index('K')
    l1, l2 = p.index('B'), p.rindex('B')
    return t1 < k < t2 and (l1 + l2) % 2 == 1


def main():
    ulaz = open(sys.argv[1]).read().split('\n')
    dobiveno = open(sys.argv[3]).read().split()
    igre, zavrsio = [], False
    for red in ulaz:
        red = red.split()
        if not red:
            continue
        if red[0] == 'GAME':
            igre.append([])
        elif red[0] == 'END':
            zavrsio = True
        else:
            igre[-1].append(int(red[0]))
    if not zavrsio:
        print('ulaz bez END')
        return 1
    poz = 0
    for i, odgovori in enumerate(igre, 1):
        pokusaji = dobiveno[poz:poz + len(odgovori)]
        poz += len(odgovori)
        if len(pokusaji) != len(odgovori):
            print('igra %d: premalo pokušaja' % i)
            return 1
        if len(odgovori) > 6 or odgovori[-1] != 8:
            print('igra %d: nije pogođeno u 6 pokušaja' % i)
            return 1
        for p in pokusaji:
            if not dopusten(p):
                print('igra %d: nedopušten položaj %s' % (i, p))
                return 1
        skriveni = pokusaji[-1]
        for p, o in zip(pokusaji, odgovori):
            if sum(a == b for a, b in zip(p, skriveni)) != o:
                print('igra %d: pokušaj %s nije suglasan s odgovorom %d' % (i, p, o))
                return 1
    if poz != len(dobiveno):
        print('višak ispisa')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
