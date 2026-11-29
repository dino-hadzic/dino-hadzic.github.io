# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 2: SPb, zadatak L ("Memo" Game With a Hint)."""

PROBLEM = {
    'letter': 'L',
    'title': '"Memo" Game With a Hint',
    'title_hr': 'Igra „Memo” sa savjetom',
    'slug': 'L_memo_game_with_a_hint',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p>„Memo” ili „Memory” je igra s kartama. U ovom zadatku igra koristi $25$ slika, a svaka je slika otisnuta na točno dvije pravokutne karte: ukupno je dakle $50$ karata. Na početku se sve karte nasumično promiješaju i podijele licem prema dolje, tako da se slike ne vide. Karte zauzimaju pozicije označene cijelim brojevima od $1$ do $50$.</p>
<p>Vasilisa vježba pamćenje igrajući „Memo”. Ona u igri vuče poteze. Svaki se potez sastoji od dvije radnje. U prvoj radnji Vasilisa odabere poziciju na kojoj je karta licem prema dolje i okrene je licem prema gore. U drugoj radnji odabere drugu takvu poziciju i tu kartu također okrene licem prema gore. Ako su slike na tim dvjema kartama jednake, karte ostaju licem prema gore. Inače se obje ponovno okreću licem prema dolje, a Vasilisa dobiva <em>promašaj</em>.</p>
<p>Vasilisa pobjeđuje kada su sve karte licem prema gore. Njezin je zadatak pobijediti uz što manje promašaja.</p>
<p>Vasilisa je dobro istrenirala pamćenje i smislila dobru strategiju, pa sada u svakoj partiji u prosjeku napravi približno $14.83$ promašaja. Da bi stvar bila zanimljivija, pozvala je sestru Sašu da igraju zajedno.</p>
<p>Poleđine svih karata su jednake, ali izgledaju drugačije kada se karta zakrene za $180$ stupnjeva bez okretanja licem prema gore. Saša i Vasilisa sada igraju ovako. Najprije Saša promiješa karte i podijeli ih licem prema gore. Zatim ih okrene licem prema dolje, pri čemu svaku kartu može ili zakrenuti za $180$ stupnjeva ili je ne zakrenuti. Na kraju Vasilisa na početku vidi ne samo $50$ karata s jednakim poleđinama, nego za svaku kartu vidi i je li zakrenuta za $180$ stupnjeva.</p>
<p>Smisli način na koji se Saša i Vasilisa mogu dogovoriti kako se karte zakreću, tako da Vasilisa može pobijediti uz u prosjeku najviše $13.5$ promašaja.</p>
<h3>Protokol interakcije</h3>
<p>Ovo je interaktivni zadatak. Osim toga, u ovom će se zadatku tvoje rješenje na svakom testu pokrenuti dvaput.</p>
<p>Svaki redak ulaza završava znakom za kraj retka.</p>
<h3>Prvo pokretanje</h3>
<p>Tijekom prvog pokretanja rješenje igra za Sašu. Prvi redak sadrži riječ „<code>prepare</code>”. Drugi redak sadrži cijeli broj $t$, broj testnih primjera ($1 \le t \le 100$). Svaki od sljedećih $t$ redaka opisuje početne pozicije karata: $50$ velikih slova engleske abecede „<code>A</code>”–„<code>Y</code>” bez razmaka. Jednakim slikama odgovaraju jednaka slova. Svako se slovo u nizu pojavljuje točno dvaput. Zajamčeno je da su, osim u primjerima, svi nizovi u svakom testu odabrani unaprijed, slučajno i jednoliko.</p>
<p>Za svaki testni primjer ispiši redak s $50$ binarnih znamenki: na svakoj poziciji treba biti jedinica ako je karta zakrenuta za $180$ stupnjeva, a nula inače.</p>
<p>Tehnički je i ovo pokretanje interaktivno, ali se cijeli ulaz daje odjednom.</p>
<h3>Drugo pokretanje</h3>
<p>Tijekom drugog pokretanja rješenje igra za Vasilisu. Prvi redak sadrži riječ „<code>play</code>”. Drugi redak sadrži cijeli broj $t$, broj testnih primjera, jednak onome u prvom pokretanju.</p>
<p>Program žirija broji ukupan broj promašaja u svim testnim primjerima. Taj broj smije biti najviše $1350$: na primjer, ako je testnih primjera točno $100$ (a ne manje), to znači da jedan testni primjer smije imati u prosjeku najviše $13.5$ promašaja.</p>
<p>Svaki testni primjer počinje retkom koji sadrži $50$ binarnih znamenki – to je redak koji je rješenje ispisalo tijekom prvog pokretanja. Nakon toga rješenje mora interaktivno ispisivati radnje sve dok sve karte ne budu licem prema gore.</p>
<p>Da bi okrenulo kartu na poziciji $p$ (cijeli broj od $1$ do $50$), rješenje ispisuje redak koji sadrži broj $p$. Kao odgovor dobiva redak s dva znaka. Taj je redak „<code>##</code>” (dvije ljestve) ako je potez nevaljan: na primjer, pozicija $p$ je nevaljana, ili je karta na toj poziciji već licem prema gore, ili ovaj potez prekoračuje najveći dopušteni broj promašaja. U tom slučaju rješenje mora završiti s radom. Inače je prvi znak veliko slovo engleske abecede „<code>A</code>”–„<code>Y</code>” koje odgovara slici na poziciji $p$. Drugi znak može biti jedan od sljedećih:</p>
<ul>
<li>„<code>.</code>” (točka) ako je to prva radnja poteza;</li>
<li>„<code>-</code>” (minus) ako je to druga radnja poteza, a slike su različite;</li>
<li>„<code>+</code>” (plus) ako je to druga radnja poteza, slike su jednake, ali Vasilisa još nije pobijedila;</li>
<li>„<code>!</code>” (uskličnik) ako je to druga radnja poteza, slike su jednake i to je pobjednička radnja.</li>
</ul>
<p>Nakon odgovora s uskličnikom sljedeći redak ulaza pripada sljedećem testnom primjeru, ili interakcija završava ako više nema testnih primjera.</p>
<p>Ne zaboravi nakon ispisa svake radnje završiti redak i odmah isprazniti izlazni međuspremnik (flush): inače ćeš vjerojatno dobiti ishod „Idleness Limit Exceeded”.</p>
<p>Kada rješenje dobije redak „<code>##</code>”, može odmah završiti s radom, kako bi dobilo ishod „Wrong Answer”, a ne neki drugi.</p>
<h3>Primjeri</h3>
<p>Za svaki test ulaz drugog pokretanja ovisi o izlazu rješenja u prvom pokretanju.</p>
<p>U nastavku su prikazana dva pokretanja jednog rješenja na prvom testu. Prazni redci dodani su samo radi preglednosti: tijekom stvarnog pokretanja praznih redaka neće biti. Radi uštede prostora gotovo su svi potezi zamijenjeni s „<code>(...)</code>”.</p>
<p><strong>Prvo pokretanje – ulaz:</strong></p>
<pre style="overflow-x:auto">prepare&#10;2&#10;ABCDEFGHIJKLMNOPQRSTUVWXYABCDEFGHIJKLMNOPQRSTUVWXY&#10;AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQRRSSTTUUVVWWXXYY</pre>
<p><strong>Prvo pokretanje – izlaz:</strong></p>
<pre style="overflow-x:auto">00000000000000000000000001111111111111111111111111&#10;11010011001111111111111111111111111111111111111010</pre>
<p><strong>Drugo pokretanje – ulaz:</strong></p>
<pre style="overflow-x:auto">play&#10;2&#10;00000000000000000000000001111111111111111111111111&#10;&#10;A.&#10;&#10;E-&#10;&#10;A.&#10;&#10;A+&#10;(...)&#10;&#10;Y.&#10;&#10;Y!&#10;11010011001111111111111111111111111111111111111010&#10;&#10;E.&#10;&#10;E+&#10;(...)&#10;&#10;A.&#10;&#10;A!</pre>
<p><strong>Drugo pokretanje – izlaz:</strong></p>
<pre style="overflow-x:auto">&#10;&#10;&#10;&#10;1&#10;&#10;5&#10;&#10;26&#10;&#10;1&#10;&#10;(...)&#10;25&#10;&#10;50&#10;&#10;&#10;10&#10;&#10;9&#10;&#10;(...)&#10;1&#10;&#10;2&#10;</pre>
''',
    'hints': [
        r'''
<p>Jedino što Saša može poručiti Vasilisi je $50$ zakretanja, dakle niz od $50$ bitova. Koliko informacije nosi cijeli raspored parova, a koliko samo jedan par? I koliko uopće treba uštedjeti: bez savjeta je prosjek oko $14.83$, a traži se $13.5$.</p>
''',
        r'''
<p>Ako se zna koja je karta prva u paru (npr. najljevija još neiskorištena), za njezin par ima samo $49$ mogućnosti, za sljedeći par $47$, zatim $45$, … Koliko se takvih izbora može zapisati jednim brojem manjim od $2^{50}$? (Postoji i jednostavnija ideja: što Vasilisa dobiva ako je u svakom paru točno jedna karta zakrenuta?)</p>
''',
        r'''
<p>Zapiši izbore u mješovitoj bazi $49, 47, \ldots, 33$: umnožak je manji od $2^{50}$, pa $9$ parova stane u savjet i Vasilisa ih otvara bez promašaja. Preostalih $16$ parova odigraj običnom strategijom „otvaraj nepoznate karte i pamti sve viđeno” – izračunaj (ili simuliraj) koliko ona u prosjeku promašuje na $32$ karte.</p>
''',
    ],
    'tips': [
        r'''Kod zadataka u kojima jedan program ostavlja „savjet” drugome najprije prebroji bitove: koliko ih imaš i koliko ih košta ono što želiš poručiti. Niz izbora s $r_1, r_2, \ldots, r_m$ mogućnosti stane u savjet točno kad je $r_1 r_2 \cdots r_m \le 2^{\text{broj bitova}}$, a zapisuje se mješovitom bazom (isti trik kao faktorijelni brojevni sustav za permutacije).''',
        r'''Oba pokretanja ne dijele ništa osim savjeta, pa se moraju osloniti na isti kanonski poredak („najljevija još neiskorištena karta”). Tako se ne troše bitovi na ono što obje strane mogu same izračunati.''',
        r'''Kad se traži prosjek ispod praga, ne treba optimalna strategija: prije pisanja koda izračunaj očekivanje malim DP-om po stanjima ili ga procijeni simulacijom i provjeri koliko si daleko od praga. Velik razmak ($9.31$ prema $13.5$) znači da se tehničke sitnice smiju pojednostavniti.''',
        r'''U interaktivnim zadacima nakon svakog ispisa isprazni međuspremnik i odmah završi kad sudac javi pogrešku („<code>##</code>”); lokalno napiši vlastiti interaktor koji provodi točno protokol iz teksta.''',
    ],
    'solution': r'''
<p>Prema službenom rješenju (Ivan Kazmenko, SPb SU).</p>
<p><strong>Osnovna strategija (bez savjeta).</strong> Prije svakog poteza karte su: poznati parovi licem prema gore, poznati parovi licem prema dolje, poznate karte kojima ne znamo par i nepoznate karte. U svakom potezu: ako postoji poznati par licem prema dolje, otvori ga. Inače otvori nepoznatu kartu; ako joj znamo par, otvori par; inače otvori još jednu nepoznatu kartu – ili smo srećom pronašli novi par, ili sada znamo dvije karte više. Ta strategija ima $\approx 14.83$ promašaja po partiji, a želimo prosjek $13.50$. Do toga se može doći na više načina.</p>
<p><strong>Rješenje 1 (jednostavna ideja).</strong> U $13$ poteza možemo saznati $26$ karata. U pripremi u svakom od $25$ parova jednu kartu zakrenemo, a drugu ne. U igri prvih $13$ poteza (i $13$ promašaja) potrošimo da vidimo sve zakrenute karte. U sljedećim potezima otvaramo nezakrenutu kartu – već znamo gdje joj je par. Uz malu zakrpu dovoljno je $12$ promašaja umjesto $13$.</p>
<p><strong>Rješenje 2 (mehaničko).</strong> Savjet promatramo kao $50$ bitova informacije i u njih zapisujemo podatke koji omogućuju otvaranje parova, dok god imamo bitova. Na primjer: zapišemo redni broj para najljevije karte ($49$ mogućnosti); od preostalih $48$ karata uzmemo najljeviju i zapišemo redni broj njezina para ($47$ mogućnosti); i tako dalje. Tako možemo prenijeti informaciju za $9$ poteza:</p>
$$\begin{aligned} &49 \cdot 47 \cdot 45 \cdot 43 \cdot 41 \\ &\cdot\, 39 \cdot 37 \cdot 35 \cdot 33 \\ &= 304\,513\,870\,485\,825, \end{aligned}$$
<p>što je manje od $2^{50} = 1\,125\,899\,906\,842\,624$. Nakon toga igramo osnovnom strategijom, ali na preostale $16 \cdot 2 = 32$ karte. Broj promašaja je $\approx 9.31$; razmak do $13.5$ možemo iskoristiti da preskočimo tehničke sitnice.</p>
<p>Priloženi kod implementira rješenje 2.</p>
''',
    'detailed': r'''
<h3>1. Što se zapravo traži</h3>
<p>Program se pokreće dvaput i ta dva pokretanja ne dijele nikakvu memoriju. Prvo pokretanje („Saša”) vidi cijeli raspored i za svaku od $50$ karata bira hoće li je zakrenuti. Drugo pokretanje („Vasilisa”) vidi samo ta zakretanja, tj. niz od $50$ nula i jedinica, i zatim igra. Zakretanja su dakle <em>savjet</em> od točno $50$ bitova: postoji $2^{50}$ različitih savjeta i ništa se drugo ne može prenijeti.</p>
<p>Ukupan broj promašaja u najviše $100$ partija smije biti najviše $1350$. Rasporedi su slučajni, pa je dovoljno da je <em>očekivani</em> broj promašaja po partiji osjetno manji od $13.5$.</p>
<h3>2. Osnovna strategija i njezino očekivanje</h3>
<p>Vasilisa (program) pamti sve što je vidjela. Kartu zovemo <em>viđenom</em> ako joj znamo sliku, a <em>neviđenom</em> inače. Osnovna strategija u svakom potezu radi prvo od sljedećeg što je moguće:</p>
<ol>
<li>Ako znamo obje karte nekog para koji još leži licem prema dolje, otvorimo ih (siguran pogodak).</li>
<li>Inače otvorimo neviđenu kartu $x$. Ako smo njezinu sliku već vidjeli na nekoj karti $y$, drugom radnjom otvorimo $y$ (siguran pogodak).</li>
<li>Inače drugom radnjom otvorimo još jednu neviđenu kartu $z$. Ona postoji jer par karte $x$ još nismo vidjeli. Ako je $z$ slučajno par od $x$, imamo pogodak; inače je to promašaj, ali smo saznali dvije nove karte.</li>
</ol>
<p>Uoči da se promašaj događa samo u koraku 3 i da svaki promašaj otkrije dvije dotad neviđene karte.</p>
<p><strong>Očekivanje.</strong> Stanje igre (kad nema poznatog para koji čeka) opisuju dva broja: $u$ = broj neviđenih karata i $k$ = broj viđenih karata kojima par još nismo vidjeli. Među $u$ neviđenih karata točno je $k$ onih koje su par neke viđene karte, a ostalih $u-k$ čine $(u-k)/2$ potpuno neviđenih parova. Budući da je raspored jednoliko slučajan, neviđena karta koju otvaramo jednako je vjerojatno bilo koja od tih $u$ karata. Neka je $E(u,k)$ očekivani broj promašaja do kraja partije.</p>
<ul>
<li>S vjerojatnošću $\frac{k}{u}$ karta $x$ je par neke viđene karte: pogodak, novo stanje $(u-1, k-1)$.</li>
<li>Inače (vjerojatnost $\frac{u-k}{u}$) $x$ je nova slika i otvaramo $z$ među preostalih $u-1$ neviđenih:
  <ul>
  <li>$z$ je par od $x$ (jedna karta): pogodak, stanje $(u-2, k)$;</li>
  <li>$z$ je par neke otprije viđene karte ($k$ karata): promašaj; sada znamo cijeli taj par i otvaramo ga u sljedećem potezu bez promašaja, a $x$ postaje viđena karta bez para, pa je stanje $(u-2, k)$;</li>
  <li>$z$ je opet nova slika ($u-k-2$ karata): promašaj, stanje $(u-2, k+2)$.</li>
  </ul>
</li>
</ul>
<p>Odatle</p>
$$\begin{aligned} E(u,k) &= \frac{k}{u}\,E(u-1,k-1) \\ &+ \frac{u-k}{u\,(u-1)}\,S, \end{aligned}$$
<p>gdje je, uz kratice $A = E(u-2,k)$ i $B = E(u-2,k+2)$,</p>
$$\begin{aligned} S &= A + k\,(1+A) \\ &+ (u-k-2)\,(1+B), \end{aligned}$$
<p>a $E(u,k)=0$ kad je $u = k$ (sve preostale karte su parovi viđenih, pa više nema promašaja). Tablica ima samo oko $50 \cdot 50$ stanja. Za partiju s $n$ parova tražimo $E(2n, 0)$:</p>
<p>$E(4,0) = \frac23$, $E(6,0) = \frac43$, $E(20,0) \approx 5.62$, $E(32,0) \approx 9.3055$, $E(50,0) \approx 14.8298$.</p>
<p>Zadnja vrijednost je upravo $14.83$ iz teksta zadatka: bez savjeta smo za oko $1.33$ promašaja iznad praga. Vrijednost $E(32,0)$ trebat će nam u rješenju 2.</p>
<h3>3. Rješenje 1: u svakom paru zakreni točno jednu kartu</h3>
<p>Saša u svakom paru zakrene jednu kartu (npr. lijevu), a drugu ne. Tada je zakrenuto točno $25$ karata i na njima je svih $25$ slika, svaka jednom; isto vrijedi za nezakrenute karte.</p>
<p>Vasilisa u prvih $12$ poteza otvara po dvije zakrenute karte. Slike su im različite, pa je to $12$ promašaja, ali sada zna $24$ zakrenute karte. Zatim redom uzima nezakrenute karte: otvori nezakrenutu kartu i pogleda njezinu sliku. Njezin par je zakrenuta karta: ili je jedna od $24$ viđene (znamo gdje je), ili je to jedina preostala neviđena zakrenuta karta (jer nijedna viđena nema tu sliku). U oba slučaja drugom radnjom sigurno pogađamo. To je „zakrpa” iz službenog rješenja: umjesto da trinaestim potezom gledamo zadnju zakrenutu kartu, zaključimo je isključivanjem.</p>
<p>Ukupno je <em>uvijek točno $12$</em> promašaja, dakle najviše $1200 \le 1350$ na $100$ partija, bez ikakve ovisnosti o sreći. Rješenje je kratko, ali koristi savjet prilično rasipno.</p>
<h3>4. Rješenje 2: savjet kao broj u mješovitoj bazi</h3>
<p><strong>Koliko informacije imamo?</strong> Raspored parova je sparivanje $50$ pozicija, a takvih ima $49 \cdot 47 \cdot 45 \cdots 3 \cdot 1 \approx 5.8 \cdot 10^{31}$, što je puno više od $2^{50} \approx 1.1 \cdot 10^{15}$. Cijeli raspored dakle ne stane u savjet, ali stane njegov dio.</p>
<p><strong>Što zapisujemo.</strong> Držimo popis <em>slobodnih</em> pozicija, na početku $1, 2, \ldots, 50$ uzlazno. Ponavljamo:</p>
<ul>
<li>neka je $a$ najmanja slobodna pozicija, a $b$ pozicija njezina para; $b$ je jedna od ostalih slobodnih pozicija, kojih je $m-1$ ako je slobodnih $m$;</li>
<li>zapišemo znamenku $d$ = redni broj pozicije $b$ među ostalim slobodnim pozicijama, brojeći od nule ($0 \le d \le m-2$);</li>
<li>izbacimo $a$ i $b$ s popisa.</li>
</ul>
<p>Prva znamenka ima $49$ mogućih vrijednosti, druga $47$, treća $45$ i tako dalje. Poziciju $a$ ne treba zapisivati: obje strane znaju da je to najmanja slobodna pozicija. Upravo zato biramo najljeviju kartu – da smo zapisivali proizvoljan par, trošili bismo $\binom{50}{2} = 1225$ mogućnosti umjesto $49$.</p>
<p><strong>Mješovita baza.</strong> Niz znamenki $d_1, \ldots, d_j$ s bazama $r_1, \ldots, r_j$ (ovdje $r_i = 51 - 2i$) pakiramo u jedan broj Hornerovim postupkom: krenemo od $N = d_1$ i za $i = 2, \ldots, j$ redom radimo $N \leftarrow N \cdot r_i + d_i$. To je isto kao zapis broja u dekadskom sustavu, samo što svako mjesto ima svoju bazu. Vrijedi $0 \le N \lt r_1 r_2 \cdots r_j$ (indukcijom: ako je dosadašnja vrijednost najviše $P-1$, nova je najviše $(P-1) r + (r-1) = Pr - 1$), a znamenke se jednoznačno vraćaju od zadnje prema prvoj: $d_j = N \bmod r_j$, zatim $N \leftarrow \lfloor N / r_j \rfloor$, pa $d_{j-1} = N \bmod r_{j-1}$ i tako redom.</p>
<p><strong>Koliko parova stane?</strong> Treba biti $r_1 \cdots r_j \le 2^{50}$:</p>
$$\begin{aligned} &49 \cdot 47 \cdot 45 \cdot 43 \cdot 41 \\ &\cdot\, 39 \cdot 37 \cdot 35 \cdot 33 \\ &= 304\,513\,870\,485\,825 \\ &\lt 2^{50}, \end{aligned}$$
<p>dok bi s još jednim faktorom $31$ umnožak bio $\approx 9.4 \cdot 10^{15}$, što je više od $2^{50} = 1\,125\,899\,906\,842\,624$. Stane dakle točno $j = 9$ parova. Saša ispisuje $N$ kao binarni broj s točno $50$ znamenki (s vodećim nulama); svaki međurezultat je manji od $2^{50}$, pa je dovoljan 64-bitni cjelobrojni tip.</p>
<p><strong>Vasilisa.</strong> Pročita $50$ bitova, sastavi $N$, izvadi znamenke $d_9, d_8, \ldots, d_1$ i ponovi isti postupak s popisom slobodnih pozicija: u $i$-tom koraku otvori najmanju slobodnu poziciju $a$ i slobodnu poziciju $b$ s rednim brojem $d_i$ među ostalima, pa obje izbaci s popisa. Indukcijom po $i$ popis slobodnih pozicija kod Vasilise jednak je onome kod Saše (na početku su jednaki, a obje strane izbacuju iste dvije pozicije), pa je $b$ zaista par od $a$. Prvih $9$ poteza su dakle sigurni pogoci: $0$ promašaja i $18$ karata otvoreno.</p>
<p><strong>Ostatak partije.</strong> Preostaju $32$ karte, tj. $16$ parova, o kojima Vasilisa ne zna ništa, pa ih igra osnovnom strategijom iz odjeljka 2. Je li očekivanje i dalje $E(32,0)$? Jest: savjet ovisi samo o tome koje su pozicije činile prvih $9$ parova. Uz zadane te pozicije svako je sparivanje preostale $32$ pozicije jednako vjerojatno, jer je jednoliko slučajan bio cijeli raspored. Preostale karte su dakle jednoliko slučajna partija sa $16$ parova i očekivani broj promašaja je</p>
$$E(32, 0) \approx 9.31.$$
<h3>5. Zašto je to dovoljno sigurno</h3>
<p>Rješenje 2 nema jamstvo u najgorem slučaju, pa treba procijeniti vjerojatnost neuspjeha. U jednoj partiji svaki promašaj otkrije dvije neviđene karte od njih $32$, pa je promašaja najviše $16$. Partije su nezavisne, a očekivani zbroj u $100$ partija je $\approx 930.5$. Hoeffdingova nejednakost (zbroj $n$ nezavisnih veličina iz intervala duljine $c$ premašuje svoje očekivanje za barem $s$ s vjerojatnošću najviše $e^{-2s^2/(nc^2)}$) uz $n = 100$, $c = 16$, $s = 1350 - 930.5 = 419.5$ daje</p>
$$\begin{aligned} &P(\text{zbroj} \gt 1350) \\ &\quad\le e^{-2 \cdot 419.5^2 / (100 \cdot 16^2)} \\ &\quad\approx 10^{-6} \end{aligned}$$
<p>po testu. Za $t \lt 100$ zbroj je još manji, a granica je ista. U lokalnih $200$ testova s $t = 100$ najveći zbroj bio je $953$.</p>
<p>Od $2^{50}$ savjeta koristimo ih oko $3 \cdot 10^{14}$, tj. ostaje neiskorišteno manje od dva bita ($2^{50} / 304\,513\,870\,485\,825 \approx 3.7$). Njima bi se moglo još malo pomoći Vasilisi, ali to nije potrebno – to je onaj „razmak” koji službeno rješenje spominje.</p>
<h3>6. Implementacija i rubni slučajevi</h3>
<ul>
<li><strong>Način rada.</strong> Prva riječ ulaza („<code>prepare</code>” ili „<code>play</code>”) određuje koju ulogu program igra. U prvom pokretanju samo ispišemo $t$ redaka savjeta.</li>
<li><strong>Kodiranje.</strong> Popis slobodnih pozicija je običan niz; par najljevije karte nalazimo linearnim prolazom, a izbacivanje je $O(50)$. Najznačajniji bit broja $N$ ide na poziciju $1$.</li>
<li><strong>Stanje u igri.</strong> Za svaku poziciju pamtimo viđenu sliku i je li karta trajno otvorena; za svaku sliku pamtimo poziciju viđene karte bez poznatog para. Kad u koraku 3 promašimo, a $z$ je par otprije viđene karte, taj par spremamo kao „par koji čeka” i otvaramo ga na početku sljedećeg poteza. Takav par može biti najviše jedan odjednom jer ga odmah otvaramo.</li>
<li><strong>Postojanje karte $z$.</strong> U koraku 3 par karte $x$ nije viđen, a nije ni $x$ sama, pa postoji još barem jedna neviđena karta.</li>
<li><strong>Kraj partije.</strong> Brojimo neotvorene parove; nakon odgovora „<code>!</code>” partija je gotova i sljedeći redak je savjet sljedeće partije. Tijekom prvih $9$ poteza „<code>!</code>” se ne može pojaviti jer ostaje još $16$ parova.</li>
<li><strong>Odgovor „<code>##</code>”.</strong> Ako ga dobijemo (ili ulaz završi), program odmah završava.</li>
<li><strong>Ispis.</strong> Nakon svake radnje ispisujemo kraj retka i praznimo međuspremnik.</li>
</ul>
<h3>7. Složenost</h3>
<p>Kodiranje i dekodiranje jedne partije su $O(9 \cdot 50)$ operacija, a igra najviše $25 + 16 = 41$ potez, svaki uz $O(50)$ traženja neviđene karte. Ukupno za $t \le 100$ partija nekoliko stotina tisuća operacija i najviše $8200$ redaka interakcije – zanemarivo u odnosu na ograničenja.</p>
''',
    'verified': r'''Zadatak je interaktivan i pokreće se dvaput. <code>stress.py</code> provjerava prvo pokretanje: uzorak 1/1 (checker <code>check.py</code> dekodira svaki savjet i provjerava da daje $9$ pravih parova), $300$ slučajnih malih testova protiv neovisne implementacije u Pythonu (<code>brute.py</code>, izlaz mora biti jednak) i $3$ velika testa s $t = 100$ (najviše $0.03$ s). Oba pokretanja zajedno provjerava <code>run_interactive.py</code> s lokalnim interaktorom <code>interactor.py</code>, koji preko cijevi provodi točno protokol iz teksta (odgovori <code>.</code>, <code>-</code>, <code>+</code>, <code>!</code>, <code>##</code> za nevaljan potez ili više od $1350$ promašaja): službeni primjer i posebni rasporedi ($8, 0, 8, 8, 0$ promašaja), zatim $200$ testova s $t = 100$ slučajnih rasporeda – svi prolaze, najveći zbroj $953$ od dopuštenih $1350$, najviše $13$ promašaja u jednoj partiji, prosjek $9.313$ (točno očekivanje iz DP-a: $9.3055$ s $9$ zapisanih parova, $14.8298$ bez savjeta), oba pokretanja zajedno ispod $1$ s po testu; na $20$ tih testova <code>brute.py</code> odigran kroz isti interaktor daje jednak broj promašaja u svakoj partiji.''',
}
