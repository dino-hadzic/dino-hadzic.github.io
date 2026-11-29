# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 4: Taipei, zadatak E "Except One"."""

PROBLEM = {
    'letter': 'E',
    'title': 'Except One',
    'title_hr': 'Svi osim jednog',
    'slug': 'E_except_one',
    'tl': '1 s',
    'ml': '256 MiB',
    'statement': r'''
<p>Zadana su tri cijela broja $p$, $k$, $t$, pri čemu je $p$ prost broj.</p>
<p>Skup $S$ definiran je ovako: $$\begin{aligned} S = \{\,x \mid{} & x \in \mathbb{N},\\ & 1 \le x \le p-1,\\ & x \ne k\,\}. \end{aligned}$$</p>
<p>Odredi zbroj umnožaka svih $t$-članih podskupova skupa $S$, modulo $p$.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalaze se tri cijela broja $p$, $k$, $t$ ($p$ je prost broj; $1 \le k \le p-1$; $1 \le t \le p-2$; $p \le 10^9$).</p>
<h3>Izlaz</h3>
<p>Ispiši zbroj umnožaka svih $t$-članih podskupova skupa $S$, modulo $p$.</p>
<h3>Primjeri</h3>
<p>Ulaz:</p>
<pre>7 5 3</pre>
<p>Izlaz:</p>
<pre>1</pre>
<p>Ulaz:</p>
<pre>11 6 7</pre>
<p>Izlaz:</p>
<pre>3</pre>
''',
    'hints': [
        r'''
<p>Skup $S$ je „skoro” cijeli skup $\{1, 2, \dots, p-1\}$ – nedostaje mu samo $k$. Izračunaj (rukom ili kratkim programom) isti zbroj umnožaka za <em>cijeli</em> skup $\{1,\dots,p-1\}$ i male $p$, za sve veličine podskupa $m = 1, 2, \dots, p-2$. Što uočavaš modulo $p$?</p>
''',
        r'''
<p>Za cijeli skup $\{1,\dots,p-1\}$ zbroj umnožaka svih $m$-članih podskupova djeljiv je s $p$ za svaki $1 \le m \le p-2$. Pokušaj to dokazati: što se dogodi sa skupom $\{1,\dots,p-1\}$ modulo $p$ ako svaki element pomnožiš istim brojem $q \not\equiv 0$? A što sa zbrojem umnožaka $m$-članih podskupova?</p>
''',
        r'''
<p>Podijeli $m$-člane podskupove cijelog skupa na one koji sadrže $k$ i one koji ga ne sadrže. Tako dobivaš vezu između traženog zbroja za veličinu $t$, traženog zbroja za veličinu $t-1$ i zbroja za cijeli skup (koji je $0$). Ostaje riješiti vrlo jednostavnu rekurziju.</p>
''',
    ],
    'tips': [
        r'''<strong>„Skup bez jednog elementa” = „cijeli skup” minus ispravak.</strong> Kad je za lijep, simetričan skup odgovor poznat, a zadani skup se od njega razlikuje u jednom elementu, raspiši po tome je li taj element odabran: $$\begin{aligned} &e_m(A \cup \{k\}) \\ &\ \ = e_m(A) + k\, e_{m-1}(A). \end{aligned}$$ Dobivena rekurzija često se odmah rješava.''',
        r'''<strong>Simetrija množenjem.</strong> Množenje svih ostataka $1,\dots,p-1$ istim $q \not\equiv 0 \pmod p$ samo ih permutira. Svaka veličina koja je simetrična i homogena stupnja $m$ zato zadovoljava $X \equiv q^m X$, pa je $X \equiv 0$ čim postoji $q$ s $q^m \not\equiv 1$. Isti trik daje $\sum_{x=1}^{p-1} x^m \equiv 0$ za $(p-1) \nmid m$.''',
        r'''<strong>Zapamti identitet</strong> (modulo $p$) $$x^{p-1} - 1 \equiv \prod_{i=1}^{p-1} (x-i).$$ Iz njega slijede Wilsonov teorem $(p-1)! \equiv -1$ i činjenica da su svi „srednji” elementarni simetrični polinomi brojeva $1,\dots,p-1$ djeljivi s $p$.''',
        r'''Kad su ograničenja ogromna ($p \le 10^9$), a ulaz čine samo tri broja, gotovo sigurno postoji zatvorena formula – napiši brute force, ispiši tablicu za male vrijednosti i potraži pravilnost prije nego što kreneš dokazivati.''',
    ],
    'solution': r'''
<p>Promotrimo najprije sve elementarne simetrične polinome brojeva $1, 2, \dots, p-1$ (zbroj umnožaka svih $m$-članih podskupova, za svaki $m$).</p>
<p>Neka je $q$ primitivni korijen modulo $p$. Neka je $x$ vrijednost takvog polinoma stupnja $m \lt p-1$. Budući da je modulo $p$ $$\begin{aligned} &\{1, 2, \dots, p-1\} \\ &\quad= \{q, 2q, \dots, (p-1)q\}, \end{aligned}$$ mora vrijediti $x \equiv x q^m \pmod p$, a to znači $x \equiv 0$ (jer je $q^m - 1 \not\equiv 0 \pmod p$).</p>
<p>Označimo traženi odgovor s $f(p,k,t)$. Usporedbom koeficijenata (podskupovi cijelog skupa ili ne sadrže $k$ ili ga sadrže) dobivamo $$\begin{aligned} &f(p,k,t) + k\, f(p,k,t-1) \\ &\quad\equiv 0 \pmod p, \end{aligned}$$ pa je odgovor $(-k)^t \bmod p$. Računamo ga brzim potenciranjem u $O(\log t)$.</p>
<p><em>Napomena prevoditelja:</em> na službenom slajdu relacija je zapisana s minusom, „$f(p,k,t) - k f(p,k,t-1) = 0$”; to je tiskarska pogreška – ispravan je predznak plus, što se slaže s konačnim odgovorom $(-k)^t$ navedenim na istom slajdu.</p>
''',
    'detailed': r'''
<h3>1. Oznake: elementarni simetrični polinomi</h3>
<p>Za konačan skup brojeva $A$ i cijeli broj $m \ge 0$ označimo s $e_m(A)$ <strong>zbroj umnožaka svih $m$-članih podskupova</strong> skupa $A$. To je vrijednost tzv. <em>elementarnog simetričnog polinoma</em> stupnja $m$ u elementima skupa $A$. Dogovorno je $e_0(A) = 1$ (jedini $0$-člani podskup je prazan skup, a prazan umnožak je $1$), a $e_m(A) = 0$ ako je $m$ veći od broja elemenata. Primjerice, za $A = \{1,2,3\}$ je $e_1 = 1+2+3 = 6$, $e_2 = 1\cdot 2 + 1\cdot 3 + 2\cdot 3 = 11$, $e_3 = 6$.</p>
<p>Neka je $U = \{1, 2, \dots, p-1\}$ cijeli skup ostataka različitih od nule i $S = U \setminus \{k\}$. Zadatak traži $$f(t) = e_t(S) \bmod p.$$ Skup $S$ ima $p-2$ elementa, pa je uvjet $1 \le t \le p-2$ upravo „podskup postoji”. Primijeti i da za $p = 2$ nema nijednog dopuštenog $t$, pa je u svakom ulazu $p \ge 3$, tj. $p$ je neparan.</p>
<p>Izravno računanje (DP po elementima, $O(p \cdot t)$) beznadno je za $p \le 10^9$; treba nam zatvorena formula.</p>

<h3>2. Veza između $S$ i cijelog skupa $U$</h3>
<p>Svaki $m$-člani podskup skupa $U$ (za $m \ge 1$) ili <em>ne sadrži</em> $k$ – tada je to $m$-člani podskup skupa $S$ – ili <em>sadrži</em> $k$ – tada je to $k$ zajedno s nekim $(m-1)$-članim podskupom skupa $S$, a umnožak mu je $k$ puta umnožak tog manjeg podskupa. Zbrajanjem po svim podskupovima dobivamo $$e_m(U) = e_m(S) + k \cdot e_{m-1}(S).$$ Ovu ćemo relaciju zvati (1).</p>
<p>Ako bismo znali $e_m(U)$ za sve $m$, iz (1) bismo redom izračunali $e_1(S), e_2(S), \dots$ Pokazat će se da je $e_m(U)$ modulo $p$ iznimno jednostavan.</p>

<h3>3. Ključna tvrdnja: $e_m(U) \equiv 0 \pmod p$ za $1 \le m \le p-2$</h3>
<p>Primjer za $p = 7$, $U = \{1,\dots,6\}$: $e_1 = 21 = 3 \cdot 7$, $e_2 = 175 = 25 \cdot 7$, $e_3 = 735 = 105 \cdot 7$, $e_4 = 1624 = 232 \cdot 7$, $e_5 = 1764 = 252 \cdot 7$ – sve djeljivo sa $7$. Tek $e_6 = 6! = 720 \equiv 6 \equiv -1$ nije.</p>
<p><strong>Dokaz.</strong> Koristimo tri činjenice.</p>
<p><em>(a) Množenje s $q$ permutira ostatke.</em> Neka je $q$ bilo koji cijeli broj koji nije djeljiv s $p$. Tada su brojevi $q \cdot 1, q \cdot 2, \dots, q \cdot (p-1)$ modulo $p$ međusobno različiti i različiti od nule: iz $q a \equiv q b \pmod p$ slijedi $p \mid q(a-b)$, a kako je $p$ prost i ne dijeli $q$, mora dijeliti $a - b$, tj. $a = b$ (jer $|a-b| \lt p$). Imamo dakle $p-1$ različitih ostataka različitih od nule, a to su onda svi: (modulo $p$) $$\begin{aligned} &\{q, 2q, \dots, (p-1)q\} \\ &\quad\equiv \{1, 2, \dots, p-1\}. \end{aligned}$$</p>
<p><em>(b) $e_m$ je homogen stupnja $m$.</em> Ako svaki element skupa pomnožimo s $q$, umnožak svakog $m$-članog podskupa pomnoži se s $q^m$, pa se i cijeli zbroj pomnoži s $q^m$: $e_m(qU) = q^m e_m(U)$, gdje je $qU = \{q, 2q, \dots, (p-1)q\}$.</p>
<p><em>(c) Postoji $q$ s $q^m \not\equiv 1 \pmod p$.</em> Službeno rješenje uzima <em>primitivni korijen</em> modulo $p$: to je broj $q$ čije potencije $q^1, q^2, \dots, q^{p-1}$ modulo $p$ daju sve ostatke $1, \dots, p-1$, svaki točno jednom. Poznat je teorem da primitivni korijen postoji za svaki prost $p$. Kako je $q^{p-1} \equiv 1$ (mali Fermatov teorem), a sve su potencije $q^1, \dots, q^{p-1}$ različite, nijedna ranija potencija ne može biti $1$: $q^m \not\equiv 1$ za $1 \le m \le p-2$.</p>
<p>Ako ne želiš koristiti teorem o primitivnom korijenu, dovoljno je slabije: polinom $x^m - 1$ stupnja $m$ nad poljem ostataka modulo $p$ ima najviše $m$ korijena (Lagrangeov teorem), a $m \le p-2 \lt p-1$, pa među $p-1$ ostataka različitih od nule postoji barem jedan $q$ koji nije korijen, tj. $q^m \not\equiv 1$.</p>
<p><em>Zaključak.</em> Označimo $X = e_m(U) \bmod p$. Zbroj $e_m$ ovisi samo o ostacima elemenata modulo $p$ i ne ovisi o njihovu poretku, pa iz (a) slijedi $e_m(qU) \equiv e_m(U) = X$. Iz (b) je pak $e_m(qU) = q^m X$. Dakle $$X \equiv q^m X \pmod p,$$ odnosno $$(q^m - 1)\, X \equiv 0 \pmod p.$$ Po (c) $p$ ne dijeli $q^m - 1$, a $p$ je prost, pa $p$ dijeli $X$: $e_m(U) \equiv 0 \pmod p$. $\blacksquare$</p>
<p><strong>Drugi pogled na istu tvrdnju.</strong> Po malom Fermatovu teoremu svaki od brojeva $1, \dots, p-1$ korijen je polinoma $x^{p-1} - 1$ modulo $p$. Polinom stupnja $p-1$ s vodećim koeficijentom $1$ i $p-1$ različitih korijena jednak je umnošku pripadnih linearnih faktora: $$\begin{aligned} x^{p-1} - 1 &\equiv \prod_{i=1}^{p-1} (x - i) \\ &= \sum_{m=0}^{p-1} (-1)^m e_m x^{p-1-m} \end{aligned}$$ (kongruencija je modulo $p$, a $e_m$ ovdje znači $e_m(U)$). Na lijevoj strani svi su koeficijenti uz $x^1, \dots, x^{p-2}$ jednaki nuli, pa je $e_m(U) \equiv 0$ za $1 \le m \le p-2$. Slobodni član daje $(-1)^{p-1}(p-1)! \equiv -1$, tj. Wilsonov teorem $(p-1)! \equiv -1 \pmod p$.</p>

<h3>4. Rješavanje rekurzije</h3>
<p>Uvrstimo tvrdnju iz 3. odjeljka u (1). Za svaki $1 \le m \le p-2$ vrijedi (modulo $p$) $$f(m) + k\, f(m-1) \equiv 0,$$ tj. $$f(m) \equiv -k\, f(m-1).$$ Početna vrijednost je $f(0) = e_0(S) = 1$. Svaki korak množi s $-k$, pa indukcijom $$f(t) \equiv (-k)^t \pmod p$$ za sve $0 \le t \le p-2$. Bitno je da smo relaciju koristili samo za $m \le t \le p-2$, točno u rasponu u kojem tvrdnja $e_m(U) \equiv 0$ vrijedi – ograničenje $t \le p-2$ iz teksta zadatka upravo to jamči.</p>
<p><em>Napomena o predznaku.</em> Na službenom slajdu piše „$f(p,k,t) - k f(p,k,t-1) = 0$”, što bi dalo $k^t$; riječ je o tiskarskoj pogrešci. Ispravna je relacija s plusom, a konačni odgovor $(-k)^t$ na slajdu je točan.</p>

<h3>5. Provjera na primjerima</h3>
<p><strong>Prvi primjer:</strong> $p = 7$, $k = 5$, $t = 3$, $S = \{1,2,3,4,6\}$. Umnošci svih deset tročlanih podskupova su $6, 8, 12, 12, 18, 24, 24, 36, 48, 72$, zbroj je $260 = 37 \cdot 7 + 1$, dakle odgovor $1$. Formula: $(-5)^3 = -125$, a $-125 = -18 \cdot 7 + 1$, dakle $\equiv 1$. Slaže se.</p>
<p><strong>Drugi primjer:</strong> $p = 11$, $k = 6$, $t = 7$. $-6 \equiv 5$, a $5^2 \equiv 3$, $5^4 \equiv 9$, $5^6 \equiv 27 \equiv 5$, $5^7 \equiv 25 \equiv 3 \pmod{11}$. Odgovor je $3$.</p>

<h3>6. Rubni slučajevi i jedna provjera dosljednosti</h3>
<ul>
<li><strong>Najmanji ulaz</strong> je $p = 3$, $t = 1$: $S = \{3 - k\}$ i odgovor je $3 - k \equiv -k \pmod 3$, u skladu s formulom.</li>
<li><strong>$t = p-2$</strong> (cijeli $S$): traženi broj je umnožak svih elemenata skupa $S$, tj. $(p-1)!/k \equiv -k^{-1}$ po Wilsonovu teoremu. Formula daje $(-k)^{p-2} = -k^{p-2}$ (jer je $p-2$ neparan), a $k^{p-2} \equiv k^{-1}$ po malom Fermatovu teoremu – isto. To je ujedno relacija (1) za $m = p-1$: $e_{p-1}(U) = (p-1)! \equiv -1$, $e_{p-1}(S) = 0$, pa $k \cdot f(p-2) \equiv -1$.</li>
<li><strong>Ispis u rasponu $[0, p-1]$.</strong> Ne potenciramo negativan broj: $-k \equiv p - k \pmod p$, a $p - k$ je u rasponu $1, \dots, p-1$. Rezultat nikad nije $0$ jer $p \nmid k$.</li>
<li><strong>Prelijevanje.</strong> Svi su međurezultati manji od $p \le 10^9$, pa je umnožak dvaju takvih manji od $10^{18}$ i stane u 64-bitni cijeli broj; 32-bitni tip nije dovoljan.</li>
</ul>

<h3>7. Algoritam i složenost</h3>
<p>Učitamo $p, k, t$ i ispišemo $(p-k)^t \bmod p$. Potenciju računamo <em>brzim (binarnim) potenciranjem</em>: eksponent $t$ zapišemo binarno, bazu uzastopno kvadriramo ($b, b^2, b^4, \dots$) i u rezultat množimo one potencije koje odgovaraju jedinicama u binarnom zapisu od $t$. Sve operacije radimo modulo $p$.</p>
<p>Vremenska složenost je $O(\log t)$ – najviše oko $30$ kvadriranja – a memorijska $O(1)$.</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova (prosti $3 \le p \le 400$, uključujući rubne $k \in \{1, p-1\}$ i $t \in \{1, p-2\}$) protiv brute forcea koji zbroj računa izravno po definiciji DP-om u $O(p \cdot t)$; 3 velika testa s prostim $p \approx 10^9$ i velikim $t$ (najviše $0.00$ s uz ograničenje od $1$ s).''',
}
