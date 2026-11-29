# Referentno "rjesenje" za male n: doda SVE bridove a -> c (redom po duljini), pa je svaki
# upit jedan brid. Broj bridova je n(n-1)/2, sto je unutar granice 6n samo za n <= 13;
# zato ga stress test koristi samo kao usporedbu formata, a ispravnost provjerava check.py.
import sys
def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    out = []
    edges = []
    for d in range(2, n + 1):
        for a in range(0, n - d + 1):
            edges.append((a, a + d - 1, a + d))
    out.append(str(len(edges)))
    for e in edges:
        out.append('%d %d %d' % e)
    q = int(data[1])
    for i in range(q):
        l, r = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        out.append('%d %d' % (l, r))
    print('\n'.join(out))
main()
