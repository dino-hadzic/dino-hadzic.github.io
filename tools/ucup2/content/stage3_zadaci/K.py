# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 3: Binjiang – K. Sequence Shift"""

PROBLEM = {
    'letter': 'K',
    'title': 'Sequence Shift',
    'title_hr': 'Pomak niza',
    'slug': 'K_sequence_shift',
    'tl': '2.5 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Zadana su dva niza duljine $n$: $[a_1, a_2, \dots, a_n]$ i $[b_1, b_2, \dots, b_n]$. Vrijednost $f(a, b)$ definirana je kao $f(a, b) = \max\{a_i + b_i\}$, gdje je $1 \le i \le n$.</p>
<p>Niz $b$ može se pomicati. Bit će ti zadano $q$ operacija, a svaka se operacija sastoji od sljedeća dva koraka:</p>
<ul>
<li>Najprije se niz $b$ pomakne ulijevo za jedno mjesto i odbaci mu se prvi element, pa niz $b'$ postaje $[b'_1 = b_2,$ $b'_2 = b_3,$ $\dots,$ $b'_{n-1} = b_n]$.</li>
<li>Zatim se na krajnje desno mjesto niza $b$ doda $v$, pa niz $b'$ postaje $[b'_1 = b_2,$ $b'_2 = b_3,$ $\dots,$ $b'_{n-1} = b_n,$ $b'_n = v]$.</li>
</ul>
<p>Tvoj je zadatak odrediti vrijednost $f(a, b)$ prije prve operacije i nakon svake operacije.</p>
<h3>Ulaz</h3>
<p>Prvi redak ulaza sadrži dva cijela broja $n$ i $q$ ($1 \le n \le 1\,000\,000$, $0 \le q \le 1\,000\,000$): duljinu nizova i broj operacija.</p>
<p>Drugi redak sadrži $n$ cijelih brojeva $a_1, a_2, \dots, a_n$: niz $a$.</p>
<p>Treći redak sadrži $n$ cijelih brojeva $b_1, b_2, \dots, b_n$: početni niz $b$.</p>
<p>Svaki od sljedećih $q$ redaka sadrži jedan cijeli broj $v$: vrijednost koja se dodaje u toj operaciji. Vrijednost $v$ je šifrirana kako bi se nametnula obrada operacija redom (<em>online</em>).</p>
<p><strong>Zajamčeno je da su sve vrijednosti $a_i$, $b_i$ i $v$ odabrane jednoliko slučajno među cijelim brojevima iz raspona $[1, 10^9]$.</strong> Uvjet slučajnosti ne vrijedi za probni primjer (primjere), ali tvoje rješenje mora proći i njih.</p>
<p>Neka je $last$ prethodna vrijednost $f(a, b)$ koju si ispisao. Za svaku operaciju stvarna vrijednost $v$ jednaka je $v \oplus last$, gdje simbol „$\oplus$” označava operaciju bitovnog isključivog ILI (XOR). Napomena: gore navedena ograničenja vrijede za odgovarajuće parametre tek nakon dešifriranja; šifrirane vrijednosti ne podliježu tim ograničenjima.</p>
<h3>Izlaz</h3>
<p>Ispiši $q + 1$ redaka.</p>
<p>U prvi redak ispiši jedan cijeli broj: početnu vrijednost $f(a, b)$.</p>
<p>U $k$-ti redak ($2 \le k \le q + 1$) ispiši jedan cijeli broj: trenutačnu vrijednost $f(a, b)$ nakon $(k-1)$-ve operacije.</p>
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>5 3
1 4 3 2 5
7 5 8 3 2
3
6
4</pre>
<p>Izlaz:</p>
<pre>11
13
16
25</pre>
''',
    'hints': [
        r'''
<p>Zamisli jedan dugačak niz $B$ koji se sastoji od početnog $b$ i svih kasnije dodanih brojeva. Koji su elementi $a_i$ i $B_j$ „jedan ispod drugoga” nakon $t$ operacija? Ako znaš par $(i, j)$, znaš li odmah i trenutak $t$ u kojem će taj par sudjelovati u maksimumu?</p>
''',
        r'''
<p>Brojevi su slučajni iz $[1, 10^9]$, a maksimum se uzima po $n$ parova. Koliko je vjerojatno da je odgovor malen, recimo ispod $1.9 \cdot 10^9$? Ako je odgovor gotovo uvijek blizu $2 \cdot 10^9$, koji parovi $(a_i, B_j)$ uopće mogu biti odgovor?</p>
''',
        r'''
