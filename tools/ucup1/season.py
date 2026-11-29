"""Sezona Universal Cupa s kojom alati rade (varijabla okoline UCUP_SEASON, zadano 1).

Sadržaj, rješenja i statistika sezone N žive u tools/ucupN/, a stranice u prijevodi/ucup/<ORDINAL>/.
Skripte u tools/ucup2/ samo postave UCUP_SEASON=2 i pokrenu istoimenu skriptu odavde.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))

SEASON = int(os.environ.get('UCUP_SEASON', '1'))
ORDINAL = {1: '1st', 2: '2nd', 3: '3rd'}.get(SEASON, f'{SEASON}th')
BASE = os.path.join(REPO, 'tools', f'ucup{SEASON}')
CONTENT = os.path.join(BASE, 'content')
SOLUTIONS = os.path.join(BASE, 'solutions')
OUT = os.path.join(REPO, 'prijevodi', 'ucup', ORDINAL)

# stage -> contest id na contest.ucup.ac (isti id vrijedi i za qoj.ac/contest)
CONTESTS = {
    1: {
        1: 1096, 2: 1099, 3: 1103, 4: 1106, 5: 1111, 6: 1124, 7: 1129, 8: 1070,
        9: 1187, 10: 1195, 11: 1197, 12: 1207, 13: 1212, 14: 1214, 15: 1221,
        16: 1223, 17: 1244, 18: 1245, 19: 1248, 20: 1259, 21: 1277, 22: 1287,
    },
    2: {2: 1356, 3: 1358, 4: 1382, 5: 1388},
}[SEASON]


def load_problems(stage_no):
    """Zadaci stagea zapisani jedan po datoteci: content/stage<N>_zadaci/<slovo>.py s varijablom PROBLEM."""
    d = os.path.join(CONTENT, f'stage{stage_no}_zadaci')
    out = []
    for name in sorted(os.listdir(d)):
        if name.endswith('.py') and not name.startswith('_'):
            ns = {}
            with open(os.path.join(d, name), encoding='utf-8') as f:
                exec(compile(f.read(), os.path.join(d, name), 'exec'), ns)
            out.append(ns['PROBLEM'])
    return out
