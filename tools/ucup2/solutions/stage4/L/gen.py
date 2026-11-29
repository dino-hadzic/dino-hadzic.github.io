import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def konkavan(n, d):
    # niz s padajućim razlikama (sve točke su na gornjoj ljusci), pomaknut tako da je minimum 0
    dif = sorted((random.randint(-d, d) for _ in range(n)), reverse=True)
    v = [0]
    for x in dif:
        v.append(v[-1] + x)
    lo = min(v)
    return [x - lo for x in v]

def niz(n, hi, d):
    r = random.random()
    if r < 0.25:
        return konkavan(n, d)
    if r < 0.35:
        k = random.randint(0, hi // max(n, 1))      # aritmetički niz: sve točke kolinearne
        return [k * x for x in range(n + 1)] if random.random() < 0.5 else [k * (n - x) for x in range(n + 1)]
    if r < 0.45:
        return [random.randint(0, hi)] * (n + 1)     # konstantan niz
    return [random.randint(0, hi) for _ in range(n + 1)]

if mode == 'big':
    n = 300000
    if seed % 3 == 1:
        arr = [konkavan(n, 3000) for _ in range(3)]            # najviše bridova, mnogo jednakih nagiba
    elif seed % 3 == 2:
        arr = [[random.randint(0, 10**9) for _ in range(n + 1)] for _ in range(3)]
    else:
        arr = [konkavan(n, 3000), [random.randint(0, 10**9) for _ in range(n + 1)], [3000 * x for x in range(n + 1)]]
else:
    n = random.randint(1, random.choice([1, 2, 3, 5, 8]))
    hi = random.choice([1, 2, 5, 20, 10**9])
    d = random.choice([1, 2, 5])
    arr = [niz(n, hi, d) for _ in range(3)]
print(n)
for v in arr:
    print(' '.join(map(str, v)))
