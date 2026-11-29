# Pravo dvostruko pokretanje (stress.py ga ne podržava):  python3 run_twice.py [broj testova] [broj velikih]
#  1. gen.py napravi prvo pokretanje (završava sa serialize), sol ga izvede;
#  2. zadnji redak ispisa (serijalizirana datoteka) postaje argument naredbe deserialize
#     drugog pokretanja, iza koje slijede ispisi cijele datoteke i nove slučajne naredbe;
#  3. ispis drugog pokretanja uspoređuje se s modelom iz brute.py koji NE čita serijalizirani
#     niz, nego nastavlja iz stvarnog stanja datoteke nakon prvog pokretanja.
# Veliki testovi (n = 10^4 u oba pokretanja) samo mjere vrijeme i memoriju (/usr/bin/time).
import os
import random
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import brute  # noqa: E402
import gen    # noqa: E402

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
BIG = int(sys.argv[2]) if len(sys.argv) > 2 else 3
tmp = tempfile.mkdtemp(prefix='run_twice_')
exe = os.path.join(tmp, 'sol')
subprocess.run(['g++', '-O2', '-std=c++17', os.path.join(HERE, 'sol.cpp'), '-o', exe], check=True)


def pokreni(ulaz):
    r = subprocess.run(['/usr/bin/time', '-f', '%e %M', exe], input=ulaz, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit('RE: ' + r.stderr[-300:])
    sek, kb = r.stderr.split()[-2:]
    return r.stdout.split('\n')[:-1], float(sek), int(kb) / 1024


def valjan(s):
    return 1 <= len(s) <= 10 ** 7 and re.fullmatch(r'[!-~]+', s) is not None


for seed in range(1, N + 1):
    random.seed(seed)
    prvo = gen.test('small', 'run1')
    izlaz1, _, _ = pokreni('\n'.join(prvo) + '\n')
    ocekivano1, ed = brute.izvedi(prvo[1:])
    ser = izlaz1[-1]
    if izlaz1[:-1] != ocekivano1[:-1] or not valjan(ser):
        sys.exit('seed %d: krivo prvo pokretanje' % seed)
    # stvarno stanje nakon prvog pokretanja -> početno stanje modela drugog pokretanja
    dat = ed.dat()
    L = brute.duljina(dat)
    ed2 = brute.Uredjivac()
    ed2.povijest, ed2.tren = ['', dat], 1
    st = gen.Duljine()
    st.nova(L)
    drugo = []
    if 0 < L <= 300:
        drugo.append('print 0 %d' % L)
    elif L > 300:
        for _ in range(5):
            l = random.randint(0, L - 40)
            drugo.append('print %d %d' % (l, l + 40))
        drugo += ['print 0 40', 'print %d %d' % (L - 40, L)]
    tezine = random.choice([[5, 2, 4, 2, 2, 3, 2, 2, 0], [3, 1, 4, 1, 1, 2, 1, 1, 6], [2, 2, 3, 2, 2, 2, 5, 5, 1]])
    dodatne, _ = gen.naredbe(random.randint(0, 30), st, tezine, 5, 'abc0,S', [100])
    drugo += dodatne
    ulaz2 = '%d\ndeserialize %s\n%s\n' % (len(drugo) + 1, ser, '\n'.join(drugo))
    izlaz2, _, _ = pokreni(ulaz2)
    ocekivano2, _ = brute.izvedi(drugo, ed2)
    if izlaz2 != ocekivano2:
        open(os.path.join(HERE, 'fail.in'), 'w').write('\n'.join(prvo) + '\n')
        sys.exit('seed %d: drugo pokretanje KRIVO\n%s\n--- ocekivano %s\n--- dobiveno %s' % (seed, ulaz2[:500], ocekivano2[:5], izlaz2[:5]))
print('dvostruko pokretanje: %d/%d slučajnih testova OK' % (N, N))

najsek = najmb = najser = 0
for seed in range(1, BIG + 1):
    random.seed(1000 + seed)
    prvo = gen.test('big', 'run1')
    izlaz1, s1, m1 = pokreni('\n'.join(prvo) + '\n')
    ser = izlaz1[-1]
    if not valjan(ser):
        sys.exit('big %d: neispravna serijalizacija' % seed)
    # duljinu datoteke nakon prvog pokretanja izračunamo modelom duljina iz generatora
    st = gen.Duljine()
    d1 = gen.Duljine()
    for r in prvo[1:-1]:
        t = r.split()
        L = d1.d()
        if t[0] == 'insert':
            d1.nova(L + len(t[2]))
        elif t[0] in ('erase', 'cut'):
            if t[0] == 'cut':
                d1.medju = int(t[2]) - int(t[1])
            d1.nova(L - (int(t[2]) - int(t[1])))
        elif t[0] == 'copy':
            d1.medju = int(t[2]) - int(t[1])
        elif t[0] == 'paste':
            d1.nova(L + d1.medju)
        elif t[0] == 'undo':
            d1.tren = max(0, d1.tren - 1)
        elif t[0] == 'redo':
            d1.tren = min(len(d1.pov) - 1, d1.tren + 1)
    st.nova(d1.d())
    dodatne, _ = gen.naredbe(9999, st, [1, 3, 1, 3, 3, 6, 1, 1, 0], 100, 'abcXYZ', [10 ** 6], maxprint=99, ogromno=True)
    izlaz2, s2, m2 = pokreni('10000\ndeserialize %s\n%s\n' % (ser, '\n'.join(dodatne)))
    najsek, najmb, najser = max(najsek, s1, s2), max(najmb, m1, m2), max(najser, len(ser))
if BIG:
    print('veliki parovi pokretanja: %d, najviše %.2f s, %.0f MiB, serijalizacija najviše %d znakova' % (BIG, najsek, najmb, najser))
