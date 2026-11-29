import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)


def plant(s):
    """Osiguraj da niz sadrži podniz "spbsu" (jamstvo iz zadatka)."""
    pos = sorted(random.sample(range(len(s)), 5))
    for p, c in zip(pos, 'spbsu'):
        s[p] = c
    return s


if mode == 'big':
    n = 10**5
    kind = seed % 3
    if kind == 0:
        s = [random.choice('spbsu') for _ in range(n)]
    elif kind == 1:
        s = [random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(n)]
    else:
        # jedina kodna riječ razvučena preko cijelog niza: najveći odgovor
        s = ['a'] * n
        s[0] = 's'; s[1] = 'p'; s[n // 2] = 'b'; s[n - 2] = 's'; s[n - 1] = 'u'
    s = plant(s)
else:
    n = random.randint(5, 13)
    alph = random.choice(['spbsu', 'spbsua', 'spbsuax', 'sspbbuua'])
    s = plant([random.choice(alph) for _ in range(n)])
print(len(s))
print(''.join(s))
