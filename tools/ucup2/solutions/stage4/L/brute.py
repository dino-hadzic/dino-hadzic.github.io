# Brute force: g_i izravno po definiciji (O(n^3)), a zatim za svaki i tražimo t takav da je
# F_i(t) > F_j(t) za sve j != i:  t > (g_j - g_i)/(i - j) za j < i  i  t < (g_i - g_j)/(j - i) za j > i.
import sys
from fractions import Fraction

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = list(map(int, data[1:n + 2]))
    b = list(map(int, data[n + 2:2 * n + 3]))
    c = list(map(int, data[2 * n + 3:3 * n + 4]))
    m = 3 * n
    g = [None] * (m + 1)
    for x in range(n + 1):
        for y in range(n + 1):
            for z in range(n + 1):
                s = a[x] + b[y] + c[z]
                if g[x + y + z] is None or s > g[x + y + z]:
                    g[x + y + z] = s
    res = []
    for i in range(m + 1):
        lo = None   # t mora biti strogo veći od lo
        hi = None   # t mora biti strogo manji od hi
        for j in range(i):
            v = Fraction(g[j] - g[i], i - j)
            if lo is None or v > lo:
                lo = v
        for j in range(i + 1, m + 1):
            v = Fraction(g[i] - g[j], j - i)
            if hi is None or v < hi:
                hi = v
        pobjeduje = lo is None or hi is None or lo < hi
        if not pobjeduje:
            res.append(i)
    print(len(res))
    print(' '.join(map(str, res)))

main()
