# Checker: python3 check.py <ulaz> <očekivano|-> <dobiveno>
# Provjerava da je svaki "Yes" popraćen permutacijom utrka u kojoj taj natjecatelj zaista pobjeđuje
# te da se Yes/No podudara s očekivanim izlazom (ako je zadan).
import sys

def fail(msg):
    print(msg)
    sys.exit(1)

def parse(tokens, n):
    """Vrati listu duljine n: None za No, inače lista utrka."""
    res = []
    i = 0
    for _ in range(n):
        if i >= len(tokens):
            fail('premalo odgovora')
        t = tokens[i].lower(); i += 1
        if t == 'no':
            res.append(None)
        elif t == 'yes':
            res.append(tokens[i:i + n - 1]); i += n - 1
        else:
            fail('očekivano Yes/No, dobiveno ' + t)
    if i != len(tokens):
        fail('višak izlaza')
    return res

def main():
    data = open(sys.argv[1]).read().split()
    n = int(data[0])
    races = [[int(x) for x in data[1 + r * n: 1 + (r + 1) * n]] for r in range(n - 1)]
    got = parse(open(sys.argv[3]).read().split(), n)
    exp = None
    if sys.argv[2] != '-':
        exp = parse(open(sys.argv[2]).read().split(), n)
    for p in range(1, n + 1):
        g = got[p - 1]
        if exp is not None and (exp[p - 1] is None) != (g is None):
            fail('natjecatelj %d: Yes/No se ne podudara' % p)
        if g is None:
            continue
        try:
            perm = [int(x) for x in g]
        except ValueError:
            fail('natjecatelj %d: nije broj' % p)
        if sorted(perm) != list(range(1, n)):
            fail('natjecatelj %d: nije permutacija utrka' % p)
        alive = [True] * (n + 1)
        for r in perm:
            last = next(q for q in reversed(races[r - 1]) if alive[q])
            if last == p:
                fail('natjecatelj %d ispada u utrci %d' % (p, r))
            alive[last] = False
    sys.exit(0)

main()
