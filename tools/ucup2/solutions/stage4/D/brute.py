import sys
from itertools import combinations
def main():
    d = sys.stdin.read().split(); p = 0
    n, q = int(d[0]), int(d[1]); p = 2
    a = [int(d[p + i]) for i in range(n)]; p += n
    P = [sum(a[j] for j in range(n) if i >> j & 1) for i in range(1 << n)]
    out = []
    for _ in range(q):
        t = int(d[p]); l = int(d[p + 1], 2); r = int(d[p + 2], 2); p += 3
        if t == 1:
            x = int(d[p]); p += 1
            for i in range(l, r + 1): P[i] += x
        else:
            s = 0
            for i, j, k in combinations(range(l, r + 1), 3):
                s += P[i] * P[j] * P[k]
            out.append(s % 998244353)
    print('\n'.join(map(str, out)))
main()
