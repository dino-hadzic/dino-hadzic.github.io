# Brute force za male ulaze. Radi dvije nezavisne stvari:
#  1) najmanje vrijeme traži iscrpno: za svakog kandidata T i svaki izbor "najdalje mete" svake
#     banshee provjerava (prefiksnim sumama) može li se potreban broj hitaca rasporediti;
#  2) za nađeni raspored sastavi stvaran plan leta i gađanja i SIMULIRA ga po pravilima zadatka
#     (dva projektila po 12, štitovi, obnova štitova nakon 10 s po 2/s) u egzaktnoj aritmetici;
#     ako neka zgrada preživi ili se nešto dogodi nakon T, program pada (assert).
# Vrijeme je cijeli broj u jedinici 1/2100 s (let duljine 1 = 400, hitac = 1869, 10 s = 21000).
import sys
from fractions import Fraction
from itertools import combinations_with_replacement

LET, HITAC, DESET = 400, 1869, 21000


def kapaciteti(T, F, dol):
    return [max(0, (T - dol[f]) // HITAC) for f in F]


def izvedivo(T, F, dol, treba):
    n = len(treba)
    k = kapaciteti(T, F, dol)
    # za svaki sufiks zgrada: hitaca treba najviše koliko ih imaju banshee koje lete barem dotle
    for i in range(n):
        if sum(treba[i:]) > sum(kj for kj, f in zip(k, F) if f >= i):
            return False
    return True


def plan(T, F, dol, treba):
    """Tablica: redak = banshee, stupac q = njezin q-ti termin; vraća popis (vrijeme, zgrada)."""
    n = len(treba)
    k = kapaciteti(T, F, dol)
    slob = k[:]                       # duljina još praznog početka retka
    hici = []
    for i in range(n - 1, -1, -1):
        stupci = set()
        for _ in range(treba[i]):
            j = max((j for j in range(len(F)) if F[j] >= i), key=lambda j: slob[j])
            assert slob[j] >= 1
            q = slob[j]
            slob[j] -= 1
            stupci.add(q)
            t = dol[i] + HITAC * q
            assert t <= T
            hici.append((t, i, j))
        # termini u kojima se gađa zgrada i čine neprekinut niz
        assert max(stupci) - min(stupci) + 1 == len(stupci)
    # provjera da svaka banshee stigne: mete ne padaju, između hitaca ima vremena za let i punjenje
    for j in range(len(F)):
        moji = sorted((t, i) for t, i, jj in hici if jj == j)
        proslo_t, prosla_poz = 0, 0
        for t, i in moji:
            assert dol[i] >= prosla_poz and t - proslo_t >= (dol[i] - prosla_poz) + HITAC
            proslo_t, prosla_poz = t, dol[i]
    return sorted((t, i) for t, i, _ in hici)


def simuliraj(hici, zg, T):
    n = len(zg)
    hp = [Fraction(z[2]) for z in zg]
    st = [Fraction(z[3]) for z in zg]
    zadnje = [None] * n               # vrijeme zadnje štete
    for t, i in hici:
        assert t <= T
        if hp[i] <= 0:
            continue
        if zadnje[i] is not None and t - zadnje[i] > DESET:
            st[i] = min(Fraction(zg[i][3]), st[i] + Fraction(2 * (t - zadnje[i] - DESET), 2100))
        for _ in range(2):            # dva projektila po 12
            d = Fraction(12)
            u = min(st[i], d)
            st[i] -= u
            hp[i] -= d - u
        zadnje[i] = t
    assert all(x <= 0 for x in hp), 'zgrada je prezivjela'


def rijesi(n, m, zg):
    dol = [LET * max(0, z[0] - 6) for z in zg]
    treba = [(z[2] + z[3] + 23) // 24 for z in zg]
    ukupno = sum(treba)
    kandidati = sorted({d + HITAC * q for d in dol for q in range(1, ukupno + 1)})
    izbori = list(combinations_with_replacement(range(n), min(m, ukupno)))
    for T in kandidati:
        for F in izbori:
            if izvedivo(T, F, dol, treba):
                simuliraj(plan(T, F, dol, treba), zg, T)
                return T
    raise AssertionError('nema rjesenja')


def main():
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos]); pos += 1
    out = []
    for _ in range(t):
        n, m = int(data[pos]), int(data[pos + 1]); pos += 2
        zg = []
        for _ in range(n):
            zg.append(tuple(int(x) for x in data[pos:pos + 4])); pos += 4
        T = rijesi(n, m, zg)
        out.append('%.9f' % (Fraction(T, 2100)))
    print('\n'.join(out))


main()
