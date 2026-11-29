# Generator: python3 gen.py <seed> [small|big] [run1|run2]
# Prati samo duljine (datoteke po verzijama i međuspremnika), što je dovoljno da sve
# naredbe budu valjane. Test je ili "prvo pokretanje" (završava sa serialize) ili
# "drugo pokretanje" (počinje s deserialize i dnevnikom u formatu našeg rješenja,
# koji generator sam sastavi iz slučajnog niza naredbi).
import random
import sys

LIM = 2 ** 63 - 1


class Duljine:
    def __init__(self):
        self.pov = [0]
        self.tren = 0
        self.medju = 0

    def d(self):
        return self.pov[self.tren]

    def nova(self, x):
        del self.pov[self.tren + 1:]
        self.pov.append(x)
        self.tren += 1


def niz(k, abeceda):
    return ''.join(random.choice(abeceda) for _ in range(k))


def interval(L, najvise=None):
    """Slučajan neprazan [l, r) unutar [0, L)."""
    if najvise is None:
        l = random.randint(0, L - 1)
        r = random.randint(l + 1, L)
    else:
        k = random.randint(1, min(L, najvise))
        l = random.randint(0, L - k)
        r = l + k
    return l, r


def naredbe(m, st, tezine, maxstr, abeceda, proracun, ispis=True, maxprint=30, ogromno=False):
    """m slučajnih valjanih naredbi; vraća (retke, dnevnik u formatu rješenja)."""
    redci, dn = [], []
    vrste = ['insert', 'erase', 'print', 'copy', 'cut', 'paste', 'undo', 'redo', 'dupl']
    while len(redci) < m:
        op = random.choices(vrste, tezine)[0]
        L = st.d()
        if op == 'insert':
            k = min(random.randint(1, maxstr), proracun[0])
            if k <= 0 or L + k > LIM:
                continue
            proracun[0] -= k
            p = random.randint(0, L)
            s = niz(k, abeceda)
            redci.append('insert %d %s' % (p, s))
            dn.append('i%d,%d,%s' % (p, k, s))
            st.nova(L + k)
        elif op in ('erase', 'copy', 'cut'):
            if L == 0:
                continue
            if ogromno and op != 'copy':
                l, r = interval(L, random.choice([5, 1000, L // 1000 + 1]))
            else:
                l, r = interval(L, random.choice([None, 5]))
            redci.append('%s %d %d' % (op, l, r))
            dn.append('%s%d,%d' % ({'erase': 'e', 'copy': 'c', 'cut': 'x'}[op], l, r))
            if op != 'erase':
                st.medju = r - l
            if op != 'copy':
                st.nova(L - (r - l))
        elif op == 'print':
            if L == 0 or not ispis:
                continue
            l, r = interval(L, maxprint)
            redci.append('print %d %d' % (l, r))
        elif op == 'paste':
            if st.medju == 0 or L + st.medju > LIM:
                continue
            p = random.randint(0, L)
            redci.append('paste %d' % p)
            dn.append('p%d' % p)
            st.nova(L + st.medju)
        elif op == 'undo':
            redci.append('undo')
            dn.append('u')
            if st.tren > 0:
                st.tren -= 1
        elif op == 'redo':
            redci.append('redo')
            dn.append('r')
            if st.tren + 1 < len(st.pov):
                st.tren += 1
        else:  # udvostručenje: kopiraj sve i zalijepi (dvije naredbe)
            if L == 0 or 2 * L > LIM or len(redci) + 2 > m:
                continue
            p = random.choice([0, L, random.randint(0, L)])
            redci += ['copy 0 %d' % L, 'paste %d' % p]
            dn += ['c0,%d' % L, 'p%d' % p]
            st.medju = L
            st.nova(2 * L)
    return redci, 'S' + ''.join(dn)


def test(mode, vrsta=None):
    svi = ''.join(chr(c) for c in range(33, 127))
    if mode == 'small':
        n = random.randint(1, random.choice([6, 15, 40]))
        abeceda = random.choice(['ab', 'abc', svi, '0123456789,iecxpurS'])
        maxstr = random.choice([1, 3, 8])
        #          ins era pri cop cut pas und red dupl
        tezine = random.choice([
            [5, 2, 4, 2, 2, 3, 2, 2, 0],
            [3, 1, 4, 1, 1, 2, 1, 1, 6],     # duljina brzo raste do 2^63
            [2, 2, 3, 2, 2, 2, 5, 5, 1],     # puno undo/redo
        ])
        proracun = [200]
        maxprint, ogromno = 30, False
    else:
        n = 10000
        abeceda = svi
        tip = random.randint(0, 2)
        if tip == 0:    # ogromna datoteka, puno rezanja i lijepljenja (najviše čvorova)
            maxstr, tezine, proracun = 100, [1, 3, 1, 3, 3, 6, 1, 1, 0], [10 ** 6]
        elif tip == 1:  # puno umetanja i ispisa
            maxstr, tezine, proracun = 200, [6, 1, 3, 1, 1, 2, 1, 1, 0], [10 ** 6]
        else:           # sve podjednako
            maxstr, tezine, proracun = 100, [2, 2, 2, 2, 2, 2, 1, 1, 0], [10 ** 6]
        maxprint, ogromno = 99, True
    if vrsta is None:
        vrsta = random.choice(['run1', 'run2'])

    def uvod(st, m, k):
        """Za velike testove: jedan niz duljine k pa udvostručenja do blizu 2^63."""
        s = niz(k, abeceda)
        redci, dn = ['insert 0 ' + s], ['i0,%d,%s' % (k, s)]
        st.nova(k)
        while 4 * st.d() <= LIM and len(redci) + 2 <= m:
            L = st.d()
            redci += ['copy 0 %d' % L, 'paste %d' % L]
            dn += ['c0,%d' % L, 'p%d' % L]
            st.medju = L
            st.nova(2 * L)
        return redci, ''.join(dn)

    st = Duljine()
    if vrsta == 'run1':
        pocetak = []
        if mode == 'big':
            proracun[0] -= 700000
            pocetak, _ = uvod(st, n - 1, 700000)
        ostalo, _ = naredbe(n - 1 - len(pocetak), st, tezine, maxstr, abeceda, proracun,
                            maxprint=maxprint, ogromno=ogromno)
        return [str(n)] + pocetak + ostalo + ['serialize']
    # run2: dnevnik "prvog pokretanja" sastavi generator
    m = 9999 if mode == 'big' else random.randint(0, 25)
    stari = [proracun[0] // 2]   # znakovi za umetanja u dnevniku "prvog pokretanja"
    if mode == 'big':
        _, dn1 = uvod(st, m, 500000)
        _, dn2 = naredbe(m - 130, st, tezine, maxstr, abeceda, stari, ispis=False, ogromno=ogromno)
        dn = 'S' + dn1 + dn2[1:]
    else:
        _, dn = naredbe(m, st, tezine, maxstr, abeceda, stari, ispis=False)
    L = st.d()
    st = Duljine()
    st.nova(L)
    ostalo, _ = naredbe(n - 1, st, tezine, maxstr, abeceda, proracun, maxprint=maxprint, ogromno=ogromno)
    return [str(n), 'deserialize ' + dn] + ostalo


if __name__ == '__main__':
    seed = int(sys.argv[1])
    mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
    vrsta = sys.argv[3] if len(sys.argv) > 3 else None
    random.seed(seed * 2 + (mode == 'big'))
    print('\n'.join(test(mode, vrsta)))
