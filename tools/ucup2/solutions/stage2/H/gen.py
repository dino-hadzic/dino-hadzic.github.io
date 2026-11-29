import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
if mode == 'big':
    n = [65536, 65535, 65251][seed % 3]
    q = 200000
    qs = []
    for _ in range(q):
        t = random.random()
        if t < 0.5:
            l = random.randint(0, n - 1); r = random.randint(l + 1, n)
        elif t < 0.8:   # kratki upiti (duboko u rekurziji)
            l = random.randint(0, n - 1); r = min(n, l + random.randint(1, 40))
        else:
            l = random.randint(0, n - 1); r = min(n, l + random.randint(1, 3000))
        qs.append((l, r))
else:
    n = random.choice([random.randint(0, 13), random.randint(0, 60), random.randint(0, 400)])
    pairs = [(l, r) for l in range(n) for r in range(l + 1, n + 1)]
    q = min(len(pairs), random.randint(0, 60))
    qs = random.sample(pairs, q)
print(n)
print(len(qs))
for l, r in qs:
    print(l, r)
