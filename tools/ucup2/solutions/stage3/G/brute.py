# Brute force: isproba sva injektivna pridruživanja slovo -> znamenka (prva znamenka nije 0)
# i izračuna gcd svih dobivenih brojeva.
import sys
from itertools import permutations
from math import gcd

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for q in range(t):
        m = int(data[1 + 2 * q]); p = data[2 + 2 * q]
        slova = sorted(set(p))
        g = 0
        for perm in permutations(range(m), len(slova)):
            d = dict(zip(slova, perm))
            if d[p[0]] == 0:
                continue
            x = 0
            for ch in p:
                x = x * m + d[ch]
            g = gcd(g, x)
        out.append(str(g))
    print('\n'.join(out))

main()
