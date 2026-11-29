import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
def val(big):
    c = random.random()
    if c < 0.1: return 0
    if c < 0.2: return 10**9
    if c < 0.3: return random.choice([998244353, 998244352, 998244354])
    return random.randint(0, 10**9) if big or c < 0.6 else random.randint(0, 5)
if mode == 'big':
    n, q = 100, 50000
    # seed 1: same izmjene (najviše novih čvorova), inače miješano
    pu = 1.0 if seed % 3 == 1 else 0.5
else:
    n = random.randint(1, 5); q = random.randint(1, 12); pu = 0.5
N = 1 << n
print(n, q)
print(*[val(mode == 'big') for _ in range(n)])
for i in range(q):
    c = random.random()
    if c < 0.15: l, r = 0, N - 1
    elif c < 0.25: l = r = random.randrange(N)
    else:
        l = random.randrange(N); r = random.randrange(N)
        if l > r: l, r = r, l
    sl = format(l, '0%db' % n); sr = format(r, '0%db' % n)
    last = (mode == 'big' and i >= q - 5)
    if random.random() < pu and not last and not (mode != 'big' and i == q - 1):
        print(1, sl, sr, val(mode == 'big'))
    else:
        print(2, sl, sr)
