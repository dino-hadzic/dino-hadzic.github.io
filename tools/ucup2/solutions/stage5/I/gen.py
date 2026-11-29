import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

if mode == 'big':
    n = 2 * 10**6
    tip = seed % 6
    if tip == 1:
        p = [0, 0, 0]                      # sve rubne sume aktivne od pocetka
    elif tip == 2:
        p = [0, 10**6, 10**6]              # najveci faktorijeli (n + c - a)
    elif tip == 3:
        p = [0, 0, 10**6]
    elif tip == 4:
        p = [random.randint(0, 10**6) for _ in range(3)]
    elif tip == 5:
        x = random.randint(0, 10**6 - 5)
        p = [x + random.randint(0, 5) for _ in range(3)]
    else:
        p = [10**6, 10**6, 10**6]
else:
    n = random.randint(1, 45)
    tip = random.randint(0, 4)
    if tip == 0:
        p = [random.randint(0, 3) for _ in range(3)]
    elif tip == 1:
        p = [random.randint(0, 12) for _ in range(3)]
    elif tip == 2:
        p = [random.randint(0, 40) for _ in range(3)]
    elif tip == 3:
        x = random.randint(0, 10**6); p = [x, x, random.randint(x, min(10**6, x + 15))]
    else:
        x = random.randint(0, 10**6 - 20); p = [x + random.randint(0, 20) for _ in range(3)]
p.sort()
print(*p)
print(n)