<p>Odaberi prag $lim$ i unaprijed (čim $B_j$ stigne) obradi samo parove sa zbrojem $a_i + B_j \ge lim$ – njih za jedan $B_j$ nalaziš prolazom po silazno sortiranom nizu $a$. Što napraviti u rijetkom slučaju kad u nekom trenutku nijedan par ne prelazi prag? Kako odabrati $lim$ da ni „dobrih” parova ni takvih rijetkih slučajeva ne bude previše?</p>
''',
    ],
    'tips': [
        r'''<strong>Jamstvo slučajnih podataka je dio zadatka, ne ukras.</strong> Kad piše da su ulazi jednoliko slučajni, gotovo uvijek se traži algoritam čija je <em>točnost</em> bezuvjetna, a samo je <em>brzina</em> očekivana: brzi put za tipičan slučaj i spora, ali sigurna rezerva za rijedak.''',
        r'''<strong>Prag + rezerva.</strong> Kod maksimuma (ili minimuma) mnogo slučajnih veličina odgovor je gotovo sigurno u „repu” razdiobe. Obradi samo kandidate iznad praga; ako ih nema, izračunaj grubom silom. Prag biraš tako da se cijena kandidata i (vjerojatnost neuspjeha) $\times$ (cijena grube sile) uravnoteže – tipično vjerojatnost neuspjeha reda $1/n$ i kandidata $O(\log n)$ po upitu.''',
        r'''<strong>Promijeni indeksiranje da se pomak pretvori u razliku indeksa.</strong> Umjesto da se niz stvarno pomiče, zapiši sve elemente u jedan dugačak niz; par $(i, j)$ tada pripada točno jednom trenutku $t = j - i$, pa se doprinosi mogu upisati unaprijed.''',
        r'''Vjerojatnost da <em>nijedan</em> od $n$ nezavisnih događaja vjerojatnosti $P$ ne nastupi je $(1-P)^n \le e^{-nP}$; za $P = \frac{c \ln n}{n}$ to je $n^{-c}$. Ova ocjena dovoljna je za većinu analiza slučajnih algoritama na natjecanjima.''',
    ],
    'solution': r'''
<p>Neka je $lim$ = ($k$-ta najveća vrijednost niza $a$) + ($k$-ta najveća vrijednost niza $b$, uključujući i $q$ kasnije dodanih brojeva). Neka je $ans_i$ odgovor nakon $i$-te operacije; na početku je svih $q+1$ vrijednosti $ans$ jednako $0$.</p>
<p>Svaki put kad se na kraj niza $b$ doda novi broj $v$, prolazimo po nizu $a$ od najveće vrijednosti prema manjima, po svim $a_i$ za koje je $a_i + v \ge lim$, i ažuriramo odgovarajuću vrijednost $ans$. Ako je odgovor koji treba ispisati barem $lim$, pripadni $ans$ nije $0$ i samo ga ispišemo; inače trenutačni odgovor izračunamo grubom silom u $O(n)$.</p>
<p>Ako je $k$ premalen, grubu silu pozivamo prečesto; ako je prevelik, previše je parova s $a_i + v \ge lim$. Treba odabrati $k$ tako da su oba očekivanja razumna. Radi lakšeg izvoda neka je $m = n + q$, pretpostavimo (ekvivalentno) da su svi brojevi jednoliko slučajni iz $[0, 1]$ i da tražimo minimum umjesto maksimuma. Tada je $lim \approx \frac{k}{n} + \frac{k}{m}$.</p>
<p>Očekivani broj $E$ parova s $a_i + b_j \le lim$ (zamijenimo $a_i \approx \frac{i}{n}$, $b_j \approx \frac{j}{m}$ za sortirane nizove):</p>
$$E \approx \sum_{i=1}^{n}\sum_{j=1}^{m}\left[\frac{i}{n} + \frac{j}{m} \le \frac{k}{n} + \frac{k}{m}\right]$$
$$\approx \frac{\left(1 + \frac{n}{m}\right)k\left(\frac{km}{n} + k\right)}{2} = \frac{k^2 (n+m)^2}{2nm}.$$
<p>Vjerojatnost da jedan par zadovoljava $a_i + b_j \le lim$ je $P = \frac{E}{nm}$. Jedan odgovor ovisi o $n$ parova, pa je vjerojatnost da nijedan od njih ne zadovoljava uvjet $(1-P)^n$; tada trošimo $O(n)$ na grubu silu. Odgovora je $q + 1 = m - n + 1$, pa je ukupno očekivano vrijeme</p>
$$T = E + (m - n + 1)\, n \left(1 - \frac{E}{nm}\right)^{n}.$$
<p>Da minimiziramo $T$, deriviramo po $E$ i izjednačimo s nulom:</p>
$$1 - (m-n+1)\,\frac{n}{m}\left(1 - \frac{E}{nm}\right)^{n-1} = 0,$$
$$\frac{E}{nm} = 1 - \left(\frac{m}{n(m-n+1)}\right)^{\frac{1}{n-1}}.$$
<p>Odatle dobivamo optimalni $E$, a zatim i optimalni $k$. Uz $q = tn$, $m = (t+1)n$ i razvoj u Puiseuxov red oko $\frac1n \to 0$ (tj. $n \to \infty$) dobivamo</p>
$$E = (t+1)\,n \ln\frac{tn}{t+1} + o(1) = O\!\left(m \log \frac{nq}{m}\right) = O(m \log m),$$
$$T - E = \frac{(t+1)(tn+1)}{t} + o(1) = O\!\left(\frac{m(q+1)}{q}\right) = O(m).$$
<p>Očekivana složenost je dakle $O(m \log m)$, a iz $E \approx \frac{k^2(n+m)^2}{2nm}$ slijedi približna vrijednost</p>
$$k \approx \frac{m}{n+m}\sqrt{2n \ln \frac{nq}{m}}.$$
<p>Stvarni $E$ kao funkcija od $k$ poprima samo diskretne vrijednosti, ali razlika susjednih je reda $O(m)$ pa to ne utječe bitno na složenost; prikladan $k$ može se naći i binarnim pretraživanjem prema željenom $E$.</p>
''',
    'detailed': r'''
