# Brute force: BFS iz svakog vrha po matrici susjedstva komplementa, O(n^3).
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    ok = [[True] * n for _ in range(n)]
    for i in range(m):
        u, v = int(data[2 + 2 * i]) - 1, int(data[3 + 2 * i]) - 1
        ok[u][v] = ok[v][u] = False
    ans = [0] * n
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in range(n):
                if w != u and ok[u][w] and d[w] < 0:
                    d[w] = d[u] + 1
                    q.append(w)
        for v in range(s + 1, n):
            if d[v] > 0:
                ans[d[v]] += 1
    print(*ans[1:])

main()
