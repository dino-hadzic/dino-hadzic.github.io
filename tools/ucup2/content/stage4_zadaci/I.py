# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 4: Taipei, zadatak I (Interval Addition)."""

PROBLEM = {
    'letter': 'I',
    'title': 'Interval Addition',
    'title_hr': 'Zbrajanje na intervalu',
    'slug': 'I_interval_addition',
    'tl': '4 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Dan je niz $a$ od $n$ cijelih brojeva. Na tom nizu možeš izvoditi operacije. U jednoj operaciji možeš nekom uzastopnom intervalu niza $a$ dodati bilo koji realan broj $x$ (isti $x$ dodaje se svakom elementu intervala).</p>
<p>Odredi najmanji broj operacija koje treba izvesti da bi svi elementi niza $a$ postali jednaki $0$.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se cijeli broj $n$ ($1 \le n \le 23$).</p>
<p>U drugom retku nalazi se niz $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 10^9$).</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s jednim cijelim brojem: najmanjim potrebnim brojem operacija.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>5
1 2 3 2 1</pre>
<p>Izlaz 1:</p>
<pre>3</pre>
<p>Ulaz 2:</p>
<pre>6
1 1 4 5 1 4</pre>
<p>Izlaz 2:</p>
<pre>4</pre>
''',
    'hints': [
        r'''
<p>Operacija na intervalu mijenja mnogo elemenata niza $a$ odjednom. Postoji li drugi zapis istog niza u kojem ista operacija mijenja samo <em>dva</em> broja? Pogledaj razlike susjednih elemenata, $b_i = a_i - a_{i-1}$, uz $a_0 = a_{n+1} = 0$.</p>
''',
        r'''
<p>U nizu razlika operacija na $[l, r]$ znači: $b_l$ se poveća za $x$, a $b_{r+1}$ smanji za $x$ – vrijednost se „prelijeva” između dva elementa, a njihov zbroj se ne mijenja. Nacrtaj svaku operaciju kao brid između vrhova $l$ i $r+1$. Što mora vrijediti za zbroj početnih vrijednosti u svakoj povezanoj komponenti tog grafa? Koliko najmanje bridova treba komponenta s $s$ vrhova?</p>
''',
        r'''
<p>Odgovor je $(n+1) - k$, gdje je $k$ najveći broj skupina na koje se elementi $b_1, \ldots, b_{n+1}$ mogu podijeliti tako da svaka skupina ima zbroj $0$. Elemenata je najviše $24$: DP po podskupovima, $dp[S]$ = najviše disjunktnih podskupova zbroja $0$ unutar $S$. Je li u prijelazu potrebno gledati sve podmaske ili je dovoljno izbaciti jedan element?</p>
''',
    ],
    'tips': [
        r'''Operacija „dodaj $x$ na interval” u nizu razlika mijenja samo dva elementa ($b_l$ i $b_{r+1}$). Kad god se u zadatku pojavljuju intervalna zbrajanja, prvo pogledaj niz razlika – često se zadatak pretvori u nešto posve drugo (ovdje u podjelu skupa).''',
        r'''Operacije koje „prebacuju vrijednost između dva elementa uz očuvanje zbroja” modeliraj kao bridove grafa: zbroj svake povezane komponente je invarijanta, a komponenta sa $s$ vrhova treba barem $s-1$ bridova. Odatle odmah slijedi „najmanje operacija = broj elemenata − najveći broj skupina zbroja $0$”.''',
        r'''Kad je $n \le 20$–$24$, ograničenje gotovo sigurno traži DP po podskupovima sa složenošću $O(n 2^n)$, a ne $O(3^n)$. Ako je funkcija monotona po uključivanju podskupova, umjesto po svim podmaskama dovoljno je uzeti maksimum po maskama s jednim izbačenim bitom.''',
        r'''Pripazi na memoriju kod $2^{24}$ stanja: zbrojevi podskupova trebaju 64 bita ($24 \cdot 10^9 \gt 2^{32}$), ali vrijednost DP-a stane u jedan bajt. Zbroj maske računa se iz maske bez najnižeg bita u $O(1)$.''',
    ],
    'solution': r'''
