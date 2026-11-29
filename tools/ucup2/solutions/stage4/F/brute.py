# Brute force: za svaki upit doslovno primijeni promjenu na podstablu i
# izračunaj udaljenost od x do svakog čvora penjanjem do zajedničkog pretka.
import sys
def main():
    data = sys.stdin.read().split()
    n, q = int(data[0]), int(data[1])
    a = [0] + [int(t) for t in data[2:2 + n]]
    par = [0] * (n + 1); w = [0] * (n + 1); lvl = [0] * (n + 1)
    p = 2 + n
    for i in range(2, n + 1):
        par[i] = int(data[p]); w[i] = int(data[p + 1]); p += 2
        lvl[i] = lvl[par[i]] + 1
    def dist(u, v):
        d = 0
        while u != v:
            if lvl[u] < lvl[v]:
                u, v = v, u
            d += w[u]; u = par[u]
        return d
    def in_subtree(j, y):
        while j != 0:
            if j == y:
                return True
            j = par[j]
        return False
    out = []
    for _ in range(q):
        x, y, v = int(data[p]), int(data[p + 1]), int(data[p + 2]); p += 3
        for j in range(1, n + 1):
            if in_subtree(j, y):
                a[j] += v
        best = None; bi = 0
        for j in range(1, n + 1):
            val = dist(x, j) - a[j]
            if best is None or val > best:
                best = val; bi = j
        out.append('%d %d' % (bi, best))
    print('\n'.join(out))
main()
