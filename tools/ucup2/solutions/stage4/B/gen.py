import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
if mode == 'big':
    n = 50000
    q = [1.0, 0.9, 0.5][seed % 3]       # udio upitnika
else:
    n = random.randint(2, 7)
    q = random.choice([0.2, 0.5, 0.8, 1.0])
s = []
for i in range(n):
    s.append('?' if random.random() < q else random.choice('YP'))
    s.append('?' if random.random() < q else random.choice('RB'))
print(n)
print(''.join(s))
