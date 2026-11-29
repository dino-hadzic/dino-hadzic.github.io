# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 2: SPb – zadatak H (Very Sparse Table)."""

PROBLEM = {
    'letter': 'H',
    'title': 'Very Sparse Table',
    'title_hr': 'Vrlo rijetka tablica',
    'slug': 'H_very_sparse_table',
    'tl': '10 s',
    'ml': '512 MiB',
    'statement': r'''
<p><strong>Ovo je interaktivan zadatak.</strong></p>
<p>Zadan je usmjeren graf $G$ s vrhovima označenima brojevima od $0$ do $n$. Na početku $G$ sadrži točno $n$ bridova oblika $v \to v + 1$. Tvoj je zadatak dodati u graf neke bridove tako da za svaka dva vrha $v$, $u$ ($v \lt u$) postoji usmjeren put od $v$ do $u$ koji se sastoji od najviše tri brida. Moraš zadovoljiti i dva dodatna uvjeta:</p>
<ol>
<li>Brid $a \to c$ smiješ dodati ako i samo ako postoji takav $b$ da su bridovi $a \to b$ i $b \to c$ već prisutni u $G$.</li>
<li>Ukupno smiješ dodati najviše $6 \cdot n$ bridova.</li>
</ol>
<h3>Protokol interakcije</h3>
<p>Interakcija počinje tako da interaktor ispiše jedini cijeli broj $n$ ($0 \le n \le 2^{16}$) u jednom retku. Nakon toga tvoj program treba ispisati $k$ ($0 \le k \le 6 \cdot n$): broj bridova koje želiš dodati u graf. Sljedećih $k$ redaka treba sadržavati opise dodanih bridova redom kojim se dodaju. Svaki brid opisan je s tri cijela broja $a$, $b$, $c$, što znači da dodaješ brid $a \to c$ te da su bridovi $a \to b$ i $b \to c$ već prisutni u $G$.</p>
<p>Ne zaboravi nakon toga isprazniti izlazni međuspremnik (u C++-u možeš koristiti <code>cout &lt;&lt; flush;</code>), inače će rješenje dobiti „Idleness Limit Exceeded”.</p>
<p>Zatim interaktor ispisuje broj upita $q$ ($0 \le q \le 2 \cdot 10^5$) i $q$ upita u sljedećih $q$ redaka. Svaki upit opisan je s dva cijela broja $\ell$, $r$ ($0 \le \ell \lt r \le n$), za koje tvoj program treba ispisati redak s putom u $G$ duljine najviše tri koji počinje u vrhu $\ell$ i završava u vrhu $r$. Put se ispisuje kao niz svih vrhova koje posjećuje (uključujući oba kraja), odvojenih razmacima.</p>
<p>Da bi dobilo sljedeći upit, rješenje mora ispisati odgovor na prethodni upit, završiti redak znakom novog retka i isprazniti izlazni međuspremnik. Upiti ovise o bridovima koje si ispisao.</p>
<p>U primjeru ispod u ulazu i izlazu nema stvarnih praznih redaka: dodani su samo zato da se ulazi vizualno poravnaju s odgovarajućim izlazima.</p>
<h3>Primjer</h3>
<p>Standardni ulaz (ono što ispisuje interaktor):</p>
<pre>9







3
1 8

2 4

0 5
</pre>
<p>Standardni izlaz (ono što ispisuje rješenje):</p>
<pre>
7
1 2 3
0 1 3
6 7 8
6 8 9
3 4 5
4 5 6
3 5 6


1 3 6 8

2 3 4

0 1 3 5
</pre>
<p>Tijek interakcije: interaktor ispiše $n = 9$; rješenje doda $7$ bridova ($1 \to 3$, $0 \to 3$, $6 \to 8$, $6 \to 9$, $3 \to 5$, $4 \to 6$, $3 \to 6$); interaktor ispiše $q = 3$ i upit „1 8”, rješenje odgovori „1 3 6 8”; na upit „2 4” odgovori „2 3 4”; na upit „0 5” odgovori „0 1 3 5”.</p>
''',
    'hints': [
r'''
<p>Zamisli da na svakom početnom bridu $i \to i+1$ piše element $a_i$ nekog niza, a da brid $a \to c$ znači „unaprijed izračunat umnožak $a_a a_{a+1} \cdots a_{c-1}$”. Što tada znači pravilo 1, a što put od najviše tri brida? Koju poznatu strukturu to podsjeća i zašto obična <em>sparse</em> tablica (s $n \log n$ vrijednosti) ovdje nije dovoljno dobra?</p>
''',
r'''
<p>Podijeli vrhove na blokove duljine $B$. Ako u svakom bloku imaš brid od početka bloka do svakog vrha u bloku i brid od svakog vrha do kraja bloka, upit koji počinje i završava u različitim blokovima potrošit će dva brida na „izlazak” i „ulazak”. Koliko bridova ostaje za put između granica blokova i koliko bi koštalo da se to uvijek može? Koji $B$ tu cijenu čini linearnom?</p>
''',
r'''
<p>Ostaju upiti unutar jednog bloka: za njih istu konstrukciju ponovi rekurzivno unutar bloka. Ako je $B \approx \sqrt{m}$, koliko razina ima rekurzija i koliko bridova troši svaka razina? Granica $6n$ je tijesna, pa na kraju pažljivo prebroji bridove (koji se bridovi broje dvaput, koje podsegmente uopće ne treba rješavati) i veličinu bloka odaberi tako da je broj bridova što manji.</p>
''',
    ],
    'tips': [
r'''<strong>Bridovi kao unaprijed izračunati intervali.</strong> Zadaci oblika „dodaj prečace tako da je svaki par blizu” često su prerušene strukture podataka za upite na intervalima nad proizvoljnim monoidom: brid je spremljena vrijednost intervala, a duljina puta broj operacija po upitu. Vrijedi i obrat – o sparse tablici možeš razmišljati kao o grafu prečaca.''',
r'''<strong>Blokovi + prefiksi/sufiksi + struktura nad blokovima + rekurzija u bloku.</strong> Ta shema daje cijelu hijerarhiju: $0$ operacija $\Rightarrow n^2$, $1 \Rightarrow n\log n$, $2 \Rightarrow n \log\log n$, $3 \Rightarrow n\log^* n$, … Veličinu bloka biraj tako da je struktura nad blokovima linearna.''',
r'''<strong>Kad je konstanta tijesna, pusti računalo da je podesi.</strong> Umjesto pogađanja „$B = \sqrt{m}$ puta nešto”, napiši rekurziju za točan broj bridova i malim DP-om odaberi najbolji $B$ za svaku duljinu; isti DP odmah provjeri granicu za <em>svaki</em> dopušteni $n$.''',
r'''U interaktivnim zadacima s puno kratkih odgovora ispis prazni nakon svakog odgovora (<code>fflush</code>), ali veliki početni ispis (ovdje do $6n$ redaka) ispiši odjednom i isprazni samo jednom.''',
    ],
    'solution': r'''
<p>Treba konstruirati „sparse tablicu” koja radi s proizvoljnim monoidom, na upit odgovara s najviše dvije operacije monoida, a učinkovitija je od obične disjunktne sparse tablice. (Brid $a \to c$ je spremljen umnožak elemenata na bridovima $a \to a+1, \dots, c-1 \to c$; put od tri brida znači dvije operacije, a pravilo 1 da se svaka spremljena vrijednost dobiva jednom operacijom iz dviju već spremljenih.)</p>
<p>Riješit ćemo općenitiju inačicu s $k$ dopuštenih operacija po upitu (kod nas je $k = 2$). Konstrukcija je rekurzivna. Podijelimo niz na blokove veličine $B$ (odredit ćemo ga kasnije), unutar svakog bloka izračunamo prefiksne i sufiksne „zbrojeve”, a nad samim blokovima izgradimo sparse tablicu s $k - 2$ operacije. Sada možemo odgovoriti na svaki upit koji nije sadržan u jednom bloku. Za ostale upite istu sparse tablicu gradimo rekurzivno unutar svakog bloka.</p>
<p>Što su sparse tablice s nula i s jednom operacijom po upitu? S nula operacija moramo unaprijed izračunati sve moguće odgovore (u vremenu $\Theta(n^2)$). S jednom operacijom možemo izgraditi disjunktnu sparse tablicu.</p>
<p>Kako odabrati $B$? Optimalan $B$ je onaj za koji je konstrukcija nad blokovima linearna. Primjerice, u našem slučaju $B \approx \sqrt{n}$, a da imamo jednu operaciju više, optimalan izbor bio bi $B \approx \log n$.</p>
<p>Može se pokazati da je ova konstrukcija optimalna i po vremenu i po memoriji. Ako znamo da je broj upita $\Theta(n)$, možemo postići složenost $\Theta(n\,\alpha(n))$, gdje je $\alpha$ inverzna Ackermannova funkcija (i to je također optimalno).</p>
<div style="overflow-x:auto"><table style="overflow-wrap:normal">
<tr><th>Operacija po upitu</th><th>Vrijeme izgradnje ($\Theta$ izostavljen)</th></tr>
<tr><td>$0$</td><td>$n^2$</td></tr>
<tr><td>$1$</td><td>$n \log n$</td></tr>
<tr><td>$2$</td><td>$n \log \log n$</td></tr>
<tr><td>$3$</td><td>$n \log^{*} n$</td></tr>
<tr><td>$4$</td><td>$n \log^{*} n$</td></tr>
<tr><td>$5$</td><td>$n \log^{**} n$</td></tr>
<tr><td>$6$</td><td>$n \log^{**} n$</td></tr>
<tr><td>$7$</td><td>$n \log^{***} n$</td></tr>
<tr><td>$\dots$</td><td>$\dots$</td></tr>
<tr><td>$k+1$</td><td>$n \log^{* \cdots *} n$ s $\lfloor k/2 \rfloor$ zvjezdica</td></tr>
</table></div>
<p>U našem zadatku ($k = 2$, tj. put od najviše tri brida) nad granicama blokova dodajemo sve izravne bridove, pa se upit $\ell \to r$ kroz različite blokove rješava putom: $\ell \to$ kraj bloka od $\ell$ $\to$ početak bloka od $r$ $\to r$. Broj bridova je $O(n \log\log n)$; da stane u $6n$ za $n \le 2^{16}$, veličinu bloka na svakoj razini biramo malim DP-om koji minimizira točan broj bridova (najviše $\approx 5{,}975\,n$).</p>
''',
    'detailed': r'''
<h3>1. Što zadatak zapravo traži</h3>
<p>Zamislimo niz $a_0, a_1, \dots, a_{n-1}$ elemenata nekog <em>monoida</em> – skupa s asocijativnom operacijom (npr. množenje matrica, spajanje nizova, minimum); ne pretpostavljamo ni komutativnost ni postojanje inverza. Element $a_i$ „piše” na početnom bridu $i \to i+1$. Brid $a \to c$ ($a \lt c$) neka predstavlja unaprijed izračunat umnožak $a_a a_{a+1} \cdots a_{c-1}$, tj. vrijednost intervala između vrhova $a$ i $c$.</p>
<ul>
<li>Pravilo 1 („brid $a \to c$ smije se dodati ako već postoje $a \to b$ i $b \to c$”) znači: novu vrijednost dobivamo <strong>jednom operacijom</strong> iz dviju već spremljenih, susjednih vrijednosti.</li>
<li>Put $\ell \to x \to y \to r$ od najviše tri brida znači: odgovor na upit o intervalu $[\ell, r)$ dobiva se iz najviše tri spremljene vrijednosti, tj. s <strong>najviše dvije operacije</strong>.</li>
<li>Ograničenje $6n$ je ograničenje na memoriju i vrijeme izgradnje strukture.</li>
</ul>
<p>Obična <em>disjunktna sparse tablica</em> (za svaku razinu $j$ niz se podijeli na komade duljine $2^j$ i od sredine svakog komada spreme se svi sufiksi lijeve i prefiksi desne polovice) odgovara na upit dvama bridovima, ali ima $\approx n \log_2 n = 16n$ bridova – previše. Dopušten nam je jedan brid više po upitu i to moramo iskoristiti da broj bridova spustimo na $O(n \log\log n)$.</p>
<p>Od sada govorimo samo o grafu. <em>Segment</em> $[L, R]$ su vrhovi $L, L+1, \dots, R$; njegova <em>duljina</em> je $m = R - L$ (broj početnih bridova u njemu). Želimo postupak $\text{izgradi}(L, R)$ nakon kojeg za svaka dva vrha $\ell \lt r$ segmenta postoji put od najviše tri brida koji cijeli leži u segmentu.</p>
<h3>2. Jedna razina konstrukcije</h3>
<p>Ako je $m \le 3$, ne treba ništa: put $\ell \to \ell+1 \to \dots \to r$ početnim bridovima ima najviše tri brida.</p>
<p>Inače odaberemo veličinu bloka $B$ ($2 \le B \lt m$) i <em>granice</em> $$b_0 = L,\; b_1 = L + B,\; b_2 = L + 2B,\; \dots,\; b_c = R,$$ gdje je $c = \lceil m / B \rceil$ broj blokova; $i$-ti blok je segment $[b_i, b_{i+1}]$ (zadnji može biti kraći). Susjedni blokovi dijele granični vrh. Dodajemo tri vrste bridova.</p>
<p><strong>(a) Prefiksi bloka.</strong> Za blok $[s, e]$ dodamo bridove $s \to v$ za $v = s+2, s+3, \dots, e$, tim redom. Brid $s \to v$ dobiva se iz $s \to v-1$ (početni brid ako je $v - 1 = s + 1$, inače upravo dodan) i početnog brida $v-1 \to v$. Sada iz $s$ jednim bridom stižemo u svaki drugi vrh bloka, posebno i u $e$.</p>
<p><strong>(b) Sufiksi bloka.</strong> Dodamo bridove $v \to e$ za $v = e-2, e-3, \dots, s+1$, tim redom; $v \to e$ dobiva se iz početnog $v \to v+1$ i brida $v+1 \to e$. Brid $s \to e$ već postoji iz (a), pa ga ne dodajemo ponovno. Sada iz svakog vrha bloka (osim $e$) jednim bridom stižemo u $e$.</p>
<p>Blok duljine $t \ge 2$ tako dobiva $(t-1) + (t-2) = 2t - 3$ bridova, a blok duljine $1$ nijedan.</p>
<p><strong>(c) Svi parovi granica.</strong> Za svaki par $i \lt j$ želimo izravan brid $b_i \to b_j$. Za $j = i+1$ on već postoji (to je brid $s \to e$ bloka, odnosno početni brid ako je blok duljine $1$). Za $j \ge i+2$ dodajemo ga rastućim redom po $j$: $b_i \to b_j$ nastaje iz $b_i \to b_{j-1}$ i $b_{j-1} \to b_j$. To je $\binom{c+1}{2} - c = \binom{c}{2}$ novih bridova. U jeziku službenog rješenja ovo je „sparse tablica s nula operacija nad blokovima”: sve odgovore za granice imamo spremljene.</p>
<p><strong>(d) Rekurzija.</strong> Za svaki blok $[s, e]$ pozovemo $\text{izgradi}(s+1, e-1)$, dakle samo za <em>unutrašnjost</em> bloka (duljine $t - 2$). Zašto je to dovoljno, vidi se iz odgovaranja na upite.</p>
<h3>3. Odgovaranje na upit i dokaz ispravnosti</h3>
<p>Tvrdnja: nakon $\text{izgradi}(L, R)$ za svake $L \le \ell \lt r \le R$ postoji put od najviše tri brida. Dokaz ide indukcijom po duljini segmenta i ujedno je algoritam za upit.</p>
<ul>
<li>Ako je $r - \ell \le 3$, ispišemo $\ell, \ell+1, \dots, r$ (to pokriva i sve segmente duljine $m \le 3$).</li>
<li>Inače je $m \ge 4$ i segment je podijeljen na blokove. Neka je $i$ indeks bloka za koji vrijedi $b_i \le \ell \lt b_{i+1}$, a $j$ indeks bloka za koji vrijedi $b_j \lt r \le b_{j+1}$. (Granični vrh pripada dvama blokovima; za lijevi kraj upita biramo blok u kojem on nije zadnji vrh, a za desni kraj blok u kojem nije prvi.) U kodu: $i = \lfloor (\ell - L)/B \rfloor$, $j = \lfloor (r - L - 1)/B \rfloor$. Kako je $\ell \lt r$, vrijedi $i \le j$.</li>
<li><strong>$i \lt j$ (različiti blokovi).</strong> Put je $$\ell \;\to\; b_{i+1} \;\to\; b_j \;\to\; r.$$ Prvi brid je sufiks bloka $i$ (postoji jer je $b_i \le \ell \lt b_{i+1}$; za $\ell = b_i$ to je brid $s \to e$, za $\ell = b_{i+1} - 1$ početni brid). Zadnji brid je prefiks bloka $j$ (postoji jer je $b_j \lt r \le b_{j+1}$). Srednji brid je brid među granicama iz (c); ako je $j = i+1$, vrijedi $b_{i+1} = b_j$ pa srednjeg brida nema i put ima samo dva brida.</li>
<li><strong>$i = j$ (isti blok $[s, e]$).</strong> Ako je $\ell = s$, brid $s \to r$ je prefiks – jedan brid. Ako je $r = e$, brid $\ell \to e$ je sufiks – jedan brid. Inače je $s \lt \ell \lt r \lt e$, tj. oba vrha leže u unutrašnjosti $[s+1, e-1]$, koja je kraći segment obrađen rekurzivno, pa put postoji po pretpostavci indukcije. Upravo zato rekurzija smije preskočiti rubne vrhove bloka – time na svakoj razini štedimo bridove.</li>
</ul>
<p>Upit se dakle rješava spuštanjem kroz razine: na svakoj razini izračunamo $i$ i $j$ i ili odmah ispišemo put ili prijeđemo na segment $[s+1, e-1]$. Razina je vrlo malo (za $n = 2^{16}$ tri), pa je upit praktički $O(1)$. Ništa ne treba pamtiti osim veličine bloka za svaku duljinu segmenta: granice blokova računaju se iz $L$, $R$ i $B$.</p>
<p>Redoslijed dodavanja bridova je valjan: bridovi (a) i (b) koriste samo početne bridove i ranije dodane bridove istog bloka, bridovi (c) koriste bridove $s \to e$ iz (a) i ranije bridove iz (c), a rekurzivni pozivi koriste samo početne bridove i vlastite bridove. Zato je svejedno kojim redom obrađujemo segmente; u kodu ih držimo na stogu (bez rekurzije).</p>
<h3>4. Koliko je to bridova</h3>
<p>Neka je $g(m)$ broj bridova koje doda $\text{izgradi}$ na segmentu duljine $m$. Tada je $g(m) = 0$ za $m \le 3$, a inače, ako su duljine blokova $t_1, \dots, t_c$, $$g(m) = \sum_{i=1}^{c} \bigl(\max(2t_i - 3,\, 0) + g(t_i - 2)\bigr) + \binom{c}{2}.$$</p>
<p><strong>Zašto $B \approx \sqrt{m}$.</strong> Prefiksi i sufiksi koštaju manje od $2m$ bez obzira na $B$. Parovi granica koštaju $\binom{c}{2} \approx \frac{m^2}{2B^2}$, što je linearno u $m$ upravo kad je $B$ reda $\sqrt{m}$ – to je značenje rečenice „optimalan $B$ je onaj za koji je konstrukcija nad blokovima linearna”. Manji $B$ čini taj dio kvadratnim, a veći $B$ ostavlja prevelike blokove za rekurziju. Za $B = \sqrt{m}$ jedna razina košta najviše $2m + \frac{m}{2} = 2{,}5\,m$ bridova, a blokova na sljedećoj razini ima $\sqrt{m}$, svaki duljine manje od $\sqrt{m}$, pa je njihova ukupna duljina opet najviše $m$. Dakle <em>svaka razina košta $O(m)$</em>, a duljina segmenta se iz razine u razinu korjenuje: $$m \;\to\; m^{1/2} \;\to\; m^{1/4} \;\to\; \dots$$ Nakon $j$ razina duljina je $m^{1/2^j}$, što padne ispod konstante kad je $2^j \approx \log_2 m$, tj. nakon $j \approx \log_2 \log_2 m$ razina. Ukupno $g(n) = O(n \log\log n)$, a za $n = 2^{16}$ je $\log_2\log_2 n = 4$.</p>
<p><strong>Konstanta je tijesna.</strong> Gruba ocjena „$2{,}5n$ po razini, četiri razine” daje $10n$, što je previše. Točno brojanje pomaže (zadnje razine su jeftinije, rekurzija ide samo u unutrašnjost, segmenti duljine $\le 3$ su besplatni), ali izbor $B = \lceil\sqrt{m}\rceil$ na svim razinama i dalje daje oko $6{,}1n$–$6{,}2n$ bridova za neke $n$ blizu $2^{16}$ – malo iznad granice. Isplati se uzeti nešto veći blok: tada je parova granica manje, a rekurzija ima razinu manje.</p>
<p><strong>DP za veličinu bloka.</strong> Umjesto pogađanja, točnu formulu za $g$ minimiziramo po $B$. U kodu su svi blokovi duljine $B$, osim zadnjeg duljine $t = m - (c-1)B$: $$g(m) = \min_{2 \le B \lt m} \Bigl[(c-1)\bigl(2B - 3 + g(B-2)\bigr) + \max(2t-3,0) + g(t-2) + \tbinom{c}{2}\Bigr].$$ Tablicu $g(m)$ i pripadni najbolji $B$ računamo za sve $m \le 1024$ (oko $5 \cdot 10^5$ koraka). Za cijeli niz, ako je $n \gt 1024$, isprobamo sve $B \le 1024$; svi dublji segmenti kraći su od $1024$ pa za njih čitamo tablicu. Ista tablica koristi se i pri odgovaranju na upite, pa izgradnja i upiti uvijek vide istu podjelu.</p>
<p>Za $n = 65536$ DP odabire $B = 398$ na vrhu ($165$ blokova, $130\,577$ bridova prefiksa i sufiksa te $13\,530$ bridova među granicama), zatim $B = 22$ za unutrašnjosti duljine $396$ i $B = 5$ za unutrašnjosti duljine $20$; unutrašnjosti duljine $3$ su besplatne. Ukupno $391\,556 \approx 5{,}975\,n$ bridova, što je manje od $6n = 393\,216$. Istim DP-om provjereno je da za <strong>svaki</strong> $n$ od $0$ do $65536$ broj bridova ne prelazi $6n$ (najveći omjer je $\approx 5{,}975$, pri $n$ blizu $2^{16}$); za male $n$ omjer je bitno manji.</p>
<h3>5. Rubni slučajevi</h3>
<ul>
<li>$n = 0$: ispisujemo $k = 0$; upita nema ($q = 0$) jer ne postoji par $\ell \lt r$.</li>
<li>$n \le 3$: ne dodajemo bridove, svaki je upit put početnim bridovima.</li>
<li>Zadnji blok može imati duljinu $1$ ili $2$: tada nema sufiksa (odnosno ima samo brid $s \to e$), a formule za indekse $i$ i $j$ i dalje vrijede jer se desni kraj bloka računa kao $\min(R, s + B)$.</li>
<li>U putu ne smije biti ponovljenih vrhova koji bi značili nepostojeći brid $x \to x$: zato srednji vrh $b_j$ ispisujemo samo ako je $b_j \ne b_{i+1}$. Slučajevi $\ell = b_{i+1}$ i $r = b_j$ ne mogu nastupiti zbog definicije $i$ i $j$.</li>
<li>Interakcija: nakon popisa bridova i nakon svakog odgovora prazni se izlazni međuspremnik. Upiti su adaptivni, ali to nam ne smeta jer konstrukcija jamči put za <em>svaki</em> par.</li>
</ul>
<h3>6. Složenost</h3>
<p>Priprema tablice je $O(M^2)$ za $M = 1024$, izgradnja je linearna u broju ispisanih bridova, $O(n \log\log n)$ (najviše $6n \approx 3{,}9 \cdot 10^5$ redaka), a svaki upit traje $O(\log\log n)$ – najviše tri razine. Memorija je $O(n \log\log n)$ za popis bridova.</p>
<h3>7. Šira slika</h3>
<p>Ista shema s $k$ operacija po upitu glasi: blokovi veličine $B$, prefiksi i sufiksi u bloku (dvije operacije), nad granicama blokova struktura s $k - 2$ operacije, a unutar bloka rekurzivno ista struktura s $k$ operacija. Za $k = 2$ struktura nad granicama je „sve unaprijed” (kvadratna) pa je $B \approx \sqrt{n}$ i dubina $\log\log n$. Za $k = 3$ nad granicama stoji disjunktna sparse tablica ($c \log c$ bridova), linearna za $B \approx \log n$, pa je dubina $\log^{*} n$. Tako nastaje tablica iz sažetog rješenja, a u granici, kad broj operacija raste, dobiva se inverzna Ackermannova funkcija.</p>
''',
    'verified': r'''uzorak 1/1; 300 slučajnih malih testova ($n \le 400$) kroz <code>stress.py</code>: izlaz provjerava <code>check.py</code> (granica $6n$, valjanost svakog dodanog brida i svakog puta, a za $n \le 400$ i da baš svaki par ima put od najviše tri brida), uz <code>brute.py</code> koji dodaje sve bridove; 3 velika testa ($n \approx 2^{16}$, $q = 2 \cdot 10^5$) najviše 0,43 s uz ograničenje 10 s. Interaktivno (<code>run_interactive.py</code> + <code>interactor.py</code> s adaptivnim upitima koji izbjegavaju izravne bridove): svi $n = 0, \dots, 300$ sa svim parovima $(\ell, r)$ te $n = 65536$, $65535$, $65251$, $40000$, $4096$, $1025$, $1024$ s $2 \cdot 10^5$ upita – sve točno; najviše $391\,556 \approx 5{,}975\,n$ bridova. DP-om je broj bridova provjeren za sve $n \le 65536$.''',
}
