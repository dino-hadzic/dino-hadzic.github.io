import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def zgrade(n, maxc, maxhp):
    # n disjunktnih segmenata (smiju se dodirivati) s rastućim l
    tocke = sorted(random.sample(range(0, maxc + 1), 2 * n))
    out = []
    for i in range(n):
        l, r = tocke[2 * i], tocke[2 * i + 1]
        if i + 1 < n and random.random() < 0.3:
            r = tocke[2 * i + 2]                     # dodiruje sljedeću zgradu
        h = random.randint(1, maxhp)
        s = random.choice([0, random.randint(0, maxhp)])
        out.append((l, r, h, s))
    return out

if mode == 'big':
    vrsta = seed % 3
    if vrsta == 0:                                   # jedan golemi test
        testovi = [(200000, random.choice([1, 1000, 10**9]))]
    elif vrsta == 1:                                 # jedan golemi test, puno bansheeja, zgusnuto
        testovi = [(200000, random.randint(10**4, 10**6))]
    else:                                            # puno srednjih testova
        testovi = [(2000, random.randint(1, 10**9)) for _ in range(100)]
    print(len(testovi))
    for n, m in testovi:
        maxc = 10**12 if vrsta != 1 else 10**7
        print(n, m)
        for z in zgrade(n, maxc, 10**6):
            print(*z)
else:
    t = random.randint(1, 3)
    print(t)
    for _ in range(t):
        n = random.randint(1, 5)
        m = random.randint(1, 4)
        maxc = random.choice([12, 30, 80, 300])
        maxhp = random.choice([10, 30, 80])
        print(n, m)
        for z in zgrade(n, maxc, maxhp):
            print(*z)
