# Brute force: za svaki upit "?" linearno trazi prvi zivi brid s tocno jednim krajem u U.
import sys
def main():
    data = sys.stdin.read().split()
    p = 0
    n = int(data[p]); m = int(data[p + 1]); p += 2
    edges = []
    for _ in range(m):
        edges.append((int(data[p]), int(data[p + 1]))); p += 2
    q = int(data[p]) if p < len(data) else 0; p += 1
    inU = [False] * (n + 1)
    alive = [True] * m
    out = []
    for _ in range(q):
        c = data[p]; p += 1
        if c == '?':
            ans = 0
            for i, (u, v) in enumerate(edges):
                if alive[i] and inU[u] != inU[v]:
                    alive[i] = False
                    ans = i + 1
                    break
            out.append(ans)
        else:
            v = int(data[p]); p += 1
            assert inU[v] == (c == '-')
            inU[v] = not inU[v]
    print('\n'.join(map(str, out)))
main()
