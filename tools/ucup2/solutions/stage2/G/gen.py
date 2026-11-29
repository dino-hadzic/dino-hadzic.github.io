import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def emit(n, edges, q, pq, hot=None):
    # pq = vjerojatnost upita "?"; hot = vrhovi koji se najcesce mijenjaju
    out = [f'{n} {len(edges)}']
    out += [f'{u} {v}' for u, v in edges]
    out.append(str(q))
    inU = [False] * (n + 1)
    for _ in range(q):
        if n == 0 or random.random() < pq:
            out.append('?')
        else:
            v = random.choice(hot) if hot and random.random() < 0.9 else random.randint(1, n)
            out.append(('- ' if inU[v] else '+ ') + str(v))
            inU[v] = not inU[v]
    print('\n'.join(out))

def rand_edges(n, m):
    s = set()
    while len(s) < m:
        u = random.randint(1, n); v = random.randint(1, n)
        if u != v:
            s.add((min(u, v), max(u, v)))
    e = [(u, v) if random.random() < 0.5 else (v, u) for u, v in s]
    random.shuffle(e)
    return e

if mode == 'big':
    kind = seed % 6
    Q = 100000
    if kind == 1:
        # potpun graf na 447 vrhova: svi vrhovi "teski"
        n = 447
        e = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1)]
        random.shuffle(e); e = e[:100000]
        emit(n, e, Q, 0.3)
    elif kind == 2:
        # slucajan rijedak graf
        n = 100000
        emit(n, rand_edges(n, 100000), Q, 0.5)
    elif kind == 3:
        # potpun bipartitan graf 316 x 316, mijenjaju se samo vrhovi (gotovo bez "?")
        a = 316
        e = [(i, a + j) for i in range(1, a + 1) for j in range(1, a + 1)]
        random.shuffle(e)
        emit(2 * a, e, Q, 0.02)
    elif kind == 4:
        # 300 sredista stupnja ~333 i listovi; najcesce se mijenjaju listovi/sredista
        c = 300; n = 100000
        s = set()
        while len(s) < 100000:
            s.add((random.randint(1, c), random.randint(c + 1, n)))
        e = list(s); random.shuffle(e)
        emit(n, e, Q, 0.3, hot=list(range(1, c + 1)))
    elif kind == 5:
        # zvijezda + klika: jedan vrh golemog stupnja
        n = 60000
        e = [(1, i) for i in range(2, n + 1)]
        k = 280
        e += [(i, j) for i in range(2, k + 2) for j in range(i + 1, k + 2)]
        random.shuffle(e); e = e[:100000]
        emit(n, e, Q, 0.4, hot=list(range(1, k + 2)))
    else:
        # klika, sve se mijenja pa se sve brise
        n = 447
        e = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1)]
        random.shuffle(e); e = e[:100000]
        emit(n, e, Q, 0.7)
else:
    n = random.choice([0, 1, 2, 3, 4, 5, 6, 7, 8])
    maxm = n * (n - 1) // 2
    m = random.randint(0, maxm) if random.random() < 0.7 else maxm
    e = rand_edges(n, m) if n >= 2 else []
    q = random.randint(0, 30)
    emit(n, e, q, random.choice([0.2, 0.5, 0.8]))
