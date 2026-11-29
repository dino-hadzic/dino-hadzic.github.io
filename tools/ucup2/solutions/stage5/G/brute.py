"""Naivna O(n^3) izvedba iste bijekcije nad listama (bez bitovnih trikova), za usporedbu sa sol.cpp."""
import sys


def good_to_lucky(a):
    n = len(a)
    a = [row[:] for row in a]
    b = [[None] * n for _ in range(n)]
    used = [False] * n
    for i in range(n):
        j = next(c for c in range(n) if not used[c] and a[i][c] == 1)
        for c in range(n):
            if not used[c]:
                assert b[i][c] is None
                b[i][c] = a[i][c]
        for r in range(i + 1, n):
            assert b[r][j] is None
            b[r][j] = a[r][j]
        for r in range(i + 1, n):
            if a[r][j] == 1:
                for c in range(n):
                    a[r][c] ^= a[i][c]
        used[j] = True
    return b


def lucky_to_good(b):
    n = len(b)
    used = [False] * n
    match = []
    a = []
    for i in range(n):
        j = next(c for c in range(n) if not used[c] and b[i][c] == 1)
        match.append(j)
        a.append([0 if used[c] else b[i][c] for c in range(n)])
        used[j] = True
    for i in range(n - 1, -1, -1):
        for r in range(i + 1, n):
            if b[r][match[i]] == 1:
                for c in range(n):
                    a[r][c] ^= a[i][c]
    return a


def main():
    tok = sys.stdin.read().split()
    t = int(tok[0]); p = 1
    out = []
    for _ in range(t):
        typ = tok[p]; n = int(tok[p + 1]); p += 2
        m = [[int(ch) for ch in tok[p + i]] for i in range(n)]; p += n
        res = good_to_lucky(m) if typ == 'good' else lucky_to_good(m)
        out.append(str(n))
        out.extend(''.join(map(str, row)) for row in res)
    print('\n'.join(out))


main()
