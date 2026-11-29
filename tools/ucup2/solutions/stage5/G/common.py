"""Zajedničke pomoćne funkcije za gen.py, check.py i bijection.py (retci su cijeli brojevi-maske)."""


def is_good(rows):
    """Determinanta mod 2 je neparna <=> retci su linearno nezavisni nad GF(2)."""
    basis = {}
    for x in rows:
        while x:
            h = x.bit_length() - 1
            if h not in basis:
                basis[h] = x
                break
            x ^= basis[h]
        if x == 0:
            return False
    return True


def is_lucky(rows, n):
    """Pohlepno sparivanje iz teksta zadatka; bit c (od lijeva) retka je znak c niza."""
    used = [False] * n
    for s in rows:
        for c in range(n):
            if s[c] == '1' and not used[c]:
                used[c] = True
                break
        else:
            return False
    return True


def to_ints(strs):
    return [int(s, 2) for s in strs]
