import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

if mode == 'big':
    n = 5000
    tip = seed % 4
    if tip == 0:
        # sve težine 1, svi vjetrovi 1: svaki vjetar spoji jednu mačku, granica Yes/No
        k = random.choice([4998, 4999, 5000])
        w = [1] * n
        s = [1] * k
    elif tip == 1:
        # male težine, mali vjetrovi: puno različitih stanja, dug rad
        k = 5000
        w = [random.randint(1, 3) for _ in range(n)]
        s = [random.randint(1, 4) for _ in range(k)]
    elif tip == 2:
        # "planina": teške mačke u sredini, vjetrovi jedva dovoljni
        k = 5000
        w = [min(i + 1, n - i) * 1000 + random.randint(0, 999) for i in range(n)]
        s = [random.randint(1, 4000000) for _ in range(k)]
    else:
        # velike slučajne težine i snage
        k = 5000
        w = [random.randint(1, 10 ** 9) for _ in range(n)]
        s = [random.randint(1, 10 ** 9) for _ in range(k)]
else:
    n = random.randint(1, 8)
    k = random.randint(1, 6)
    mw = random.choice([1, 2, 3, 5, 9])
    ms = random.choice([mw, 2 * mw, 3 * mw, 5 * mw])
    w = [random.randint(1, mw) for _ in range(n)]
    s = [random.randint(1, ms) for _ in range(k)]
    if random.random() < 0.2:
        s = [random.choice(s)] * k

print(n, k)
print(' '.join(map(str, w)))
print(' '.join(map(str, s)))
