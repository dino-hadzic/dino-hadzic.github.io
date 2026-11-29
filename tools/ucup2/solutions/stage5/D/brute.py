# Brute force za stress test: ulaz je drugo pokretanje ("2 n x y" + drugi dio toka) kojem je
# gen.py dodao treći redak s prvim dijelom toka (rješenje ga ne čita). Brojimo pojavljivanja u
# cijelom toku i ispisujemo dva broja koja se pojavljuju točno jednom.
import sys
from collections import Counter

lines = sys.stdin.read().split('\n')
head = lines[0].split()
assert head[0] == '2'
n = int(head[1])
second = lines[1].split() if len(lines) > 1 else []
first = lines[2].split() if len(lines) > 2 else []
assert len(second) == n
cnt = Counter(int(v) for v in second + first)
ans = sorted(v for v, c in cnt.items() if c == 1)
assert len(ans) == 2
print(ans[0], ans[1])
