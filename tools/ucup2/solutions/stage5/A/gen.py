import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
out = []
if mode == 'big':
    n, q, M = 10**5, 10**3, 2 * 10**5
    kind = seed % 4
    blocks = [[] for _ in range(q)]
    if kind == 0:      # slučajni bridovi, slučajne težine
        for _ in range(M):
            blocks[random.randrange(q)].append((random.randint(1, n), random.randint(1, n)))
    elif kind == 1:    # dugi put: brid i -- i i brid i+1 -- i, težine tako da su povećavajući putovi dugi
        for i in range(1, n):
            blocks[0].append((i + 1, i))
        for i in range(1, n + 1):
            blocks[1 + (i * 999) // (n + 1)].append((i, i))
    elif kind == 2:    # sve u jednoj težini + slučajni ostatak (jedno veliko sparivanje)
        for _ in range(M // 2):
            blocks[0].append((random.randint(1, n), random.randint(1, n)))
        for _ in range(M // 2):
            blocks[random.randrange(1, q)].append((random.randint(1, n), random.randint(1, n)))
    else:              # rijetko: svaka težina dodaje malo bridova među malo vrhova stupnja ~2
        for i in range(M):
            x = random.randint(1, n)
            blocks[(i * q) // M].append((x, min(n, max(1, x + random.randint(-2, 2)))))
    out.append(f'{n} {q}')
    for b in blocks:
        random.shuffle(b)
        out.append(str(len(b)))
        out.extend(f'{x} {y}' for x, y in b)
else:
    n = random.randint(1, 6)
    q = random.randint(1, 5)
    dens = random.choice([0.5, 1, 2, 3])
    out.append(f'{n} {q}')
    total = 0
    for _ in range(q):
        m = min(random.randint(0, int(dens * n) + 1), 16 - total)
        total += m
        out.append(str(m))
        for _ in range(m):
            out.append(f'{random.randint(1, n)} {random.randint(1, n)}')
print('\n'.join(out))
