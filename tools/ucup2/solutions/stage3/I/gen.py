import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
V = 10**15
if mode == 'big':
    n = 100
    m = 10**18 if seed % 4 else random.randint(10**14, 10**16)
    kind = seed % 3
    rows = []
    if kind == 0:
        # veliki pocetni brojevi, mali prirasti: ~10^4 razlicitih trenutaka promjene poretka
        lim = random.choice([10**3, 10**6])
        for _ in range(n):
            rows.append([random.randint(1, V), random.randint(1, lim), random.randint(1, V), random.randint(1, lim)])
    elif kind == 1:
        # svaki par se sijece: a (i b) rastu dok prirasti padaju
        A = sorted(random.sample(range(1, V + 1), n)); DA = sorted(random.sample(range(1, 10**5), n), reverse=True)
        B = sorted(random.sample(range(1, V + 1), n), reverse=True); DB = sorted(random.sample(range(1, 10**5), n))
        idx = list(range(n)); random.shuffle(idx)
        for i in range(n):
            rows.append([A[i], DA[i], B[idx[i]], DB[idx[i]]])
    else:
        # cjelobrojna sjecista: mali razliciti prirasti, pocetne vrijednosti kvadratne
        P = random.sample(range(1, 400), n); Q = random.sample(range(1, 400), n)
        c = random.randint(10**9, 10**10)
        for i in range(n):
            rows.append([V - c * P[i] * P[i] + random.randint(0, 3), P[i], V - c * Q[i] * Q[i] + random.randint(0, 3), Q[i]])
    random.shuffle(rows)
else:
    n = random.randint(1, 6)
    t = random.random()
    if t < 0.5:
        m = random.randint(0, 40); hi = random.choice([3, 10, 40])       # mnogo promjena poretka i izjednacenja
    elif t < 0.8:
        m = random.randint(0, 25); hi = random.choice([1000, 10**6])
    else:
        m = random.randint(0, 25); hi = V                               # veliki brojevi (prelijevanje)
    rows = []
    for _ in range(n):
        if random.random() < 0.2 and hi <= 40:
            x = random.randint(1, hi); y = random.randint(1, hi)
            rows.append([x, y, x, y] if random.random() < 0.5 else [x, y, random.randint(1, hi), y])
        else:
            rows.append([random.randint(1, hi) for _ in range(4)])
print(n, m)
for r in rows:
    print(*r)
