# Checker: odgovor je točan ako se od očekivanog razlikuje najviše 1e-4 (apsolutno).
import sys
inp, exp, got = sys.argv[1], sys.argv[2], sys.argv[3]
e = open(exp).read().split(); g = open(got).read().split()
if len(e) != len(g): print('broj redaka', len(e), len(g)); sys.exit(1)
for a, b in zip(e, g):
    if abs(float(a) - float(b)) > 1e-4:
        print('razlika', a, b); sys.exit(1)
sys.exit(0)
