import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)


def rand_good(n, dens=0.5):
    """Slučajna regularna matrica: retke dodajemo dok su linearno nezavisni."""
    basis = {}
    rows = []
    while len(rows) < n:
        x = 0
        for c in range(n):
            if random.random() < dens:
                x |= 1 << c
        y = x
        while y:
            h = y.bit_length() - 1
            if h not in basis:
                basis[h] = y
                rows.append(x)
                break
            y ^= basis[h]
    return [format(x, '0%db' % n) for x in rows]


def rand_good_big(n):
    basis = {}
    rows = []
    while len(rows) < n:
        x = random.getrandbits(n)
        y = x
        while y:
            h = y.bit_length() - 1
            if h not in basis:
                basis[h] = y
                rows.append(x)
                break
            y ^= basis[h]
    return [format(x, '0%db' % n) for x in rows]


def rand_lucky(n, dens=0.5, big=False):
    """Slučajna sretna matrica: u retku i barem jedna jedinica u slobodnom stupcu."""
    used = [False] * n
    rows = []
    for i in range(n):
        while True:
            if big:
                x = random.getrandbits(n)
                s = format(x, '0%db' % n)
            else:
                s = ''.join('1' if random.random() < dens else '0' for _ in range(n))
            j = next((c for c in range(n) if s[c] == '1' and not used[c]), -1)
            if j >= 0:
                break
        used[j] = True
        rows.append(s)
    return rows


if mode == 'big':
    n = 2000
    if seed % 3 == 1:
        typ, m = 'good', rand_good_big(n)
    elif seed % 3 == 2:
        typ, m = 'lucky', rand_lucky(n, big=True)
    else:
        # matrica samih jedinica je sretna: najveći mogući broj xor-ova redaka pri obratu
        typ, m = 'lucky', ['1' * n for _ in range(n)]
    print(1)
    print(typ); print(n); print('\n'.join(m))
else:
    t = random.randint(1, 4)
    print(t)
    for _ in range(t):
        n = random.randint(1, random.choice([2, 3, 5, 8, 70]))
        dens = random.choice([0.2, 0.5, 0.8])
        if random.random() < 0.5:
            typ, m = 'good', rand_good(n, dens)
        else:
            typ, m = 'lucky', rand_lucky(n, dens)
        print(typ); print(n); print('\n'.join(m))
