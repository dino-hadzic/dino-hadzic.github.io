import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def utrka(n, oblik, r):
    p = list(range(1, n + 1))
    if oblik == 'slucajno':
        random.shuffle(p)
    elif oblik == 'lokalno':            # gotovo sortirano: svaki se pomakne za najviše ~k mjesta
        k = random.choice([1, 2, 3, max(1, n // 10)])
        p.sort(key=lambda x: x + random.uniform(0, k))
    elif oblik == 'ciklicki':           # ciklički pomak iste permutacije
        s = (r * random.choice([1, 1, 2])) % n
        p = p[s:] + p[:s]
    elif oblik == 'blokovi':            # blokovi ostaju u istom redoslijedu, unutar bloka slučajno
        b = random.choice([2, 3, max(2, n // 5)])
        q = []
        for i in range(0, n, b):
            blok = p[i:i + b]; random.shuffle(blok); q += blok
        p = q
    elif oblik == 'zamjene':            # identiteta s nekoliko slučajnih zamjena
        for _ in range(random.randint(0, 3)):
            i, j = random.randrange(n), random.randrange(n)
            p[i], p[j] = p[j], p[i]
    elif oblik == 'jaki':               # prva polovica natjecatelja uvijek ispred druge
        a = p[:n // 2]; b = p[n // 2:]
        random.shuffle(a); random.shuffle(b)
        p = a + b
    elif oblik == 'pomak':              # ciklički pomaci s malo šuma: tijesna sparivanja
        s = (r + 1) % n
        p = p[s:] + p[:s]
        for _ in range(random.randint(0, 3)):
            i = random.randrange(n - 1)
            p[i], p[i + 1] = p[i + 1], p[i]
    else:                               # 'obrnuto': pola utrka sortirano, pola obrnuto + šum
        if r % 2: p.reverse()
        k = max(1, n // 20)
        p = sorted(p, key=lambda x: p.index(x) + random.uniform(0, k)) if n <= 50 else \
            [x for _, x in sorted((i + random.uniform(0, k), x) for i, x in enumerate(p))]
    return p

OBLICI = ['slucajno', 'jaki', 'pomak', 'lokalno', 'ciklicki', 'blokovi', 'zamjene', 'obrnuto']
if mode == 'big':
    n = 500
    oblik = OBLICI[(seed - 1) % len(OBLICI)]
else:
    n = random.randint(2, 7)
    oblik = random.choice(OBLICI + ['mjesano'])
relabel = list(range(1, n + 1)); random.shuffle(relabel)
print(n)
for r in range(n - 1):
    o = random.choice(OBLICI) if oblik == 'mjesano' else oblik
    print(*[relabel[x - 1] for x in utrka(n, o, r)])
