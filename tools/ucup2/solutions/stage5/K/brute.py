# Spori model: datoteka je nebalansirano nepromjenjivo "uže" (rope) - list je str,
# unutarnji čvor je (duljina, lijevo, desno). Nema treapa ni slučajnosti; podnosi i
# duljine do 2^63 jer se kopirani dijelovi dijele. Serijalizacija je isti dnevnik
# naredbi kao u sol.cpp (format: vidi sol.cpp), deserijalizacija ga ponovno izvede.
import sys
sys.setrecursionlimit(1000000)


def duljina(x):
    return len(x) if isinstance(x, str) else x[0]


def spoji(a, b):
    if duljina(a) == 0:
        return b
    if duljina(b) == 0:
        return a
    return (duljina(a) + duljina(b), a, b)


def podniz(x, l, r):
    """Uže koje predstavlja znakove [l, r) užeta x."""
    if l >= r:
        return ''
    if l == 0 and r == duljina(x):
        return x
    if isinstance(x, str):
        return x[l:r]
    la = duljina(x[1])
    if r <= la:
        return podniz(x[1], l, r)
    if l >= la:
        return podniz(x[2], l - la, r - la)
    return spoji(podniz(x[1], l, la), podniz(x[2], 0, r - la))


def tekst(x):
    dijelovi, stog = [], [x]
    while stog:
        y = stog.pop()
        if isinstance(y, str):
            dijelovi.append(y)
        else:
            stog.append(y[2])
            stog.append(y[1])
    return ''.join(dijelovi)


class Uredjivac:
    def __init__(self):
        self.povijest = ['']
        self.tren = 0
        self.medju = ''
        self.dnevnik = 'S'

    def dat(self):
        return self.povijest[self.tren]

    def nova(self, x):
        del self.povijest[self.tren + 1:]
        self.povijest.append(x)
        self.tren += 1

    def insert(self, p, s):
        d = self.dat()
        self.nova(spoji(spoji(podniz(d, 0, p), s), podniz(d, p, duljina(d))))
        self.dnevnik += 'i%d,%d,%s' % (p, len(s), s)

    def erase(self, l, r, znak='e'):
        d = self.dat()
        self.nova(spoji(podniz(d, 0, l), podniz(d, r, duljina(d))))
        self.dnevnik += '%s%d,%d' % (znak, l, r)

    def copy(self, l, r):
        self.medju = podniz(self.dat(), l, r)
        self.dnevnik += 'c%d,%d' % (l, r)

    def cut(self, l, r):
        self.medju = podniz(self.dat(), l, r)
        self.erase(l, r, 'x')

    def paste(self, p):
        d = self.dat()
        self.nova(spoji(spoji(podniz(d, 0, p), self.medju), podniz(d, p, duljina(d))))
        self.dnevnik += 'p%d' % p

    def undo(self):
        if self.tren > 0:
            self.tren -= 1
        self.dnevnik += 'u'

    def redo(self):
        if self.tren + 1 < len(self.povijest):
            self.tren += 1
        self.dnevnik += 'r'

    def print(self, l, r):
        return tekst(podniz(self.dat(), l, r))

    def deserialize(self, s):
        i = 1

        def broj():
            nonlocal i
            j = i
            while j < len(s) and s[j].isdigit():
                j += 1
            v = int(s[i:j])
            i = j
            return v
        while i < len(s):
            op = s[i]
            i += 1
            if op == 'u':
                self.undo()
            elif op == 'r':
                self.redo()
            elif op == 'p':
                self.paste(broj())
            else:
                x = broj()
                i += 1
                y = broj()
                if op == 'i':
                    i += 1
                    self.insert(x, s[i:i + y])
                    i += y
                elif op == 'e':
                    self.erase(x, y)
                elif op == 'c':
                    self.copy(x, y)
                else:
                    self.cut(x, y)
        d = self.dat()
        self.povijest = ['', d]
        self.tren = 1
        self.medju = ''


def izvedi(redci, ed=None):
    """Izvedi naredbe (lista redaka bez prvog retka s n); vrati (ispis, uređivač)."""
    ed = ed or Uredjivac()
    out = []
    for line in redci:
        t = line.split()
        if not t:
            continue
        op = t[0]
        if op == 'insert':
            ed.insert(int(t[1]), t[2])
        elif op == 'erase':
            ed.erase(int(t[1]), int(t[2]))
        elif op == 'print':
            out.append(ed.print(int(t[1]), int(t[2])))
        elif op == 'copy':
            ed.copy(int(t[1]), int(t[2]))
        elif op == 'cut':
            ed.cut(int(t[1]), int(t[2]))
        elif op == 'paste':
            ed.paste(int(t[1]))
        elif op == 'undo':
            ed.undo()
        elif op == 'redo':
            ed.redo()
        elif op == 'serialize':
            out.append(ed.dnevnik)
        elif op == 'deserialize':
            ed.deserialize(t[1])
    return out, ed


if __name__ == '__main__':
    data = sys.stdin.read().split('\n')
    out, _ = izvedi(data[1:1 + int(data[0])])
    sys.stdout.write('\n'.join(out) + '\n')
