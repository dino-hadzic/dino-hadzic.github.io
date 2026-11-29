# Brute force: BFS po stvarnom procesu, bez ikakve formule.
# Isprobamo svaki podniz "spbsu" kao kodnu riječ; ostala slova su zasebne poruke
# od po jednog slova (to je najslobodnija moguća podjela). Od primljenog niza
# unatrag radimo zamjene susjednih slova (kodno slovo <-> drugo slovo, ili dva
# druga slova) dok kodna riječ ne postane uzastopna. Najmanji broj zamjena = odgovor.
import sys
from itertools import combinations
from collections import deque


def main():
    data = sys.stdin.read().split()
    n = int(data[0]); s = data[1]
    w = 'spbsu'
    best = None
    for pos in combinations(range(n), 5):
        if any(s[pos[i]] != w[i] for i in range(5)):
            continue
        # stanje: niz oznaka, 1 = slovo kodne riječi, 0 = drugo slovo
        # (zamjena dvaju drugih slova ne mijenja niz oznaka pa je nikad ne trebamo;
        #  dva kodna slova ne smiju se zamijeniti)
        start = tuple(1 if i in pos else 0 for i in range(n))
        dist = {start: 0}
        q = deque([start])
        res = None
        while q:
            cur = q.popleft()
            d = dist[cur]
            if best is not None and d >= best:
                break
            ones = [i for i in range(n) if cur[i]]
            if ones[-1] - ones[0] == 4:
                res = d
                break
            for i in range(n - 1):
                if cur[i] != cur[i + 1]:
                    nxt = list(cur)
                    nxt[i], nxt[i + 1] = nxt[i + 1], nxt[i]
                    nxt = tuple(nxt)
                    if nxt not in dist:
                        dist[nxt] = d + 1
                        q.append(nxt)
        if res is not None and (best is None or res < best):
            best = res
    print(best)


main()
