# Brute force: nabroji sve jednostavne cikluse (DFS po putovima) i izračunaj gcd njihovih duljina.
import sys
from math import gcd
def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        a, b, c = int(data[2 + 3 * i]), int(data[3 + 3 * i]), int(data[4 + 3 * i])
        adj[a].append((b, c)); adj[b].append((a, c))
    g = 0
    used = [False] * (n + 1)
    sys.setrecursionlimit(10000)
    def dfs(s, v, length, cnt):
        nonlocal g
        for to, c in adj[v]:
            if to == s and cnt >= 3:
                g = gcd(g, length + c)
            elif to > s and not used[to]:
                used[to] = True
                dfs(s, to, length + c, cnt + 1)
                used[to] = False
    for s in range(1, n + 1):   # s je najmanji vrh ciklusa
        used[s] = True
        dfs(s, s, 0, 1)
        used[s] = False
    print(g)
main()