<h3>1. Preformulacija: jedan dugačak niz</h3>
<p>Stvarno pomicanje niza $b$ samo smeta. Umjesto toga zapišimo sve brojeve koji će ikad biti u $b$ u jedan niz $B_1, B_2, \dots, B_m$ duljine $m = n + q$: prvih $n$ elemenata je početni niz $b$, a $B_{n+t}$ je (dešifrirani) broj dodan u $t$-toj operaciji. Nakon $t$ operacija niz $b$ je upravo prozor $B_{t+1}, B_{t+2}, \dots, B_{t+n}$, pa je traženi odgovor</p>
$$odg(t) = \max_{1 \le i \le n} \left(a_i + B_{i+t}\right)$$
<p>za $t = 0, 1, \dots, q$.</p>
<p>Važna posljedica: par $(a_i, B_j)$ nalazi se „jedan ispod drugoga” u točno jednom trenutku, $t = j - i$ (ako je $0 \le j - i \le q$; inače nikad). Dakle svaki par doprinosi točno jednom odgovoru i čim znamo $B_j$, znamo i kojem.</p>
<p>Izravno računanje svakog $odg(t)$ traje $O(n)$, ukupno $O(nq) = 10^{12}$ – previše. Šifriranje s $last$ znači da $B_{n+t}$ saznajemo tek kad ispišemo $odg(t-1)$, pa odgovore moramo računati redom (<em>online</em>) i ne možemo unaprijed pročitati cijeli $B$.</p>
<h3>2. Ključno opažanje: odgovor je gotovo uvijek velik</h3>
<p>Za opće nizove zadatak je težak (to je „$(\max,+)$-konvolucija”, za koju se ne zna bitno brži algoritam od kvadratnog). No ovdje su svi brojevi slučajni iz $[1, 10^9]$, a maksimum se uzima po čak $n$ parova. Među $n$ slučajnih parova gotovo sigurno postoji neki u kojem su <em>oba</em> broja velika, pa je $odg(t)$ vrlo blizu $2 \cdot 10^9$. Parovi s malim zbrojem zato praktički nikad nisu odgovor i ne želimo na njih trošiti vrijeme.</p>
<p>Odaberimo broj $lim$ (<strong>prag</strong>) i nazovimo par $(i, j)$ <strong>teškim</strong> ako je $a_i + B_j \ge lim$.</p>
<h3>3. Algoritam</h3>
<p>Držimo polje $ans[0..q]$, na početku sve nule. $ans[t]$ će biti najveći zbroj teškog para koji pripada trenutku $t$ (ili $0$ ako takvog para još nema).</p>
<ol>
<li><strong>Priprema.</strong> Sortiramo indekse niza $a$ silazno po vrijednosti.</li>
<li><strong>Dolazak elementa $B_j$</strong> (za $j \le n$ pri čitanju početnog niza, za $j = n + t$ u $t$-toj operaciji). Prolazimo po sortiranom nizu $a$ od najvećeg prema manjima i stajemo čim je $a_i + B_j \lt lim$. Za svaki posjećeni $i$ izračunamo $t' = j - i$ i, ako je $0 \le t' \le q$, postavimo $ans[t']$ na veći od brojeva $ans[t']$ i $a_i + B_j$.</li>
<li><strong>Odgovor za trenutak $t$.</strong> Ako je $ans[t] \ne 0$, ispišemo $ans[t]$. Inače izračunamo $\max_i (a_i + B_{i+t})$ izravno u $O(n)$ („gruba sila”).</li>
</ol>
<p>Budući da je niz $a$ sortiran silazno, teški parovi s fiksnim $B_j$ čine <em>početni dio</em> (prefiks) sortiranog niza: ako je $a_i + B_j \lt lim$, onda je to istina i za sve manje $a$. Zato korak 2 traje (broj teških parova s $B_j$) $+ 1$.</p>
<h3>4. Točnost ne ovisi o slučajnosti</h3>
<p><strong>Tvrdnja.</strong> Algoritam ispisuje točan odgovor za <em>svaki</em> ulaz i <em>svaki</em> $lim$.</p>
<p><strong>Dokaz.</strong> Promotrimo trenutak $t$. Svi parovi koji mu pripadaju su $(i, i+t)$ za $1 \le i \le n$, a najveći indeks $j$ među njima je $n + t$ – to je element koji je upravo stigao. Dakle u trenutku kad odgovaramo za $t$, korak 2 je već izvršen za sve $B_j$ koji sudjeluju, pa je svaki teški par trenutka $t$ već upisan u $ans[t]$. Kako su svi zbrojevi barem $2$, vrijednost $0$ znači „nema teškog para”.</p>
<ul>
<li>Ako je $ans[t] \ne 0$, to je najveći zbroj među teškim parovima trenutka $t$. Svi ostali parovi imaju zbroj $\lt lim \le ans[t]$, pa je $ans[t]$ doista maksimum svih parova.</li>
<li>Ako je $ans[t] = 0$, računamo maksimum izravno, što je točno po definiciji.</li>
</ul>
<p>Zato algoritam radi i na probnom primjeru, koji nije slučajan: ondje je $n = 5$ pa je gruba sila ionako trenutačna. Slučajnost ulaza trebamo samo za ocjenu <em>vremena</em>.</p>
<h3>5. Koliko to traje? Dva suprotstavljena troška</h3>
<p>Vrijeme (bez sortiranja i čitanja) je zbroj dvaju dijelova:</p>
<ul>
<li>$E$ = ukupan broj teških parova $(i, j)$, $1 \le i \le n$, $1 \le j \le m$ (korak 2);</li>
<li>$n \cdot$ (broj trenutaka $t$ bez ijednog teškog para) (korak 3).</li>
</ul>
<p>Visok prag znači malo teških parova, ali čestu grubu silu; nizak prag obrnuto. Izračunajmo oba očekivanja.</p>
<p><strong>Normalizacija.</strong> Stavimo $x_i = \frac{10^9 - a_i}{10^9}$ i $y_j = \frac{10^9 - B_j}{10^9}$. To su („udaljenosti od vrha”) nezavisni brojevi praktički jednoliko raspoređeni na $[0, 1]$. Prag zapišimo kao $lim = 2 \cdot 10^9 - s \cdot 10^9$; par je težak točno kad je $x_i + y_j \le s$. Tako je maksimum postao minimum, baš kao u službenom rješenju.</p>
<p><strong>Vjerojatnost da je jedan par težak.</strong> Točka $(x, y)$ jednoliko je raspoređena u jediničnom kvadratu, a uvjet $x + y \le s$ (za $s \le 1$) opisuje pravokutni trokut s katetama duljine $s$. Vjerojatnost je njegova površina:</p>
$$P = \frac{s^2}{2}.$$
<p>(Brojevi su zapravo cijeli, pa je točna vjerojatnost $\frac{(d+1)(d+2)}{2 \cdot 10^{18}}$ za $d = 2\cdot 10^9 - lim$; to je barem $\frac{s^2}{2}$ i veće od toga za zanemarivo malo.)</p>
<p><strong>Očekivani broj teških parova.</strong> Parova ima $nm$, pa je po linearnosti očekivanja $E = nmP$.</p>
<p><strong>Vjerojatnost grube sile.</strong> Fiksirajmo trenutak $t$. Njegovi parovi su $(a_1, B_{1+t}),$ $(a_2, B_{2+t}),$ $\dots,$ $(a_n, B_{n+t})$. Nikoja dva para nemaju zajednički element, pa su događaji „par je težak” <em>nezavisni</em>. Vjerojatnost da nijedan nije težak je stoga točno</p>
$$(1 - P)^n \le e^{-nP},$$
<p>gdje smo upotrijebili nejednakost $1 - P \le e^{-P}$. (Šifriranje ne kvari nezavisnost: dešifrirane vrijednosti su po uvjetu zadatka slučajne.) Trenutaka ima $q + 1$, pa je očekivani trošak grube sile najviše $(q+1)\, n\, e^{-nP}$.</p>
<p>Ukupno očekivano vrijeme je</p>
$$T(P) \le nmP + (q+1) n e^{-nP}.$$
<h3>6. Izbor praga</h3>
<p>Prvi pribrojnik raste s $P$, drugi pada. Minimum nalazimo deriviranjem po $P$:</p>
$$nm - (q+1)\, n^2 e^{-nP} = 0,$$
$$e^{-nP} = \frac{m}{n(q+1)},$$
$$P = \frac{1}{n}\ln\frac{n(q+1)}{m}.$$
<p>Uvrštavanjem:</p>
$$E = nmP = m \ln\frac{n(q+1)}{m}$$
$$\le m \ln m,$$
$$(q+1) n e^{-nP} = \frac{(q+1) n m}{n(q+1)}$$
$$= m.$$
<p>Dakle uz ovaj izbor svaki element $B_j$ ima u prosjeku $O(\log m)$ teških parova, a gruba sila se ukupno pozove očekivano oko $\frac{m}{n}$ puta (trošak $m$). Ukupno očekivano vrijeme je $O(m \log m)$, uz $O(n \log n)$ za sortiranje.</p>
<p>Službeno rješenje računa s točnim $(1-P)^n$ umjesto $e^{-nP}$ i dobiva isti rezultat u obliku $E \approx m \ln\frac{nq}{m}$, $T - E \approx \frac{m(q+1)}{q}$; razlika između $q$ i $q+1$ pod logaritmom je nebitna.</p>
<p><strong>Veza s brojem $k$ iz službenog rješenja.</strong> Ondje je prag zadan kao zbroj $k$-te najveće vrijednosti niza $a$ i $k$-te najveće vrijednosti cijelog niza $B$. Među $n$ slučajnih brojeva $k$-ti najveći je približno $10^9\left(1 - \frac{k}{n}\right)$, a među $m$ brojeva $10^9\left(1 - \frac{k}{m}\right)$, pa je to isto što i</p>
$$s = \frac{k}{n} + \frac{k}{m} = \frac{k(n+m)}{nm}.$$
<p>Odatle $E = nm \cdot \frac{s^2}{2} = \frac{k^2(n+m)^2}{2nm}$, točno formula iz službenog rješenja, a iz $nP = \ln\frac{nq}{m}$ slijedi $k = \frac{m}{n+m}\sqrt{2n\ln\frac{nq}{m}}$. Budući da zbog šifriranja buduće elemente niza $B$ ne znamo unaprijed, u kodu prag ne određujemo iz stvarnih $k$-tih najvećih vrijednosti, nego izravno iz $s$: zadamo $L = nP$ i izračunamo</p>
$$s = \sqrt{\frac{2L}{n}},$$
$$lim = \left\lceil 2\cdot 10^9 - s \cdot 10^9 \right\rceil.$$
<p>To je isti prag (do na slučajna odstupanja $k$-tih vrijednosti od njihova očekivanja), a analiza iz odjeljka 5 za fiksan $lim$ vrijedi doslovno.</p>
<h3>7. Rubni slučajevi izbora praga</h3>
<p>U kodu uzimamo $L = \max\left(1,\ \ln\frac{nq}{m}\right)$, a za $q = 0$ jednostavno $L = 1$.</p>
<ul>
<li>Za $q \ge 1$ vrijedi $e^{-L} \le \frac{m}{nq}$, pa je očekivani trošak grube sile najviše $(q+1)\, n \cdot \frac{m}{nq} \le 2m$. Za $q = 0$ imamo jedan jedini odgovor i najviše jednu grubu silu, $O(n)$.</li>
<li>Donja granica $L \ge 1$ pokriva slučajeve u kojima je $\ln\frac{nq}{m}$ malen ili negativan (npr. $q = 1$ ili $n = 1$). Tada je $E \le nm \cdot \frac{L}{n}$ i dalje $O(m)$.</li>
<li>Formula $P = \frac{s^2}{2}$ vrijedi za $s \le 1$. Kako je $L \le \max(1, \ln n)$, uvjet $s = \sqrt{2L/n} \le 1$ ispunjen je za sve $n \ge 2$. Za $n = 1$ teških parova ionako ima najviše $m$, a „gruba sila” je $O(1)$, pa je sve linearno. Ako bi ispalo $s \ge 2$, stavljamo $lim = 0$ (svi su parovi teški).</li>
<li>Kad je $n$ malen (npr. $n = 10$, $q = 10^6$), teških parova ima najviše $nm$, a gruba sila stoji samo $n$ po pozivu – oba su troška $O(nm)$ s malim $n$, odnosno i dalje unutar ocjene $O(m \log m)$.</li>
</ul>
<h3>8. Primjer</h3>
<p>U probnom primjeru je $a = [1, 4, 3, 2, 5]$, $b = [7, 5, 8, 3, 2]$. Početni odgovor je $\max(8, 9, 11, 5, 7)$ $= 11$. Prva šifrirana vrijednost je $3$, stvarna je $3 \oplus 11 = 8$, pa je $b = [5, 8, 3, 2, 8]$ i odgovor $\max(6, 12, 6, 4, 13) = 13$. Zatim $6 \oplus 13 = 11$, $b = [8, 3, 2, 8, 11]$, odgovor $16$. Na kraju $4 \oplus 16 = 20$, $b = [3, 2, 8, 11, 20]$, odgovor $5 + 20 = 25$. U zapisu s dugačkim nizom: $B = [7, 5, 8, 3, 2, 8, 11, 20]$, a npr. par $(a_5, B_8)$ pripada trenutku $t = 8 - 5 = 3$.</p>
<h3>9. Implementacija</h3>
<ul>
<li>Zbroj dvaju brojeva ide do $2 \cdot 10^9$, što ne stane u 32-bitni tip s predznakom: zbrojeve računamo u <code>long long</code>, a $ans$ čuvamo kao <code>unsigned</code> (stane do $\approx 4.29 \cdot 10^9$) radi uštede memorije.</li>
<li>Šifrirana vrijednost $v \oplus last$ može biti veća od $10^9$ (jer $last$ ide do $2\cdot 10^9$), pa je čitamo u <code>long long</code> i tek nakon XOR-a spremamo.</li>
<li>Pri obradi $B_j$ provjeravamo $0 \le j - i \le q$: parovi s $j \lt i$ nikad nisu poravnati, a za početne elemente može biti i $j - i \gt q$.</li>
<li>Uz silazno sortirane indekse čuvamo i same vrijednosti u posebnom polju, tako da je prolaz po prefiksu slijedan u memoriji; jedini „skok” je upis u $ans[j - i]$.</li>
<li>Ulaz ima do $3 \cdot 10^6$ brojeva, a izlaz do $10^6 + 1$ – nužno je brzo čitanje (vlastiti čitač preko <code>fread</code>) i ispis u jednom komadu. To je dopušteno iako je zadatak „online”: ulaz je već cijeli u datoteci, samo ga ne možemo <em>dešifrirati</em> unaprijed.</li>
</ul>
<h3>10. Složenost</h3>
<p>Očekivano vrijeme $O(n \log n + m \log m)$ za slučajne ulaze, gdje je $m = n + q$ (za $n = q = 10^6$ to je oko $2.6 \cdot 10^7$ upisa teških parova i tek nekoliko poziva grube sile). U najgorem slučaju (neslučajan ulaz) vrijeme može biti $O(nm)$, ali je odgovor i tada točan. Memorija je $O(n + q)$.</p>
''',
    'verified': r'''uzorak 1/1; 300 slučajnih malih testova protiv brute forcea $O(nq)$ (uključujući neslučajne ulaze s izjednačenim i ekstremnim vrijednostima te $n$ do $400$, gdje se koriste i prag i gruba sila); 9 velikih slučajnih testova (npr. $n = q = 10^6$; $n = 10^6$ uz $q \in \{0, 1000\}$; $n \in \{1, 10, 1000, 30000\}$ uz $q = 10^6$), najviše $0.36$ s uz ograničenje $2.5$ s, od čega je pet s manjim $n \cdot q$ dodatno uspoređeno s brute forceom.''',
}
