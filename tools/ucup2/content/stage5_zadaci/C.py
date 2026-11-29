# -*- coding: utf-8 -*-
"""2nd Universal Cup, Stage 5: Northern – zadatak C (Courses)."""

PROBLEM = {
    'letter': 'C',
    'title': 'Courses',
    'title_hr': 'Tečajevi',
    'slug': 'C_courses',
    'tl': '15 s',
    'ml': '1024 MiB',
    'statement': r'''
<p>Mali Miša želi promijeniti svoj IQ (na početku mu je IQ jednak $0$). Na internetu je pronašao $m$ vrsta tečajeva. Tečaj $i$-te vrste stoji $c_i$ bitcoina, mijenja mu IQ za $d_i$ ($d_i$ može biti negativan, tj. IQ se nakon tečaja može i smanjiti), a postoji $n_i$ različitih tečajeva $i$-te vrste. Autori tečajeva žele zaraditi, pa vrijedi $c_i \ge |d_i|$.</p>
<p>Miša želi dosegnuti IQ od barem $k$ (naravno, $k$ može biti negativan). Da bi ostvario svoj cilj, svakog će dana, sve do nekog dana, pohađati točno jedan tečaj. Isti se tečaj može pohađati više puta i svaki put utječe na Mišin IQ.</p>
<p>Miša trenutačno ima $n$ bitcoina. Zanima ga: na koliko načina može potrošiti točno $t$ bitcoina i na kraju imati IQ barem $k$, za svaki $1 \le t \le n$? Dva se načina smatraju različitima ako se razlikuju u broju dana učenja ili u tečaju pohađanom nekog dana (različiti tečajevi iste vrste također se smatraju različitima).</p>
<h3>Ulaz</h3>
<p>Prvi redak sadrži jedan cijeli broj $m$ ($0 \lt m \lt 100$): broj vrsta tečajeva.</p>
<p>Svaki od sljedećih $m$ redaka sadrži tri cijela broja $c_i$, $d_i$, $n_i$ ($0 \lt c_i \lt 10$, $|d_i| \le c_i$, $0 \le n_i \le 10^4$).</p>
<p>Na kraju, posljednji redak sadrži dva cijela broja $n$ i $k$ ($|k| \le n \le 3 \cdot 10^4$, $n \gt 0$).</p>
<h3>Izlaz</h3>
<p>Ispišite $n$ cijelih brojeva, svaki u svom retku. Broj u $i$-tom retku treba biti broj načina da se potroši točno $i$ bitcoina i postigne IQ barem $k$. Budući da ti brojevi mogu biti veliki, ispišite ih modulo $998\,244\,353$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>1
1 1 2
5 2</pre>
<p>Izlaz 1:</p>
<pre>0
4
8
16
32</pre>
<p>Ulaz 2:</p>
<pre>2
1 -1 1
1 1 2
4 2</pre>
<p>Izlaz 2:</p>
<pre>0
4
8
48</pre>
''',
    'hints': [
        r'''
<p>Kreni od očitog dinamičkog programiranja $dp[t][j]$ = broj nizova tečajeva ukupne cijene $t$ i ukupne promjene IQ-a $j$. Stanja ima oko $2n^2$, što je previše. Zapiši jedan „redak” tog DP-a kao polinom $F_t(x) = \sum_j dp[t][j]\,x^j$ (s pozitivnim i negativnim potencijama). Kako izgleda dvodimenzionalna funkcija izvodnica $\sum_t F_t(x)\,y^t$?</p>
''',
        r'''
<p>Ne trebaju nam pojedini koeficijenti od $F_t$, nego samo <em>zbroj</em> koeficijenata uz $x^j$ za $j \ge k$. Sjeti se diskretne Fourierove transformacije: koeficijenti polinoma stupnja manjeg od $N$ mogu se izraziti preko njegovih vrijednosti u $N$-tim korijenima jedinice. Dakle traženi je zbroj linearna kombinacija $\sum_s \lambda_s F_t(\omega^s)$ s koeficijentima $\lambda_s$ koji ne ovise o $t$. Modul $998\,244\,353$ ima korijene jedinice reda $2^{23}$.</p>
''',
        r'''
<p>Za fiksni broj $\omega^s$ niz $F_0(\omega^s), F_1(\omega^s), \ldots$ zadovoljava linearnu rekurziju reda najviše $\max c \le 9$, tj. $\sum_t F_t(\omega^s)\,y^t$ je racionalna funkcija $1/Q_s(y)$ s nazivnikom stupnja najviše $9$. Odgovor je zbroj oko $2n$ takvih razlomaka. Kako brzo zbrojiti mnogo razlomaka malog stupnja, ako nas zanima samo prvih $n+1$ koeficijenata rezultata?</p>
''',
    ],
    'tips': [
        r'''Kad se traži zbroj koeficijenata po nekom rasponu eksponenata (ili po ostatku eksponenta), a sam polinom je preskup, pomisli na <em>filtar korijena jedinice</em>: zbroj je linearna kombinacija vrijednosti polinoma u korijenima jedinice, a vrijednost u točki često je mnogo lakše opisati nego sve koeficijente.''',
        r'''Brojanje nizova sastavljenih od „koraka” s težinom daje funkciju izvodnicu $1/(1-P)$, gdje je $P$ funkcija izvodnica jednog koraka. Čim u $P$ uvrstiš brojeve umjesto svih varijabli osim jedne, dobiješ racionalnu funkciju, tj. linearnu rekurziju malog reda.''',
        r'''Zbroj mnogo razlomaka $\sum_s a_s(y)/b_s(y)$ malih stupnjeva računa se tehnikom „podijeli pa vladaj”: zbrajaj susjedne parove i svodi ih na zajednički nazivnik FFT/NTT množenjem. Ukupno $O(D \log^2 D)$ za zbroj stupnjeva $D$, umjesto kvadratnog.''',
        r'''Ako te zanima samo prvih $n+1$ koeficijenata reda potencija, sve međurezultate smiješ rezati modulo $y^{n+1}$; tako stupnjevi u „podijeli pa vladaj” nikad ne prijeđu $n$, a dijeljenje redova na kraju radi se jednom Newtonovom iteracijom.''',
    ],
    'solution': r'''
<p>Prema službenom rješenju autora. Prirodno dinamičko programiranje je $dp[i][j]$ sa stanjima „potrošeni novac” i „IQ”, uz prijelaze $dp[i][j] = \sum n_{c,d} \cdot dp[i-c][j-d]$; to radi u vremenu $n^2 (\max c)^2$, što je presporo.</p>
<p>Promotrimo funkciju izvodnicu $F_i(x) = \sum_j dp[i][j]\,x^j$. Za svaki $i \le n$ trebamo zbroj nekih koeficijenata od $F_i$. Prisjetimo se Fourierove transformacije: taj se zbroj koeficijenata može zapisati kao</p>
<p>$$\sum_t c_t\, F_i(\epsilon_t),$$</p>
<p>gdje su $\epsilon_t$ korijeni jedinice, a $c_t$ konstante koje ne ovise o $i$. Kako izgleda $F_i(\epsilon_t)$? Promotrimo funkciju izvodnicu $\sum_i F_i(\epsilon_t)\,y^i$: to je racionalna funkcija kojoj su stupnjevi brojnika i nazivnika najviše $\max c$ (konkretno $1 / (1 - \sum_i n_i\,\epsilon_t^{d_i}\,y^{c_i})$).</p>
<p>Preostaje izračunati linearnu kombinaciju takvih racionalnih funkcija, što se radi tehnikom „podijeli pa vladaj” (svođenjem na zajednički nazivnik uz brzo množenje polinoma), i na kraju razviti dobiveni razlomak u red do $y^n$. Složenost je $O(n \cdot \max c \cdot \log^2 n)$.</p>
''',
    'detailed': r'''
<h3>1. Polazno dinamičko programiranje</h3>
<p>„Način” je konačan niz tečajeva (redoslijed je bitan, jer se načini razlikuju po tečaju pohađanom određenog dana). Neka je $dp[t][j]$ broj nizova tečajeva čija je ukupna cijena točno $t$, a ukupna promjena IQ-a točno $j$. Vrijedi $dp[0][0] = 1$ (prazan niz), a za $t \ge 1$ niz razlikujemo po posljednjem tečaju: ako je on vrste $i$, možemo ga odabrati na $n_i$ načina, a ostatak niza ima cijenu $t - c_i$ i promjenu $j - d_i$:</p>
<p>$$dp[t][j] = \sum_{i=1}^{m} n_i \cdot dp[t - c_i][j - d_i].$$</p>
<p>Traženi odgovor za $t$ je $\sum_{j \ge k} dp[t][j]$. Zbog uvjeta $|d_i| \le c_i$ ukupna promjena IQ-a po apsolutnoj vrijednosti nikad ne prelazi ukupnu cijenu, pa je $dp[t][j] = 0$ za $|j| \gt t$. To ćemo svojstvo bitno koristiti: zanimaju nas samo $j \in [-n, n]$.</p>
<p>Stanja ima oko $n \cdot 2n = 1{,}8 \cdot 10^9$, a svako ima do $9 \cdot 19$ različitih prijelaza (različitih parova $(c, d)$), pa je izravni DP daleko prespor. On nam služi samo kao spora provjera (brute force).</p>
<h3>2. Funkcija izvodnica</h3>
<p><em>Funkcija izvodnica</em> niza brojeva je formalni red potencija kojem su ti brojevi koeficijenti; operacije nad nizovima (npr. rekurzije) postaju algebarske operacije nad redovima. Za svaki $t$ definiramo</p>
<p>$$F_t(x) = \sum_{j=-t}^{t} dp[t][j]\, x^j.$$</p>
<p>To je „polinom” u kojem se smiju pojaviti i negativne potencije od $x$ (Laurentov polinom). Jednom tečaju vrste $i$ pridružimo član $n_i\,x^{d_i}\,y^{c_i}$ i označimo</p>
<p>$$P(x, y) = \sum_{i=1}^{m} n_i\, x^{d_i}\, y^{c_i}.$$</p>
<p>Rekurzija iz 1. odjeljka kaže točno $F_t(x) = \sum_i n_i\,x^{d_i}\,F_{t-c_i}(x)$ za $t \ge 1$ (uz $F_t = 0$ za $t \lt 0$) i $F_0 = 1$. Pomnožimo s $y^t$ i zbrojimo po svim $t \ge 0$. Uz oznaku $H(x, y) = \sum_{t \ge 0} F_t(x)\,y^t$ dobivamo $H = 1 + P \cdot H$, odnosno</p>
<p>$$H(x, y) = \frac{1}{1 - P(x, y)} = 1 + P + P^2 + P^3 + \cdots$$</p>
<p>To je i kombinatorno jasno: $P^r$ je funkcija izvodnica nizova od točno $r$ tečajeva. Red je dobro definiran jer svaki član od $P$ sadrži barem $y^1$ (vrijedi $c_i \ge 1$), pa u koeficijent uz $y^t$ ulaze samo $P^0, \ldots, P^t$.</p>
<h3>3. Zbroj koeficijenata preko korijena jedinice</h3>
<p>Trebamo zbroj koeficijenata od $F_t$ uz $x^j$ za $k \le j \le n$ (veći $j$ ionako nemaju koeficijent). Poslužit ćemo se diskretnom Fourierovom transformacijom, ali ne nad kompleksnim brojevima, nego u polju ostataka modulo $p = 998\,244\,353$.</p>
<p><strong>Korijeni jedinice modulo $p$.</strong> Vrijedi $p - 1 = 2^{23} \cdot 7 \cdot 17$, a $g = 3$ je primitivni korijen modulo $p$ (njegove potencije daju sve ostatke različite od nule). Za svaku potenciju broja dva $N \le 2^{23}$ broj $\omega = g^{(p-1)/N}$ ima red točno $N$: $\omega^N = 1$ i $\omega^e \ne 1$ za $0 \lt e \lt N$. Takav $\omega$ zovemo <em>primitivni $N$-ti korijen jedinice</em>. Negativne potencije imaju smisla: $\omega^{-1} = \omega^{N-1}$.</p>
<p><strong>Lema (ortogonalnost).</strong> Za cijeli broj $e$ vrijedi $\sum_{s=0}^{N-1} \omega^{se} = N$ ako je $e$ djeljiv s $N$, a inače $0$.</p>
<p><strong>Dokaz.</strong> Ako $N \mid e$, svaki je pribrojnik $1$. Inače je $r = \omega^e \ne 1$, a zbroj je geometrijski:</p>
<p>$$(r - 1)\sum_{s=0}^{N-1} r^s = r^N - 1 = (\omega^N)^e - 1 = 0.$$</p>
<p>Kako je $r - 1 \ne 0$, a računamo u polju, zbroj je $0$. $\blacksquare$</p>
<p><strong>Izbor $N$.</strong> Uzmimo najmanju potenciju broja dva $N \ge 2n + 1$ (za $n = 3 \cdot 10^4$ to je $N = 65536$). Definirajmo konstante</p>
<p>$$\lambda_s = \frac{1}{N} \sum_{j=k}^{n} \omega^{-sj}, \qquad 0 \le s \lt N.$$</p>
<p><strong>Tvrdnja.</strong> Za svaki $0 \le t \le n$ vrijedi</p>
<p>$$\sum_{j \ge k} dp[t][j] = \sum_{s=0}^{N-1} \lambda_s\, F_t(\omega^s).$$</p>
<p><strong>Dokaz.</strong> Uvrstimo definicije i zamijenimo redoslijed zbrajanja:</p>
<p>$$\sum_{s} \lambda_s F_t(\omega^s) = \sum_{j'=-t}^{t} dp[t][j'] \sum_{j=k}^{n} \frac{1}{N}\sum_{s=0}^{N-1} \omega^{s(j'-j)}.$$</p>
<p>Po lemi je unutarnji zbroj po $s$ (podijeljen s $N$) jednak $1$ ako $N \mid j' - j$, inače $0$. Budući da su $j', j \in [-n, n]$, vrijedi $|j' - j| \le 2n \lt N$, pa je $N \mid j' - j$ samo za $j' = j$. Dakle svaki $dp[t][j']$ ulazi s koeficijentom $1$ ako je $k \le j' \le n$, a inače s $0$. $\blacksquare$</p>
<p>Ovdje se vidi zašto je nužno $N \gt 2n$: s manjim $N$ različiti bi se eksponenti „preklopili” modulo $N$ i pribrojili bismo krive koeficijente. Bitno je i da $\lambda_s$ ne ovisi o $t$.</p>
<p><strong>Računanje $\lambda_s$.</strong> Neka je $L = n - k + 1$ broj dopuštenih vrijednosti IQ-a. Za $s = 0$ je $\lambda_0 = L / N$. Za $s \ne 0$ je $r = \omega^{-s} \ne 1$, pa je zbroj geometrijski:</p>
<p>$$\lambda_s = \frac{1}{N} \cdot \frac{r^{k}\,(r^{L} - 1)}{r - 1}.$$</p>
<p>Sve potencije od $\omega$ unaprijed spremimo u tablicu ($r^k = \omega^{(-sk) \bmod N}$, pri čemu ostatak treba svesti u $[0, N)$ jer $k$ može biti negativan), a dijeljenje je množenje modularnim inverzom.</p>
<h3>4. Vrijednosti u jednoj točki zadovoljavaju kratku rekurziju</h3>
<p>Pojedine polinome $F_t$ ne možemo si priuštiti, ali za čvrsti broj $\omega^s$ niz vrijednosti $F_0(\omega^s), F_1(\omega^s), \ldots$ vrlo je jednostavan. Uvrštavanje $x = \omega^s$ čuva zbrajanje i množenje, pa iz $H = 1/(1-P)$ slijedi</p>
<p>$$\sum_{t \ge 0} F_t(\omega^s)\, y^t = \frac{1}{Q_s(y)},$$</p>
<p>$$Q_s(y) = 1 - \sum_{i=1}^{m} n_i\, \omega^{s d_i}\, y^{c_i}.$$</p>
<p>$Q_s$ je običan polinom u $y$ stupnja najviše $C = \max c_i \le 9$ sa slobodnim članom $1$. Funkcija oblika polinom kroz polinom zove se <em>racionalna funkcija</em>; ovo je drugi zapis činjenice da niz $F_t(\omega^s)$ zadovoljava linearnu rekurziju reda najviše $C$ (to je rekurzija iz 1. odjeljka u kojoj je dimenzija IQ-a „sažeta” u brojeve $\omega^{s d_i}$). Sve vrste tečajeva s istom cijenom $c$ pribrajaju se istom koeficijentu, pa $m$ ne utječe na stupanj.</p>
<p>Neka je $A(y) = \sum_{t \ge 0} a_t\, y^t$, gdje je $a_t$ odgovor za $t$. Iz tvrdnje 3. odjeljka, koeficijent po koeficijent:</p>
<p>$$A(y) \equiv \sum_{s=0}^{N-1} \frac{\lambda_s}{Q_s(y)} \pmod{y^{n+1}}.$$</p>
<p>(Jednakost vrijedi samo za koeficijente do $y^n$, jer je tvrdnja dokazana za $t \le n$; više nam i ne treba.) Razviti svaki razlomak zasebno stajalo bi $N \cdot n \cdot C \approx 1{,}8 \cdot 10^{10}$ operacija, što je i dalje previše, pa razlomke treba zbrojiti pametnije.</p>
<h3>5. Zbrajanje razlomaka tehnikom „podijeli pa vladaj”</h3>
<p>Dva se razlomka zbrajaju svođenjem na zajednički nazivnik:</p>
<p>$$\frac{B_1}{Q_1} + \frac{B_2}{Q_2} = \frac{B_1 Q_2 + B_2 Q_1}{Q_1 Q_2}.$$</p>
<p>Kad bismo razlomke pribrajali jedan po jedan, nazivnik bi rastao do stupnja $C \cdot N$ i svako bi množenje bilo skupo. Umjesto toga razlomke poredamo u listove potpunog binarnog stabla (njih $N$, potencija broja dva) i u svakom čvoru zbrojimo razlomke njegove djece. Čvor na visini $h$ pokriva $2^h$ listova, pa mu je nazivnik stupnja najviše $C \cdot 2^h$, a brojnik stupnja manjeg od toga (indukcijom: u listu je brojnik konstanta $\lambda_s$, a u formuli gore brojnik ima stupanj manji od stupnja nazivnika). Uvijek množimo polinome <em>podjednake</em> veličine, što je ključ učinkovitosti.</p>
<p><strong>Rezanje.</strong> Zanima nas samo $A(y)$ modulo $y^{n+1}$. Slobodni član svakog nazivnika je $1$ (umnožak polinoma sa slobodnim članom $1$), pa je svaki nazivnik invertibilan kao red potencija, a prvih $n+1$ koeficijenata kvocijenta $B/Q$ ovisi samo o prvih $n+1$ koeficijenata od $B$ i $Q$. Isto vrijedi za zbroj i umnožak:</p>
<p>$$(a \bmod y^{n+1})(b \bmod y^{n+1}) \equiv ab \pmod{y^{n+1}}.$$</p>
<p>Zato u svakom čvoru smijemo zadržati samo prvih $n+1$ koeficijenata brojnika i nazivnika. Nakon rezanja brojnik i nazivnik više nisu „pravi” polinomi razlomka, ali kao redovi potencija modulo $y^{n+1}$ daju isti rezultat.</p>
<p><strong>Množenje polinoma.</strong> Polinome množimo NTT-om (<em>number theoretic transform</em>): to je brza Fourierova transformacija nad poljem ostataka modulo $p$, koja koristi iste korijene jedinice kao u 3. odjeljku. Dva polinoma ukupne duljine $D$ pomnoži u $O(D \log D)$: izračuna vrijednosti obaju polinoma u $D' \ge D$ korijena jedinice, pomnoži vrijednosti i vrati se inverznom transformacijom. Za jedan zbroj razlomaka trebaju četiri transformacije unaprijed ($B_1, Q_1, B_2, Q_2$) i dvije unatrag (brojnik i nazivnik), jer se izraz $B_1 Q_2 + B_2 Q_1$ može složiti već nad vrijednostima. Vrlo male polinome (pri dnu stabla) brže je množiti izravno.</p>
<h3>6. Dijeljenje redova potencija</h3>
<p>U korijenu stabla imamo $B(y)$ i $Q(y)$ (odrezane na $n+1$ koeficijenata) i trebamo $B/Q \bmod y^{n+1}$. Računamo inverz $R = 1/Q$ <em>Newtonovom iteracijom</em>: ako je $R_\ell$ inverz modulo $y^\ell$, tj. $Q R_\ell \equiv 1 \pmod{y^\ell}$, onda je</p>
<p>$$R_{2\ell} = R_\ell\,(2 - Q R_\ell) \bmod y^{2\ell}$$</p>
<p>inverz modulo $y^{2\ell}$. <strong>Dokaz.</strong> Zapišimo $1 - Q R_\ell = y^\ell E$. Tada je</p>
<p>$$1 - Q R_\ell (2 - Q R_\ell) = (1 - Q R_\ell)^2 = y^{2\ell} E^2,$$</p>
<p>što je $\equiv 0 \pmod{y^{2\ell}}$. $\blacksquare$</p>
<p>Krećemo od $R_1 = 1/Q(0) = 1$ i udvostručujemo preciznost dok ne dosegnemo $n + 1$. Duljine čine geometrijski niz, pa je ukupna cijena $O(n \log n)$. Na kraju je $A \equiv B \cdot R \pmod{y^{n+1}}$ i ispisujemo koeficijente uz $y^1, \ldots, y^n$.</p>
<h3>7. Cijeli algoritam</h3>
<ol>
<li>Odredi $N$ (najmanja potencija broja dva $\ge 2n + 1$), $\omega = 3^{(p-1)/N}$ i tablicu potencija $\omega^0, \ldots, \omega^{N-1}$.</li>
<li>Za svaki $s$ izračunaj $\lambda_s$ i koeficijente polinoma $Q_s$: za svaku vrstu $i$ od koeficijenta uz $y^{c_i}$ oduzmi $n_i\,\omega^{(s d_i) \bmod N}$. To je $O(N m)$ operacija.</li>
<li>Zbroji razlomke $\lambda_s / Q_s$ po razinama stabla, režući na $n+1$ koeficijenata.</li>
<li>Podijeli brojnik nazivnikom kao redove potencija i ispiši koeficijente.</li>
</ol>
<p><strong>Provjera na 2. primjeru.</strong> $P = y\,(x^{-1} + 2x)$, pa je $F_t = (x^{-1} + 2x)^t$. Za $t = 4$ i $k = 2$: koeficijent uz $x^4$ je $2^4 = 16$, uz $x^2$ je $\binom{4}{1} \cdot 2^3 = 32$, zbroj $48$. Za $t = 3$ brojimo samo $x^3$: $8$; za $t = 2$ samo $x^2$: $4$; za $t = 1$ najveći eksponent je $1 \lt 2$: $0$. Slaže se s izlazom.</p>
<h3>8. Rubni slučajevi</h3>
<ul>
<li><strong>Negativni $d_i$ i $k$.</strong> Eksponente $s d_i$, $-sk$ i $-sL$ treba svesti modulo $N$ u raspon $[0, N)$ prije čitanja iz tablice potencija; umnošci stanu u 64-bitni tip.</li>
<li><strong>$n_i = 0$.</strong> Takva vrsta ne pridonosi ničemu; $Q_s$ i dalje ima slobodni član $1$. Ako su svi $n_i = 0$, svi su odgovori $0$.</li>
<li><strong>$k = -n$.</strong> Tada je $L = 2n + 1$ i broje se svi nizovi; formula za $\lambda_s$ vrijedi bez promjene.</li>
<li><strong>Prazan niz.</strong> Pridonosi samo koeficijentu uz $y^0$, koji se ne ispisuje.</li>
<li><strong>Mali $n$.</strong> Za $n \lt 9$ polinome $Q_s$ treba odmah odrezati na $n+1$ koeficijenata.</li>
<li><strong>Više vrsta s istim $(c_i, d_i)$</strong> jednostavno se zbraja u isti koeficijent.</li>
</ul>
<h3>9. Složenost</h3>
<p>Na razini stabla u kojoj čvorovi pokrivaju $2^h$ listova ima $N / 2^h$ čvorova, svaki s polinomima duljine najviše $\min(C \cdot 2^h, n) + 1$. Ukupna duljina po razini je $O(C N)$, pa je cijena razine $O(C N \log N)$, a razina ima $\log_2 N$. Zajedno s pripremom listova i završnim dijeljenjem:</p>
<p>$$O(N m + C N \log^2 N) = O(n \cdot \max c \cdot \log^2 n).$$</p>
<p>Za $n = 3 \cdot 10^4$ to je $N = 65536$ razlomaka i šesnaest razina; memorija je $O(C N)$. Rješenje nema rekurzije: stablo se obrađuje razinu po razinu, odozdo prema gore.</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($m \le 6$, $n \le 40$, razni $k$ uključujući $\pm n$, vrste s $n_i = 0$ i $d_i \in \{0, \pm c_i\}$) protiv izravnog DP-a $dp[t][j]$ te dodatnih 40 srednjih testova ($n \le 700$, $m \le 12$) protiv istog DP-a, kako bi se provjerila i NTT grana zbrajanja razlomaka; 3 velika testa ($m = 99$, $n = 30000$, $n_i \le 10^4$; slučajni $k$, $k = -n$ i $k$ blizu $0$): najviše 1.75 s uz zadano ograničenje stress testa od 2 s, a službeno je ograničenje 15 s.''',
}
