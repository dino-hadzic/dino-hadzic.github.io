# Brute force: DP po svim stanjima (broj koraka prvog i drugog zetona), O(n^3), aritmetika modulo p.
import sys
MOD = 998244353
def main():
    data = sys.stdin.read().split()
    a, b, c, n = map(int, data[:4])
    inv3 = pow(3, MOD - 2, MOD)
    # vjer[x][y] = vjerojatnost da je nakon t koraka prvi zeton napravio x, drugi y, treci t - x - y koraka
    vjer = {(0, 0): 1}
    out = []
    for t in range(1, n + 1):
        nova = {}
        for (x, y), pr in vjer.items():
            q = pr * inv3 % MOD
            for k in ((x + 1, y), (x, y + 1), (x, y)):
                nova[k] = (nova.get(k, 0) + q) % MOD
        vjer = nova
        e = 0
        for (x, y), pr in vjer.items():
            e = (e + pr * max(a + x, b + y, c + t - x - y)) % MOD
        out.append(e)
    print('\n'.join(map(str, out)))
main()
