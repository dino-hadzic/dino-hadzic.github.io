import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
if mode == 'big':
    n = 20
    if seed % 3 == 1:
        # nizovi s mnogo grananja (pronađeni slučajnom pretragom / "stepenice")
        s = random.choice(['URRDRDLDLDDLDLULULLU', 'RU' * 10])
    elif seed % 3 == 2:
        s = ''.join(random.choice('LRDU') for _ in range(n))
    else:
        a, b = random.sample('LRDU', 2)
        s = ''.join(random.choice(a + b) for _ in range(n))
else:
    # brute isprobava sve karte u pravokutniku (#L+#R+1) x (#D+#U+1), pa ga držimo <= 25 polja
    while True:
        n = random.randint(1, 9)
        slova = random.choice(['LRDU', 'LRDU', 'LR', 'DU', 'RU', 'LRU', 'LDU'])
        s = ''.join(random.choice(slova) for _ in range(n))
        w = s.count('L') + s.count('R') + 1
        h = s.count('D') + s.count('U') + 1
        if w * h <= 25:
            break
print(n)
print(s)
