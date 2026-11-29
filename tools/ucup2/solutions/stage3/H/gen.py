import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)


def out(n, edges):
    edges = sorted(set((min(u, v), max(u, v)) for u, v in edges if u != v))
    random.shuffle(edges)
    print(n, len(edges))
    for u, v in edges:
        print(u, v)


def all_pairs(n):
    return [(u, v) for u in range(1, n + 1) for v in range(u + 1, n + 1)]


def keep_sparse(n, kind):
    """Skup cesta koje OSTAJU prohodne (rijedak graf s velikim udaljenostima)."""
    p = list(range(1, n + 1)); random.shuffle(p)
    keep = set()
    if kind == 'path':
        for i in range(n - 1): keep.add((p[i], p[i + 1]))
    elif kind == 'tree':
        for i in range(1, n): keep.add((p[random.randrange(max(0, i - 3), i)], p[i]))
    elif kind == 'forest':
        for i in range(1, n):
            if random.random() < 0.8: keep.add((p[random.randrange(max(0, i - 2), i)], p[i]))
    for _ in range(random.randint(0, n // 3)):
        a, b = random.sample(p, 2); keep.add((a, b))
    return set((min(a, b), max(a, b)) for a, b in keep)


if mode == 'small':
    n = random.randint(2, 12)
    t = seed % 5
    P = all_pairs(n)
    if t == 0:      # proizvoljna gustoća
        out(n, random.sample(P, random.randint(0, len(P))))
    elif t == 1:    # malo uništenih cesta
        out(n, random.sample(P, random.randint(0, min(len(P), n))))
    elif t in (2, 3):  # ostaje rijedak graf (put / stablo / šuma)
        keep = keep_sparse(n, random.choice(['path', 'tree', 'forest']))
        out(n, [e for e in P if e not in keep])
    else:           # nekoliko vrhova s puno uništenih cesta + šum
        hv = random.sample(range(1, n + 1), random.randint(1, max(1, n // 3)))
        E = [(h, v) for h in hv for v in range(1, n + 1) if v != h and random.random() < 0.8]
        E += random.sample(P, random.randint(0, min(len(P), n)))
        out(n, E)
else:
    M = 200000
    t = seed % 6
    if t == 1:      # najveći n, slučajne ceste
        n = 100000
        E = set()
        while len(E) < M:
            u, v = random.randint(1, n), random.randint(1, n)
            if u != v: E.add((min(u, v), max(u, v)))
        out(n, E)
    elif t == 2:    # gotovo potpun graf uništenih cesta: svi vrhovi teški, ostaje put
        n = 633
        keep = keep_sparse(n, 'path')
        E = [e for e in all_pairs(n) if e not in keep]
        out(n, E[:M] if len(E) > M else E)
    elif t == 3:    # oko 4m/n teških vrhova stupnja ~n/2
        n = 1264
        E = set()
        h = 1
        while len(E) + n // 2 + 1 <= M and h <= n:
            for v in random.sample(range(1, n + 1), n // 2 + 1):
                if v != h: E.add((min(h, v), max(h, v)))
            h += 1
        out(n, E)
    elif t == 4:    # svi teški, ostaje stablo (velike udaljenosti)
        n = 630
        keep = keep_sparse(n, 'tree')
        out(n, [e for e in all_pairs(n) if e not in keep])
    elif t == 5:    # slučajan gust graf, n ~ 900
        n = 895
        out(n, random.sample(all_pairs(n), M))
    else:           # 4 teška vrha u velikom grafu
        n = 100000
        E = set()
        for h in range(1, 4):
            for v in random.sample(range(1, n + 1), 60000):
                if v != h: E.add((min(h, v), max(h, v)))
        E = list(E)[:M]
        out(n, E)
