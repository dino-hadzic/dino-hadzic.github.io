import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def emit(n, a, edges):
    # edges su parovi (i, j), i < j, u topoloskim pozicijama; cvor n-1 je jedini ponor
    perm = list(range(1, n + 1))
    random.shuffle(perm)
    random.shuffle(edges)
    val = [0] * (n + 1)
    for i in range(n):
        val[perm[i]] = a[i]
    out = ['%d %d' % (n, len(edges)), ' '.join(map(str, val[1:]))]
    out += ['%d %d' % (perm[i], perm[j]) for i, j in edges]
    print('\n'.join(out))

if mode == 'big':
    n = 10000; M = 100000
    es = set()
    if seed % 3 == 1:
        # lanac + bridovi prema bliskim cvorovima: dug put i mnogo putova, c_i raste brzo
        for i in range(n - 1):
            for d in range(1, 11):
                if i + d < n and len(es) < M:
                    es.add((i, i + d))
    elif seed % 3 == 2:
        # potpuni DAG na zadnjih ~440 cvorova + lanac do njega
        for i in range(n - 1):
            es.add((i, i + 1))
        k = 440
        for i in range(n - k, n):
            for j in range(i + 1, n):
                if len(es) < M:
                    es.add((i, j))
    else:
        for i in range(n - 1):
            es.add((i, random.randint(i + 1, min(n - 1, i + 3))))
        while len(es) < M:
            i = random.randint(0, n - 2)
            es.add((i, random.randint(i + 1, min(n - 1, i + 50))))
    a = [random.randint(10**9 - 5, 10**9) for _ in range(n)]
    emit(n, a, list(es))
else:
    n = random.randint(2, 9)
    es = set()
    for i in range(n - 1):
        es.add((i, random.randint(i + 1, n - 1)))
    p = random.random()
    for i in range(n - 1):
        for j in range(i + 1, n):
            if random.random() < p:
                es.add((i, j))
    r = random.random()
    if r < 0.1:
        a = [0] * n
    elif r < 0.3:
        a = [random.choice([0, 0, 0, 1]) for _ in range(n)]
    elif r < 0.7:
        a = [random.randint(0, 5) for _ in range(n)]
    else:
        a = [random.choice([0, random.randint(0, 10**9), 10**9]) for _ in range(n)]
    emit(n, a, list(es))
