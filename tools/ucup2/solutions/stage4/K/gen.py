# Generator za K. Keychain:  python3 gen.py <seed> [small|big]
import math
import random
import sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
C = 10 ** 5

def output(pts):
    pts = list(dict.fromkeys(pts))
    random.shuffle(pts)
    print(len(pts))
    for x, y in pts:
        print(x, y)

def convex(k):
    # strogo konveksan mnogokut: primitivni vektori poredani po kutu (v i -v, pa je zbroj 0)
    vs = []
    r = 1
    while len(vs) < k // 2:
        vs = [(dx, dy) for dx in range(-r, r + 1) for dy in range(0, r + 1)
              if (dy > 0 or dx > 0) and math.gcd(abs(dx), dy) == 1]
        r += 1
    random.shuffle(vs)
    vs = vs[:k // 2]
    vs = vs + [(-dx, -dy) for dx, dy in vs]
    vs.sort(key=lambda v: math.atan2(v[1], v[0]))
    pts = []; x = y = 0
    for dx, dy in vs:
        pts.append((x, y)); x += dx; y += dy
    mx = min(p[0] for p in pts); my = min(p[1] for p in pts)
    pts = [(p[0] - mx, p[1] - my) for p in pts]
    assert max(max(p) for p in pts) <= C
    return pts

if mode == 'big':
    n = 3000
    t = seed % 6
    if t == 1:      # slučajne točke
        pts = set()
        while len(pts) < n:
            pts.add((random.randint(0, C), random.randint(0, C)))
        output(list(pts))
    elif t == 2:    # sve točke u konveksnom položaju (najviše bridova u oba dijagrama)
        output(convex(n))
    elif t == 3:    # rešetka: mnogo kocikličnih i kolinearnih točaka
        s = random.randint(1, 1800)
        output([(i * s, j * s) for i in range(55) for j in range(55)][:n])
    elif t == 4:    # konveksni mnogokut + točke unutra
        pts = convex(1500)
        cx = sum(p[0] for p in pts) // len(pts); cy = sum(p[1] for p in pts) // len(pts)
        s = set(pts)
        while len(s) < n:
            s.add((cx + random.randint(-2000, 2000), cy + random.randint(-2000, 2000)))
        output(list(s))
    elif t == 5:    # gotovo kolinearne točke (središta vrlo daleko)
        s = set()
        while len(s) < n:
            x = random.randint(0, C)
            s.add((x, min(C, max(0, x // 2 + random.randint(0, 2)))))
        output(list(s))
    else:           # točke blizu kružnice
        s = set()
        while len(s) < n:
            a = random.random() * 2 * math.pi
            s.add((50000 + round(49990 * math.cos(a)) + random.randint(-1, 1), 50000 + round(49990 * math.sin(a))))
        output(list(s))
else:
    n = random.randint(1, 7)
    t = random.randint(0, 7)
    K = random.choice([2, 3, 4, 6, 10, 30, 1000, C])
    if t <= 2:
        pts = [(random.randint(0, K), random.randint(0, K)) for _ in range(n)]
    elif t == 3:    # kolinearne
        dx, dy = random.randint(0, 3), random.randint(0, 3)
        if dx == 0 and dy == 0: dx = 1
        pts = [(k * dx, k * dy) for k in random.sample(range(0, 30), n)]
    elif t == 4:    # dva paralelna pravca
        dx, dy = random.randint(1, 4), random.randint(0, 4)
        ox, oy = random.randint(0, 5), random.randint(1, 9)
        pts = []
        for _ in range(n):
            k = random.randint(0, 10)
            pts.append((k * dx, k * dy) if random.random() < 0.5 else (ox + k * dx, oy + k * dy))
    elif t == 5:    # kocikličke točke (cjelobrojne točke kružnice x^2 + y^2 = 25, 65 ili 325) + poneka slučajna
        r2 = random.choice([25, 65, 325])
        circ = [(x + 20, y + 20) for x in range(-19, 20) for y in range(-19, 20) if x * x + y * y == r2]
        pts = random.sample(circ, min(n, len(circ)))
        if random.random() < 0.5:
            pts.append((random.randint(0, 40), random.randint(0, 40)))
    elif t == 6:    # gotovo kolinearne s velikim koordinatama (daleka središta)
        pts = []
        for _ in range(n):
            x = random.randint(0, C)
            pts.append((x, x // 2 + random.randint(0, 1)))
    else:           # mala rešetka
        pts = [(random.randint(0, 2) * K, random.randint(0, 2) * K) for _ in range(n)]
    output(pts)
