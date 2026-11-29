# Brute force: isproba SVE cjelobrojne vrijednosti f_k u sigurnom rasponu i za svaku
# izračuna DFT točno po definiciji iz teksta zadatka.
import sys, cmath, math

def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    f = [int(x) for x in data[2:2 + n]]
    # Za |v| > 2 * (zbroj |f_s| ostalih) + 1 već je |F_0| veći nego za v = 0, pa je raspon dovoljan.
    R = 2 * sum(abs(x) for x in f) + 3
    best = float('inf')
    for v in range(-R, R + 1):
        f[k] = v
        cur = 0.0
        for t in range(n):
            F = 0j
            for s in range(n):
                F += f[s] * cmath.exp(-2j * math.pi * s * t / n)
            cur = max(cur, abs(F))
        best = min(best, cur)
    print('%.12f' % best)

main()
