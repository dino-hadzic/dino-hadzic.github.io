# Brute force: za svakog natjecatelja isprobaj sve permutacije utrka i simuliraj prvenstvo.
import sys
from itertools import permutations

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    races = [[int(x) for x in data[1 + r * n: 1 + (r + 1) * n]] for r in range(n - 1)]
    out = []
    for p in range(1, n + 1):
        found = None
        for perm in permutations(range(n - 1)):
            alive = [True] * (n + 1)
            ok = True
            for r in perm:
                last = next(q for q in reversed(races[r]) if alive[q])
                if last == p:
                    ok = False
                    break
                alive[last] = False
            if ok:
                found = perm
                break
        if found is None:
            out.append('No')
        else:
            out.append('Yes')
            out.append(' '.join(str(r + 1) for r in found))
    print('\n'.join(out))

main()
