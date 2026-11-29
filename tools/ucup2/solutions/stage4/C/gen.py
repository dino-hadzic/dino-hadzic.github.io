import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def primijeni(a, ops):
    for o in ops:
        a = [x + 1 for x in a] if o == '+' else [x // 2 for x in a]
    return a

if mode == 'big':
    n = 10 ** 6
    tip = seed % 3
    if tip == 0:
        # rješiv test: b nastaje iz a slučajnim nizom operacija
        a = [random.randint(0, 10 ** 9 - 100) for _ in range(n)]
        ops = [random.choice('+//') for _ in range(random.randint(20, 45))]
        b = primijeni(a, ops)
    elif tip == 1:
        # blizu jedne vrijednosti: mnogo k-ova prolazi prvu provjeru
        baza = random.randint(2 ** 29, 10 ** 9 - 10)
        a = [baza + random.randint(0, 3) for _ in range(n)]
        b = primijeni(a, list('+' * 3 + '/' * 12 + '+' + '/' * 5 + '++'))
    else:
        a = [random.randint(0, 10 ** 9) for _ in range(n)]
        b = [random.randint(0, 10 ** 9) for _ in range(n)]
else:
    n = random.randint(1, 4)
    V = random.choice([3, 8, 20, 40])
    a = [random.randint(0, V) for _ in range(n)]
    r = random.random()
    if r < 0.75:
        ops = [random.choice('+/') for _ in range(random.randint(0, 10))]
        b = primijeni(a, ops)
        if random.random() < 0.15:
            i = random.randrange(n)
            b[i] = max(0, b[i] + random.choice([-1, 1]))
    else:
        b = [random.randint(0, V) for _ in range(n)]
print(n)
print(*a)
print(*b)
