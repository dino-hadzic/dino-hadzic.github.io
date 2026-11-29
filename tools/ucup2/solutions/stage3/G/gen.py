import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def uzorak(m, n, k):
    # niz duljine n s točno k različitih slova (k <= min(m, n))
    slova = random.sample('abcdefghijklmnopqrstuvwxyz', k)
    s = slova + [random.choice(slova) for _ in range(n - k)]
    random.shuffle(s)
    return ''.join(s)

if mode == 'big':
    t = 500000
    print(t)
    out = []
    for _ in range(t):
        m = random.choice([16, 16, 16, random.randint(2, 16)])
        n = random.choice([16, 16, random.randint(1, 16)])
        k = random.choice([min(m, n), random.randint(1, min(m, n))])
        out.append('%d %s' % (m, uzorak(m, n, k)))
    print('\n'.join(out))
else:
    t = random.randint(1, 8)
    print(t)
    for _ in range(t):
        m = random.randint(2, 7)
        r = random.random()
        if r < 0.3:
            n = random.randint(m, 9)      # sve znamenke iskorištene (k = m)
            k = m
        else:
            n = random.randint(1, 9)
            k = random.randint(1, min(m, n))
        print(m, uzorak(m, n, k))
