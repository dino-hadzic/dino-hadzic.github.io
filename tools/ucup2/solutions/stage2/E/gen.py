#!/usr/bin/env python3
"""Generator: python3 gen.py <seed> [small|big]

Zadatak je interaktivan, a stress.py zna samo proslijediti gotov ulaz. Zato generator odabere
skrivene položaje, odigra igre referentnom strategijom iz brute.py i ispiše ono što bi sudac
poslao ("GAME i", odgovori, "END"). Determinističko rješenje koje igra istu strategiju na tom
ulazu ponovi iste pokušaje; check.py zatim provjeri da je zapis igre valjan i suglasan.
small: 1-3 igre, big: 100 igara (najveći dopušteni broj).
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brute  # noqa: E402

seed = int(sys.argv[1])
mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

igara = 100 if mode == 'big' else random.randint(1, 3)
redovi = []
for i in range(1, igara + 1):
    skriveni = random.choice(brute.POLOZAJI)
    redovi.append('GAME %d' % i)
    kandidati = brute.POLOZAJI
    while True:
        g = brute.odaberi(kandidati)
        odgovor = brute.podudaranja(g, skriveni)
        redovi.append(str(odgovor))
        if odgovor == 8:
            break
        kandidati = [h for h in kandidati if brute.podudaranja(g, h) == odgovor]
redovi.append('END')
print('\n'.join(redovi))
