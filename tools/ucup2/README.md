# 2nd Universal Cup – sadržaj

Alati su zajednički s 1. sezonom (`tools/ucup1/`, vidi tamošnji README za polja i pravila); skripte ovdje samo postave `UCUP_SEASON=2`.

Za razliku od 1. sezone, svaki zadatak je u vlastitoj datoteci `content/stage<N>_zadaci/<slovo>.py` s jednom varijablom `PROBLEM` (dict s istim poljima kao element liste `PROBLEMS` u `tools/ucup1/content/stage19.py`). `content/stage<N>.py` sadrži samo `STAGE` i učitava zadatke.

```
python3 tools/ucup2/gen.py 2 3 4 5        # stranice u prijevodi/ucup/2nd/stageN/
python3 tools/ucup2/inject_stats.py       # statistika na karticama
python3 tools/ucup2/stress.py stage2/A -n 300 --big 3
```

Prevedeni su prvi stageovi sa službenim editorialom: 2 (SPb), 3 (Binjiang), 4 (Taipei), 5 (Northern). Stage 1 (Qingdao) nema službeni editorial.
