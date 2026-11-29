import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def ispis(n, edges):
    # slučajno preimenuj vrhove, promiješaj bridove i krajeve
    perm = list(range(1, n + 1)); random.shuffle(perm)
    edges = [(perm[a], perm[b]) for a, b in edges]
    random.shuffle(edges)
    print(n, len(edges))
    for a, b in edges:
        if random.random() < 0.5:
            a, b = b, a
        print(a, b)

def svi_parovi(vrhovi):
    return [(vrhovi[i], vrhovi[j]) for i in range(len(vrhovi)) for j in range(i + 1, len(vrhovi))]

if mode == 'big':
    M = 1000
    vrsta = seed % 4
    if vrsta == 1:
        # K45 (990 bridova) + 10 bridova prema ostalim vrhovima
        n = 1000
        edges = svi_parovi(list(range(45)))
        dodatni = set()
        while len(dodatni) < M - len(edges):
            dodatni.add((random.randrange(45), random.randrange(45, n)))
        edges += list(dodatni)
    elif vrsta == 2:
        # gotovo potpun graf na 46 vrhova: 1000 od 1035 bridova
        n = 46
        edges = random.sample(svi_parovi(list(range(n))), M)
    elif vrsta == 3:
        # potpun multipartitan graf (mnogo klika, veliki izlazni stupnjevi) dopunjen do 1000 bridova
        n = 1000
        k = 48
        dio = [i % 12 for i in range(k)]
        edges = [(a, b) for a, b in svi_parovi(list(range(k))) if dio[a] != dio[b]]
        edges = random.sample(edges, min(len(edges), M))
        s = set(edges)
        while len(s) < M:
            a, b = random.sample(range(n), 2)
            if (a, b) not in s and (b, a) not in s:
                s.add((a, b))
        edges = list(s)
    else:
        # slučajan rijedak graf
        n = 1000
        s = set()
        while len(s) < M:
            a, b = sorted(random.sample(range(n), 2))
            s.add((a, b))
        edges = list(s)
    ispis(n, edges)
else:
    n = random.randint(2, 16)
    parovi = svi_parovi(list(range(n)))
    vrsta = random.randint(0, 3)
    if vrsta == 0:
        p = random.random()
        edges = [e for e in parovi if random.random() < p]
    elif vrsta == 1:
        # gust graf: izbaci nekoliko bridova
        edges = [e for e in parovi if random.random() < 0.9]
    elif vrsta == 2:
        # potpun graf
        edges = parovi
    else:
        # nekoliko klika + malo šuma
        boja = [random.randint(0, 2) for _ in range(n)]
        edges = [(a, b) for a, b in parovi if boja[a] == boja[b] or random.random() < 0.15]
    if not edges:
        edges = [random.choice(parovi)]   # m >= 1
    ispis(n, edges)
