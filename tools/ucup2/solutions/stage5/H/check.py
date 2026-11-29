#!/usr/bin/env python3
"""Checker: python3 check.py <ulaz> <očekivano|-> <dobiveno>.
Provjerava da je ispisani skup paketa izvediv (spremnik nikad ne prelazi B kad
primamo samo te pakete) i, ako je zadan očekivani izlaz, da je iste veličine."""
import sys


def main():
    data = open(sys.argv[1]).read().split()
    n, B = int(data[0]), int(data[1])
    q = [int(x) for x in data[2:2 + n]]
    got = open(sys.argv[3]).read().split()
    if not got:
        print('prazan izlaz'); return 1
    cnt = int(got[0])
    ids = [int(x) for x in got[1:]]
    if len(ids) != cnt:
        print('broj indeksa ne odgovara prvom retku'); return 1
    if len(set(ids)) != cnt:
        print('ponovljeni indeksi'); return 1
    for i in ids:
        if not (1 <= i <= n) or q[i - 1] == -1:
            print(f'indeks {i} nije dolazak paketa'); return 1
    if sys.argv[2] != '-':
        exp = int(open(sys.argv[2]).read().split()[0])
        if exp != cnt:
            print(f'očekivano {exp} paketa, dobiveno {cnt}'); return 1
    take = set(ids)
    length = {}
    tot = 0
    for i, x in enumerate(q, 1):
        if x == -1:
            for k in list(length):
                length[k] -= 1
                tot -= 1
                if length[k] == 0:
                    del length[k]
        elif i in take:
            length[x] = length.get(x, 0) + 1
            tot += 1
            if tot > B:
                print(f'spremnik prepunjen nakon upita {i}'); return 1
    return 0


sys.exit(main())
