# Brute force za male ulaze, dva neovisna izračuna.
# 1) particije(): isprobaj SVE podjele niza razlika b_1..b_{n+1} na skupine i nađi podjelu s
#    najviše skupina u kojoj svaka skupina ima zbroj 0; odgovor je (n+1) - broj skupina.
# 2) bfs() (samo n <= 5): najkraći niz stvarnih operacija BFS-om po stanjima niza razlika, pri
#    čemu operacija prebacuje cijelu vrijednost jednog elementa u drugi (takve operacije su
#    dovoljne za optimum: unutar skupine zbroja 0 vrijednosti se redom "guraju" u susjeda).
#    Oba izračuna se moraju slagati (assert).
import sys
from collections import deque


def particije(b):
    m = len(b)
    best = 0
    sums = []

    def rec(i):
        nonlocal best
        if i == m:
            if all(s == 0 for s in sums):
                best = max(best, len(sums))
            return
        for k in range(len(sums)):
            sums[k] += b[i]
            rec(i + 1)
            sums[k] -= b[i]
        sums.append(b[i])
        rec(i + 1)
        sums.pop()

    rec(0)
    return m - best


def bfs(a):
    # stanje: niz razlika; operacija (l, r), l < r: prebaci cijeli b_l u b_r (x = -b_l)
    # ili cijeli b_r u b_l. Svako rješenje u obliku šume može se tako izvesti (list -> susjed).
    m = len(a) + 1
    b = tuple((a[i] if i < len(a) else 0) - (a[i - 1] if i > 0 else 0) for i in range(m))
    cilj = tuple([0] * m)
    dist = {b: 0}
    q = deque([b])
    while q:
        s = q.popleft()
        if s == cilj:
            return dist[s]
        for l in range(m):
            if s[l] == 0:
                continue
            for r in range(m):
                if r == l:
                    continue
                t = list(s)
                t[r] += t[l]
                t[l] = 0
                t = tuple(t)
                if t not in dist:
                    dist[t] = dist[s] + 1
                    q.append(t)
    return -1


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = [int(x) for x in data[1:1 + n]]
    m = n + 1
    b = [(a[i] if i < n else 0) - (a[i - 1] if i > 0 else 0) for i in range(m)]
    odg = particije(b)
    if n <= 5:
        assert bfs(a) == odg, (bfs(a), odg)
    print(odg)


main()
