# Prijevodi Universal Cupa – alati

Stranice u `prijevodi/ucup/1st/stageN/` generiraju se iz `content/stageN.py`; ništa se u njima ne uređuje ručno.

Isti alati služe i za 2nd Universal Cup: sadržaj i rješenja su u `tools/ucup2/` (`content/`, `solutions/`), stranice u `prijevodi/ucup/2nd/`, a skripte `tools/ucup2/{gen,stress,fetch_stats,inject_stats}.py` samo postave `UCUP_SEASON=2` i pokrenu istoimenu skriptu odavde (vidi `season.py`).

```
python3 gen.py 19            # (re)generira stage19/*.html + stage19/index.html i ispisuje upozorenja
python3 inject_stats.py      # osvježi kartice na prijevodi/ucup/1st/index.html iz content/stage_stats.json
python3 stress/stress.py stage19/A -n 300 --big 3   # lokalna provjera rješenja
```

## Polja zadatka (`content/stageN.py`)

| polje | sadržaj |
|---|---|
| `statement` | prijevod teksta zadatka (HTML, MathJax `$…$`) |
| `hints` | 2–3 naputka, svaki u vlastitom spoileru |
| `tips` | opći savjeti/prečaci (2–4 stavke, `<li>` sadržaj) koji vrijede i izvan ovog zadatka; prikazuju se na kraju detaljnog rješenja |
| `solution` | sažeto rješenje (prijevod službenog ili izvedeno iz AC predaja) |
| `detailed` | detaljno rješenje: svaki korak objašnjen, dokazi tvrdnji, rubni slučajevi, složenost; prikazuje se samo uz prekidač „Detaljno rješenje” |
| `verified` | kratak opis lokalne provjere koda (ispis `stress.py` je dobar predložak) |
| `code` | (neobvezno) put do koda; zadano `solutions/stageN/<slovo>/sol.cpp` |
| `alternatives` | (neobvezno) drugi pristupi: popis dictova `{'title', 'detailed', 'code', 'verified'}`; `code` je put unutar `solutions/` (npr. `stage11/A/sol_alt.cpp`), provjerava se s `stress.py stage11/A --sol sol_alt.cpp` |

**Jedan pristup po polju.** `hints` i `detailed` uvijek razrađuju isti pristup kao `solution` (službeni editorial, odnosno sažeto rješenje). Ako postoji bitno drugačiji pristup (drugi algoritam, druga redukcija – ne samo drugačija implementacija), on ide u `alternatives` s vlastitim objašnjenjem i, kad je moguće, vlastitim testiranim kodom; na stranici se prikazuje iza glavnog detaljnog rješenja kao „2. RJEŠENJE”.

Polja stagea: `no_editorial` (organizatori nisu objavili editorial), `community` (rješenja izvedena iz prihvaćenih predaja – na stranici se ispisuje napomena da nisu službena).

## Kod rješenja (`solutions/stageN/<slovo>/`)

* `sol.cpp` – rješenje koje se prikazuje (C++17, čitljivo, komentari na hrvatskom); implementira pristup iz `solution`/`detailed`
* `sol_alt.cpp` – (neobvezno) kod drugog pristupa iz `alternatives`
* `brute.cpp` ili `brute.py` – očito točan spori algoritam za male ulaze
* `gen.py <seed> small|big` – generator slučajnog testa
* `check.py <ulaz> <očekivano|-> <dobiveno>` – samo za zadatke s više točnih odgovora
* `samples/K.in`, `samples/K.out` – službeni primjeri

`gen.py` odbija generirati stranicu s poljem `detailed` ako nema `sol.cpp`, `verified` ili `tips`.

## QOJ (`qoj/`)

`qoj/login.py` i `qoj/fetch_ac.py` čitaju prihvaćene predaje s qoj.ac preko već prijavljenog Chromea (CDP). Račun je isključivo za čitanje: ništa se ne predaje. Preuzeti kod ne ide u repozitorij.
