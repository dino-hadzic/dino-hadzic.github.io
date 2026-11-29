# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 3: Binjiang, zadatak C (Clique Challenge)."""

PROBLEM = {
    'letter': 'C', 'title': 'Clique Challenge', 'title_hr': 'Izazov s klikama', 'slug': 'C_clique_challenge',
    'tl': '1 s', 'ml': '512 MiB',
    'statement': r'''
<p><em>Klika</em> grafa $G$ je skup $X$ vrhova grafa $G$ sa svojstvom da su svaka dva različita vrha iz $X$ susjedna u $G$. Zadan je neusmjeren graf $G$ s $n$ vrhova i $m$ bridova. Odredi broj različitih nepraznih klika grafa $G$.</p>
<h3>Ulaz</h3>
<p>Prvi redak ulaza sadrži dva cijela broja $n$ i $m$ ($1 \le n, m \le 1\,000$), broj vrhova i broj bridova.</p>
<p>Svaki od sljedećih $m$ redaka sadrži dva cijela broja $u_i$ i $v_i$ ($1 \le u_i, v_i \le n$, $u_i \ne v_i$), koji opisuju neusmjeren brid između $u_i$-tog i $v_i$-tog vrha.</p>
<p>Zajamčeno je da između svakog para različitih vrhova postoji najviše jedan brid.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s jednim cijelim brojem, brojem klika. Budući da odgovor može biti iznimno velik, ispiši ga modulo $(10^9 + 7)$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>3 2
1 2
2 3</pre>
<p>Izlaz 1:</p>
<pre>5</pre>
<p>Ulaz 2:</p>
<pre>3 3
1 2
1 3
2 3</pre>
<p>Izlaz 2:</p>
<pre>7</pre>
<h3>Napomena</h3>
<p>U prvom primjeru klike su $\{1\}$, $\{2\}$, $\{3\}$, $\{1, 2\}$ i $\{2, 3\}$.</p>
<p>U drugom primjeru klike su $\{1\}$, $\{2\}$, $\{3\}$, $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ i $\{1, 2, 3\}$.</p>
''',
    'hints': [
        r'''
<p>Graf ima samo $1000$ bridova. Koliko najviše vrhova može imati klika u takvom grafu? Svaku kliku želimo prebrojati točno jednom – primjerice kod njezina „prvog” vrha u nekom poretku vrhova. Koji vrhovi tada uopće mogu biti ostatak klike?</p>
''',
        r'''
<p>Ako je $x$ prvi vrh klike, ostatak klike leži među susjedima od $x$ koji su u poretku iza njega. Možeš li poredak odabrati tako da svaki vrh ima malo takvih „desnih” susjeda? Probaj poredati vrhove po stupnju i pokaži da tada svaki vrh ima najviše $\sqrt{2m} \approx 44$ desnih susjeda.</p>
''',
        r'''
<p>Ostaje prebrojati klike u grafu s $k \le 44$ vrhova. $2^{44}$ je previše, ali $2^{22}$ nije: podijeli vrhove na dvije polovice. Klika je unija klike iz lijeve i klike iz desne polovice, pri čemu desni dio mora ležati među zajedničkim susjedima lijevog dijela. Što treba unaprijed izračunati za svaki podskup desne polovice?</p>
''',
    ],
    'tips': [
        r'''Usmjeravanje bridova od vrha manjeg stupnja prema vrhu većeg stupnja daje izlazni stupanj najviše $\sqrt{2m}$. Isti trik rješava brojanje trokuta i četverokuta u $O(m\sqrt{m})$ te općenito nabrajanje malih podgrafova.''',
        r'''„Svaki objekt prebroji kod njegova najmanjeg elementa” – standardan način da se brojanje podskupova razbije na mnogo malih, međusobno neovisnih potproblema bez dvostrukog brojanja.''',
        r'''Meet in the middle za klike/nezavisne skupove: za jednu polovicu izračunaj tablicu „broj klika unutar maske” rekurzijom po najnižem bitu, $f(T) = f(T \setminus v) + f((T \setminus v) \cap N(v))$, u $O(2^{k/2})$ bez dodatnog faktora $k$; drugu polovicu samo nabroji.''',
        r'''Kad je zbroj veličina potproblema ograničen ($\sum k_x \le m$), a cijena eksponencijalna u veličini, najgori je slučaj malo potproblema najveće veličine – ukupna cijena je (broj takvih) $\times$ (cijena najvećeg), a ne $n \times$ (cijena najvećeg).''',
    ],
    'solution': r'''
<p>Prema službenom rješenju (Claris, quailty, tangjz). Za svaki vrh $x$ brojimo klike u kojima je $x$ vrh s najmanjom oznakom; ostali vrhovi klike tada mogu biti samo susjedi od $x$ s oznakom većom od $x$.</p>
<p>Ako vrhove preimenujemo tako da budu poredani uzlazno po stupnju, svaki vrh ima najviše $\sqrt{2m}$ bridova „udesno”: kad bi neki vrh imao stupanj veći od $\sqrt{2m}$ i više od $\sqrt{2m}$ desnih susjeda, svi bi ti susjedi također imali stupanj veći od $\sqrt{2m}$, pa bi zbroj stupnjeva bio veći od $2m$ – kontradikcija.</p>
<p>Time je broj desnih susjeda (izlazni stupanj $out_x$) svakog vrha malen. Broj klika grafa jednak je broju nezavisnih skupova komplementa, a tehnikom <em>meet in the middle</em> broj nezavisnih skupova (odnosno klika) grafa s $out_x$ vrhova računa se u $O(2^{out_x/2})$.</p>
<p>Zbroj svih izlaznih stupnjeva je $m$, pa u najgorem slučaju imamo $\frac{m}{\sqrt{2m}} = O(\sqrt{m})$ vrhova izlaznog stupnja $\sqrt{2m}$. Ukupna složenost:</p>
$$O\!\left(\sqrt{m}\cdot 2^{\sqrt{2m}/2}\right) = O\!\left(\sqrt{m}\cdot 1.414^{\sqrt{2m}}\right).$$
''',
    'detailed': r'''
<h3>1. Što brojimo i zašto je to teško</h3>
<p><em>Klika</em> je skup vrhova u kojem su svaka dva spojena bridom. Jedan vrh je klika, dva susjedna vrha su klika, trokut je klika itd. Brojanje klika u općem grafu je težak problem (nema polinomnog algoritma), pa moramo iskoristiti to što je graf malen: $m \le 1000$.</p>
<p>Prvo opažanje: klika s $k$ vrhova ima $\binom{k}{2}$ bridova, pa iz $\binom{k}{2} \le 1000$ slijedi $k \le 45$ ($\binom{45}{2} = 990$, $\binom{46}{2} = 1035$). No klika može biti <em>jako mnogo</em>: potpun graf na $45$ vrhova ima $2^{45} - 1$ nepraznih klika (svaki neprazan podskup). Zato klike ne možemo nabrajati jednu po jednu – trebamo ih <em>brojati</em>, i zato se odgovor traži modulo $10^9+7$.</p>

<h3>2. Svaku kliku brojimo kod njezina prvog vrha</h3>
<p>Fiksirajmo bilo koji poredak vrhova (permutaciju) i reći ćemo da je vrh $y$ <em>desno</em> od $x$ ako dolazi kasnije u poretku. Svaka neprazna klika $K$ ima jedinstven <em>prvi</em> vrh $x$ (onaj koji je u poretku najranije). Svi ostali vrhovi iz $K$ su susjedi od $x$ (jer je $K$ klika) i nalaze se desno od $x$ (jer je $x$ prvi). Označimo</p>
$$R(x) = \{\, y : y \text{ je susjed od } x \text{ i } y \text{ je desno od } x \,\}.$$
<p>Dakle $K \setminus \{x\} \subseteq R(x)$ i $K \setminus \{x\}$ je (možda prazna) klika. Obratno, za svaku kliku $C \subseteq R(x)$, uključujući praznu, skup $C \cup \{x\}$ je klika kojoj je $x$ prvi vrh: $x$ je susjedan svima iz $C$, a svi su desno od njega. To je bijekcija, pa vrijedi</p>
$$\text{odgovor} = \sum_{x} c\big(R(x)\big),$$
<p>gdje je $c(S)$ broj klika (računajući i praznu) u podgrafu induciranom skupom $S$. Svaka klika je prebrojana točno jednom jer ima točno jedan prvi vrh. Formula vrijedi za <em>svaki</em> poredak; poredak ćemo izabrati tako da skupovi $R(x)$ budu mali.</p>

<h3>3. Poredak po stupnju: $|R(x)| \le \sqrt{2m}$</h3>
<p><em>Stupanj</em> $\deg(v)$ je broj bridova iz vrha $v$. Poredajmo vrhove uzlazno po stupnju (izjednačenja razriješimo po oznaci, bilo kako, ali dosljedno).</p>
<p><strong>Tvrdnja.</strong> U tom poretku za svaki vrh $x$ vrijedi $|R(x)| \le \sqrt{2m}$.</p>
<p><em>Dokaz.</em> Neka je $k = |R(x)|$. S jedne strane, $R(x)$ su susjedi od $x$, pa je $\deg(x) \ge k$. S druge strane, svaki $y \in R(x)$ je desno od $x$, pa je $\deg(y) \ge \deg(x) \ge k$. Imamo dakle $k$ različitih vrhova od kojih svaki ima stupanj barem $k$, pa je zbroj njihovih stupnjeva barem $k^2$. Zbroj stupnjeva <em>svih</em> vrhova je točno $2m$ (svaki brid pridonosi po $1$ na oba svoja kraja). Zato je $k^2 \le 2m$, tj. $k \le \sqrt{2m}$. $\square$</p>
<p>Za $m \le 1000$ to daje $|R(x)| \le \lfloor\sqrt{2000}\rfloor = 44$. Usporedbe radi, u poretku po oznakama zvijezda sa središtem u vrhu $1$ dala bi $|R(1)| = n - 1$.</p>
<p>Još jedna korisna činjenica: svaki brid $\{u, v\}$ pripada točno jednom od skupova $R$ (onome kraju koji je lijevo), pa je</p>
$$\sum_x |R(x)| = m.$$

<h3>4. Brojanje klika u malom grafu: meet in the middle</h3>
<p>Preostaje za graf $H$ s $k \le 44$ vrhova (podgraf induciran s $R(x)$) izračunati $c(H)$, broj klika uključujući praznu. Provjera svih $2^{44} \approx 1.8\cdot10^{13}$ podskupova je prespora. <em>Meet in the middle</em> („susret u sredini”) je tehnika u kojoj problem veličine $k$ podijelimo na dvije polovice veličine $k/2$, svaku obradimo potpunim pretraživanjem ($2^{k/2}$ umjesto $2^k$), a zatim rezultate polovica pametno spojimo.</p>
<p>Podijelimo vrhove od $H$ na $A$ (prvih $\lfloor k/2\rfloor$) i $B$ (ostalih $\lceil k/2\rceil \le 22$). Svaki skup vrhova $K$ jednoznačno se rastavlja na $S = K \cap A$ i $T = K \cap B$. Skup $K$ je klika točno kad vrijedi sve troje:</p>
<ul>
<li>$S$ je klika (svi parovi unutar $A$),</li>
<li>$T$ je klika (svi parovi unutar $B$),</li>
<li>svaki vrh iz $T$ susjedan je svakom vrhu iz $S$ (parovi između $A$ i $B$).</li>
</ul>
<p>Treći uvjet kaže da je $T \subseteq Z(S)$, gdje je $Z(S)$ skup vrhova iz $B$ koji su susjedni <em>svim</em> vrhovima iz $S$ (zajednički susjedi; $Z(\emptyset) = B$). Zato je</p>
$$c(H) = \sum_{\substack{S \subseteq A \\ S \text{ klika}}} f\big(Z(S)\big),$$
<p>gdje je $f(M)$ za $M \subseteq B$ broj klika (s praznom) sadržanih u $M$. Trebaju nam dakle dvije tablice indeksirane bitmaskama (podskup predstavljamo cijelim brojem čiji $i$-ti bit govori je li $i$-ti vrh u skupu).</p>
<p><strong>Tablica $f$ za sve $M \subseteq B$.</strong> Neka je $v$ vrh iz $M$ s najmanjim indeksom (najniži postavljeni bit) i $M' = M \setminus \{v\}$. Klike unutar $M$ dijelimo na one koje ne sadrže $v$ (to su točno klike unutar $M'$) i one koje sadrže $v$ (ostatak je klika unutar $M' \cap N(v)$, gdje je $N(v)$ skup susjeda od $v$; i obratno, svaka klika unutar $M' \cap N(v)$ s dodanim $v$ ostaje klika). Stoga</p>
$$f(\emptyset) = 1, \qquad f(M) = f(M') + f\big(M' \cap N(v)\big).$$
<p>Obje maske na desnoj strani su brojčano manje od $M$, pa tablicu punimo redom $M = 1, 2, \ldots, 2^{|B|} - 1$ u $O(1)$ po maski. Vrijednosti su najviše $2^{22}$, pa stanu u 32-bitni broj i ne treba modulo.</p>
<p><strong>Tablica $Z$ i provjera „$S$ je klika” za sve $S \subseteq A$.</strong> Opet neka je $v$ najniži vrh iz $S$ i $S' = S \setminus \{v\}$. Tada je $S$ klika točno kad je $S'$ klika i $S' \subseteq N(v)$, te vrijedi $Z(S) = Z(S') \cap N_B(v)$, gdje je $N_B(v)$ skup susjeda od $v$ u $B$. Ako $S$ nije klika, u tablicu upišemo posebnu oznaku (u kodu <code>NIJE_KLIKA</code>); svaki nadskup koji se na njega oslanja tada također nije klika. Opet $O(1)$ po maski.</p>
<p>Ukupno $c(H)$ računamo u $O(2^{\lfloor k/2\rfloor} + 2^{\lceil k/2\rceil})$ vremena i memorije, uz $O(k^2)$ za izgradnju maski susjedstva. Zbroj može doseći $2^{44}$, pa ga držimo u 64-bitnom broju i tek na kraju svodimo modulo $10^9+7$.</p>
<p><em>Veza sa službenim tekstom.</em> Službeno rješenje govori o nezavisnim skupovima komplementa: skup je klika u $H$ točno kad je <em>nezavisan skup</em> (nikoja dva vrha nisu susjedna) u komplementu $\overline{H}$, grafu koji ima brid točno ondje gdje ga $H$ nema. To je isti račun zapisan drugim riječima; ovdje ostajemo pri klikama da ne moramo graditi komplement.</p>

<h3>5. Algoritam</h3>
<ol>
<li>Učitaj graf; spremi matricu susjedstva ($n \le 1000$, milijun bajtova) i liste susjeda.</li>
<li>Poredaj vrhove po paru (stupanj, oznaka) i za svaki $x$ odredi $R(x)$.</li>
<li>Za svaki $x$: podijeli $R(x)$ na $A$ i $B$, izgradi maske susjedstva, ispuni tablice $f$ i $Z$ te pribroji $\sum_{S} f(Z(S))$ odgovoru.</li>
<li>Ispiši odgovor modulo $10^9+7$.</li>
</ol>
<p><strong>Primjer.</strong> Prvi primjer: put $1 - 2 - 3$. Stupnjevi su $1, 2, 1$, poredak je $1, 3, 2$. $R(1) = \{2\}$, $R(3) = \{2\}$, $R(2) = \emptyset$. Vrijedi $c(\{2\}) = 2$ (prazna klika i $\{2\}$), $c(\emptyset) = 1$, pa je odgovor $2 + 2 + 1 = 5$: klike $\{1\}, \{1,2\}$ pripadaju vrhu $1$, klike $\{3\}, \{2,3\}$ vrhu $3$, a $\{2\}$ vrhu $2$.</p>

<h3>6. Složenost</h3>
<p>Neka je $k_x = |R(x)|$. Posao za vrh $x$ je $O(2^{\lceil k_x/2 \rceil} + k_x^2)$. Znamo $k_x \le \sqrt{2m}$ i $\sum_x k_x = m$. Funkcija $2^{k/2}$ je konveksna, pa je zbroj $\sum_x 2^{k_x/2}$ uz ta ograničenja najveći kad je što više vrijednosti $k_x$ na gornjoj granici: najviše $m / \sqrt{2m} = \sqrt{m/2}$ vrhova može imati $k_x = \sqrt{2m}$. Preciznije, iz $2^{k/2} - 1 \le \frac{k}{L}\,(2^{L/2} - 1)$ za $0 \le k \le L = \sqrt{2m}$ (konveksna funkcija je ispod tetive) slijedi</p>
$$\sum_x 2^{k_x/2} \le n + \frac{m}{\sqrt{2m}}\cdot 2^{\sqrt{2m}/2}.$$
<p>Ukupno je vrijeme</p>
$$O\!\left(n^2 + \sqrt{m}\cdot 2^{\sqrt{2m}/2}\right),$$
<p>gdje je $n^2$ cijena matrice susjedstva. Za $m = 1000$ drugi je član približno $22 \cdot 2^{22} \approx 10^8$ jednostavnih operacija nad nizovima; u praksi je i manje jer potpun graf $K_{45}$ ima vrijednosti $k_x = 44, 43, \ldots, 0$, a ne $22$ puta po $44$. Memorija: dvije tablice po $2^{22}$ 32-bitnih brojeva (oko $32$ MiB) koje se koriste iznova za svaki vrh.</p>

<h3>7. Rubni slučajevi i zamke</h3>
<ul>
<li><strong>Poredak mora biti strog.</strong> Vrhove jednakog stupnja treba razriješiti dosljedno (npr. po oznaci); inače bi brid između dvaju vrhova istog stupnja mogao biti pribrojen objema stranama ili nijednoj.</li>
<li><strong>Prazna klika.</strong> $c(R(x))$ uključuje praznu kliku – ona odgovara kliki $\{x\}$. Ukupan zbroj zato već broji točno neprazne klike i ništa se ne oduzima.</li>
<li><strong>Izolirani vrhovi i $R(x) = \emptyset$.</strong> Tada su obje polovice prazne, tablice imaju po jedan element i doprinos je $1$.</li>
<li><strong>Neparan $k$.</strong> Polovice su veličina $\lfloor k/2 \rfloor$ i $\lceil k/2 \rceil$; tablice dimenzioniramo prema $\lceil k_{\max}/2 \rceil$.</li>
<li><strong>Preljev.</strong> Zbroj za jedan vrh može biti $2^{44}$ – treba 64-bitni tip; modulo se primjenjuje tek pri pribrajanju odgovoru.</li>
<li><strong>Faktor $k$ u tablicama.</strong> Računanje $f$ zbrajanjem po podskupovima („SOS DP”) koštalo bi $O(k\,2^{k/2})$; rekurzija po najnižem bitu daje isto u $O(2^{k/2})$, što je uz ograničenje od $1$ s primjetna razlika.</li>
</ul>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($n \le 16$: slučajni, gusti, potpuni grafovi i unije klika) protiv brute forcea koji provjerava svaki podskup vrhova; dodatno 60 srednjih testova ($20 \le n \le 45$, uključujući potpune grafove $K_n$ s poznatim odgovorom $2^n - 1$) protiv rekurzivnog brojanja klika; 8 velikih testova s $m = 1000$ ($K_{45}$ s dodatnim bridovima, gotovo potpun graf na $46$ vrhova, potpun multipartitan graf, rijedak slučajan graf; najviše $0.06$ s uz ograničenje $1$ s).''',
}
