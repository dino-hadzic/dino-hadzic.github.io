# Checker: python3 check.py <ulaz> <ocekivano|-> <dobiveno>
# Simulira upite: svaki ispisani brid mora biti ziv i imati tocno jedan kraj u U;
# 0 je dopusteno samo ako takav brid ne postoji.
import sys
def main():
    data = open(sys.argv[1]).read().split()
    got = open(sys.argv[3]).read().split()
    p = 0
    n = int(data[p]); m = int(data[p + 1]); p += 2
    edges = []
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        u = int(data[p]); v = int(data[p + 1]); p += 2
        edges.append((u, v)); adj[u].append(i); adj[v].append(i)
    q = int(data[p]) if p < len(data) else 0; p += 1
    inU = [False] * (n + 1)
    alive = [True] * m
    g = 0
    for qi in range(q):
        c = data[p]; p += 1
        if c == '?':
            if g >= len(got):
                print('premalo odgovora'); sys.exit(1)
            try:
                a = int(got[g])
            except ValueError:
                print('odgovor nije broj'); sys.exit(1)
            g += 1
            if a == 0:
                if any(alive[i] and inU[edges[i][0]] != inU[edges[i][1]] for i in range(m)):
                    print(f'upit {qi + 1}: ispisano 0, a rez nije prazan'); sys.exit(1)
            else:
                if not (1 <= a <= m) or not alive[a - 1]:
                    print(f'upit {qi + 1}: brid {a} ne postoji ili je vec obrisan'); sys.exit(1)
                u, v = edges[a - 1]
                if inU[u] == inU[v]:
                    print(f'upit {qi + 1}: brid {a} nije u rezu'); sys.exit(1)
                alive[a - 1] = False
        else:
            v = int(data[p]); p += 1
            inU[v] = not inU[v]
    if g != len(got):
        print('previse odgovora'); sys.exit(1)
    # referentni izlaz se ne usporeduje: razlicit izbor bridova mijenja i kasnije odgovore
main()
