# Brute force: za svaki dan isproba sve poretke cudovista (n <= 7, mali m).
import sys
from itertools import permutations

def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    mon = [tuple(int(x) for x in data[2 + 4 * i: 6 + 4 * i]) for i in range(n)]
    total = 0
    for k in range(m + 1):
        cur = [(a + da * k, b + db * k) for a, da, b, db in mon]
        best = None
        for p in permutations(cur):
            need = 0   # potreban pocetni HP za ovaj poredak
            bal = 0    # promjena HP-a dosad
            for a, b in p:
                need = max(need, a - bal)
                bal += b - a
            if best is None or need < best:
                best = need
        total += best
    print(total % (1 << 64))

main()
