# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 2: SPb. Zadaci su u stage2_zadaci/<slovo>.py (jedan zadatak po datoteci)."""
import season

STAGE = {
    'no': 2,
    'name': 'Stage 2: SPb',
    'source_name': 'SPb SU Contest: LVII SPb SU Championship',
    'source_html': r'''
<p>Zadaci potječu s natjecanja LVII SPb SU Championship (27. kolovoza 2023.). Rješenje je prijevod i razrada službenog rješenja autora: <a href="https://contest.ucup.ac/download.php?type=attachments&amp;id=1356&amp;r=1">Tutorial 1 (en)</a>, <a href="https://contest.ucup.ac/download.php?type=attachments&amp;id=1356&amp;r=2">Tutorial 2 (en)</a>, <a href="https://contest.ucup.ac/download.php?type=attachments&amp;id=1356&amp;r=3">Tutorial 3 (en)</a>. Tekst zadatka preveden je prema službenim <a href="https://contest.ucup.ac/download.php?type=attachments&amp;id=1356&amp;r=0">engleskim tekstovima zadataka</a>. Zadatak je dostupan na <a href="https://contest.ucup.ac/contest/1356">Universal Cup Judging System</a>.</p>
''',
}

PROBLEMS = season.load_problems(2)
