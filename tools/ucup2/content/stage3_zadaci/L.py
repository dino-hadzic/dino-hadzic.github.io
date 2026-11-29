# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 3: Binjiang – L. Partially Free Meal"""

PROBLEM = {
    'letter': 'L',
    'title': 'Partially Free Meal',
    'title_hr': 'Djelomično besplatan obrok',
    'slug': 'L_partially_free_meal',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p>U Bytelandu je otvoren novi restoran. Kako bi privukao što više gostiju, obrok je djelomično besplatan. Točnije, u ponudi je $n$ vrsta jela, označenih brojevima $1, 2, \dots, n$. Svako jelo može se naručiti najviše jednom. Za $i$-to jelo poznata je njegova osnovna cijena od $a_i$ dolara i akcijska cijena od $b_i$ dolara. Ako naručiš $k$ jela $p_1, p_2, \dots, p_k$ ($1 \le p_i \le n$, $p_i \lt p_{i+1}$), ukupan iznos u dolarima koji trebaš platiti jest:</p>
$$\sum_{i=1}^{k} a_{p_i} + \max_{i=1}^{k} \{ b_{p_i} \}$$
<p>Ti si gost tog restorana i odlučio si naručiti točno $k$ jela. Koliki je najmanji mogući iznos u dolarima koji trebaš platiti?</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se cijeli broj $n$ ($1 \le n \le 200\,000$), broj jela.</p>
<p>U svakom od sljedećih $n$ redaka nalaze se dva cijela broja $a_i$ i $b_i$ ($1 \le a_i, b_i \le 10^9$), osnovna i akcijska cijena pojedinog jela.</p>
<h3>Izlaz</h3>
<p>Ispiši $n$ redaka; u $k$-tom retku ($1 \le k \le n$) ispiši jedan cijeli broj: najmanji mogući iznos u dolarima koji trebaš platiti ako naručiš točno $k$ jela.</p>
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>3
2 5
4 3
3 7</pre>
<p>Izlaz:</p>
<pre>7
11
16</pre>
''',
    'hints': [
        r'''
<p>Riješi najprije zadatak za jedan fiksni $k$. Član $\max b$ je nezgodan; što ako unaprijed odlučiš koje će jelo biti ono s najvećim $b$ među naručenima? Koja se jela tada smiju naručiti uz njega i koja se od njih isplati uzeti?</p>
''',
        r'''
<p>Sortiraj jela po $b$. Ako je $x$-to jelo ono s najvećim $b$, uz njega uzimaš $k-1$ jela s najmanjim $a$ među prvih $x-1$. Zbroj „$j$ najmanjih među prvih $x$” treba ti za mnogo parova $(x, j)$ – koja struktura odgovara na takav upit u $O(\log n)$ bez ponovnog sortiranja prefiksa?</p>
''',
        r'''
<p>Označi s $w(k, x)$ cijenu za par ($k$, položaj $x$ jela s najvećim $b$). Usporedi dva kandidata $x \lt y$: kad $k$ naraste za jedan, tko od njih dobiva jeftinije novo jelo? Što to govori o tome kako se optimalni $x$ pomiče kad $k$ raste, i koja tehnika iskorištava takvu monotonost?</p>
''',
    ],
    'tips': [
        r'''<strong>Fiksiraj element koji određuje maksimum.</strong> Kad cijena sadrži $\max$ (ili $\min$) po odabranom skupu, sortiraj po toj veličini i pobroji element koji maksimum postiže; ostatak problema postaje običan pohlepni izbor na prefiksu.''',
        r'''<strong>Monotonost optimuma dokazuje se usporedbom prirasta.</strong> Ako za $x \lt y$ razlika $w(k,x)-w(k,y)$ ne pada s $k$, optimalni $x$ ne pada s $k$ i može se primijeniti „podijeli pa vladaj” optimizacija: $O(n \log n)$ izračuna funkcije $w$ umjesto $O(n^2)$.''',
        r'''„Zbroj $j$ najmanjih elemenata na prefiksu” (i općenito $k$-ti najmanji na prefiksu ili intervalu) je standardni upit za perzistentno segmentno stablo: jedna verzija po prefiksu, spuštanje po stablu u $O(\log n)$.''',
        r'''Podijeli pa vladaj po odgovorima ne zahtijeva da $w$ bude brzo „pomična” – dovoljno je da se pojedina vrijednost $w(k,x)$ može izračunati neovisno o ostalima. Ako to nije moguće u $O(\log n)$, ali se može jeftino prijeći s $(k,x)$ na susjedni par, ista tehnika radi s pomičnim pokazivačima.''',
    ],
    'solution': r'''
<p>Promotrimo najprije kako izračunati odgovor za fiksni $k$. Sortirajmo sva jela uzlazno po $b$ i pobrojimo $x$ ($k \le x \le n$) – položaj odabranog jela s najvećim $b$. Preostalih $k-1$ jela očito treba pohlepno odabrati kao $k-1$ jela s najmanjim $a$ među prvih $x-1$ jela. Za zadane $k$ i $x$ vrijednost takvog izbora, $w(k, x)$, može se perzistentnim segmentnim stablom izračunati u $O(\log n)$.</p>
<p>Neka je $f(k)$ onaj $x$ za koji se postiže optimum za $k$. Za dvije različite odluke $x \lt y$: ako je $w(k, x) \ge w(k, y)$, onda nakon povećanja $k$, budući da skup jela među kojima bira $y$ strogo sadrži skup među kojima bira $x$, novo jelo koje odabere $y$ ima $a$ koji sigurno nije veći od onoga koje odabere $x$, tj. $w(k', x) \ge w(k', y)$ vrijedi za sve $k \le k' \le n$. Odatle slijedi $f(1) \le f(2) \le \dots \le f(n)$: optimalna odluka je monotona, pa zadatak možemo riješiti tehnikom podijeli pa vladaj, pri čemu ukupno treba izračunati $O(n \log n)$ vrijednosti $w(k, x)$.</p>
<p>Vremenska složenost je $O(n \log^2 n)$.</p>
''',
    'detailed': r'''
<h3>1. Jedan fiksni $k$: tko određuje maksimum?</h3>
<p>Cijena narudžbe je zbroj svih $a$ odabranih jela plus <em>najveći</em> $b$ među njima. Zbroj je jednostavan, a maksimum nije, pa ćemo se maksimuma riješiti tako da unaprijed odlučimo koje ga jelo postiže.</p>
<p>Sortirajmo jela uzlazno po $b$ (jednake $b$ poredamo bilo kako) i od sada ih označavajmo položajem u tom poretku: $b_1 \le b_2 \le \dots \le b_n$. Uzmimo bilo koju narudžbu od $k$ jela i neka je $x$ <strong>najveći položaj</strong> među odabranim jelima. Tada je:</p>
<ul>
<li>$\max b$ narudžbe jednak $b_x$ (sva ostala odabrana jela imaju položaj manji od $x$, dakle $b \le b_x$);</li>
<li>ostalih $k-1$ jela leži među prvih $x-1$ jela, pa mora biti $x \ge k$.</li>
</ul>
<p>Kad je $x$ fiksiran, član $b_x$ i član $a_x$ su zadani, a ostalih $k-1$ jela utječe na cijenu samo svojim $a$. Zato je najbolje uzeti $k-1$ jela s <strong>najmanjim $a$</strong> među prvih $x-1$ jela. Označimo sa $S(x, j)$ zbroj $j$ najmanjih vrijednosti $a$ među prvih $x$ jela (za $j \le x$; $S(x,0)=0$) i definirajmo</p>
$$w(k, x) = S(x-1,\,k-1) + a_x + b_x,\qquad k \le x \le n.$$
<p>Tvrdimo da je odgovor za $k$ jednak $\min_{k \le x \le n} w(k,x)$:</p>
<ul>
<li>Svaka narudžba s najvećim položajem $x$ košta barem $w(k,x)$, jer zbroj $a$ njezinih ostalih $k-1$ jela nije manji od $S(x-1,k-1)$. Dakle odgovor $\ge \min_x w(k,x)$.</li>
<li>Svaki $w(k,x)$ je cijena jedne stvarne narudžbe ($x$ i $k-1$ jela s najmanjim $a$ ispred njega; njezin je maksimum upravo $b_x$). Dakle odgovor $\le \min_x w(k,x)$.</li>
</ul>
<p>Izravno računanje svih $w(k,x)$ značilo bi $\Theta(n^2)$ parova, što je za $n = 200\,000$ previše ($2\cdot 10^{10}$). Trebaju nam dvije stvari: brz izračun jednog $w(k,x)$ i način da ih ne računamo sve.</p>

<h3>2. Brz izračun $S(x, j)$: perzistentno segmentno stablo</h3>
<p>Poredajmo sva jela po $a$ (izjednačenja razriješimo indeksom) i neka je $r_i \in \{0,\dots,n-1\}$ rang jela $i$ u tom poretku; rangovi su međusobno različiti. Zamislimo segmentno stablo nad rangovima $0..n-1$ u kojem svaki čvor pamti <em>koliko</em> je jela u njegovu rasponu rangova ubačeno i koliki je <em>zbroj njihovih $a$</em>.</p>
<p>Ako su u stablo ubačena upravo jela $1..x$, onda $S(x,j)$ dobivamo spuštanjem od korijena: ako lijevo dijete (manji rangovi, dakle manji $a$) sadrži barem $j$ jela, svih $j$ traženih je u njemu pa idemo lijevo; inače uzimamo cijeli zbroj lijevog djeteta, smanjujemo $j$ za broj jela u njemu i idemo desno. Čim je broj jela u trenutnom čvoru jednak $j$, dodamo njegov zbroj i stajemo. To je $O(\log n)$ koraka.</p>
<p>Problem je što nam trebaju upiti nad <em>različitim prefiksima</em> $x$ u proizvoljnom redoslijedu. Tu pomaže <strong>perzistentnost</strong>: stablo koje pamti sve svoje prijašnje verzije. Ubacivanje jednog jela mijenja samo čvorove na putu od korijena do jednog lista, njih $O(\log n)$. Umjesto da ih prepišemo, napravimo njihove <em>kopije</em> s novim vrijednostima, a kopije pokazuju na neizmijenjenu djecu stare verzije. Tako verzija $x$ (korijen $\text{korijen}[x]$) predstavlja stablo s jelima $1..x$, stare verzije ostaju netaknute, a ukupno nastaje samo $n(\lceil \log_2 n\rceil + 1) \le 19n$ čvorova. Verzija $0$ je prazno stablo; u kodu je to čvor $0$ čija djeca pokazuju na njega samog.</p>
<p>Time je $w(k,x)$, tj. $S(x-1,k-1)$ uvećan za $a_x + b_x$, izračunljiv u $O(\log n)$ za bilo koji par, neovisno o ostalim upitima.</p>

<h3>3. Ključna lema: razlika dvaju kandidata je monotona</h3>
<p>Neka su $x \lt y$ dva kandidata i $k \le x$ (da su oba dopuštena). Promotrimo</p>
$$D(k) = w(k, x) - w(k, y).$$
<p><strong>Lema.</strong> $D(k+1) \ge D(k)$ za svaki $k$ s $k + 1 \le x$.</p>
<p><em>Dokaz.</em> Kad $k$ naraste za jedan, kandidat $x$ uz dosadašnjih $k-1$ najmanjih uzima još jedno jelo – ono s $k$-tim najmanjim $a$ među prvih $x-1$ jela. Dakle</p>
$$w(k+1, x) - w(k, x) = S(x-1,k) - S(x-1,k-1) = m_k(x-1),$$
<p>gdje $m_k(t)$ označava $k$-ti najmanji $a$ među prvih $t$ jela. Isto vrijedi za $y$, pa je</p>
$$D(k+1) - D(k) = m_k(x-1) - m_k(y-1).$$
<p>Skup prvih $y-1$ jela je nadskup skupa prvih $x-1$ jela. Dodavanjem elemenata u skup $k$-ti najmanji element može se samo smanjiti ili ostati isti (u većem skupu i dalje postoji $k$ elemenata koji su $\le m_k(x-1)$). Zato je $m_k(y-1) \le m_k(x-1)$ i $D(k+1) - D(k) \ge 0$. $\blacksquare$</p>
<p>Riječima: što je $k$ veći, to kasniji kandidat (koji bira iz većeg skupa) relativno više dobiva. Ako je $y$ jednom postao barem jednako dobar kao $x$, takav i ostaje – to je tvrdnja iz službenog rješenja.</p>

<h3>4. Monotonost optimalne odluke</h3>
<p>Neka je $p$ bilo koji optimalni položaj za neki $k_0$, tj. $w(k_0,p) = \min_x w(k_0,x)$. Iz leme slijede dvije tvrdnje koje su točno ono što treba algoritmu:</p>
<p><strong>(a) Za $k \gt k_0$ postoji optimalni položaj $\ge p$.</strong> Uzmimo dopušteni $x \lt p$ (dakle $k \le x$). Neka je $D$ razlika za par $x \lt p$. Zbog optimalnosti $p$ je $D(k_0) \ge 0$, a po lemi (primijenjenoj uzastopno od $k_0$ do $k$, sve su to vrijednosti $\le x$) $D(k) \ge D(k_0) \ge 0$, tj. $w(k,x) \ge w(k,p)$. Uz to je $p \gt x \ge k$, pa je $p$ dopušten za $k$. Nijedan $x \lt p$ nije strogo bolji od $p$, pa se minimum postiže i na nekom položaju $\ge p$.</p>
<p><strong>(b) Za $k \lt k_0$ postoji optimalni položaj $\le p$.</strong> Uzmimo $y \gt p$. Položaj $p$ je dopušten za $k$ jer $p \ge k_0 \gt k$. Za par $p \lt y$ lema daje $$w(k,p) - w(k,y) \le w(k_0,p) - w(k_0,y) \le 0,$$ tj. $w(k,p) \le w(k,y)$. Nijedan $y \gt p$ nije strogo bolji od $p$.</p>
<p>Posebno, ako za svaki $k$ odaberemo npr. najmanji optimalni položaj $f(k)$, vrijedi $f(1) \le f(2) \le \dots \le f(n)$.</p>

<h3>5. Podijeli pa vladaj po $k$</h3>
<p>Tehnika (poznata kao <em>divide and conquer optimizacija</em>) koristi monotonost ovako. Procedura $\text{rijesi}(k_l, k_r, x_l, x_r)$ računa odgovore za sve $k \in [k_l, k_r]$ uz jamstvo da svaki od njih ima optimalni položaj u $[x_l, x_r]$:</p>
<ol>
<li>uzmi srednji $k = \lfloor (k_l + k_r)/2 \rfloor$;</li>
<li>izračunaj $w(k,x)$ za sve $x$ od $\max(x_l, k)$ do $x_r$ i zapamti najmanju vrijednost (to je odgovor za $k$) i položaj $p$ na kojem se postiže;</li>
<li>pozovi $\text{rijesi}(k_l, k-1, x_l, p)$ i $\text{rijesi}(k+1, k_r, p, x_r)$ – ispravno po tvrdnjama (b) i (a).</li>
</ol>
<p>Početni poziv je $\text{rijesi}(1, n, 1, n)$. Raspon u koraku 2 nikad nije prazan: po jamstvu neki optimalni položaj za $k$ leži u $[x_l,x_r]$ i on je $\ge k$.</p>
<p><strong>Zašto je to brzo?</strong> Dubina rekurzije je $O(\log n)$ jer se raspon $k$ svaki put prepolovi. Na jednoj razini rekurzije rasponi položaja susjednih poziva dijele samo rubnu točku $p$, pa je zbroj njihovih duljina najviše $n$ plus broj poziva na toj razini, dakle $O(n)$. Ukupno se izračuna $O(n \log n)$ vrijednosti $w$, svaka u $O(\log n)$.</p>

<h3>6. Rubni slučajevi i implementacija</h3>
<ul>
<li><strong>Jednaki $b$.</strong> Poredak među jelima jednakog $b$ nije bitan: dokaz iz 1. odjeljka koristi samo $b_i \le b_x$ za $i \lt x$.</li>
<li><strong>Jednaki $a$.</strong> Rangovi se dodjeljuju različitima (izjednačenja po indeksu), pa svaki list stabla sadrži najviše jedno jelo i spuštanje nikad ne mora „dijeliti” list.</li>
<li><strong>$k = 1$.</strong> $S(x-1, 0) = 0$, pa je $w(1,x) = a_x + b_x$; upit s $j = 0$ odmah vraća $0$.</li>
<li><strong>Veličina brojeva.</strong> Odgovor može biti oko $2\cdot 10^{14}$ ($n$ jela cijene $10^9$ i još jedan $b$), pa treba 64-bitni tip.</li>
<li><strong>Memorija.</strong> Oko $19n \approx 3{,}8\cdot 10^6$ čvorova s dva pokazivača, brojačem i 64-bitnim zbrojem – približno $80$ MiB, daleko ispod ograničenja.</li>
<li><strong>Rekurzija.</strong> Ubacivanje i upit u stablu napisani su iterativno; rekurzivna je samo procedura podijeli pa vladaj, dubine najviše oko $18$.</li>
</ul>

<h3>7. Složenost</h3>
<p>Sortiranje i izgradnja $n$ verzija stabla: $O(n \log n)$. Podijeli pa vladaj: $O(n \log n)$ izračuna $w$, svaki $O(\log n)$. Ukupno $O(n \log^2 n)$ vremena i $O(n \log n)$ memorije.</p>
''',
    'verified': r'''uzorak 1/1; 300 slučajnih malih testova ($n \le 12$, vrijednosti do $3$, $10$, $100$ ili $10^9$) protiv brute forcea koji isprobava sve podskupove; 3 velika testa s $n = 200\,000$ (slučajni, $a$ pada dok $b$ raste, mnogo jednakih najvećih vrijednosti; najviše $0{,}29$ s uz ograničenje $2$ s).''',
}
