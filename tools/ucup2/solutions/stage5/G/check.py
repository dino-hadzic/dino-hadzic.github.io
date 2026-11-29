"""Checker: python3 check.py <ulaz> <očekivano|-> <dobiveno>

Provjerava da je svaki odgovor matrica suprotne vrste i iste veličine te da DRUGO pokretanje
sol.cpp na ispisanim matricama vraća točno ulazne matrice (uvjet A = C iz teksta zadatka).
Odgovor -1 se odbija jer dobrih i sretnih matrica ima jednako mnogo.
"""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import is_good, is_lucky, to_ints


def parse(tok, with_type):
    t = None
    p = 0
    if with_type:
        t = int(tok[0]); p = 1
    cases = []
    while p < len(tok) and (t is None or len(cases) < t):
        typ = None
        if with_type:
            typ = tok[p]; p += 1
        n = int(tok[p]); p += 1
        if n == -1:
            cases.append((typ, -1, []))
            continue
        cases.append((typ, n, tok[p:p + n])); p += n
    return cases


def sol_binary():
    src = os.path.join(HERE, 'sol.cpp')
    exe = os.path.join(tempfile.gettempdir(), 'ucup2_s5G_sol_%d' % int(os.path.getmtime(src)))
    if not os.path.exists(exe):
        subprocess.run(['g++', '-O2', '-std=c++17', src, '-o', exe], check=True)
    return exe


def fail(msg):
    print(msg)
    sys.exit(1)


def main():
    inp = parse(open(sys.argv[1]).read().split(), True)
    got = parse(open(sys.argv[3]).read().split(), False)
    if len(got) != len(inp):
        fail('krivi broj odgovora')
    second = [str(len(inp))]
    for (typ, n, m), (_, n2, m2) in zip(inp, got):
        if n2 != n or len(m2) != n or any(len(s) != n or set(s) - set('01') for s in m2):
            fail('krivi format ili -1')
        other = 'lucky' if typ == 'good' else 'good'
        ok = is_lucky(m2, n) if other == 'lucky' else is_good(to_ints(m2))
        if not ok:
            fail('ispisana matrica nije vrste ' + other)
        second += [other, str(n)] + m2
    r = subprocess.run([sol_binary()], input='\n'.join(second) + '\n', capture_output=True, text=True)
    back = parse(r.stdout.split(), False)
    if len(back) != len(inp):
        fail('drugo pokretanje: krivi broj odgovora')
    for (typ, n, m), (_, n3, m3) in zip(inp, back):
        if n3 != n or m3 != m:
            fail('drugo pokretanje ne vraca polaznu matricu')
    sys.exit(0)


main()
