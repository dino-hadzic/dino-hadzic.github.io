import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
if mode == 'big':
    n = 200000
    t = seed % 3
    if t == 0:      # mnogo redova, mali spremnik: stalna izbacivanja
        B = random.randint(100, 2000); kmax = n; p = 0.02
    elif t == 1:    # malo redova, velik spremnik
        B = random.randint(20000, 100000); kmax = 300; p = 0.003
    else:           # jedan golemi red + mnogo kratkih
        B = random.randint(1000, 50000); kmax = 1000; p = 0.01
    q = []
    for i in range(n):
        if random.random() < p:
            q.append(-1)
        elif t == 2 and random.random() < 0.5:
            q.append(1)
        else:
            q.append(random.randint(1, kmax))
else:
    n = random.randint(0, 22)
    kmax = random.randint(1, 4)
    p = random.choice([0.15, 0.3, 0.5])
    q = []
    arr = 0
    for i in range(n):
        if random.random() < p or arr >= 16:
            q.append(-1)
        else:
            q.append(random.randint(1, min(kmax, max(n, 1)))); arr += 1
    B = random.randint(0, 6)
print(n, B)
print(' '.join(map(str, q)))
