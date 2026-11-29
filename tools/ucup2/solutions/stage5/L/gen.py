import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)


def word(length, alphabet):
    return ''.join(random.choice(alphabet) for _ in range(length))


if mode == 'big':
    kind = seed % 3
    if kind == 0:      # n ima sve bitove postavljene -> najviše množenja
        n, m = 2 ** 49 - 1, 10 ** 15
        al = 'AB'
    elif kind == 1:
        n, m = 10 ** 15, 10 ** 15 - random.randint(0, 10 ** 6)
        al = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    else:
        n, m = 10 ** 15 - random.randint(0, 10 ** 6), random.randint(1, 10 ** 15)
        al = 'ABC'
    print(n, m)
    print(word(500, al))
    print(word(500, al))
else:
    al = random.choice(['A', 'AB', 'AB', 'ABC', 'ABCD', 'ABCDEFG'])
    la = random.randint(1, random.choice([2, 4, 8]))
    lb = random.randint(1, random.choice([2, 4, 8]))
    lim = random.choice([3, 10, 60, 300])
    n = random.randint(1, lim)
    m = random.randint(1, lim)
    if random.random() < 0.2:
        m = n + random.randint(-2, 2)
        m = max(1, m)
    print(n, m)
    print(word(la, al))
    print(word(lb, al))
