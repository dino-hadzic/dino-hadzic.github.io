import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)


def odgovor(upit, tajna):
    return ''.join('=' if t == u else ('<' if t < u else '>') for u, t in zip(upit, tajna))


def konzistentno(parovi):
    for p in range(5):
        lo, hi = 0, 25
        for u, o in parovi:
            c = ord(u[p]) - 65
            if o[p] == '=':
                lo, hi = max(lo, c), min(hi, c)
            elif o[p] == '<':
                hi = min(hi, c - 1)
            else:
                lo = max(lo, c + 1)
        if lo > hi:
            return False
    return True


if mode == 'big':
    n = 100000
    abeceda = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    laz = [0.0, 0.00002, 0.3][seed % 3]      # udio nasumičnih odgovora
else:
    n = random.randint(1, 8)
    k = random.choice([2, 3, 5, 26])
    poc = random.randint(0, 26 - k)
    abeceda = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'[poc:poc + k]
    if k < 26 and random.random() < 0.3:
        abeceda += random.choice('AZ')
    laz = random.choice([0.0, 0.1, 0.3, 1.0])


def generiraj(laz):
    tajna = ''.join(random.choice(abeceda) for _ in range(5))
    upiti = set()
    while len(upiti) < n:
        upiti.add(''.join(random.choice(abeceda) for _ in range(5)))
    upiti = list(upiti)
    random.shuffle(upiti)
    parovi = []
    for u in upiti:
        if random.random() < laz:
            o = ''.join(random.choice('<=>' if random.random() < 0.5 else '<>') for _ in range(5))
        else:
            o = odgovor(u, tajna)
        parovi.append((u, o))
    return parovi


# jamstvo zadatka: svi odgovori zajedno moraju biti proturječni
while True:
    parovi = generiraj(laz)
    if not konzistentno(parovi):
        break
    # dodamo jednu laž: na slučajnoj poziciji slučajnog upita tvrdimo nešto drugo
    i = random.randrange(n)
    u, o = parovi[i]
    p = random.randrange(5)
    novo = random.choice([x for x in '<=>' if x != o[p]])
    parovi[i] = (u, o[:p] + novo + o[p + 1:])
    if konzistentno(parovi) and random.random() < 0.5:
        # upit koji sam sebi proturječi: ništa nije manje od A
        parovi[i] = ('A' + u[1:], '<' + o[1:])
        if len(set(x for x, _ in parovi)) < n:
            continue
    if not konzistentno(parovi):
        break
    laz = min(1.0, laz + 0.1)
print(n)
for u, o in parovi:
    print(u, o)
