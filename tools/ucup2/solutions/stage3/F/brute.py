# Brute force: pamti sve robe i za svaki upit pregleda sve.
import sys
def main():
    data = sys.stdin.read().split()
    q = int(data[0]); p = 1
    goods = []
    last = 0
    out = []
    for _ in range(q):
        t = int(data[p]); x = int(data[p + 1]) ^ last; y = int(data[p + 2]) ^ last; p += 3
        if t == 1:
            w = int(data[p]) ^ last; p += 1
            goods.append((x, y, w))
        else:
            last = max([w for (a, b, w) in goods if a != x and b != y], default=0)
            out.append(last)
    print('\n'.join(map(str, out)))
main()
