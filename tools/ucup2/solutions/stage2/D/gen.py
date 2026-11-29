import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

if mode == 'big':
    M = 10 ** 5 + 1
    tip = seed % 6
    if tip == 0:
        n, m = M, M
    elif tip == 1:
        n, m = M, M - 1
    elif tip == 2:
        n, m = M - 1, M - 1
    elif tip == 3:
        n, m = random.choice([(1, M), (M, 2), (3, M - 1)])
    elif tip == 4:
        n, m = M - 1, M - random.choice([2, 3])
    else:
        n, m = random.randint(1, M), random.randint(1, M)
else:
    if random.random() < 0.6:
        n, m = random.randint(1, 6), random.randint(1, 6)
    else:
        n, m = random.randint(1, 3), random.randint(1, 10)
        if random.random() < 0.5:
            n, m = m, n
print(n, m)
