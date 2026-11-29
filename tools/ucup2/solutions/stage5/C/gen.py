import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

if mode == 'big':
    m = 99
    n = 30000
    maxc, maxn = 9, 10000
    # tri vrste velikih testova: slučajni k, k = -n (sve se broji), k blizu 0
    k = [random.randint(-n, n), -n, random.randint(-50, 50)][seed % 3]
else:
    m = random.randint(1, 6)
    n = random.randint(1, random.choice([3, 8, 20, 40]))
    maxc = random.choice([1, 2, 3, 9])
    maxn = random.choice([1, 3, 10000])
    k = random.choice([random.randint(-n, n), random.randint(-min(n, 3), min(n, 3)), -n, n])

print(m)
for _ in range(m):
    c = random.randint(max(1, maxc - 2), maxc) if mode == 'big' else random.randint(1, maxc)
    r = random.random()
    if r < 0.15:
        d = random.choice([-c, c])
    elif r < 0.25:
        d = 0
    else:
        d = random.randint(-c, c)
    cnt = 0 if (mode != 'big' and random.random() < 0.1) else random.randint(1, maxn)
    print(c, d, cnt)
print(n, k)
