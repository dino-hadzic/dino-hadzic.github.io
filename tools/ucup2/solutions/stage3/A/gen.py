import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def rnd(n, k):
    return ''.join(random.choice('abcdefghijklmnopqrstuvwxyz'[:k]) for _ in range(n))

if mode == 'big':
    N = 10**6
    if seed % 3 == 1:
        # sve isto slovo: svi LCP-ovi maksimalni
        s = 'a' * N; t = 'a' * N
    elif seed % 3 == 2:
        # periodičan T, S = isti uzorak s rijetkim izmjenama (dugi LCP-ovi, puno binarnog pretraživanja)
        p = rnd(random.randint(1, 5), 2)
        t = (p * N)[:N]
        s = list(t)
        for _ in range(2000):
            s[random.randrange(N)] = random.choice('ab')
        s = ''.join(s)
    else:
        # T je kratak periodičan, S dug s rijetkim izmjenama
        t = ('ab' * N)[:random.randint(N // 2, N)]
        s = list(('ab' * N)[:N])
        for _ in range(300000):
            s[random.randrange(N)] = random.choice('abc')
        s = ''.join(s)
    print(s); print(t)
else:
    k = random.randint(1, 3)
    typ = random.random()
    n = random.randint(1, 12); m = random.randint(1, 12)
    if typ < 0.5:
        s = rnd(n, k); t = rnd(m, k)
    else:
        # S sastavljen od (malo pokvarenih) prefiksa od T
        t = rnd(m, k); s = ''
        while len(s) < n:
            p = list(t[:random.randint(1, m)])
            if random.random() < 0.6:
                p[random.randrange(len(p))] = random.choice('abc'[:max(k, 2)])
            s += ''.join(p)
        s = s[:n]
    print(s); print(t)
