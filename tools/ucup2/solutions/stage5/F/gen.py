import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def rand_partition(total):
    # slučajna particija broja total (nerastući niz pozitivnih brojeva)
    parts = []
    while total > 0:
        x = random.randint(1, total if not parts else min(total, parts[-1]))
        parts.append(x); total -= x
    return parts

def staircase_like(total):
    # "stepenice" imaju najviše poddijagrama; ostatak ćelija dodamo nasumično
    p = []
    m = 1
    while (m + 1) * (m + 2) // 2 <= total: m += 1
    p = list(range(m, 0, -1)); total -= m * (m + 1) // 2
    while total > 0:
        i = random.randint(0, len(p))
        if i == len(p): p.append(1); total -= 1
        elif i == 0 or p[i - 1] > p[i]: p[i] += 1; total -= 1
    return p

def out(p):
    print(len(p)); print(*p)

if mode == 'big':
    a = staircase_like(60 - random.randint(0, 3)) if seed % 3 else rand_partition(60)
    b = staircase_like(60 - random.randint(0, 3)) if seed % 2 else rand_partition(60)
    if seed == 1:
        # oblik s oko 2.2e5 poddijagrama (najgori koji smo našli lokalnim pretraživanjem)
        a = [14, 10, 8, 6, 5, 4, 3, 2, 2, 2, 1, 1, 1, 1]; b = list(a)
    k = 10**6 - random.randint(0, 5)
    if (k - sum(a) - sum(b)) % 2: k -= 1   # paran paritet, da odgovor nije trivijalno 0
else:
    a = rand_partition(random.randint(0, 7))
    r = random.random()
    if r < 0.2: b = list(a)
    elif r < 0.5:
        # b nastaje iz a s nekoliko slučajnih koraka
        b = list(a)
        for _ in range(random.randint(1, 6)):
            i = random.randint(0, len(b))
            if i == len(b): b.append(1)
            elif random.random() < 0.5:
                if i == 0 or b[i - 1] > b[i]: b[i] += 1
            else:
                if (i + 1 == len(b) or b[i + 1] < b[i]):
                    b[i] -= 1
                    if b[i] == 0: b.pop()
    else: b = rand_partition(random.randint(0, 7))
    k = random.randint(0, 18)
    if random.random() < 0.7 and (k - sum(a) - sum(b)) % 2: k += 1
out(a); out(b); print(k)
