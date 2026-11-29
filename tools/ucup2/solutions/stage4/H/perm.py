"""Skrivena permutacija p brojeva 0..2^64-1 s p(0) = 0, odredena kljucem ili eksplicitnom tablicom (ista kao u interactor.cpp)."""
MASK = (1 << 64) - 1


def _mix(z):
    z = (z + 0x9E3779B97F4A7C15) & MASK
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
    return z ^ (z >> 31)


class Perm:
    def __init__(self, key):
        self.ident = key == 0
        self.fw = self.bw = None  # eksplicitna tablica (samo za sluzbeni primjer)
        if not self.ident:
            self.m1 = _mix(key) | 1
            self.m2 = _mix((key + 1) & MASK) | 1
            self.i1 = pow(self.m1, -1, 1 << 64)
            self.i2 = pow(self.m2, -1, 1 << 64)

    @staticmethod
    def from_tokens(tok):
        """Odvoji opis permutacije s kraja liste tokena testa; vrati (Perm, preostali tokeni)."""
        if 'key' in tok:
            i = tok.index('key')
            return Perm(int(tok[i + 1])), tok[:i]
        if 'map' in tok:
            i = tok.index('map')
            P = Perm(0)
            v = list(map(int, tok[i + 2:]))
            P.fw = {0: 0}
            P.fw.update(zip(v[0::2], v[1::2]))
            P.bw = {b: a for a, b in P.fw.items()}
            return P, tok[:i]
        return Perm(0), tok

    def p(self, x):
        if self.fw is not None:
            return self.fw[x]
        if self.ident:
            return x
        y = (x * self.m1) & MASK
        y ^= y >> 31
        y = (y * self.m2) & MASK
        y ^= y >> 29
        return y

    def pinv(self, y):
        if self.fw is not None:
            return self.bw[y]
        if self.ident:
            return y
        y ^= (y >> 29) ^ (y >> 58)
        y = (y * self.i2) & MASK
        y ^= (y >> 31) ^ (y >> 62)
        return (y * self.i1) & MASK
