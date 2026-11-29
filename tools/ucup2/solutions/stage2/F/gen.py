#!/usr/bin/env python3
"""Generator: python3 gen.py <seed> [small|big]
small: nekoliko slučajnih razumnih pozicija; big: SVE razumne pozicije u slučajnom poretku."""
import random
import sys

seed = int(sys.argv[1])
mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
rnd = random.Random(seed)


def name(sq):
    return 'abcdefgh'[sq % 8] + str(sq // 8 + 1)


def reasonable(wk, p, bk, side):
    if len({wk, p, bk}) < 3 or not 1 <= p // 8 <= 6:
        return False
    if max(abs(wk // 8 - bk // 8), abs(wk % 8 - bk % 8)) <= 1:
        return False
    if side == 'w':
        if bk == p + 8:
            return False
        if p // 8 == 1 and bk == p + 16 and wk != p + 8:
            return False
    return True


every = [(wk, p, bk, s) for wk in range(64) for p in range(64) for bk in range(64) for s in 'wb'
         if reasonable(wk, p, bk, s)]
if mode == 'big':
    rnd.shuffle(every)
    chosen = every
else:
    t = rnd.randint(1, 60)
    if rnd.random() < 0.5:
        # pozicije u kojima su figure blizu jedna drugoj (zanimljiviji slučajevi)
        near = [e for e in every if max(abs(e[0] // 8 - e[1] // 8), abs(e[0] % 8 - e[1] % 8)) <= 2
                or max(abs(e[2] // 8 - e[1] // 8), abs(e[2] % 8 - e[1] % 8)) <= 2]
        chosen = rnd.sample(near, t)
    else:
        chosen = rnd.sample(every, t)
print(len(chosen))
for wk, p, bk, s in chosen:
    print(name(wk), name(p), name(bk), s)
