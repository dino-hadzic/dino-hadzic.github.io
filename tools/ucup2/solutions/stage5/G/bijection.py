"""Iscrpna provjera bijekcije za male n (stress.py ne podržava dva pokretanja).

python3 bijection.py [max_n=4]
Za svaki n <= max_n nabroji SVE dobre i SVE sretne matrice, pokrene sol.cpp na njima (prvo pokretanje),
provjeri da su odgovori matrice suprotne vrste i međusobno različiti, pa pokrene sol.cpp na odgovorima
(drugo pokretanje) i provjeri da se dobiju polazne matrice.
"""
import itertools, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import is_good, is_lucky, to_ints

exe = os.path.join(tempfile.mkdtemp(), 'sol')
subprocess.run(['g++', '-O2', '-std=c++17', os.path.join(HERE, 'sol.cpp'), '-o', exe], check=True)


def run(typ, n, mats):
    inp = [str(len(mats))]
    for m in mats:
        inp += [typ, str(n)] + list(m)
    tok = subprocess.run([exe], input='\n'.join(inp) + '\n', capture_output=True, text=True, check=True).stdout.split()
    assert len(tok) == len(mats) * (n + 1), 'krivi broj tokena (ima li -1?)'
    return [tuple(tok[k * (n + 1) + 1:(k + 1) * (n + 1)]) for k in range(len(mats))]


max_n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
for n in range(1, max_n + 1):
    rows = [''.join(p) for p in itertools.product('01', repeat=n)]
    allm = list(itertools.product(rows, repeat=n))
    good = [m for m in allm if is_good(to_ints(m))]
    lucky = [m for m in allm if is_lucky(m, n)]
    assert len(good) == len(lucky)
    for typ, src, dst_ok in (('good', good, lambda m: is_lucky(m, n)), ('lucky', lucky, lambda m: is_good(to_ints(m)))):
        other = 'lucky' if typ == 'good' else 'good'
        first = run(typ, n, src)
        assert all(dst_ok(m) for m in first), 'odgovor nije suprotne vrste'
        assert len(set(first)) == len(src), 'preslikavanje nije injektivno'
        second = run(other, n, first)
        assert second == src, 'drugo pokretanje ne vraca polaznu matricu'
    print('n = %d: %d dobrih = %d sretnih, bijekcija u oba smjera OK' % (n, len(good), len(lucky)))
