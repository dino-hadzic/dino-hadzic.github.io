# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 4: Taipei, zadatak D (Digit DP)."""

PROBLEM = {
    'letter': 'D',
    'title': 'Digit DP',
    'title_hr': 'Digit DP',
    'slug': 'D_digit_dp',
    'tl': '5 s',
    'ml': '1024 MiB',
    'statement': r'''
<p>U tvornici se nalazi $2^n$ strojeva, označenih brojevima od $0$ do $2^n - 1$. Stroj $i$ troši $p_i$ jedinica energije. Tvornica potrošnjom strojeva upravlja sustavom koji se zove Digit Dynamic Powering (Digit DP).</p>
<p>Na početku je zadan niz $a_0, \dots, a_{n-1}$. Sustav zatim postavlja početni $p_i$ na $\sum_{j \in S_i} a_j$, gdje je $S_i$ skup pozicija jedinica u binarnom zapisu broja $i$.</p>
<p>Nakon toga mogu slijediti izmjene; svaka izmjena dodaje određenu vrijednost potrošnji strojeva koji čine interval. Formalno, zadana su tri cijela broja $\ell$, $r$, $x$, što znači da se potrošnja svakog stroja s oznakom između $\ell$ i $r$ (uključivo) povećava za $x$. Krajevi intervala zadani su kao binarni nizovi od $n$ znamenaka.</p>
<p>Kad se neka tri različita stroja upotrijebe za izradu proizvoda, cijena proizvoda uvijek je jednaka umnošku vrijednosti $p_i$ tih strojeva.</p>
<p>Između izmjena upravitelj može postavljati pitanja o intervalima: koliki je zbroj cijena ako za izradu proizvoda isprobamo svaku moguću kombinaciju triju različitih strojeva iz intervala?</p>
<p>Formalno, zadana su dva cijela broja $\ell$, $r$, a treba ispisati zbroj umnožaka $p_i \cdot p_j \cdot p_k$ po svim trojkama $(i, j, k)$ za koje vrijedi $\ell \le i \lt j \lt k \le r$. Budući da odgovor može biti vrlo velik, ispiši ga modulo $998\,244\,353$. Krajevi intervala i ovdje su zadani kao binarni nizovi od $n$ znamenaka.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalaze se dva cijela broja $n$ i $q$ ($1 \le n \le 100$; $1 \le q \le 5 \cdot 10^4$).</p>
<p>U drugom retku nalazi se niz cijelih brojeva $a_0, a_1, \dots, a_{n-1}$ ($0 \le a_i \le 10^9$).</p>
<p>Sljedećih $q$ redaka sadrži upite. U svakom retku prvi cijeli broj $t$ označava vrstu upita.</p>
<p>Ako je $t = 1$, slijede tri cijela broja $\ell$, $r$, $x$ ($0 \le \ell \le r \lt 2^n$, $0 \le x \le 10^9$).</p>
<p>Ako je $t = 2$, slijede dva cijela broja $\ell$, $r$ ($0 \le \ell \le r \lt 2^n$).</p>
<p>Brojevi $\ell$ i $r$ zadani su kao binarni nizovi od $n$ bitova, a krajnji lijevi bit je najviši.</p>
<h3>Izlaz</h3>
<p>Za svaki upit vrste $2$ ispiši redak s jednim cijelim brojem: odgovor modulo $998\,244\,353$.</p>
<h3>Primjer 1</h3>
<p>Ulaz:</p>
<pre>3 3<br>1 2 4<br>2 000 111<br>1 010 101 1<br>2 000 111</pre>
<p>Izlaz:</p>
<pre>1960<br>3040</pre>
<h3>Primjer 2</h3>
<p>Ulaz:</p>
<pre>2 2<br>1 1<br>2 00 10<br>2 00 11</pre>
<p>Izlaz:</p>
<pre>0<br>2</pre>
''',
    'hints': [
        r'''
<p>Zamisli da je $n$ malen i da niz $p$ stane u obično segmentno stablo s lijenim dodavanjem. Što mora pamtiti čvor da bi se zbroj umnožaka trojki mogao (a) spojiti iz dviju polovica i (b) ispraviti kad se svim elementima čvora doda $x$?</p>
''',
        r'''
<p>Niz $p$ ima $2^{100}$ elemenata, ali vrlo pravilnu građu: druga polovica niza jednaka je prvoj polovici kojoj je svakom elementu dodan $a_{n-1}$, i tako dalje rekurzivno. Koliko <em>različitih</em> podstabala ima segmentno stablo ako „isto do na dodanu konstantu” računamo kao isto?</p>
''',
        r'''
<p>Dovoljan je jedan čvor po razini: oba djeteta čvora razine $m$ pokazuju na isti čvor razine $m-1$, a razliku nosi lijena oznaka $a_{m-1}$. Izmjena intervala dira samo $O(n)$ čvorova na dva puta od korijena – njih kopiraj (perzistentno stablo), ostalo ostaje dijeljeno. Kako se spustiti po stablu ako su $\ell$ i $r$ brojevi od $100$ bitova?</p>
''',
    ],
    'tips': [
        r'''<strong>Golem, ali samosličan niz ⇒ dijeljeno (perzistentno) stablo.</strong> Kad se niz duljine $2^n$ dobiva udvostručavanjem („druga polovica = prva polovica + konstanta”), segmentno stablo ima samo $n+1$ različitih čvorova. Izmjene tada rade kopiranjem čvorova na putu (<em>copy-on-write</em>), pa memorija raste za $O(n)$ po izmjeni.''',
        r'''<strong>Elementarni simetrični polinomi su „zbrojivi”.</strong> Zbroj umnožaka svih $k$-torki ($e_k$) dvaju disjunktnih skupova spaja se konvolucijom $e_k = \sum_j e_j^{A} e_{k-j}^{B}$, a dodavanje konstante $x$ svim elementima daje $e_k' = \sum_j \binom{c-j}{k-j} x^{k-j} e_j$. Zato se $e_1, \dots, e_k$ mogu držati u segmentnom stablu s lijenim dodavanjem.''',
        r'''<strong>Lijene oznake na bridovima, a ne u čvorovima.</strong> Ako se oznaka „dodaj cijelom podstablu” drži uz pokazivač na dijete i nikad se ne gura naniže, dijeljeni čvor se ne mora kopirati samo zato što je cijeli pokriven izmjenom – to prepolovi broj novih čvorova.''',
        r'''Kad su granice intervala preveliki brojevi, spuštaj se po stablu s dvije zastavice „još sam na donjoj granici / još sam na gornjoj granici”, točno kao u DP-u po znamenkama; nikad ne treba računati s $100$-bitnim brojevima. Veličinu čvora ($2^m$) dovoljno je znati modulo prostog broja, jer se pojavljuje samo unutar polinoma.''',
    ],
    'solution': r'''
<p>Najlakši način da se golemi početni niz smjesti u strukturu podataka jest perzistentno segmentno stablo.</p>
<p>Za svaki $m \lt n$: ako imamo dvije kopije perzistentnog segmentnog stabla izgrađenog od $a_0, \dots, a_{m-1}$, jednoj od njih možemo svim vrijednostima dodati $a_m$ (lijenom oznakom) i zatim te dvije kopije spojiti pod zajednički korijen. Tako dobivamo perzistentno segmentno stablo izgrađeno od $a_0, \dots, a_m$. Budući da su kopije dijeljene, cijelo početno stablo ima samo $n+1$ čvorova.</p>
<p>U čvoru pamtimo zbroj elemenata, zbroj umnožaka parova i zbroj umnožaka trojki; to je dovoljno i za spajanje dvaju čvorova i za dodavanje konstante cijelom čvoru. Izmjene i upiti na intervalu obrađuju se jednako kao u običnom segmentnom stablu (uz kopiranje čvorova koji se mijenjaju), a svaki posjećuje $O(n)$ čvorova. Ukupna složenost je $O(nq)$.</p>
''',
    'detailed': r'''
<h3>1. Što se zapravo traži</h3>
<p>Za skup brojeva $A$ označimo</p>
$$e_1(A) = \sum_{i} p_i,$$
$$e_2(A) = \sum_{i \lt j} p_i p_j,$$
$$e_3(A) = \sum_{i \lt j \lt k} p_i p_j p_k.$$
<p>To su prva tri <em>elementarna simetrična polinoma</em>: $e_k$ je zbroj umnožaka po svim $k$-članim podskupovima. Upit vrste $2$ traži upravo $e_3$ strojeva iz intervala $[\ell, r]$, a upit vrste $1$ svim strojevima iz intervala dodaje $x$. Kad bi strojeva bilo malo, to bi bio standardan zadatak za segmentno stablo s lijenim dodavanjem. Zato rješenje ima tri dijela: (a) koje podatke drži čvor i kako se oni spajaju, odnosno mijenjaju pri dodavanju konstante; (b) kako stablo nad $2^{100}$ pozicija uopće prikazati; (c) kako se po njemu kretati kad su $\ell$ i $r$ brojevi od $100$ bitova.</p>

<h3>2. Sažetak čvora: $(c, e_1, e_2, e_3)$</h3>
<p>Za svaki skup pamtimo broj elemenata $c$ te $e_1, e_2, e_3$ (sve modulo $P = 998\,244\,353$).</p>
<p><strong>Spajanje.</strong> Neka su $A$ i $B$ disjunktni skupovi. Svaki par iz $A \cup B$ ili je cijeli u $A$, ili cijeli u $B$, ili ima po jedan element u svakom; svaka trojka ima $3$, $2$, $1$ ili $0$ elemenata u $A$. Zbrajanjem po tim slučajevima dobivamo</p>
$$e_1 = e_1^A + e_1^B,$$
$$e_2 = e_2^A + e_2^B + e_1^A e_1^B,$$
$$e_3 = e_3^A + e_3^B + e_2^A e_1^B + e_1^A e_2^B.$$
<p>Primjerice, član $e_2^A e_1^B$ je zbroj umnožaka svih trojki s dva elementa iz $A$ i jednim iz $B$: umnožak dvaju zbrojeva nakon množenja „svaki sa svakim” daje točno po jedan pribrojnik za svaki izbor para iz $A$ i elementa iz $B$.</p>
<p><strong>Dodavanje konstante.</strong> Neka skup ima $c$ elemenata i svakom dodamo $x$. Tvrdimo:</p>
$$e_1' = e_1 + c\,x,$$
$$e_2' = e_2 + (c-1)\,x\,e_1 + \tbinom{c}{2} x^2,$$
$$e_3' = e_3 + (c-2)\,x\,e_2$$
$${} + \tbinom{c-1}{2} x^2 e_1 + \tbinom{c}{3} x^3.$$
<p><em>Dokaz.</em> Pogledajmo $e_3'$, zbroj umnožaka $(p_i + x)(p_j + x)(p_k + x)$ po svim trojkama. Kad zagradu izmnožimo, iz svakog faktora biramo ili $p$ ili $x$. Pribrojnik u kojem smo $p$ uzeli točno za elemente skupa $J$ (veličine $j$) jednak je $x^{3-j} \prod_{t \in J} p_t$. Koliko se puta pojavi isti $J$? Jednom za svaku trojku koja sadrži $J$, a preostala $3-j$ elementa trojke biramo među $c-j$ elemenata izvan $J$: na $\binom{c-j}{3-j}$ načina. Zato je $e_3' = \sum_{j=0}^{3} \binom{c-j}{3-j} x^{3-j} e_j$ (uz $e_0 = 1$), što je gornja formula. Isti argument s parovima daje $e_2' = \sum_{j=0}^{2} \binom{c-j}{2-j} x^{2-j} e_j$, a za $e_1'$ je tvrdnja očita. $\blacksquare$</p>
<p><strong>Broj elemenata modulo $P$.</strong> Čvor može imati $2^{100}$ elemenata, pa $c$ pamtimo samo modulo $P$. To je dovoljno: $c$ se u formulama pojavljuje samo kroz $c$, $c-1$, $c-2$ i binomne koeficijente $\binom{c}{2} = \frac{c(c-1)}{2}$, $\binom{c-1}{2} = \frac{(c-1)(c-2)}{2}$, $\binom{c}{3} = \frac{c(c-1)(c-2)}{6}$. To su polinomi u $c$ podijeljeni s $2$ ili $6$; brojnik smijemo računati modulo $P$, a dijeljenje zamijeniti množenjem s modularnim inverzom od $2$ odnosno $6$ (oni postoje jer je $P$ prost i veći od $6$). Rezultat je ostatak pravog binomnog koeficijenta modulo $P$. Isto tako $x$ i $a_i$ odmah svodimo modulo $P$ (mogu biti veći od $P$, npr. $10^9$).</p>
<p>Skupovi s manje od tri elementa ne traže poseban slučaj: formule tada same daju $e_3 = 0$ (npr. za $c = 2$ nestaju $c-2$, $\binom{c-1}{2}$ i $\binom{c}{3}$).</p>

<h3>3. Početni niz ima samo $n+1$ različitih podstabala</h3>
<p>Neka je $T_m$ niz početnih potrošnji prvih $2^m$ strojeva, tj. brojeva $0, \dots, 2^m - 1$, koji koriste samo $a_0, \dots, a_{m-1}$. Stroj $i$ s $2^m \le i \lt 2^{m+1}$ ima bit $m$ postavljen, a ostali bitovi čine broj $i - 2^m$, pa je $p_i = p_{i - 2^m} + a_m$. Dakle</p>
$$T_{m+1} = T_m \ \Vert\ (T_m + a_m),$$
<p>gdje $\Vert$ znači nadovezivanje, a $T_m + a_m$ niz $T_m$ kojem je svakom elementu dodano $a_m$. Općenitije, blok od $2^m$ uzastopnih strojeva čiji viši bitovi čine fiksan prefiks jednak je nizu $T_m$ uvećanom za zbroj onih $a_j$ koji odgovaraju jedinicama prefiksa.</p>
<p>Segmentno stablo nad pozicijama $0, \dots, 2^n - 1$ ima razine $n, n-1, \dots, 0$: čvor razine $m$ pokriva $2^m$ uzastopnih pozicija sa zajedničkim prefiksom viših $n - m$ bitova, lijevo dijete odgovara bitu $m-1$ jednakom $0$, a desno bitu jednakom $1$. Po gornjem, svi čvorovi iste razine na početku su „isti do na dodanu konstantu”. Zato umjesto $2^{n+1}$ čvorova stvorimo samo $n+1$:</p>
<ul>
<li>čvor $T_0$ je list s jednim elementom vrijednosti $0$: $(c, e_1, e_2, e_3) = (1, 0, 0, 0)$;</li>
<li>čvor $T_m$ ima <em>oba</em> pokazivača na djecu usmjerena na isti čvor $T_{m-1}$; brid prema lijevom djetetu nosi oznaku $0$, a brid prema desnom oznaku $a_{m-1}$.</li>
</ul>
<p><strong>Oznake na bridovima.</strong> Oznaka $d$ na bridu znači: „svim elementima podstabla tog djeteta treba dodati $d$”. Sažetak spremljen u čvoru opisuje njegovo podstablo <em>u vlastitom okviru</em>, tj. bez oznaka na bridovima iznad njega; stvarna potrošnja stroja jednaka je zbroju oznaka na svim bridovima puta od korijena do njegova lista. Sažetak čvora razine $m$ računa se iz djece ovako:</p>
$$S(v) = \text{spoji}(A_0, A_1),$$
$$A_b = \text{pomakni}(S(u_b),\ d_b),$$
<p>gdje je $S(v)$ sažetak čvora $v$, $u_b$ njegovo dijete $b$, $d_b$ oznaka na bridu prema njemu, „spoji” i „pomakni” su formule iz 2. odjeljka, a broj elemenata djeteta je $2^{m-1} \bmod P$ (potencije dvojke izračunamo unaprijed). Građenje od $T_1$ do $T_n$ traje $O(n)$. To je točno konstrukcija iz službenog rješenja: dvije kopije stabla za $a_0, \dots, a_{m-1}$, jednoj dodamo $a_m$, i spojimo ih – samo što „kopija” ne košta ništa jer je to isti čvor.</p>
<p>Ovakvo stablo, u kojem više roditelja pokazuje na isti čvor, zove se <em>perzistentno</em> (ili dijeljeno) stablo: čvor koji je jednom stvoren i na koji pokazuje više roditelja nikad se ne mijenja, nego se po potrebi napravi njegova izmijenjena kopija.</p>

<h3>4. Spuštanje po stablu bez velikih brojeva</h3>
<p>U običnom segmentnom stablu za svaki čvor uspoređujemo njegov interval s $[\ell, r]$. Ovdje bi to tražilo aritmetiku na $100$-bitnim brojevima, pa radimo kao u dinamici po znamenkama. Za čvor razine $m$ pamtimo dvije zastavice:</p>
<ul>
<li>$t_\ell$: prefiks čvora (viših $n-m$ bitova) jednak je prefiksu broja $\ell$ – donja granica još „steže”;</li>
<li>$t_r$: prefiks čvora jednak je prefiksu broja $r$ – gornja granica još „steže”.</li>
</ul>
<p>Posjećujemo samo čvorove čiji je prefiks između prefiksa od $\ell$ i prefiksa od $r$ (uključivo). Za takav čvor vrijedi: ako nijedna zastavica nije postavljena, prefiks je strogo veći od prefiksa od $\ell$ i strogo manji od prefiksa od $r$, pa su <em>sve</em> pozicije čvora u $[\ell, r]$ – čvor je potpuno pokriven. Inače gledamo bit $m-1$ granica, označimo ga $\ell_{m-1}$ i $r_{m-1}$, i za dijete $b \in \{0, 1\}$:</p>
<ul>
<li>dijete $0$ preskačemo ako je $t_\ell$ i $\ell_{m-1} = 1$ (sve njegove pozicije manje su od $\ell$);</li>
<li>dijete $1$ preskačemo ako je $t_r$ i $r_{m-1} = 0$ (sve njegove pozicije veće su od $r$);</li>
<li>inače dijete nasljeđuje zastavice $t_\ell' = t_\ell \wedge (\ell_{m-1} = b)$ i $t_r' = t_r \wedge (r_{m-1} = b)$.</li>
</ul>
<p>Dijete razine $0$ (list) koje nije preskočeno uvijek je potpuno pokriveno. U korijenu su obje zastavice postavljene (prazan prefiks).</p>
<p><strong>Broj posjećenih čvorova.</strong> Na svakoj razini najviše je jedan čvor s $t_\ell$ (onaj na putu prema $\ell$) i najviše jedan s $t_r$ (na putu prema $r$). U djecu se spuštamo samo ako imaju barem jednu zastavicu, pa rekurzivno posjećujemo najviše dva čvora po razini, ukupno najviše $2n$; dubina rekurzije je $n \le 100$.</p>

<h3>5. Upit vrste 2</h3>
<p>Funkcija $\text{upit}(v, m, t_\ell, t_r)$ vraća sažetak onog dijela podstabla čvora $v$ koji leži u $[\ell, r]$, u okviru čvora $v$. Za svako nepreskočeno dijete uzme: gotov sažetak djeteta ako je potpuno pokriveno, inače rezultat rekurzivnog poziva. Taj sažetak pomakne za oznaku na bridu (s brojem elemenata $c$ iz samog sažetka – kod djelomično pokrivenog djeteta to je broj pozicija u presjeku, modulo $P$) i spoji s rezultatom drugog djeteta. Odgovor je $e_3$ rezultata u korijenu. Upit ništa ne mijenja i ne stvara čvorove.</p>

<h3>6. Upit vrste 1 (izmjena)</h3>
<p>Spuštamo se jednako. Kad je dijete potpuno pokriveno, dovoljno je <em>oznaku na bridu</em> prema njemu povećati za $x$ – samo dijete (možda dijeljeno) ne diramo. Kad je dijete djelomično pokriveno, rekurzivno ga izmijenimo. Na povratku ponovno izračunamo sažetak čvora formulom iz 3. odjeljka.</p>
<p>Problem: čvor koji mijenjamo (njegove oznake, pokazivače i sažetak) možda dijeli mnogo roditelja – početni čvor $T_m$ predstavlja sve blokove razine $m$ odjednom. Zato vrijedi pravilo <em>kopiraj pri pisanju</em>: ako je čvor koji posjećujemo jedan od početnih $n+1$ čvorova, najprije napravimo njegovu kopiju i mijenjamo nju, a roditelju (koji je i sam već kopija, dakle samo naš) upišemo pokazivač na kopiju. Kopija ima točno jednog roditelja, pa je kasnije izmjene smiju mijenjati na mjestu. Indukcijom: u svakom trenutku čvorovi s indeksom većim od $n$ čine obično stablo (svaki ima jednog roditelja) koje sadrži korijen, a dijeljeni su samo početni čvorovi, koje nikad ne mijenjamo. Time svi ostali blokovi koji se oslanjaju na $T_m$ ostaju netaknuti, što i treba biti jer se njihove vrijednosti nisu promijenile.</p>
<p>Zašto je točnost očuvana: stvarna vrijednost svakog stroja je zbroj oznaka na putu od korijena do lista. Povećanje oznake brida prema potpuno pokrivenom djetetu povećava za $x$ točno strojeve tog podstabla; potpuno pokrivena djeca na koja naiđemo međusobno su disjunktna i zajedno čine točno $[\ell, r]$. Sažeci se osvježavaju od dna prema korijenu na svim čvorovima čije se podstablo promijenilo (to su upravo posjećeni čvorovi), pa svaki čvor opet ispravno opisuje svoje podstablo.</p>

<h3>7. Rubni slučajevi</h3>
<ul>
<li>$\ell = r$: obje zastavice ostaju postavljene do lista; list je na kraju „potpuno pokriveno dijete” razine $0$.</li>
<li>Interval s manje od tri stroja daje $0$ (2. primjer: $p = (0, 1, 1, 2)$, upit $[0, 2]$ daje $0 \cdot 1 \cdot 1 = 0$, a $[0, 3]$ daje $0 + 0 + 0 + 1 \cdot 1 \cdot 2 = 2$).</li>
<li>$a_j$ pripada bitu težine $2^j$, a ulazni niz granica počinje najvišim bitom – pri čitanju ga okrećemo.</li>
<li>$n = 1$: korijen je razine $1$, a djeca su mu listovi; spuštanje nikad ne ulazi u razinu $0$.</li>
</ul>

<h3>8. Složenost</h3>
<p>Svaki upit posjeti najviše $2n$ čvorova i u svakom obavi stalan broj modularnih množenja: vrijeme je $O(nq)$, oko $10^7$ posjeta čvorova u najgorem slučaju. Izmjena stvori najviše $2n$ novih čvorova (samo posjećeni čvorovi se kopiraju; potpuno pokrivena djeca ne, zahvaljujući oznakama na bridovima), pa je čvorova najviše $n + 1 + 2nq \approx 10^7$. Čvor zauzima $28$ bajtova (dva pokazivača, dvije oznake, $e_1, e_2, e_3$; broj elemenata slijedi iz razine), što je u najgorem slučaju oko $280$ MiB, unutar ograničenja od $1024$ MiB.</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($n \le 5$, $q \le 12$, vrijednosti uključuju $0$, $10^9$ i brojeve oko modula) protiv brute forcea koji drži cijeli niz $p$ i zbraja po svim trojkama; 3 velika testa $n = 100$, $q = 5 \cdot 10^4$ (jedan samo s izmjenama, uz 5 završnih upita): najviše $0{,}55$ s (ograničenje $5$ s) i oko $190$ MiB memorije.''',
}
