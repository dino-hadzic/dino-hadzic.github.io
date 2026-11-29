#!/usr/bin/env python3
"""Lokalna provjera interaktivnog zadatka H (stress.py ne podrzava interakciju).

  python3 run.py [-n 300] [--big 3] [--tl 30]

Prevede sol.cpp i interactor.cpp, spoji ih cijevima i provjeri:
  1) sluzbene primjere (samples/K.in -> K.out; uz ulaz je zapisana tablica skrivene
     permutacije uskladena s odgovorima suca iz teksta zadatka),
  2) -n slucajnih malih testova (gen.py <seed> small): sudac provjerava pozive i odgovore,
     a odgovori se dodatno usporeduju s brute.py,
  3) --big velikih testova (gen.py <seed> big): vrijeme i broj poziva (granica 1.6e6).
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
CXX = ['g++', '-O2', '-std=c++17', '-Wall', '-Wno-unused-result', '-Wno-sign-compare']


def interact(sol, inter, test, ansfile, tl):
    """Vrati (ok, broj poziva, vrijeme, poruka suca)."""
    t = time.time()
    pi = subprocess.Popen([inter, test, ansfile], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE)
    ps = subprocess.Popen([sol], stdin=pi.stdout, stdout=pi.stdin)
    pi.stdout.close()
    pi.stdin.close()
    try:
        ps.wait(timeout=tl)
        msg = pi.stderr.read().decode().strip()
        pi.wait(timeout=tl)
    except subprocess.TimeoutExpired:
        ps.kill()
        pi.kill()
        return False, 0, tl, 'TLE'
    dt = time.time() - t
    ok = pi.returncode == 0 and ps.returncode == 0 and msg.startswith('OK')
    calls = int(msg.split('=')[1]) if ok else 0
    return ok, calls, dt, msg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-n', type=int, default=300)
    ap.add_argument('--big', type=int, default=3)
    ap.add_argument('--tl', type=float, default=30.0)
    a = ap.parse_args()
    tmp = tempfile.mkdtemp(prefix='ucupH_')
    try:
        sol, inter = os.path.join(tmp, 'sol'), os.path.join(tmp, 'interactor')
        for src, exe in (('sol.cpp', sol), ('interactor.cpp', inter)):
            subprocess.run(CXX + [os.path.join(HERE, src), '-o', exe], check=True)
        test, ans = os.path.join(tmp, 'test.in'), os.path.join(tmp, 'ans.txt')

        sdir = os.path.join(HERE, 'samples')
        ins = sorted(f for f in os.listdir(sdir) if f.endswith('.in'))
        for f in ins:
            ok, calls, dt, msg = interact(sol, inter, os.path.join(sdir, f), ans, a.tl)
            exp = open(os.path.join(sdir, f[:-3] + '.out')).read().split()
            if not ok or open(ans).read().split() != exp:
                sys.exit(f'uzorak {f}: {msg}')
        print(f'uzorci: {len(ins)}/{len(ins)}')

        mx = 0
        for seed in range(1, a.n + 1):
            inp = subprocess.run([sys.executable, os.path.join(HERE, 'gen.py'), str(seed), 'small'],
                                 capture_output=True, text=True, check=True).stdout
            open(test, 'w').write(inp)
            ok, calls, dt, msg = interact(sol, inter, test, ans, a.tl)
            exp = subprocess.run([sys.executable, os.path.join(HERE, 'brute.py')], input=inp,
                                 capture_output=True, text=True, check=True).stdout.split()
            if not ok or open(ans).read().split() != exp:
                shutil.copy(test, os.path.join(HERE, 'fail.in'))
                sys.exit(f'seed {seed}: {msg} (test spremljen u fail.in)')
            mx = max(mx, calls)
        print(f'stress: {a.n}/{a.n} slucajnih testova OK (sudac + brute.py), najvise poziva {mx}')

        worst, mx = 0.0, 0
        for seed in range(1, a.big + 1):
            inp = subprocess.run([sys.executable, os.path.join(HERE, 'gen.py'), str(seed), 'big'],
                                 capture_output=True, text=True, check=True).stdout
            open(test, 'w').write(inp)
            ok, calls, dt, msg = interact(sol, inter, test, ans, a.tl)
            if not ok:
                shutil.copy(test, os.path.join(HERE, 'fail.in'))
                sys.exit(f'big seed {seed}: {msg}')
            worst, mx = max(worst, dt), max(mx, calls)
            print(f'  big {seed}: {calls} poziva, {dt:.2f} s')
        if a.big:
            print(f'veliki testovi: {a.big}, najsporiji {worst:.2f} s (sol + sudac), najvise poziva {mx} / 1600000')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
