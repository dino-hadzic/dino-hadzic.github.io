#!/usr/bin/env python3
"""Lokalni "interaktor" za zadatak koji se pokreće dvaput: prevede sol.cpp, tok podijeli na dva
dijela, pokrene rješenje na prvom dijelu, njegov ispis (dva broja) proslijedi u prvi redak drugog
pokretanja i provjeri da je konačni odgovor točan skup dvaju brojeva.

  python3 run_twice.py [-n 2000] [--big 5]
"""
import argparse, os, random, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
M = 2 ** 64 - 1


def invoke(exe, text):
    t = time.time()
    r = subprocess.run([exe], input=text, capture_output=True, text=True, timeout=20)
    dt = time.time() - t
    if r.returncode != 0:
        sys.exit('RE (exit %d)' % r.returncode)
    out = r.stdout.split()
    if len(out) != 2 or not all(t.isdigit() and int(t) <= M for t in out):
        sys.exit('ispis nisu dva 64-bitna broja: %r' % r.stdout[:100])
    return out, dt


def play(exe, first, second):
    """Vrati (odgovor kao sortirani par, vrijeme 1. pokretanja, vrijeme 2. pokretanja)."""
    st, t1 = invoke(exe, '1 %d\n%s\n' % (len(first), ' '.join(map(str, first))))
    ans, t2 = invoke(exe, '2 %d %s %s\n%s\n' % (len(second), st[0], st[1], ' '.join(map(str, second))))
    return sorted(map(int, ans)), t1, t2


def make_stream(rnd, pairs, lo, hi):
    vals = set()
    while len(vals) < pairs + 2:
        vals.add(rnd.randint(lo, hi))
    vals = list(vals); rnd.shuffle(vals)
    s = vals[:2] + vals[2:] * 2
    rnd.shuffle(s)
    return s, sorted(vals[:2])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-n', type=int, default=2000)
    ap.add_argument('--big', type=int, default=5)
    a = ap.parse_args()
    tmp = tempfile.mkdtemp(prefix='runtwice_')
    exe = os.path.join(tmp, 'sol')
    subprocess.run(['g++', '-O2', '-std=c++17', '-Wall', os.path.join(HERE, 'sol.cpp'), '-o', exe], check=True)

    # službeni primjer: prvi dio 5 1 4 4 5, drugi dio 9 9 3, odgovor {1, 3}
    ans, _, _ = play(exe, [5, 1, 4, 4, 5], [9, 9, 3])
    if ans != [1, 3]:
        sys.exit('primjer: dobiveno %s, točno [1, 3]' % ans)
    print('primjer (oba pokretanja): OK')

    rnd = random.Random(12345)
    for it in range(a.n):
        pairs = rnd.choice([0, 0, 1, 2, rnd.randint(0, 10), rnd.randint(0, 300)])
        tip = rnd.choice(['mali', 'rub', 'veliki', 'bitovi'])
        if tip == 'mali':
            s, want = make_stream(rnd, pairs, 0, pairs + 3)
        elif tip == 'rub':
            s, want = make_stream(rnd, pairs, M - pairs - 3, M)
        elif tip == 'bitovi':   # brojevi s malo postavljenih bitova (potencije broja 2 i njihovi zbrojevi)
            vals = set()
            while len(vals) < pairs + 2:
                vals.add((1 << rnd.randint(0, 63)) | (1 << rnd.randint(0, 63)) | rnd.choice([0, 1, 1 << 63]))
            vals = list(vals); rnd.shuffle(vals)
            s = vals[:2] + vals[2:] * 2; rnd.shuffle(s); want = sorted(vals[:2])
        else:
            s, want = make_stream(rnd, pairs, 0, M)
        cut = rnd.choice([0, len(s), rnd.randint(0, len(s))])
        ans, _, _ = play(exe, s[:cut], s[cut:])
        if ans != want:
            print('KRIVO: test %d, tok %s | %s\n dobiveno %s, točno %s' % (it, s[:cut][:50], s[cut:][:50], ans, want))
            sys.exit(1)
    print('slučajni testovi s oba pokretanja: %d/%d OK' % (a.n, a.n))

    worst = 0.0
    for it in range(a.big):
        s, want = make_stream(rnd, 10 ** 6 - 1, 0, M)   # 2 * 10^6 brojeva
        cut = 10 ** 6
        ans, t1, t2 = play(exe, s[:cut], s[cut:])
        if ans != want:
            sys.exit('KRIVO na velikom testu %d' % it)
        worst = max(worst, t1, t2)
    if a.big:
        print('veliki testovi (n = 10^6 u oba pokretanja): %d OK, najsporije pokretanje %.2f s' % (a.big, worst))


if __name__ == '__main__':
    main()
