#!/usr/bin/env python3
"""Interaktivna provjera (stress.py ne podržava interakciju): python3 run_interactive.py

1. prevede sol.cpp;
2. službeni primjer: protiv skrivenog položaja RKRBBQNN rješenje mora voditi točno razgovor iz teksta;
3. svih 960 skrivenih položaja, u 10 pokretanja po 96 igara (ograničenje je 100 igara po pokretanju),
   jednom redom i jednom slučajno izmiješano - u svakoj igri najviše 6 pokušaja;
4. isto za brute.py na 100 slučajnih položaja i usporedba njegovih pokušaja s pokušajima sol.cpp;
5. mjeri najsporije pokretanje sa 100 igara.
"""
import os
import random
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import brute  # noqa: E402
import interactor  # noqa: E402


def main():
    tmp = tempfile.mkdtemp(prefix='ucup2_s2E_')
    exe = os.path.join(tmp, 'sol')
    subprocess.run(['g++', '-O2', '-std=c++17', '-Wall', '-Wno-unused-result', os.path.join(HERE, 'sol.cpp'), '-o', exe], check=True)
    sol = [exe]
    ref = [sys.executable, os.path.join(HERE, 'brute.py')]

    # 2) službeni primjer
    zapis = []
    interactor.igraj(['RKRBBQNN'], sol, zapis)
    ulaz = open(os.path.join(HERE, 'samples', '1.in')).read().split('\n')
    izlaz = open(os.path.join(HERE, 'samples', '1.out')).read().split()
    assert [z[2:] for z in zapis if z[0] == '<'] == [r for r in ulaz if r], zapis
    assert [z[2:] for z in zapis if z[0] == '>'] == izlaz, zapis
    print('primjer: razgovor jednak službenom')

    # 3) svih 960 položaja
    svi = list(brute.POLOZAJI)
    assert len(svi) == 960
    najsporije = 0.0
    for naziv, redoslijed in (('redom', svi), ('izmiješano', random.Random(2023).sample(svi, len(svi)))):
        hist = [0] * 7
        for i in range(0, 960, 96):
            t = time.time()
            for k in interactor.igraj(redoslijed[i:i + 96], sol):
                hist[k] += 1
            najsporije = max(najsporije, time.time() - t)
        assert sum(hist) == 960
        print('sol.cpp, svih 960 položaja (%s): najviše %d pokušaja, raspodjela 1..6: %s'
              % (naziv, max(k for k in range(7) if hist[k]), hist[1:]))

    # 4) referentni igrač i usporedba pokušaja
    r = random.Random(7)
    uzorak = [r.choice(svi) for _ in range(100)]
    za, zb = [], []
    t = time.time()
    a = interactor.igraj(uzorak, sol, za)
    najsporije = max(najsporije, time.time() - t)
    b = interactor.igraj(uzorak, ref, zb)
    assert a == b and za == zb
    print('brute.py: 100 slučajnih igara, najviše %d pokušaja, pokušaji jednaki onima iz sol.cpp' % max(b))
    print('najsporije pokretanje sol.cpp (do 100 igara): %.2f s' % najsporije)


if __name__ == '__main__':
    main()
