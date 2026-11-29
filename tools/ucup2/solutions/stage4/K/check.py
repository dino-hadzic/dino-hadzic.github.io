# Checker za K. Keychain:  python3 check.py <ulaz> <očekivani izlaz ili -> <dobiveni izlaz>
# Provjerava format, ograničenja na ispisane brojeve, siječe li Γ sve kružnice (ε = 1e-6, kao
# u tekstu zadatka) i odstupa li R od očekivanog (prvi broj očekivanog izlaza) najviše 1e-6
# apsolutno ili relativno. Račun je u aritmetici s 60 znamenaka.
import os
import sys
from decimal import Decimal, getcontext
getcontext().prec = 60
EPS = Decimal('1e-6')
TOL = Decimal(os.environ.get('KEYCHAIN_TOL', '1e-6'))
LIM = 10 ** 18

def fail(msg):
    print(msg)
    sys.exit(1)

def main():
    inp = open(sys.argv[1]).read().split()
    n = int(inp[0])
    P = [(int(inp[1 + 2 * i]), int(inp[2 + 2 * i])) for i in range(n)]
    got = open(sys.argv[3]).read().split()
    if len(got) < 2:
        fail('prekratak izlaz')
    try:
        R = Decimal(got[0])
    except Exception:
        fail('R nije broj')
    if not R.is_finite() or R < 0 or R > 10 ** 5:
        fail('R izvan [0, 1e5]')
    try:
        if got[1] == 'C':
            if len(got) != 6:
                fail('krivi broj tokena')
            X, Y, Z = int(got[2]), int(got[3]), int(got[4])
            r = Decimal(got[5])
            if max(abs(X), abs(Y), abs(Z)) > LIM or Z == 0:
                fail('X, Y, Z izvan ograničenja')
            if not r.is_finite() or r < 0 or r > LIM:
                fail('r izvan ograničenja')
            for x, y in P:
                d = Decimal((X - x * Z) ** 2 + (Y - y * Z) ** 2).sqrt() / abs(Z)
                if not (abs(R - r) - EPS <= d <= R + r + EPS):
                    fail('kružnica ne siječe kružnicu oko (%d, %d): d = %s' % (x, y, d))
        elif got[1] == 'L':
            if len(got) != 5:
                fail('krivi broj tokena')
            a, b, c = int(got[2]), int(got[3]), int(got[4])
            if max(abs(a), abs(b), abs(c)) > LIM or (a == 0 and b == 0):
                fail('a, b, c izvan ograničenja')
            for x, y in P:
                d = Decimal(abs(a * x + b * y - c)) / Decimal(a * a + b * b).sqrt()
                if d > R + EPS:
                    fail('pravac ne siječe kružnicu oko (%d, %d): d = %s' % (x, y, d))
        else:
            fail('nepoznata vrsta: ' + got[1])
    except ValueError:
        fail('neispravan broj')
    if sys.argv[2] != '-':
        E = Decimal(open(sys.argv[2]).read().split()[0])
        if abs(R - E) > TOL * max(Decimal(1), E):
            fail('R = %s, očekivano %s' % (R, E))
    sys.exit(0)

main()
