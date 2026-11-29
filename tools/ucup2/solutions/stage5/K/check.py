# Checker: python3 check.py <ulaz> <očekivano> <dobiveno>
# Odgovori na print moraju biti jednaki očekivanima. Odgovor na serialize smije biti
# bilo koji niz od 1 do 10^7 znakova s kodovima 33-126 (svako rješenje ima svoj format);
# da ga rješenje zna i pročitati, provjerava run_twice.py pravim dvostrukim pokretanjem.
import sys

ulaz = open(sys.argv[1]).read().split('\n')
ocekivano = open(sys.argv[2]).read().split()
dobiveno = open(sys.argv[3]).read().split('\n')
while dobiveno and dobiveno[-1] == '':
    dobiveno.pop()
n = int(ulaz[0])
ima_serialize = any(r.split()[:1] == ['serialize'] for r in ulaz[1:1 + n])
if len(dobiveno) != len(ocekivano):
    print('krivi broj redaka: %d umjesto %d' % (len(dobiveno), len(ocekivano)))
    sys.exit(1)
k = len(ocekivano) - (1 if ima_serialize else 0)
for i in range(k):
    if dobiveno[i] != ocekivano[i]:
        print('redak %d se razlikuje' % (i + 1))
        sys.exit(1)
if ima_serialize:
    s = dobiveno[-1]
    if not (1 <= len(s) <= 10 ** 7) or any(not (33 <= ord(ch) <= 126) for ch in s):
        print('neispravan ispis naredbe serialize')
        sys.exit(1)
sys.exit(0)
