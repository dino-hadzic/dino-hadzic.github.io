import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)


def razlicite(n, f):
    s = set()
    while len(s) < n:
        s.add(f())
    s = list(s)
    random.shuffle(s)
    return s


if mode == 'big':
    n = 50
    vrsta = seed % 3
    if vrsta == 0:      # potpuno slucajne tocke
        pts = razlicite(n, lambda: tuple(random.randint(1, 10000) for _ in range(3)))
    elif vrsta == 1:    # tocke blizu sfere: sve su vrhovi konveksne ljuske
        def f():
            while True:
                v = [random.gauss(0, 1) for _ in range(3)]
                l = sum(t * t for t in v) ** 0.5
                if l > 1e-6:
                    return tuple(round(5000.5 + 4999 * t / l) for t in v)
        pts = razlicite(n, f)
    else:               # najvece koordinate, tanak sloj
        pts = razlicite(n, lambda: (random.randint(1, 10000), random.randint(1, 10000), random.randint(9990, 10000)))
else:
    n = random.randint(1, 7)
    c = random.choice([2, 3, 4, 6, 10])
    while c ** 3 < n:
        c += 1
    vrsta = random.random()
    if vrsta < 0.1:     # sve u jednoj ravnini z = const
        z = random.randint(1, c)
        while c * c < n:
            c += 1
        pts = razlicite(n, lambda: (random.randint(1, c), random.randint(1, c), z))
    elif vrsta < 0.2:   # sve na jednom pravcu
        c = max(c, n)
        y, z = random.randint(1, c), random.randint(1, c)
        pts = razlicite(n, lambda: (random.randint(1, c), y, z))
    else:
        pts = razlicite(n, lambda: tuple(random.randint(1, c) for _ in range(3)))
print(n)
for q in pts:
    print(*q)
