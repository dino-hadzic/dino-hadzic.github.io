import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

if mode == 'big':
    n, k = 50000, 10
    tip = ['slucajno', 'isti_poredak', 'tijesno', 'mali_raspon', 'lanac'][seed % 5]
    maxc = 10 ** 9
else:
    n = random.randint(1, 9)
    k = random.randint(1, 4)
    tip = random.choice(['slucajno', 'isti_poredak', 'tijesno', 'mali_raspon', 'lanac'])
    maxc = random.choice([2, 5, 20, 10 ** 9])

c = []
if tip == 'isti_poredak':
    # svi žele iste kolegije: baza po kolegiju + mali šum -> puno preseljenja
    baza = sorted(random.randint(1, maxc) for _ in range(k))
    sum_ = max(1, maxc // 1000)
    for i in range(n):
        c.append([min(maxc, max(1, b + random.randint(-sum_, sum_))) for b in baza])
elif tip == 'mali_raspon':
    m = min(maxc, 3)
    for i in range(n):
        c.append([random.randint(1, m) for _ in range(k)])
elif tip == 'lanac':
    # kolegij j je to skuplji što je j veći, uz dodatak ovisan o studentu
    for i in range(n):
        t = random.randint(0, max(0, maxc // (2 * k)))
        c.append([min(maxc, 1 + j * t + random.randint(0, max(0, maxc // 2 - 1))) for j in range(k)])
else:
    for i in range(n):
        c.append([random.randint(1, maxc) for _ in range(k)])

# kapaciteti: zbroj >= n
if tip == 'tijesno' or random.random() < 0.5:
    # zbroj točno n (ili jedva iznad)
    a = [0] * k
    for _ in range(min(n * k, n + random.randint(0, 1))):
        j = random.randrange(k)
        while a[j] >= n:
            j = random.randrange(k)
        a[j] += 1
    if mode == 'big' and tip == 'isti_poredak':
        a = [n // k] * k
else:
    while True:
        a = [random.randint(0, n) for _ in range(k)]
        if sum(a) >= n:
            break

print(n, k)
for r in c:
    print(*r)
print(*a)
