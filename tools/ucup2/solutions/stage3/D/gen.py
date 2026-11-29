import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
if mode == 'big':
    n = 2000
    k = random.randrange(n)
    kind = seed % 3
    if kind == 0:
        f = [random.randint(-2000, 2000) for _ in range(n)]
    elif kind == 1:
        f = [random.choice([-2000, 2000]) for _ in range(n)]
    else:
        f = [2000] * n
else:
    n = random.randint(1, 7)
    k = random.randrange(n)
    c = random.choice([1, 2, 5, 12])
    f = [random.randint(-c, c) for _ in range(n)]
    if random.random() < 0.2:
        f = [f[0]] * n
print(n, k)
print(*f)
