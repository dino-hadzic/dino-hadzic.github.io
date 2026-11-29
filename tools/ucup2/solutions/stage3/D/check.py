# Checker: apsolutna ili relativna pogreška najviše 1e-9 (kao u tekstu zadatka).
import sys
inp, exp, got = sys.argv[1], sys.argv[2], sys.argv[3]
e = open(exp).read().split(); g = open(got).read().split()
if len(g) != 1 or len(e) != 1: print('očekujem točno jedan broj'); sys.exit(1)
a = float(g[0]); b = float(e[0])
if not abs(a - b) <= 1e-9 * max(1.0, abs(b)):
    print('razlika', b, a); sys.exit(1)
sys.exit(0)
