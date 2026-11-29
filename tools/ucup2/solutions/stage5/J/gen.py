import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
if mode == 'big':
    n = 1000
    p = [1.0, 0.5, 0.01, 0.9, 0.002][seed % 5]
else:
    n = random.randint(1, 14)
    p = random.choice([0.0, 0.1, 0.3, 0.5, 0.8, 1.0, random.random()])
perm = list(range(1, n + 1))
random.shuffle(perm)
edges = []
for i in range(n):
    for j in range(i + 1, n):
        if random.random() < p:
            e = (perm[i], perm[j])
            if random.random() < 0.5:
                e = (e[1], e[0])
            edges.append(e)
random.shuffle(edges)
print(n, len(edges))
for u, v in edges:
    print(u, v)
