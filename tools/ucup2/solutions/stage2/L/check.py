#!/usr/bin/env python3
"""Checker za prvo pokretanje: python3 check.py <ulaz> <očekivano|-> <dobiveno>.

Provjerava da je izlaz t redaka s po 50 binarnih znamenki i da se svaki redak, dekodiran
po dogovoru iz rješenja (mješovita baza 49, 47, ..., 33), pretvara u 9 pravih parova karata.
Ako je i očekivani izlaz valjan po tom dogovoru (dolazi iz brute.py), mora biti jednak
dobivenom; službeni izlaz primjera potječe od nekog drugog rješenja pa se s njim ne uspoređuje.
"""
import sys

RADICES = [49, 47, 45, 43, 41, 39, 37, 35, 33]


def valid(deck, bits):
    if len(bits) != 50 or set(bits) - set('01'):
        return False
    code = int(bits, 2)
    digits = []
    for radix in reversed(RADICES):
        digits.append(code % radix)
        code //= radix
    if code:
        return False
    free = list(range(50))
    for d in reversed(digits):
        a, b = free[0], free[d + 1]
        if deck[a] != deck[b]:
            return False
        free.remove(a)
        free.remove(b)
    return True


def main():
    inp = open(sys.argv[1]).read().split()
    got = open(sys.argv[3]).read().split()
    assert inp[0] == 'prepare'
    t = int(inp[1])
    decks = inp[2:2 + t]
    if len(got) != t:
        print(f'očekivano {t} redaka, dobiveno {len(got)}')
        sys.exit(1)
    for i in range(t):
        if not valid(decks[i], got[i]):
            print(f'test {i + 1}: redak nije valjan savjet')
            sys.exit(1)
    if sys.argv[2] != '-':
        exp = open(sys.argv[2]).read().split()
        if len(exp) == t and all(valid(decks[i], exp[i]) for i in range(t)) and exp != got:
            print('izlaz se razlikuje od referentnog')
            sys.exit(1)


main()
