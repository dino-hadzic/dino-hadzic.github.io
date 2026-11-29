import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
if mode == 'big':
    n = 200000
    t = seed % 4
    rows = []
    for i in range(n):
        if t == 1:      # potpuno slučajno
            rows.append((random.randint(1, 10**9), random.randint(1, 10**9)))
        elif t == 2:    # a pada dok b raste: optimalni x se stalno pomiče
            rows.append((10**9 - i * 4000 - random.randint(0, 3000), 1 + i * 5000 + random.randint(0, 4000)))
        elif t == 3:    # najveće vrijednosti, puno jednakih
            rows.append((10**9 - random.randint(0, 2), 10**9 - random.randint(0, 2)))
        else:           # mali a, veliki raspon b
            rows.append((random.randint(1, 1000), random.randint(1, 10**9)))
    random.shuffle(rows)
else:
    n = random.randint(1, 12)
    hi = random.choice([3, 10, 100, 10**9])
    rows = [(random.randint(1, hi), random.randint(1, hi)) for _ in range(n)]
print(n)
print('\n'.join('%d %d' % r for r in rows))
