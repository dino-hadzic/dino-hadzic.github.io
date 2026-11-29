# Generator: python3 gen.py <seed> [small|big]
# Ulaz je šifriran (x, y, w se XOR-aju s posljednjim odgovorom), pa generator mora sam
# znati odgovore. Za male testove ih računa grubom silom po svim robama; za velike pamti
# za svaki par (x, y) samo najveću cijenu i čuva robe sortirane silazno po cijeni
# (koordinate su tada iz malog skupa "vrućih" vrijednosti ili potpuno slučajne).
import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
M = 10**9
out = []
last = 0

if mode == 'big':
    q = 10**6
    out.append(str(q))
    var = seed % 3
    hot = [random.randint(1, M) for _ in range(3)] + [1, M]
    def coord():
        if var == 0:
            return random.randint(1, M)
        if var == 1:
            return random.choice(hot)
        return random.choice(hot) if random.random() < 0.7 else random.randint(1, M)
    # Odgovore računamo neovisno o rješenju: za svaki par (x, y) pamtimo najveću cijenu, a upit
    # pregledava parove silazno po cijeni dok ne naiđe na prvi koji odgovara.
    pair_best = {}
    order = []         # parovi silazno po cijeni (obnavlja se lijeno)
    dirty = False
    cnt_ins = 0
    for i in range(q):
        # nove parove dodajemo samo u prvom dijelu da lista parova ostane kratka
        if cnt_ins < 2000 and (random.random() < 0.5 or cnt_ins < 5):
            x, y = coord(), coord()
            w = random.randint(1, M)
            cnt_ins += 1
            k = (x, y)
            if pair_best.get(k, 0) < w:
                pair_best[k] = w
                dirty = True
            out.append('1 %d %d %d' % (x ^ last, y ^ last, w ^ last))
        elif random.random() < 0.5:
            # kasnije: roba na već postojećem paru s manjom ili jednakom cijenom (ne mijenja odgovore)
            k = random.choice(order) if order else (1, 1)
            w = random.randint(1, pair_best.get(k, 1))
            if k not in pair_best:
                pair_best[k] = w
                order = [k]
            out.append('1 %d %d %d' % (k[0] ^ last, k[1] ^ last, w ^ last))
        else:
            if dirty:
                order = sorted(pair_best, key=lambda k: -pair_best[k])
                dirty = False
            r = random.random()
            if r < 0.6 and order:
                # upit koji pogađa koordinate najskupljih roba
                x = random.choice(order[:4])[0]; y = random.choice(order[:4])[1]
            else:
                x, y = coord(), coord()
            ans = 0
            for k in order:
                if k[0] != x and k[1] != y:
                    ans = pair_best[k]
                    break
            out.append('2 %d %d' % (x ^ last, y ^ last))
            last = ans
else:
    q = random.randint(1, random.choice([6, 15, 40]))
    out.append(str(q))
    c = random.choice([2, 3, 4, 6])              # malo različitih koordinata -> puno poklapanja
    wmax = random.choice([3, 10, M])             # male cijene -> puno izjednačenja
    pool = [random.randint(1, M) for _ in range(c)] if random.random() < 0.3 else list(range(1, c + 1))
    goods = []
    pq = random.choice([0.3, 0.5, 0.7])
    for i in range(q):
        x = random.choice(pool); y = random.choice(pool)
        if random.random() < pq:
            ans = max([w for (a, b, w) in goods if a != x and b != y], default=0)
            out.append('2 %d %d' % (x ^ last, y ^ last))
            last = ans
        else:
            w = random.randint(1, wmax)
            goods.append((x, y, w))
            out.append('1 %d %d %d' % (x ^ last, y ^ last, w ^ last))
print('\n'.join(out))
