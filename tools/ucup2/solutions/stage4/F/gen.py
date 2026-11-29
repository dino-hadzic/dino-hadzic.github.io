import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

def parent(i, shape, n):
    # roditelj čvora i (2 <= i <= n), uvijek manji od i
    if shape == 0:
        return random.randint(1, i - 1)            # slučajno stablo
    if shape == 1:
        return i - 1                               # put
    if shape == 2:
        return i // 2                              # potpuno binarno stablo
    if shape == 3:
        return random.randint(max(1, i - 3), i - 1)  # duboko stablo
    if shape == 4:
        return 1 if random.random() < 0.5 else random.randint(1, i - 1)  # zvjezdasto
    # shape 5: binarno stablo čiji su bridovi razvučeni u puteve (puno lakih bridova na dugim lancima)
    k = max(1, int(n ** 0.5) // 2)
    if (i - 2) % k != 0:
        return i - 1
    b = (i - 2) // k + 1            # redni broj puta (1, 2, ...), put b visi na kraju puta b // 2
    if b == 1:
        return 1
    return min(i - 1, 1 + (b // 2) * k)

if mode == 'big':
    n = 200000; q = 200000
    shape = [2, 5, 1, 0, 3, 4][(seed - 1) % 6]
    V = 10 ** 9
else:
    n = random.randint(2, 9); q = random.randint(0, 8)
    shape = random.randint(0, 5)
    V = random.choice([1, 2, 3, 10, 10 ** 9])

print(n, q)
print(' '.join(str(random.randint(-V, V)) for _ in range(n)))
for i in range(2, n + 1):
    print(parent(i, shape, n), random.randint(-V, V))
for _ in range(q):
    x = random.randint(1, n)
    if mode == 'big' and random.random() < 0.7:
        x = random.randint(n - n // 20, n)       # duboki čvorovi: dugo penjanje
    y = random.randint(1, n)
    print(x, y, random.randint(-V, V))
