import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def periodic(n, alpha):
    """Riječ s mnogo rubova: ponavljanje kratkog bloka, uz poneku promjenu."""
    p = random.randint(1, max(1, n // 2))
    block = [random.choice(alpha) for _ in range(p)]
    return [block[i % p] for i in range(n)]

if mode == 'big':
    n = 100000
    kind = seed % 3
    if kind == 1:
        s = ['a'] * n                                  # svi rubovi, C(x) gust
        m = 10**9
    elif kind == 2:
        s = periodic(n, 'ab')
        m = 1 << 29                                  # eksponent m - 1 s mnogo jedinica u binarnom zapisu
    else:
        s = [random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(n)]
        m = 10**9 - random.randint(0, 1000)
    print(n, m)
    print(''.join(s))
else:
    n = random.randint(1, 10)
    alpha = random.choice(['a', 'ab', 'ab', 'abc', 'abcdefghijklmnopqrstuvwxyz'])
    r = random.random()
    if r < 0.4:
        s = periodic(n, alpha)
    elif r < 0.5:
        s = ['a'] * n
    else:
        s = [random.choice(alpha) for _ in range(n)]
    if random.random() < 0.2:
        s[random.randrange(n)] = random.choice('abz')
    m = random.choice([n, n + 1, random.randint(n, 2 * n), random.randint(n, n + 60), random.randint(n, 300)])
    print(n, m)
    print(''.join(s))