<p>Promatramo niz razlika $b_i = a_i - a_{i-1}$ za $1 \le i \le n+1$, uz $a_0 = a_{n+1} = 0$.</p>
<p>Zbrajanje na intervalu $[l, r]$ isto je što i slobodno premještanje vrijednosti između $b_l$ i $b_{r+1}$ uz očuvanje njihova zbroja.</p>
<p>Povučemo li brid između svih takvih $l$ i $r+1$, vidimo da niz operacija može završiti nizom samih nula ako i samo ako je zbroj elemenata u svakoj povezanoj komponenti jednak $0$. Ako takvih komponenti ima $k$, postoji način sa samo $n + 1 - k$ operacija (komponenta sa $s$ vrhova treba $s - 1$ operaciju).</p>
<p>Broj komponenti maksimiziramo DP-om po bitmaskama:</p>
$$dp[i] = \max_{j \subset i} dp[j] + [\text{zbroj elemenata u } i \text{ je } 0],$$
<p>gdje je $j$ podmaska od $i$. Zapravo je dovoljno promatrati samo one $j$ koji se od $i$ razlikuju u jednom bitu, pa je ukupna složenost $O(n 2^n)$.</p>
''',
    'detailed': r'''
<h3>1. Niz razlika</h3>
<p>Dodajmo nizu dva zamišljena rubna elementa $a_0 = 0$ i $a_{n+1} = 0$ (njih operacije nikad ne diraju) i definirajmo <strong>niz razlika</strong></p>
$$b_i = a_i - a_{i-1}, \qquad 1 \le i \le n+1.$$
<p>Niz $b$ ima $m = n + 1$ elemenata. Dvije činjenice:</p>
<ul>
<li>Iz $b$ se $a$ dobiva natrag zbrajanjem: $a_i = b_1 + b_2 + \cdots + b_i$. Zato je $a$ niz samih nula <em>ako i samo ako</em> je $b$ niz samih nula.</li>
<li>Zbroj svih elemenata niza $b$ jednak je $a_{n+1} - a_0 = 0$ (zbroj se „teleskopira”), i to u svakom trenutku.</li>
</ul>
<p>Što operacija „dodaj $x$ na $[l, r]$” radi nizu $b$? Razlika $a_i - a_{i-1}$ promijeni se samo ako je točno jedan od ta dva elementa u intervalu, dakle samo na rubovima:</p>
$$b_l \mathrel{+}= x, \qquad b_{r+1} \mathrel{-}= x.$$
<p>Svi ostali $b_i$ ostaju isti. Budući da je $1 \le l \le r \le n$, par $(l, r+1)$ može biti <em>bilo koji</em> par indeksa $1 \le p \lt q \le n+1$, a $x$ je bilo koji realan broj (negativan $x$ prebacuje u suprotnom smjeru). Zadatak je dakle ekvivalentan ovome:</p>
<p style="margin-left:1em"><em>Dano je $m = n+1$ brojeva zbroja $0$. U jednom potezu odaberemo dva različita broja i prebacimo proizvoljan iznos s jednoga na drugi (zbroj tog para ostaje isti). Koliko je najmanje poteza potrebno da svi brojevi postanu $0$?</em></p>
<p>Položaji u nizu više nisu važni – ostao je samo multiskup brojeva.</p>
<h3>2. Graf operacija i donja granica</h3>
<p>Uzmimo bilo koji niz od $t$ poteza koji sve dovodi na nulu. Nacrtajmo graf s vrhovima $1, \ldots, m$ i po jednim bridom za svaki potez (između dva elementa koja taj potez mijenja).</p>
<p><strong>Tvrdnja 1.</strong> U svakoj povezanoj komponenti tog grafa zbroj <em>početnih</em> vrijednosti $b_i$ jednak je $0$.</p>
<p><em>Dokaz.</em> Svaki potez mijenja dva elementa iste komponente (spojeni su bridom) i ne mijenja njihov zbroj, pa ne mijenja ni zbroj komponente. Zbroj komponente je dakle invarijanta: na kraju je $0$ (svi su elementi $0$), pa je i na početku bio $0$. $\square$</p>
<p><strong>Tvrdnja 2.</strong> Graf s $m$ vrhova i $t$ bridova ima barem $m - t$ povezanih komponenti.</p>
<p><em>Dokaz.</em> Bez bridova ima $m$ komponenti, a svaki dodani brid smanji broj komponenti najviše za $1$. $\square$</p>
<p>Neka je $k^*$ najveći broj skupina na koje možemo podijeliti <em>sve</em> indekse $1..m$ tako da svaka skupina ima zbroj $0$ (takva podjela postoji: jedna skupina sa svima, jer je ukupan zbroj $0$). Komponente grafa čine jednu takvu podjelu, pa ih ima najviše $k^*$. Zajedno s tvrdnjom 2:</p>
$$m - t \le \text{broj komponenti} \le k^* \;\Longrightarrow\; t \ge m - k^*.$$
<p>Dokaz nigdje ne koristi da je $x$ cijeli broj, pa granica vrijedi i za realne $x$.</p>
<h3>3. Konstrukcija: granica se dostiže</h3>
<p>Uzmimo optimalnu podjelu na $k^*$ skupina zbroja $0$. Skupinu s elementima na indeksima $i_1 \lt i_2 \lt \cdots \lt i_s$ rješavamo sa $s - 1$ poteza: cijelu vrijednost $b_{i_1}$ prebacimo u $b_{i_2}$ (to je operacija na intervalu $[i_1, i_2 - 1]$ s $x = -b_{i_1}$), zatim cijelu (novu) vrijednost $b_{i_2}$ u $b_{i_3}$, i tako dalje. Nakon $s-1$ poteza prvih $s-1$ elemenata skupine jednako je $0$, a posljednji sadrži zbroj cijele skupine, koji je $0$. Skupina s jednim elementom (to je $b_i = 0$) ne treba nijedan potez.</p>
<p>Ukupno je to $\sum (s - 1) = m - k^*$ poteza, pa je</p>
$$\text{odgovor} = (n + 1) - k^*.$$
<p>Uoči da su svi korišteni $x$ cijeli brojevi – dopuštanje realnih brojeva ne pomaže, ali ni ne odmaže.</p>
<h3>4. Primjeri</h3>
<p><strong>Primjer 1:</strong> $a = (1, 2, 3, 2, 1)$, $b = (1, 1, 1, -1, -1, -1)$. Najbolja podjela su tri para $\{1, -1\}$, npr. indeksi $\{1,6\}, \{2,5\}, \{3,4\}$, pa je odgovor $6 - 3 = 3$. Pripadne operacije: $-1$ na $[1,5]$, $-1$ na $[2,4]$, $-1$ na $[3,3]$.</p>
<p><strong>Primjer 2:</strong> $a = (1, 1, 4, 5, 1, 4)$, $b = (1, 0, 3, 1, -4, 3, -4)$. Skupine: $\{0\}$ i dvaput $\{1, 3, -4\}$; više od tri skupine nije moguće (osim nule, nijedan podskup s manje od tri elementa nema zbroj $0$), pa je odgovor $7 - 3 = 4$.</p>
<h3>5. DP po podskupovima</h3>
<p>Treba izračunati $k^*$ za $m \le 24$ brojeva. Podskup indeksa predstavljamo <strong>bitmaskom</strong>: cijelim brojem $S$ od $0$ do $2^m - 1$ čiji je $i$-ti bit $1$ točno kad je indeks $i$ u podskupu. Neka je $\text{zbroj}(S)$ zbroj elemenata podskupa i</p>
$$dp[S] = \text{najveći broj međusobno disjunktnih nepraznih podskupova od } S \text{ koji svi imaju zbroj } 0.$$
<p>Podskupovi ne moraju pokriti cijeli $S$ – neki elementi mogu ostati neiskorišteni. Za punu masku $U$ vrijedi $dp[U] = k^*$: ako najbolji izbor ne pokriva sve, ostatak ima zbroj $0 - 0 = 0$ i neprazan je, pa bi bio još jedna skupina – proturječje s maksimalnošću; dakle najbolji izbor je podjela cijelog skupa.</p>
<p>Službeno rješenje navodi prijelaz po svim podmaskama, što bi dalo $O(3^m)$ ($3^{24} \approx 2.8 \cdot 10^{11}$ – previše), i napominje da je dovoljno gledati podmaske bez jednog bita:</p>
$$dp[S] = \max_{i \in S} dp[S \setminus \{i\}] + [\text{zbroj}(S) = 0], \qquad dp[\emptyset] = 0.$$
<p>Ovdje je $[\,\cdot\,]$ jednako $1$ ako uvjet vrijedi, inače $0$. Dokažimo da je taj prijelaz točan za $S \ne \emptyset$.</p>
<p><em>Monotonost.</em> Ako je $T \subseteq S$, onda je $dp[T] \le dp[S]$, jer je svaki izbor unutar $T$ ujedno izbor unutar $S$. Posebno $dp[S \setminus \{i\}] \le dp[S]$.</p>
<p><em>Slučaj $\text{zbroj}(S) \ne 0$.</em> Odabrani podskupovi zajedno imaju zbroj $0$, pa ne mogu pokriti cijeli $S$: neki element $i \in S$ ostaje neiskorišten. Isti izbor tada je valjan i unutar $S \setminus \{i\}$, pa je $dp[S \setminus \{i\}] \ge dp[S]$. S monotonošću: $\max_i dp[S \setminus \{i\}] = dp[S]$.</p>
<p><em>Slučaj $\text{zbroj}(S) = 0$.</em> Kao i za punu masku, najbolji izbor je podjela cijelog $S$ na $k = dp[S] \ge 1$ skupina.</p>
<ul>
<li>$\max_i dp[S \setminus \{i\}] \ge k - 1$: izbacimo bilo koji $i$; skupine koje ne sadrže $i$ (njih $k - 1$) ostaju netaknute unutar $S \setminus \{i\}$.</li>
<li>$dp[S \setminus \{i\}] \le k - 1$ za svaki $i$: kad bi unutar $S \setminus \{i\}$ postojalo $k$ disjunktnih skupina zbroja $0$, ostatak od $S$ (koji sadrži $i$, dakle neprazan je) imao bi zbroj $0$ i bio bi $(k+1)$-va skupina unutar $S$ – proturječje.</li>
</ul>
<p>Dakle $\max_i dp[S \setminus \{i\}] = k - 1$ i $dp[S] = k = (k-1) + 1$. $\square$</p>
<p>Budući da je $S \setminus \{i\}$ kao broj manji od $S$, dovoljno je maske obraditi redom $1, 2, \ldots, 2^m - 1$.</p>
<h3>6. Implementacija</h3>
<ul>
<li><strong>Zbrojevi podskupova:</strong> ako je $j$ najniži postavljeni bit maske $S$, a $S'$ maska bez tog bita (<code>S &amp; (S - 1)</code>), onda je $\text{zbroj}(S) = \text{zbroj}(S') + b_j$. Vrijednosti dosežu $24 \cdot 10^9$, pa treba 64-bitni tip (32-bitni bi se prelio i lažno prijavio zbroj $0$).</li>
<li><strong>Memorija:</strong> $2^{24}$ zbrojeva po $8$ bajtova je $128$ MiB; $dp$ je najviše $24$, pa stane u bajt ($16$ MiB). Ukupno oko $144$ MiB, unutar $512$ MiB. Niz <code>int</code>-ova za $dp$ nepotrebno bi potrošio još $64$ MiB.</li>
<li><strong>Prijelaz:</strong> prolazimo po postavljenim bitovima maske (<code>ostatak &amp;= ostatak - 1</code>), pa se obrađuje samo onoliko bitova koliko ih maska ima – u prosjeku $m/2$.</li>
<li><strong>Ispis:</strong> $m - dp[2^m - 1]$.</li>
</ul>
<h3>7. Rubni slučajevi</h3>
<ul>
<li><strong>Niz samih nula:</strong> svi $b_i = 0$, svaki je element svoja skupina, $k^* = m$ i odgovor je $0$.</li>
<li><strong>Elementi $b_i = 0$</strong> (jednaki susjedni $a_i$, ili $a_1 = 0$, ili $a_n = 0$): svaki je zasebna skupina i smanjuje odgovor za $1$; DP to radi sam jer je jednočlana maska sa zbrojem $0$ vrijedna $1$.</li>
<li><strong>Prazna maska</strong> se ne smije brojiti kao skupina ($dp[\emptyset] = 0$, iako joj je zbroj $0$).</li>
<li><strong>$n = 1$:</strong> $b = (a_1, -a_1)$; odgovor je $1$ ako je $a_1 \ne 0$, inače $0$.</li>
<li>Ne zaboravi element $b_{n+1} = -a_n$: bez njega zbroj nije $0$ i ne vidi se da operacija može „završiti” na kraju niza.</li>
</ul>
<h3>8. Složenost</h3>
<p>Vrijeme $O(m \cdot 2^m)$ uz $m = n + 1 \le 24$, tj. oko $2 \cdot 10^8$ jednostavnih koraka (lokalno oko $0.2$ s); memorija $O(2^m)$.</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($n \le 8$; male vrijednosti, nizovi složeni od nekoliko intervala, mnogo nula, slučajne vrijednosti do $10^9$) protiv brute forcea koji isprobava sve podjele niza razlika na skupine zbroja $0$, a za $n \le 5$ dodatno BFS-om po stvarnim operacijama potvrđuje isti broj; 3 velika testa ($n = 23$: slučajne vrijednosti do $10^9$, vrijednosti $0..3$, niz složen od $11$ intervala) najviše $0.19$ s uz ograničenje od $4$ s, memorija oko $144$ MiB.''',
}
