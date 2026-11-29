import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
if mode == 'big':
    n = 100
    t = random.choice([0, 1, 5, 50, 100, random.randint(0, 100)])
    C = 100
else:
    C = random.choice([1, 2, 4, 8, 12, 12, 20, 20, 30, 100])
    n = random.choice([0, 1, 1, 2, 2, 3, 4, 6, 10])
    t = random.choice([0, 0, 1, 1, 2, 3, random.randint(0, C), random.randint(0, 2 * C)])
    t = min(t, 100)
print(n, t)
ax, ay = random.randint(0, C), random.randint(0, C)
if random.random() < 0.05:
    bx, by = ax, ay
else:
    bx, by = random.randint(0, C), random.randint(0, C)
print(ax, ay)
print(bx, by)
for _ in range(n):
    r = random.random()
    if r < 0.1:
        print(ax, random.randint(0, C))      # kuća leži na plusu
    elif r < 0.2:
        print(random.randint(0, C), by)      # izložba leži na plusu
    else:
        print(random.randint(0, C), random.randint(0, C))
