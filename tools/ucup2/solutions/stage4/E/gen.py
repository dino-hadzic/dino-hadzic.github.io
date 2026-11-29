import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)


def prost(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


if mode == 'big':
    # najveći prosti brojevi ispod 10^9, veliki t
    p = random.randint(10**9 - 10**6, 10**9)
    while not prost(p):
        p -= 1
    k = random.randint(1, p - 1)
    t = random.choice([p - 2, random.randint(1, p - 2)])
else:
    # p >= 3 (za p = 2 ne postoji t s 1 <= t <= p - 2)
    gornja = random.choice([5, 13, 60, 400])
    prosti = [x for x in range(3, gornja + 1) if prost(x)]
    p = random.choice(prosti)
    k = random.choice([1, p - 1, random.randint(1, p - 1)])
    t = random.choice([1, p - 2, random.randint(1, p - 2)])
print(p, k, t)
