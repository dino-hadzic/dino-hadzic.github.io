# Checker: realan broj s apsolutnom ili relativnom greskom najvise 1e-9
# (|a - b| / max(1, |b|) <= 1e-9, kao u tekstu zadatka).
import sys, math


def main():
    _, exp_path, got_path = sys.argv[1:4]
    got = open(got_path).read().split()
    if len(got) != 1:
        print('ocekivan je tocno jedan broj')
        return 1
    try:
        a = float(got[0])
    except ValueError:
        print('nije broj')
        return 1
    if not math.isfinite(a):
        print('nije konacan broj')
        return 1
    if exp_path == '-':
        return 0 if a >= 0 else 1
    b = float(open(exp_path).read().split()[0])
    if abs(a - b) / max(1.0, abs(b)) <= 1e-9:
        return 0
    print('dobiveno %.12f, ocekivano %.12f' % (a, b))
    return 1


sys.exit(main())
