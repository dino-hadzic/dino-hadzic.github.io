# Pokretac interaktivnog testa: prevede sol.cpp i spoji ga cjevovodima s interactor.py.
#   python3 run_interactive.py            -> n = 0..300 (svi parovi kao upiti) + veliki testovi
import os, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__))
def one(exe, n, q, seed):
    t = time.time()
    it = subprocess.Popen([sys.executable, os.path.join(HERE, 'interactor.py'), str(n), str(q), str(seed)],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    sol = subprocess.Popen([exe], stdin=it.stdout, stdout=it.stdin)
    it.stdout.close(); it.stdin.close()
    err = it.stderr.read().decode()
    rc = it.wait(); sol.wait()
    if rc != 0 or sol.returncode != 0:
        print('GRESKA n=%d seed=%d: %s (sol exit %s)' % (n, seed, err.strip(), sol.returncode)); sys.exit(1)
    return time.time() - t, err.strip()
def main():
    tmp = tempfile.mkdtemp()
    exe = os.path.join(tmp, 'sol')
    subprocess.check_call(['g++', '-O2', '-std=c++17', os.path.join(HERE, 'sol.cpp'), '-o', exe])
    for n in range(0, 301):
        one(exe, n, 10**9, n)
    print('n = 0..300, svi parovi (l, r): OK')
    for seed, n in enumerate([65536, 65535, 65251, 40000, 1025, 1024, 4096]):
        dt, msg = one(exe, n, 200000, seed)
        print('%s, %.2f s (ukljucujuci interaktor u Pythonu)' % (msg, dt))
main()
