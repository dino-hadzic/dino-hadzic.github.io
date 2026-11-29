import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def out(n, edges):
    random.shuffle(edges)
    print(n, len(edges))
    for a, b, c in edges:
        if random.random() < 0.5: a, b = b, a
        print(a, b, c)

if mode == 'big':
    t = seed % 6
    W = 10**9
    if t == 1:      # slučajan povezan graf, n = 5000, m = 10000
        n = 5000
        perm = list(range(1, n + 1)); random.shuffle(perm)
        s = set()
        for i in range(1, n):
            a, b = perm[i], perm[random.randint(0, i - 1)]
            s.add((min(a, b), max(a, b)))
        while len(s) < 10000:
            a, b = random.sample(range(1, n + 1), 2)
            s.add((min(a, b), max(a, b)))
        out(n, [(a, b, random.randint(1, W)) for a, b in s])
    elif t == 2:    # gust graf: n = 142, m = 10000 (najviše bridova izvan stabla), sve težine jednake
        n = 142
        allp = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1)]
        random.shuffle(allp)
        out(n, [(a, b, W) for a, b in allp[:10000]])
    elif t == 3:    # dugačak put + tetive (duboko DFS stablo), sve težine 10^9
        n = 5000
        s = set((i, i + 1) for i in range(1, n))
        while len(s) < 10000:
            a, b = random.sample(range(1, n + 1), 2)
            s.add((min(a, b), max(a, b)))
        out(n, [(a, b, W) for a, b in s])
    elif t == 4:    # gust graf sa slučajnim velikim težinama
        n = 142
        allp = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1)]
        random.shuffle(allp)
        out(n, [(a, b, random.randint(1, W)) for a, b in allp[:10000]])
    elif t == 5:    # potpuni bipartitni graf 100 x 100, težine višekratnici velikog broja
        n = 200
        out(n, [(a, 100 + b, 500000000 * random.randint(1, 2)) for a in range(1, 101) for b in range(1, 101)])
    else:           # srednje gust graf n = 1000 s jednakim težinama
        n = 1000
        s = set((i, i + 1) for i in range(1, n))
        while len(s) < 10000:
            a, b = random.sample(range(1, n + 1), 2)
            s.add((min(a, b), max(a, b)))
        out(n, [(a, b, W - 1) for a, b in s])
else:
    n = random.randint(1, 8)
    allp = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1)]
    random.shuffle(allp)
    kind = random.randint(0, 5)
    if kind == 5 and n >= 2:   # bipartitan graf (svi ciklusi parni)
        side = [random.randint(0, 1) for _ in range(n + 1)]
        allp = [(a, b) for a, b in allp if side[a] != side[b]]
    m = random.randint(0, min(len(allp), random.choice([n + 1, n + 3, 14])))
    d = random.choice([1, 1, 2, 3, 4, 6])
    edges = []
    for a, b in allp[:m]:
        if kind == 0: c = 1
        elif kind == 1: c = random.randint(1, 3)
        elif kind == 2: c = d * random.randint(1, 4)
        elif kind == 3: c = random.choice([d, 2 * d, 10**9])
        elif kind == 4: c = random.randint(1, 10**9)
        else: c = random.choice([1, 2, 3, 6])
        edges.append((a, b, c))
    out(n, edges)
