# Generator za stress.py. Zadatak se pokreće dvaput, a stress.py zna pokrenuti rješenje samo jednom,
# pa generator sam izvede PRVO pokretanje (prevede sol.cpp i pokrene ga na prvom dijelu toka) i
# ispiše ulaz DRUGOG pokretanja: "2 n x y" i drugi dio toka. U načinu 'small' dodaje se i treći
# redak s prvim dijelom toka (rješenje ga ne čita; služi brute forceu i checkeru).
# Pravi protokol s dva pokretanja i provjerom odgovora izvodi run_twice.py.
import hashlib, os, random, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
M = 2 ** 64 - 1


def make_stream(pairs, lo, hi):
    """Tok: `pairs` različitih brojeva po dvaput + dva broja po jednom, slučajno izmiješano."""
    vals = set()
    while len(vals) < pairs + 2:
        vals.add(random.randint(lo, hi))
    vals = list(vals); random.shuffle(vals)
    s = vals[:2] + vals[2:] * 2
    random.shuffle(s)
    return s


def sol_exe():
    src = os.path.join(HERE, 'sol.cpp')
    h = hashlib.md5(open(src, 'rb').read()).hexdigest()[:12]
    exe = os.path.join(tempfile.gettempdir(), 'ucup2_s5D_sol_' + h)
    if not os.path.exists(exe):
        tmp = exe + '.%d' % os.getpid()
        subprocess.run(['g++', '-O2', '-std=c++17', src, '-o', tmp], check=True)
        os.replace(tmp, exe)
    return exe


if mode == 'big':
    total = 2 * 10 ** 6                      # oba dijela po 10^6 brojeva
    s = make_stream((total - 2) // 2, 0, M)
    cut = 10 ** 6
else:
    pairs = random.randint(0, 8)
    tip = random.choice(['mali', 'mali', 'rub', 'veliki'])
    if tip == 'mali':
        s = make_stream(pairs, 0, pairs + 3)  # gusto: često se pojave 0 i 1
    elif tip == 'rub':
        s = make_stream(pairs, M - pairs - 3, M)
    else:
        s = make_stream(pairs, 0, M)
    cut = random.choice([0, len(s), random.randint(0, len(s))])

first, second = s[:cut], s[cut:]
inp1 = '1 %d\n%s\n' % (len(first), ' '.join(map(str, first)))
out1 = subprocess.run([sol_exe()], input=inp1, capture_output=True, text=True, check=True).stdout.split()
assert len(out1) == 2
sys.stdout.write('2 %d %s %s\n%s\n' % (len(second), out1[0], out1[1], ' '.join(map(str, second))))
if mode != 'big':
    sys.stdout.write(' '.join(map(str, first)) + '\n')
