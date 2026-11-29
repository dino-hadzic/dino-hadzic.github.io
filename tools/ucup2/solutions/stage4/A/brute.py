# Doslovna simulacija procesa iz teksta zadatka (Python ima velike cijele brojeve).
import sys

def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    a = [int(x) for x in data[2:2 + n]]
    edges = []
    outdeg = [0] * n
    for e in range(m):
        u = int(data[2 + n + 2 * e]) - 1
        v = int(data[3 + n + 2 * e]) - 1
        edges.append((u, v))
        outdeg[u] += 1
    x = [i for i in range(n) if outdeg[i] == 0][0]
    t = 0
    while any(a):
        b = a
        a = [0] * n
        for u, v in edges:
            a[v] += b[u]
        a[x] += b[x] // 2
        t += 1
    print(t % 998244353)

main()
