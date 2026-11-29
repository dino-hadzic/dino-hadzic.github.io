# Brute force: BFS po stanjima (cijeli niz a) s operacijama +1 i floor(/2).
# Vrijednosti ograničavamo na GRANICA (puno više od svih brojeva u malim testovima).
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = tuple(int(x) for x in data[1:1 + n])
    b = tuple(int(x) for x in data[1 + n:1 + 2 * n])
    GRANICA = 4 * max(max(a), max(b)) + 40
    dist = {a: 0}
    q = deque([a])
    while q:
        s = q.popleft()
        if s == b:
            print(dist[s])
            return
        d = dist[s]
        t = tuple(x + 1 for x in s)
        if max(t) <= GRANICA and t not in dist:
            dist[t] = d + 1
            q.append(t)
        t = tuple(x // 2 for x in s)
        if t not in dist:
            dist[t] = d + 1
            q.append(t)
    print(-1)

main()
