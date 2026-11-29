#!/usr/bin/env python3
"""Generator ulaza PRVOG pokretanja (prepare): python3 gen.py <seed> [small|big].

small: 1-6 slučajnih rasporeda (ponekad i posebni: sortirani, zrcalni, susjedni parovi)
big:   t = 100 slučajnih rasporeda (najveći dopušteni test)
"""
import random
import sys

seed = int(sys.argv[1])
mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
rnd = random.Random(seed * 2 + (mode == 'big'))
L = 'ABCDEFGHIJKLMNOPQRSTUVWXY'


def deck():
    if mode == 'small':
        k = rnd.randint(0, 9)
        if k == 0:
            return L + L                       # par je uvijek 25 mjesta dalje
        if k == 1:
            return L + L[::-1]                 # par najljevije karte je zadnja preostala
        if k == 2:
            return ''.join(c + c for c in L)   # par je uvijek susjedna karta
    d = list(L + L)
    rnd.shuffle(d)
    return ''.join(d)


t = 100 if mode == 'big' else rnd.randint(1, 6)
print('prepare')
print(t)
for _ in range(t):
    print(deck())
