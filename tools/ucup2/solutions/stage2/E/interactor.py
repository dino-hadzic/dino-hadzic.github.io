#!/usr/bin/env python3
"""Lokalni interaktor: python3 interactor.py <datoteka sa skrivenim položajima> <naredba rješenja...>

U datoteci je po jedan skriveni položaj u retku (najviše 100, kao na pravom sucu). Interaktor
pokrene rješenje, vodi razgovor po protokolu iz zadatka i provjerava: dopušten položaj u svakom
pokušaju, najviše 6 pokušaja po igri te da rješenje nakon "END" uredno završi.
Ispis: "OK <broj igara> <najviše pokušaja> <broj igara s 1, 2, ..., 6 pokušaja>"; izlazni kod 0 = točno.
"""
import subprocess
import sys

MAKS_POKUSAJA = 6


def dopusten(p):
    if len(p) != 8 or sorted(p) != sorted('KQRRBBNN'):
        return False
    t1, t2, k = p.index('R'), p.rindex('R'), p.index('K')
    l1, l2 = p.index('B'), p.rindex('B')
    return t1 < k < t2 and (l1 + l2) % 2 == 1


def igraj(skriveni, naredba, zapis=None):
    """Odigra sve igre; vraća popis broja pokušaja po igri ili baca RuntimeError."""
    assert 1 <= len(skriveni) <= 100 and all(dopusten(s) for s in skriveni)
    p = subprocess.Popen(naredba, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)

    def posalji(red):
        if zapis is not None:
            zapis.append('< ' + red)
        p.stdin.write(red + '\n')
        p.stdin.flush()

    brojevi = []
    try:
        for i, s in enumerate(skriveni, 1):
            posalji('GAME %d' % i)
            for korak in range(1, MAKS_POKUSAJA + 1):
                g = p.stdout.readline().strip()
                if zapis is not None:
                    zapis.append('> ' + g)
                if not dopusten(g):
                    raise RuntimeError('igra %d: nedopušten položaj %r' % (i, g))
                odgovor = sum(a == b for a, b in zip(g, s))
                posalji(str(odgovor))
                if odgovor == 8:
                    brojevi.append(korak)
                    break
            else:
                raise RuntimeError('igra %d (%s): više od %d pokušaja' % (i, s, MAKS_POKUSAJA))
        posalji('END')
        p.stdin.close()
        visak = p.stdout.read().strip()
        if visak:
            raise RuntimeError('ispis nakon END: %r' % visak[:50])
        if p.wait(timeout=10) != 0:
            raise RuntimeError('rješenje je završilo s kodom %d' % p.returncode)
    finally:
        if p.poll() is None:
            p.kill()
    return brojevi


def main():
    skriveni = open(sys.argv[1]).read().split()
    try:
        brojevi = igraj(skriveni, sys.argv[2:])
    except RuntimeError as e:
        print('KRIVO:', e)
        return 1
    print('OK', len(brojevi), max(brojevi), ' '.join(str(brojevi.count(k)) for k in range(1, MAKS_POKUSAJA + 1)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
