import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)


def tree(n, kind):
    """Bridovi stabla s vrhovima 1..n (prije nasumične permutacije oznaka)."""
    e = []
    for v in range(2, n + 1):
        if kind == 'path':
            p = v - 1
        elif kind == 'star':
            p = 1
        elif kind == 'deep':
            p = random.randint(max(1, v - 3), v - 1)
        elif kind == 'binary':
            p = v // 2
        elif kind == 'caterpillar':
            p = v - 1 if v <= n // 2 + 1 else random.randint(1, n // 2 + 1)
        else:
            p = random.randint(1, v - 1)
        e.append((p, v))
    return e


def colors(n, kind):
    if kind == 'nested':            # na putu: boja i na mjestima i i n+1-i
        return [min(i, n + 1 - i) for i in range(1, n + 1)]
    k = n // 2 if kind == 'pairs' else random.randint(0, n // 2)
    c = list(range(1, k + 1)) * 2 + list(range(k + 1, n - k + 1))
    random.shuffle(c)
    return c


def out(n, e, c, shuffle=True):
    perm = list(range(n + 1))
    if shuffle:
        p = list(range(1, n + 1)); random.shuffle(p); perm = [0] + p
        cc = [0] * (n + 1)
        for i in range(1, n + 1):
            cc[perm[i]] = c[i - 1]
        c = cc[1:]
        random.shuffle(e)
    print(n)
    print(*c)
    for a, b in e:
        a, b = perm[a], perm[b]
        if random.random() < 0.5:
            a, b = b, a
        print(a, b)


if mode == 'big':
    n = 200000
    kind, ck = [('path', 'nested'), ('random', 'pairs'), ('deep', 'pairs'), ('path', 'pairs'),
                ('binary', 'pairs'), ('caterpillar', 'pairs'), ('star', 'pairs')][(seed - 1) % 7]
    out(n, tree(n, kind), colors(n, ck))
else:
    n = random.randint(1, 14) if seed % 4 else random.randint(15, 40)
    kind = random.choice(['path', 'path', 'star', 'deep', 'binary', 'caterpillar', 'random', 'random'])
    ck = random.choice(['pairs', 'pairs', 'some', 'nested' if kind == 'path' else 'pairs'])
    out(n, tree(n, kind), colors(n, ck), shuffle=random.random() < 0.8)
