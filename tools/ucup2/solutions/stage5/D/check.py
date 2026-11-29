# Checker: python3 check.py <ulaz> <očekivano|-> <dobiveno>
#  * prvo pokretanje (q = 1): stanje je proizvoljno, provjerava se samo format (dva 64-bitna broja);
#  * drugo pokretanje (q = 2) s trećim retkom (prvi dio toka, dodaje ga gen.py): odgovor mora biti
#    skup dvaju brojeva koji se u cijelom toku pojavljuju točno jednom (redoslijed nije bitan);
#  * drugo pokretanje bez trećeg retka (službeni primjer 2): stanje "1 736" ispisalo je rješenje
#    žirija, čije kodiranje stanja ne znamo, pa se provjerava samo format; pravi odgovor za taj
#    primjer provjerava run_twice.py (naše prvo pokretanje + drugi dio toka).
import sys
from collections import Counter

inp, exp, got = sys.argv[1], sys.argv[2], sys.argv[3]
lines = open(inp).read().split('\n')
head = lines[0].split()
g = open(got).read().split()
if len(g) != 2 or not all(t.isdigit() and int(t) < 2 ** 64 for t in g):
    print('izlaz nisu dva 64-bitna broja bez predznaka'); sys.exit(1)
if head[0] == '2' and len(lines) > 2 and lines[2].strip():
    cnt = Counter(int(v) for v in lines[1].split() + lines[2].split())
    ans = sorted(v for v, c in cnt.items() if c == 1)
    if sorted(map(int, g)) != ans:
        print('krivi odgovor: %s, točno %s' % (g, ans)); sys.exit(1)
    if exp != '-' and sorted(map(int, open(exp).read().split())) != ans:
        print('brute force se ne slaže s checkerom'); sys.exit(1)
sys.exit(0)
