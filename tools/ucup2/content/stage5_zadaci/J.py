# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 5: Northern – J: Sets May Be Good."""

PROBLEM = {
    'letter': 'J',
    'title': 'Sets May Be Good',
    'title_hr': 'Skupovi mogu biti dobri',
    'slug': 'J_sets_may_be_good',
    'tl': '5 s',
    'ml': '1024 MiB',
    'statement': r'''
<p>Promatramo neusmjereni graf $G$ s $n$ vrhova. Podskup njegovih vrhova je <em>dobar</em> ako je ukupan broj bridova među njima (bridova čija su oba kraja u tom podskupu) paran. Koliko ima dobrih skupova? Budući da taj broj može biti velik, ispiši ga modulo prostog broja $998\,244\,353$.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalaze se dva cijela broja $n$ i $m$ ($1 \le n \le 1000$, $0 \le m \le \frac{n(n-1)}{2}$): broj vrhova i broj bridova grafa.</p>
<p>U svakom od sljedećih $m$ redaka nalaze se dva broja $u$ i $v$ ($1 \le u, v \le n$): vrhovi koje spaja brid.</p>
<p>Zajamčeno je da graf ne sadrži petlje ni višestruke bridove.</p>
<h3>Izlaz</h3>
<p>Ispiši broj dobrih skupova modulo $998\,244\,353$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>5 5
1 2
2 3
3 4
4 5
1 5</pre>
<p>Izlaz 1:</p>
<pre>16</pre>
<p>Ulaz 2:</p>
<pre>3 0</pre>
<p>Izlaz 2:</p>
<pre>8</pre>
<p>Ulaz 3:</p>
<pre>2 1
1 2</pre>
<p>Izlaz 3:</p>
<pre>3</pre>
<h3>Napomena</h3>
<p>U drugom primjeru svi su skupovi dobri. U trećem primjeru jedini skup koji nije dobar je $\{1, 2\}$.</p>
''',
    'hints': [
        r'''
<p>Opiši podskup vrhova bitovima $x_1, \dots, x_n \in \{0, 1\}$. Brid $(u, v)$ je unutar skupa točno kad je $x_u x_v = 1$. Što onda znači „paran broj bridova” ako računaš modulo $2$? Kakav objekt dobivaš kad zbrojiš $x_u x_v$ po svim bridovima?</p>
''',
        r'''
<p>Dobio si kvadratni polinom $P$ nad poljem $\mathbb{F}_2$ i brojiš njegove nultočke. Izdvoji jednu varijablu: $P = x_1 \cdot L + Q$, gdje $L$ i $Q$ ne sadrže $x_1$, a $L$ je linearan. Što se događa s vrijednošću $P$ kad promijeniš samo $x_1$, posebno za $L = 1$ i posebno za $L = 0$?</p>
''',
        r'''
<p>Za $L = 1$ točno je pola pridruživanja dobro – tu ne treba ništa računati. Ostaje sustav $L = 0$, $Q = 0$. Jednadžba $L = 0$ je linearna: iz nje izrazi jednu varijablu pomoću ostalih i uvrsti je u $Q$. Kakav je polinom koji dobiješ i koliko varijabli ima? (Pripazi: pojavit će se linearni članovi i konstanta, pa zadatak odmah rješavaj za općenit polinom stupnja najviše $2$.)</p>
''',
    ],
    'tips': [
        r'''<strong>Parnost = aritmetika u $\mathbb{F}_2$.</strong> Kad se u zadatku pita je li neka količina parna, zapiši je kao polinom u bitovima $x_i$ modulo $2$. „Broj bridova unutar skupa” postaje kvadratna forma $\sum x_u x_v$, a nad nju se može primijeniti linearna algebra (eliminacija, zamjena varijabli) umjesto kombinatorike.''',
        r'''<strong>Trik s uparivanjem.</strong> Ako promjena jedne varijable uvijek mijenja vrijednost funkcije, pridruživanja se uparuju i točno pola ih daje $0$. To je razlog zašto kvadratni polinom nad $\mathbb{F}_2$ ima $2^{n-1}$ ili $2^{n-1} \pm 2^{n-1-h}$ nultočaka – korisno i kao brza provjera rezultata.''',
        r'''<strong>Poopći zadatak da bi rekurzija bila zatvorena.</strong> Polazni polinom ima samo članove $x_u x_v$, ali nakon supstitucije nastaju linearni članovi i konstanta. Umjesto da se s njima boriš, od početka rješavaj zadatak za proizvoljan polinom stupnja $\le 2$.''',
        r'''<strong><code>bitset</code> za retke matrice nad $\mathbb{F}_2$.</strong> Zbrajanje redaka je XOR, pa <code>std::bitset</code> daje ubrzanje od $64$ puta; s <code>_Find_first</code>/<code>_Find_next</code> prolaziš samo po jedinicama.''',
    ],
    'solution': r'''
<p>Skupu vrhova pridružimo bitove $x_1, \dots, x_n$. Broj bridova unutar skupa modulo $2$ jednak je vrijednosti kvadratnog polinoma $P(x_1, \dots, x_n) = \sum_{(u,v) \in E} x_u x_v$ nad $\mathbb{F}_2$, pa treba izbrojiti rješenja jednadžbe $P = 0$. Možemo pretpostaviti da $P$ ne sadrži članove $x_i^2$, jer je $x_i^2 = x_i$.</p>
<p>Uzmimo jednu varijablu, $x_1$. Ako nema monoma koji je sadrže, ona ne utječe na polinom. Inače je $P = x_1 \cdot L(x_2, \dots, x_n) + Q(x_2, \dots, x_n)$, gdje je $L$ linearan.</p>
<p>Sva pridruživanja varijabli podijelimo na dva slučaja: $L = 0$ i $L = 1$. U drugom slučaju jednako je mnogo pridruživanja s $P = 0$ i s $P = 1$, jer se promjenom $x_1$ mijenja i $P$. Time je zadatak sveden na sljedeći: koliko rješenja ima sustav $P = 0$, $L = 0$?</p>
<p>No možemo napraviti zamjenu varijabli u kojoj je $L$ nova varijabla (tj. iz $L = 0$ izraziti jednu varijablu pomoću ostalih i uvrstiti je). Tako smo zadatak sveli na isti zadatak s manjim brojem varijabli, i postupak nastavljamo dalje.</p>
<p>Složenost je $O(n^3)$ (s bitsetovima $O(n^3 / 64)$).</p>
''',
    'detailed': r'''
<h3>1. Od grafa do polinoma</h3>
<p>Podskup vrhova $S$ opišemo vektorom bitova $x = (x_1, \dots, x_n)$: $x_i = 1$ ako je vrh $i$ u $S$, inače $x_i = 0$. Brid $(u, v)$ ima oba kraja u $S$ točno kad je $x_u = x_v = 1$, tj. kad je umnožak $x_u x_v$ jednak $1$. Broj bridova unutar $S$ je zato $\sum_{(u,v) \in E} x_u x_v$, a zanima nas samo njegova parnost.</p>
<p>Parnost se prirodno računa u polju $\mathbb{F}_2$: to je skup $\{0, 1\}$ u kojem zbrajamo i množimo modulo $2$ (zbrajanje je XOR, množenje je AND; vrijedi $1 + 1 = 0$, pa je oduzimanje isto što i zbrajanje). Definiramo polinom nad $\mathbb{F}_2$</p>
$$P(x_1, \dots, x_n) = \sum_{(u,v) \in E} x_u x_v .$$
<p>Skup $S$ je dobar ako i samo ako je $P(x) = 0$. Zadatak dakle glasi: <strong>koliko od $2^n$ vektora $x \in \{0,1\}^n$ zadovoljava $P(x) = 0$?</strong></p>
<h3>2. Općenitiji zadatak</h3>
<p>Tijekom rješavanja polinom će se mijenjati i u njemu će se pojaviti i linearni članovi i konstanta. Zato odmah rješavamo općenitiji zadatak: zadan je polinom stupnja najviše $2$</p>
$$\begin{aligned} P(x) = {} & \sum_{i \lt j} a_{ij}\, x_i x_j \\ & + \sum_i b_i x_i + c \end{aligned}$$
<p>s koeficijentima $a_{ij}, b_i, c \in \{0, 1\}$ i brojimo njegove nultočke. Članovi oblika $x_i^2$ nam ne trebaju: za $x_i \in \{0, 1\}$ vrijedi $x_i^2 = x_i$, pa se svaki takav član može prepisati kao linearni član $x_i$. Na početku je $a_{uv} = 1$ za bridove, a svi $b_i$ i $c$ su $0$.</p>
<p>Umjesto broja nultočaka zgodnije je pratiti <em>razliku</em></p>
$$\begin{aligned} D(P) &= \#\{x : P(x) = 0\} \\ &\quad - \#\{x : P(x) = 1\} \\ &= \sum_{x} (-1)^{P(x)} . \end{aligned}$$
<p>Ako polinom ima $k$ varijabli, onda je zbroj ta dva broja $2^k$, pa je broj nultočaka $\frac{2^k + D(P)}{2}$. Traženi odgovor je $\frac{2^n + D(P)}{2}$ za polazni polinom.</p>
<h3>3. Izdvajanje jedne varijable</h3>
<p>Odaberimo bilo koju varijablu, recimo $x_1$, i skupimo sve monome koji je sadrže. Svaki takav monom je $x_1 x_j$ ili $x_1$, pa $x_1$ možemo izlučiti:</p>
$$\begin{aligned} P &= x_1 \cdot L + Q, \\ L &= \sum_{j \ne 1} a_{1j}\, x_j + b_1 , \end{aligned}$$
<p>gdje je $Q$ zbroj svih preostalih monoma. Ni $L$ ni $Q$ ne sadrže $x_1$; $L$ je stupnja najviše $1$ (linearan izraz s mogućom konstantom $b_1$), a $Q$ stupnja najviše $2$. U jeziku grafa: $L$ je zbroj varijabli susjeda vrha $1$.</p>
<p>Razlikujemo tri slučaja.</p>
<p><strong>Slučaj A: $L$ je konstanta $0$</strong> (vrh $1$ nema susjeda i $b_1 = 0$). Tada je $P = Q$ i $x_1$ se uopće ne pojavljuje. Svako pridruživanje ostalih varijabli možemo dopuniti s $x_1 = 0$ ili $x_1 = 1$ bez promjene vrijednosti, pa je $D(P) = 2 \cdot D(Q)$, a $Q$ ima jednu varijablu manje.</p>
<p><strong>Slučaj B: $L$ je konstanta $1$</strong> (nema susjeda, ali $b_1 = 1$). Tada je $P = x_1 + Q$. Fiksirajmo ostale varijable: $Q$ je tada fiksan broj, a $P$ poprima vrijednost $Q$ za $x_1 = 0$ i $Q + 1$ za $x_1 = 1$ – jednom $0$, jednom $1$. Pridruživanja se dakle uparuju u parove od kojih točno jedno daje $0$, pa je $D(P) = 0$ i odgovor je točno polovica svih pridruživanja. Postupak tu staje.</p>
<p><strong>Slučaj C: $L$ nije konstanta</strong> (vrh $1$ ima barem jednog susjeda). Pridruživanja ostalih varijabli $(x_2, \dots)$ podijelimo prema vrijednosti $L$:</p>
<ul>
<li>Ako je $L = 1$, onda je $P = x_1 + Q$ i vrijedi isti argument uparivanja kao u slučaju B: od dva izbora za $x_1$ točno jedan daje $P = 0$. Ta pridruživanja razlici $D(P)$ doprinose ukupno $0$.</li>
<li>Ako je $L = 0$, onda je $P = Q$ bez obzira na $x_1$, pa svako takvo pridruživanje ostalih varijabli brojimo dvaput (za $x_1 = 0$ i $x_1 = 1$).</li>
</ul>
<p>Zato je</p>
$$D(P) = 2 \cdot \sum_{\substack{(x_2, \dots)\\ L = 0}} (-1)^{Q(x_2, \dots)} .$$
<p>Ostaje izračunati zbroj po rješenjima linearne jednadžbe $L = 0$ – to je „sustav $P = 0$, $L = 0$” iz službenog rješenja.</p>
<h3>4. Rješavanje uvjeta $L = 0$ supstitucijom</h3>
<p>Budući da $L$ nije konstanta, postoji susjed $j$ vrha $1$, tj. $L = x_j + T$, gdje je</p>
$$T = \sum_{i \in N(1) \setminus \{j\}} x_i + b_1$$
<p>($N(1)$ je skup trenutačnih susjeda vrha $1$). Uvjet $L = 0$ ekvivalentan je s $x_j = T$ (u $\mathbb{F}_2$ je $-T = T$). Dakle, rješenja jednadžbe $L = 0$ dobivamo tako da preostale varijable (sve osim $x_1$ i $x_j$) biramo <em>potpuno slobodno</em>, a $x_j$ je njima jednoznačno određen. To je bijekcija između rješenja jednadžbe $L = 0$ i svih pridruživanja preostalih varijabli. (To je ono što službeno rješenje naziva zamjenom varijabli u kojoj $L$ postaje nova varijabla: u novim koordinatama uvjet glasi „nova varijabla $= 0$”, pa je jednostavno izbacimo.)</p>
<p>Neka je $Q'$ polinom koji dobijemo kad u $Q$ svuda umjesto $x_j$ uvrstimo $T$. Tada je</p>
$$\begin{aligned} \sum_{L = 0} (-1)^{Q} &= \sum_{\text{preostale}} (-1)^{Q'} \\ &= D(Q'), \end{aligned}$$
<p>gdje desni zbroj ide po svim pridruživanjima preostalih varijabli, pa je</p>
$$D(P) = 2 \cdot D(Q') .$$
<p>$Q'$ je opet polinom stupnja najviše $2$ (u linearan faktor uvrštavamo linearan izraz), ali s <strong>dvije varijable manje</strong> ($x_1$ i $x_j$ su nestale). Dobili smo isti zadatak, samo manji.</p>
<p><strong>Kako izgleda $Q'$?</strong> U $Q$ varijablu $x_j$ izlučimo na isti način kao prije: $Q = x_j \cdot M + R$, gdje je</p>
$$M = \sum_{i \in N(j) \setminus \{1\}} x_i + b_j ,$$
<p>a $R$ ne sadrži ni $x_1$ ni $x_j$. Tada je $Q' = T \cdot M + R$. Polinomu $R$ treba dakle pribrojiti umnožak dvaju linearnih izraza. Napišimo $T = T_0 + t$ i $M = M_0 + m$, gdje su $T_0$, $M_0$ zbrojevi varijabli (skupove indeksa također označimo s $T_0$, $M_0$), a $t = b_1$, $m = b_j$ konstante:</p>
$$\begin{aligned} T \cdot M = {} & T_0 M_0 + t \cdot M_0 \\ & + m \cdot T_0 + t\,m . \end{aligned}$$
<ul>
<li>$T_0 M_0 = \sum_{i \in T_0} \sum_{k \in M_0} x_i x_k$. Za $i \ne k$ mijenja se (XOR s $1$) koeficijent $a_{ik}$. Ako se par $\{i, k\}$ pojavljuje dvaput (oba indeksa su u oba skupa), dobivamo $2 x_i x_k = 0$ – ništa se ne mijenja. Za $i = k$ (indeks u presjeku $T_0 \cap M_0$) dobivamo $x_i^2 = x_i$, tj. mijenja se $b_i$.</li>
<li>$t \cdot M_0$: ako je $t = 1$, mijenja se $b_i$ za sve $i \in M_0$.</li>
<li>$m \cdot T_0$: ako je $m = 1$, mijenja se $b_i$ za sve $i \in T_0$.</li>
<li>$t\,m$: ako su obje konstante $1$, mijenja se slobodni član $c$.</li>
</ul>
<p>Ovdje se vidi zašto smo morali poopćiti zadatak: i kad krenemo od „čistog” grafa, presjek $T_0 \cap M_0$ (zajednički susjedi vrhova $1$ i $j$) odmah stvara linearne članove.</p>
<h3>5. Cijeli algoritam</h3>
<p>Držimo množitelj $\mu$ (na početku $1$) i polinom zapisan matricom $a$, vektorom $b$ i bitom $c$. Dok ima varijabli, uzmemo sljedeću neeliminiranu varijablu $x_v$:</p>
<ul>
<li>slučaj A: $\mu \leftarrow 2\mu$, izbacimo $x_v$;</li>
<li>slučaj B: $D = 0$, gotovi smo;</li>
<li>slučaj C: $\mu \leftarrow 2\mu$, izbacimo $x_v$ i jednog susjeda $x_j$ te polinom ažuriramo kao u odjeljku 4.</li>
</ul>
<p>Kad varijabli više nema, polinom je konstanta $c$, a zbroj po jedinom (praznom) pridruživanju je $(-1)^c$. Zato je $D = \mu \cdot (-1)^c$ i</p>
$$\text{odgovor} = \frac{2^n + D}{2} .$$
<p>Računamo modulo $p = 998\,244\,353$: $\mu$ i $2^n$ držimo modulo $p$, negativan $D$ zapisujemo kao $p - \mu$, a dijeljenje s $2$ je množenje inverzom $\frac{p + 1}{2} = 499\,122\,177$. To je ispravno jer je $2^n + D$ kao cijeli broj paran (jednak je dvostrukom broju nultočaka).</p>
<p><em>Usput:</em> ako je slučaj A nastupio $f$ puta, a slučaj C $h$ puta i slučaj B nijednom, onda je $n = f + 2h$ i $\mu = 2^{f + h} = 2^{n - h}$. Odgovor je dakle uvijek $2^{n-1}$ ili $2^{n-1} \pm 2^{n-1-h}$.</p>
<h3>6. Primjer</h3>
<p>Prvi primjer je ciklus duljine $5$:</p>
$$\begin{aligned} P = {} & x_1 x_2 + x_2 x_3 + x_3 x_4 \\ & + x_4 x_5 + x_1 x_5 . \end{aligned}$$
<ul>
<li>Varijabla $x_1$: $L = x_2 + x_5$, $Q = x_2 x_3 + x_3 x_4 + x_4 x_5$. Slučaj C s $j = 2$: $x_2 = x_5$, pa je $Q' = x_3 x_5 + x_3 x_4 + x_4 x_5$ i $\mu = 2$.</li>
<li>Varijabla $x_3$: $L = x_4 + x_5$, $Q = x_4 x_5$. Slučaj C s $j = 4$: $x_4 = x_5$, pa je $Q' = x_5 \cdot x_5 = x_5$ (pojavio se linearni član!) i $\mu = 4$.</li>
<li>Varijabla $x_5$: $L = 1$ je konstanta – slučaj B, $D = 0$.</li>
</ul>
<p>Odgovor je $\frac{2^5 + 0}{2} = 16$. U trećem primjeru $P = x_1 x_2$: slučaj C s $x_2 = 0$ daje $Q' = 0$, $\mu = 2$, $c = 0$, pa je $D = 2$ i odgovor $\frac{4 + 2}{2} = 3$. U drugom primjeru nema bridova: tri puta slučaj A, $D = 8$, odgovor $\frac{8 + 8}{2} = 8$.</p>
<h3>7. Implementacija i složenost</h3>
<p>Matricu $a$ držimo simetrično ($a_{ik} = a_{ki}$, dijagonala $0$) kao $n$ redaka tipa <code>bitset</code>, vektor $b$ kao još jedan <code>bitset</code>, a skup još neeliminiranih varijabli kao masku <code>alive</code>. Skup susjeda varijable dobivamo kao <code>A[v] &amp; alive</code>, pa eliminirane stupce ne moramo brisati iz matrice.</p>
<p>Pribrajanje $T_0 M_0$ simetričnoj matrici: za svaki $i \in T_0$ retku $i$ XOR-amo $M_0$, i za svaki $i \in M_0$ retku $i$ XOR-amo $T_0$. Provjerimo da je to točno ono iz odjeljka 4: za par $i \in T_0$, $k \in M_0$, $i \ne k$, mijenjaju se $a_{ik}$ (prva petlja) i $a_{ki}$ (druga petlja), pa matrica ostaje simetrična; ako su oba indeksa u oba skupa, svaki se od ta dva bita mijenja dvaput, što odgovara $2 x_i x_k = 0$; za $i \in T_0 \cap M_0$ dijagonalni bit $a_{ii}$ mijenja se dvaput i ostaje $0$, a pripadni član $x_i^2 = x_i$ dodajemo posebno s <code>b ^= T0 &amp; M0</code>.</p>
<p>Koraka eliminacije je najviše $n$, a u svakom radimo najviše $|T_0| + |M_0| \le 2n$ operacija XOR nad bitsetovima duljine $n$. Ukupno $O(n^3 / 64)$ vremena i $O(n^2 / 8)$ bajtova memorije; za $n = 1000$ to je desetak milijuna strojnih operacija. I izravna implementacija u $O(n^3)$ bez bitsetova prošla bi unutar $5$ sekundi.</p>
<h3>8. Rubni slučajevi</h3>
<ul>
<li>$m = 0$: uvijek slučaj A, odgovor je $2^n$.</li>
<li>Konstanta $c$ može postati $1$ (kad su $b_v = b_j = 1$ u slučaju C); tada je na kraju $D = -\mu$, što u modularnoj aritmetici treba zapisati kao $p - \mu$.</li>
<li>Bridovi u ulazu mogu biti zadani u bilo kojem redoslijedu krajeva; matricu punimo simetrično.</li>
<li>Nakon supstitucije varijabla koja nije imala susjeda može ih dobiti i obratno, zato skup susjeda uvijek čitamo iz trenutačne matrice, a ne iz polaznog grafa.</li>
</ul>
''',
    'verified': r'''uzorci 3/3; 300 slučajnih malih testova ($n \le 14$, razne gustoće) protiv brute forcea koji isprobava sve podskupove; 5 velikih testova s $n = 1000$ (potpuni graf, gustoće $0.9$, $0.5$, $0.01$, $0.002$), najsporiji $0.05$ s uz ograničenje od $5$ s.''',
}
