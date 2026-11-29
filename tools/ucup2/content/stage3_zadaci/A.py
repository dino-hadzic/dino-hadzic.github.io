# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 3: Binjiang – A. Almost Prefix Concatenation"""

PROBLEM = {
    'letter': 'A',
    'title': 'Almost Prefix Concatenation',
    'title_hr': 'Nadovezivanje skoro prefiksa',
    'slug': 'A_almost_prefix_concatenation',
    'tl': '3 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Niz znakova (string) $A = a_1a_2\cdots a_n$ duljine $n$ nastaje nadovezivanjem $n$ znakova $a_1, a_2, \dots, a_n$, a njegovu duljinu označavamo s $|A|$. Slično, nadovezivanje dvaju nizova $A = a_1a_2\cdots a_n$ i $B = b_1b_2\cdots b_m$ je niz $a_1a_2\cdots a_nb_1b_2\cdots b_m$, koji označavamo s $A + B$.</p>
<p>Udaljenost uređivanja (<em>edit distance</em>) između dvaju nizova $A = a_1a_2\cdots a_n$ i $B = b_1b_2\cdots b_n$ iste duljine $n$ je broj indeksa $i$ za koje vrijedi $a_i \ne b_i$.</p>
<p>Niz $A$ koji čini prvih $k$ znakova nekog drugog niza $B$ ($k \le |B|$) zovemo $k$-tim prefiksom niza $B$, a niz $P$ zovemo <strong>skoro prefiksom</strong> niza $Q$ ako je $|P| \le |Q|$ i udaljenost uređivanja između $P$ i $|P|$-tog prefiksa niza $Q$ iznosi najviše $1$.</p>
<p>Zadana su dva niza $S$ i $T$ koji se sastoje od malih slova engleske abecede. Treba pronaći sve načine da se $S$ podijeli na više dijelova tako da je svaki dio neprazan skoro prefiks niza $T$, te ispisati zbroj kvadrata broja dijelova po svim tim načinima, modulo $998244353$. Formalnije, neka je $S = P_1 + P_2 + \ldots + P_n$ jedan mogući način; treba izračunati</p>
$$\Biggl(\ \sum_{\substack{S = P_1 + P_2 + \ldots + P_n \\ \forall i:\ P_i \text{ je skoro} \\ \text{prefiks od } T}} n^2 \Biggr) \bmod p,$$
<p>gdje je $p = 998\,244\,353$.</p>
<h3>Ulaz</h3>
<p>Prvi redak ulaza sadrži niz $S$ ($1 \le |S| \le 1\,000\,000$) koji se sastoji samo od malih slova engleske abecede.</p>
<p>Sljedeći redak sadrži niz $T$ ($1 \le |T| \le 1\,000\,000$) koji se sastoji samo od malih slova engleske abecede.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s jednim cijelim brojem: zbroj kvadrata broja dijelova po svim načinima, modulo $998\,244\,353$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>ababaab
aba</pre>
<p>Izlaz 1:</p>
<pre>473</pre>
<p>Ulaz 2:</p>
<pre>ac
ccpc</pre>
<p>Izlaz 2:</p>
<pre>5</pre>
<h3>Napomena</h3>
<p>U prvom primjeru ($S = \texttt{ababaab}$, $T = \texttt{aba}$) postoji $19$ načina podjele:</p>
<ul>
<li>$1$ način s $3$ dijela, a to je $\texttt{ab} + \texttt{aba} + \texttt{ab}$;</li>
<li>$6$ načina s $4$ dijela, primjerice $\texttt{a} + \texttt{b} + \texttt{aba} + \texttt{ab}$;</li>
<li>$7$ načina s $5$ dijelova, primjerice $\texttt{a} + \texttt{b} + \texttt{ab} + \texttt{a} + \texttt{ab}$;</li>
<li>$4$ načina sa $6$ dijelova, primjerice $\texttt{a} + \texttt{b} + \texttt{a} + \texttt{b} + \texttt{a} + \texttt{ab}$;</li>
<li>$1$ način sa $7$ dijelova, a to je $\texttt{a} + \texttt{b} + \texttt{a} + \texttt{b} + \texttt{a} + \texttt{a} + \texttt{b}$.</li>
</ul>
<p>Stoga je rezultat za prvi primjer</p>
$$\begin{aligned}&(3^2 + 6 \cdot 4^2 + 7 \cdot 5^2 \\ &\quad + 4 \cdot 6^2 + 7^2) \bmod p = 473,\end{aligned}$$
<p>uz $p = 998244353$.</p>
''',
    'hints': [
        r'''
<p>Fiksiraj mjesto u $S$ na kojem počinje jedan dio. Ako je dio duljine $\ell$ skoro prefiks od $T$, što možeš reći o kraćim dijelovima s istim početkom? Kako izgleda skup svih dopuštenih krajeva tog dijela?</p>
''',
        r'''
<p>Za svaki početak $i$ dovoljan je jedan broj: duljina najduljeg skoro prefiksa koji počinje u $i$. Smiješ „pogriješiti” jednom – idi dok se znakovi podudaraju, preskoči prvi znak koji se ne podudara i nastavi dok se opet podudaraju. Obje dionice su upiti „najdulji zajednički prefiks dvaju sufiksa” (hash + binarno pretraživanje).</p>
''',
        r'''
<p>Zbroj od $n^2$ ne možeš izravno nositi kroz DP jer se $(n+1)^2$ ne dobiva samo iz $n^2$. No $n^2 = 2\binom{n}{2} + \binom{n}{1}$, a binomni koeficijenti se lijepo ponašaju kad $n$ poraste za jedan: $\binom{n+1}{j} = \binom{n}{j} + \binom{n}{j-1}$. Vodi tri zbroja – po $\binom{n}{0}$, $\binom{n}{1}$ i $\binom{n}{2}$ – a prijelaz „na cijeli interval krajeva” obavi razlikovnim nizom.</p>
''',
    ],
    'tips': [
        r'''<strong>Zbroj potencija veličine kroz DP.</strong> Kad treba zbrojiti $n^k$ po svim objektima koji se grade korak po korak (broj dijelova, duljina puta, veličina skupa…), u stanju vodi zbrojeve $\binom{n}{0}, \binom{n}{1}, \dots, \binom{n}{k}$ (ili $n^0, \dots, n^k$). Povećanje $n$ za jedan tada je linearna kombinacija susjednih komponenti, a na kraju se $n^k$ složi iz njih.''',
        r'''<strong>„Podudaranje uz najviše $k$ pogrešaka” = $k+1$ LCP upita.</strong> Skoči do prve razlike, preskoči je i ponovi. S hashom i binarnim pretraživanjem ili sufiksnim poljem svaki skok je $O(\log n)$ odnosno $O(1)$.''',
        r'''<strong>Monotonost pretvara skup prijelaza u interval.</strong> Ako svojstvo „dio je dobar” nasljeđuju svi njegovi prefiksi, onda su dobri krajevi za fiksni početak uzastopni, pa „guranje” DP vrijednosti u sve njih postaje jedno pribrajanje na intervalu – razlikovni niz i $O(1)$ po stanju.''',
        r'''Polinomni hash računaj po velikom prostom modulu (npr. $2^{61}-1$) sa <em>slučajnom</em> bazom; fiksni par (baza, modul) ili prirodno prelijevanje od 64 bita mogu se namjerno srušiti unaprijed pripremljenim testom.''',
    ],
    'solution': r'''
<p>Neka je $f(i, j)$ zbroj vrijednosti $\binom{n}{j}$ po svim načinima podjele $S_1S_2\cdots S_{i-1}$, gdje je $n$ broj dijelova pripadnog načina. Neka je nadalje $R(i)$ najveći indeks $j$ takav da je $S_iS_{i+1}\cdots S_j$ prefiks od $T$ uz jedno dopušteno nepodudaranje. Zbog $\binom{n}{j} = \binom{n-1}{j-1} + \binom{n-1}{j}$ vrijedi</p>
$$f(i, j) = \sum_{\substack{i' \lt i \\ R(i') \ge i-1}} \bigl(f(i', j-1) + f(i', j)\bigr),$$
<p>pa dobivamo dvije vrste prijelaza: $f(i', j) \to f(i, j)$ i $f(i', j) \to f(i, j+1)$ za $i' \lt i \le R(i') + 1$. Obje se mogu obaviti u $O(1)$ razlikovnim nizom i prefiksnim zbrojevima. Na kraju, zbog $n^2 = 2\binom{n}{2} + \binom{n}{1}$, odgovor je $2f(|S|+1, 2) + f(|S|+1, 1)$.</p>
<p>Određivanje svakog $R(i)$ svodi se na to da se jednom izračuna LCP (najdulji zajednički prefiks), preskoči sljedeći znak, pa još jednom izračuna LCP. LCP se može računati binarnim pretraživanjem i hashom ili sufiksnim poljem.</p>
<p>Vremenska složenost je $O(n \log n)$, a može se postići i linearna.</p>
''',
    'detailed': r'''
<h3>1. Podjela kao izbor granica</h3>
<p>Neka je $N = |S|$, $M = |T|$ i znakove brojimo od nule: $S = S_0S_1\cdots S_{N-1}$. Između znakova (te prije prvog i nakon zadnjeg) nalazi se $N+1$ <em>granica</em> označenih s $0, 1, \dots, N$; granica $i$ je neposredno ispred znaka $S_i$. Podjela niza $S$ na $n$ dijelova isto je što i izbor granica $0 = c_0 \lt c_1 \lt \dots \lt c_n = N$, pri čemu je $k$-ti dio podniz $S[c_{k-1}, c_k)$ (znakovi od $S_{c_{k-1}}$ do $S_{c_k - 1}$). Podjela je <em>valjana</em> ako je svaki dio skoro prefiks od $T$, tj. nije dulji od $T$ i razlikuje se od jednako dugog prefiksa od $T$ na najviše jednom mjestu.</p>
<p>Treba zbrojiti $n^2$ po svim valjanim podjelama. Podjela može biti eksponencijalno mnogo (za $S = T = \texttt{aaa}\ldots$ ima ih $2^{N-1}$), pa ih ne možemo nabrajati – trebamo dinamičko programiranje po granicama. Za to moramo riješiti dva odvojena problema: (a) koji su prijelazi „od granice $i$ do granice $i'$” dopušteni i (b) kako kroz DP provući <em>kvadrat</em> broja dijelova.</p>

<h3>2. Dopušteni krajevi čine interval</h3>
<p><strong>Tvrdnja 1.</strong> Ako je $P$ skoro prefiks od $T$, onda je i svaki neprazan prefiks $P'$ niza $P$ skoro prefiks od $T$.</p>
<p><em>Dokaz.</em> $|P'| \le |P| \le |T|$. Mjesta na kojima se $P'$ razlikuje od prefiksa od $T$ podskup su mjesta na kojima se $P$ razlikuje od prefiksa od $T$ (uspoređujemo iste znakove, samo ih je manje), pa ih je također najviše jedno. $\blacksquare$</p>
<p>Za granicu $i \lt N$ definiramo $L_i$ kao duljinu <em>najduljeg</em> skoro prefiksa od $T$ koji počinje znakom $S_i$. Uvijek je $L_i \ge 1$: jedan jedini znak razlikuje se od $T_0$ na najviše jednom mjestu, a $M \ge 1$. Iz Tvrdnje 1 slijedi da je dio $S[i, i')$ skoro prefiks <strong>ako i samo ako</strong> je $i \lt i' \le i + L_i$. Dakle, iz granice $i$ smijemo skočiti točno na granice iz intervala $[i+1,\, i+L_i]$. (U službenom rješenju to je $R(i)$ – indeks zadnjeg znaka najduljeg dijela.)</p>

<h3>3. Računanje $L_i$: LCP, preskok, LCP</h3>
<p>Označimo s $\operatorname{lcp}(i, j)$ duljinu najduljeg zajedničkog prefiksa (engl. <em>longest common prefix</em>, LCP) sufiksa $S_iS_{i+1}\cdots$ i sufiksa $T_jT_{j+1}\cdots$, tj. najveći $\ell$ takav da je $S_{i+t} = T_{j+t}$ za sve $0 \le t \lt \ell$ (ako je $i \ge N$ ili $j \ge M$, vrijednost je $0$).</p>
<p>Neka je $a = \operatorname{lcp}(i, 0)$. Prvih $a$ znakova od $S_i$ nadalje podudara se s $T$ bez ijedne razlike. Dva su slučaja.</p>
<ul>
<li><strong>Podudaranje je stalo jer je jedan od nizova završio</strong> ($a = N - i$ ili $a = M$). Dio ne može biti dulji ni od ostatka niza $S$ ni od $T$, pa je $L_i = a$.</li>
<li><strong>Podudaranje je stalo na razlici</strong>, $S_{i+a} \ne T_a$. Svaki dio dulji od $a$ sadrži tu razliku, i to je njegova jedina dopuštena. Nakon nje se sve mora podudarati: znakovi $S_{i+a+1}, S_{i+a+2}, \dots$ s $T_{a+1}, T_{a+2}, \dots$ To je upravo $b = \operatorname{lcp}(i+a+1,\, a+1)$ znakova, pa je $L_i = a + 1 + b$. Dulje ne ide: ili je neki niz završio, ili je na mjestu $a+1+b$ druga razlika.</li>
</ul>
<p>Primijeti da je pohlepno „trošenje” razlike na prvom nepodudaranju jedino moguće – razlika na mjestu $a$ postoji u svakom dijelu duljem od $a$, ne biramo je mi.</p>

<h3>4. LCP pomoću hasha i binarnog pretraživanja</h3>
<p><em>Polinomni hash</em> niza $x_0x_1\cdots x_{k-1}$ je broj $$\begin{aligned}H(x) = \bigl(&x_0 B^{k-1} + x_1 B^{k-2} \\ &+ \dots + x_{k-1}\bigr) \bmod p\end{aligned}$$ za neku bazu $B$ i prosti modul $p$. Ako izračunamo hasheve svih prefiksa, $h_{k+1} = (h_k \cdot B + x_k) \bmod p$, hash bilo kojeg podniza $[l, l+\ell)$ dobivamo u $O(1)$: $$\begin{aligned}&H\bigl(x[l, l+\ell)\bigr) \\ &\quad= \bigl(h_{l+\ell} - h_l \cdot B^{\ell}\bigr) \bmod p.\end{aligned}$$ Jednaki nizovi imaju jednake hasheve; različiti nizovi imaju jednake hasheve samo ako je $B$ nultočka nenultog polinoma stupnja manjeg od $10^6$ modulo $p$, a takvih je nultočaka najviše $10^6$. Uz $p = 2^{61} - 1$ i slučajno odabran $B$ vjerojatnost pogreške jedne usporedbe je najviše $10^6 / 2^{61} \approx 4 \cdot 10^{-13}$; kroz cijeli program napravimo najviše oko $4 \cdot 10^7$ usporedbi, pa je ukupna vjerojatnost pogreške ispod $2 \cdot 10^{-5}$. Baza je slučajna da nitko ne može unaprijed složiti test koji izaziva koliziju.</p>
<p>Svojstvo „prvih $\ell$ znakova dvaju sufiksa se podudara” je monotono: ako vrijedi za $\ell$, vrijedi i za svaki manji $\ell$. Zato $\operatorname{lcp}(i, j)$ nalazimo binarnim pretraživanjem po $\ell \in [0, \min(N-i, M-j)]$, uspoređujući u svakom koraku hasheve podnizova $S[i, i+\ell)$ i $T[j, j+\ell)$. Jedan upit stoji $O(\log M)$, a za svaki $i$ postavljamo najviše dva upita.</p>
<p>Množenje modulo $2^{61}-1$ radimo preko 128-bitnog umnoška: kako je $2^{61} \equiv 1 \pmod p$, umnožak $c$ svodimo kao $(c \bmod 2^{61}) + \lfloor c / 2^{61} \rfloor$ i po potrebi jednom oduzmemo $p$.</p>

<h3>5. Kako kroz DP provući $n^2$</h3>
<p>Naivno bismo za svaku granicu $i$ pamtili zbroj od $n^2$ po svim valjanim podjelama prefiksa $S[0, i)$. Kad dodamo još jedan dio, $n$ postaje $n+1$, a $(n+1)^2 = n^2 + 2n + 1$ – iz samog zbroja kvadrata to se ne može izračunati; trebaju nam i zbroj od $n$ i broj podjela. Dakle, treba voditi tri veličine. Službeno rješenje ih bira u obliku binomnih koeficijenata jer je za njih prijelaz najjednostavniji. Definiramo za $j \in \{0, 1, 2\}$: $$f(i, j) = \sum_{\text{podjele}} \binom{n}{j},$$ gdje zbrajamo po svim valjanim podjelama prefiksa $S[0,i)$, a $n$ je broj dijelova podjele. Tako je $f(i, 0)$ broj podjela, $f(i, 1)$ zbroj brojeva dijelova, a $f(i, 2)$ zbroj brojeva (neuređenih) parova dijelova.</p>
<p><strong>Tvrdnja 2 (Pascalovo pravilo).</strong> $\binom{n+1}{j} = \binom{n}{j} + \binom{n}{j-1}$.</p>
<p><em>Dokaz.</em> Biramo $j$ od $n+1$ dijelova. Ili zadnji dio nije odabran (tada biramo svih $j$ među prvih $n$: $\binom{n}{j}$ načina), ili jest (preostalih $j-1$ biramo među prvih $n$: $\binom{n}{j-1}$ načina). $\blacksquare$</p>
<p><strong>Tvrdnja 3.</strong> $n^2 = 2\binom{n}{2} + \binom{n}{1}$.</p>
<p><em>Dokaz.</em> $2\binom{n}{2} + n = n(n-1) + n = n^2$. (Kombinatorno: uređenih parova dijelova ima $n^2$; od toga je $n$ parova s dva ista dijela, a svaki neuređeni par različitih dijelova broji se dvaput.) $\blacksquare$</p>
<p>Zbog Tvrdnje 3 traženi odgovor je $$2 f(N, 2) + f(N, 1),$$ naravno modulo $998244353$.</p>

<h3>6. Prijelazi</h3>
<p>Početno stanje: prazan prefiks ima točno jednu podjelu, onu s $0$ dijelova, pa je $f(0, 0) = 1$, $f(0, 1) = f(0, 2) = 0$.</p>
<p>Svaka valjana podjela prefiksa $S[0, i')$, $i' \ge 1$, na jedinstven se način dobiva tako da valjanoj podjeli nekog kraćeg prefiksa $S[0, i)$ dodamo zadnji dio $S[i, i')$; taj dio mora biti skoro prefiks, tj. $i \lt i' \le i + L_i$. Ako je stara podjela imala $n$ dijelova, nova ih ima $n+1$, pa po Tvrdnji 2 doprinosi s $\binom{n}{j} + \binom{n}{j-1}$. Zbrajanjem po svim starim podjelama: $$\begin{aligned}&f(i', j) = \\ &\sum_{\substack{i \lt i' \\ i + L_i \ge i'}} \bigl(f(i, j) + f(i, j-1)\bigr),\end{aligned}$$ uz dogovor $f(i, -1) = 0$. Konkretno, granica $i$ „šalje” svakoj granici $i' \in [i+1, i+L_i]$ trojku $$\begin{aligned}g_0 &= f(i,0),\\ g_1 &= f(i,1) + f(i,0),\\ g_2 &= f(i,2) + f(i,1).\end{aligned}$$</p>
<p>Izravno računanje bilo bi $O(N \cdot M)$ jer intervali mogu biti dugi. No granica $i$ svim granicama iz intervala šalje <em>istu</em> vrijednost, a to je pribrajanje konstante na intervalu. Za to služi <strong>razlikovni niz</strong>: umjesto da $g$ pribrojimo svim elementima od $l$ do $r$, zapišemo $d[l] \mathrel{+}= g$ i $d[r+1] \mathrel{-}= g$; stvarna vrijednost na mjestu $x$ tada je prefiksni zbroj $d[0] + d[1] + \dots + d[x]$. Granice obrađujemo slijeva nadesno i usput održavamo taj prefiksni zbroj. Kad dođemo do granice $i$, sva pribrajanja koja utječu na nju već su zapisana (dolaze od granica manjih od $i$, a one pišu samo na mjesta veća od sebe), pa je tekući prefiksni zbroj upravo $f(i, j)$. Zatim zapišemo doprinos granice $i$ na mjesta $i+1$ i $i+L_i+1$. Tri razlikovna niza – po jedan za $j = 0, 1, 2$ – i svaka granica stoji $O(1)$ uz već poznat $L_i$. Početno stanje u kodu je također pribrajanje na „intervalu” $[0, 0]$: $d_0[0] = 1$, $d_0[1] = -1$.</p>
<p>Sve se računa modulo $998244353$; pri oduzimanju dodamo modul da ostatak ne postane negativan.</p>

<h3>7. Primjer</h3>
<p>Drugi primjer: $S = \texttt{ac}$, $T = \texttt{ccpc}$.</p>
<ul>
<li>$i = 0$: $a = \operatorname{lcp}(0,0) = 0$ ($\texttt{a} \ne \texttt{c}$), razlika je na mjestu $0$; $b = \operatorname{lcp}(1, 1) = 1$ ($S_1 = \texttt{c} = T_1$, zatim $S$ završava). $L_0 = 0 + 1 + 1 = 2$.</li>
<li>$i = 1$: $a = \operatorname{lcp}(1, 0) = 1$ i $S$ je završio, pa $L_1 = 1$.</li>
</ul>
<p>$f(0, \cdot) = (1, 0, 0)$. Granica $0$ šalje $(1, 1, 0)$ granicama $1$ i $2$. Stoga $f(1, \cdot) = (1, 1, 0)$ (jedna podjela, $\texttt{a}$, s jednim dijelom). Granica $1$ šalje $(1,\, 1+1,\, 0+1) = (1, 2, 1)$ granici $2$. Ukupno $f(2, \cdot) = (1,1,0) + (1,2,1)$ $= (2, 3, 1)$: dvije podjele ($\texttt{ac}$ i $\texttt{a} + \texttt{c}$), zbroj brojeva dijelova $1 + 2 = 3$, zbroj brojeva parova $0 + 1 = 1$. Odgovor: $2 \cdot 1 + 3 = 5 = 1^2 + 2^2$.</p>

<h3>8. Rubni slučajevi</h3>
<ul>
<li><strong>Uvijek postoji barem jedna podjela</strong> (svaki znak zasebno), jer je $L_i \ge 1$; odgovor ipak može biti $0$ modulo $998244353$, što nije poseban slučaj.</li>
<li><strong>Dio ne smije biti dulji od $T$</strong> ni izaći iz $S$: oba ograničenja ugrađena su u gornju granicu binarnog pretraživanja $\min(N - i, M - j)$ i u provjeru „je li podudaranje stalo zbog kraja niza”.</li>
<li><strong>Razlika na zadnjem znaku</strong> od $S$ ili $T$ ($i + a + 1 = N$ ili $a + 1 = M$): drugi LCP je $0$ i $L_i = a + 1$, što je unutar oba niza jer je $a \lt N - i$ i $a \lt M$.</li>
<li><strong>Indeksi razlikovnog niza</strong> idu do $i + L_i + 1 \le N + 1$, pa nizovi imaju $N + 2$ elementa.</li>
<li>Ulaz ima do $10^6$ znakova po retku – čitamo ga brzo (<code>scanf</code>), a memorija je tri niza 64-bitnih brojeva i tri niza 32-bitnih, oko $40$ MiB.</li>
</ul>

<h3>9. Složenost</h3>
<p>Prefiksni hashevi i potencije baze: $O(N + M)$. Za svaku od $N$ granica najviše dva binarna pretraživanja po $O(\log M)$ koraka i $O(1)$ posla u DP-u. Ukupno $O\bigl(N + M + N\log M\bigr)$ vremena i $O(N + M)$ memorije.</p>
<p>Službeno rješenje napominje da se može postići i linearna složenost: prvi LCP (uvijek s početkom od $T$) daje Z-funkcija niza $T + \texttt{\#} + S$ u linearnom vremenu, a za drugi, između proizvoljnih sufiksa, treba struktura koja na LCP upite odgovara u $O(1)$ (sufiksno polje ili sufiksno stablo izgrađeno u linearnom vremenu, uz upite najmanjeg na intervalu). Za zadana ograničenja inačica s hashom je sasvim dovoljno brza.</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($|S|, |T| \le 12$, abeceda od $1$ do $3$ slova, uključujući $S$ složen od pokvarenih prefiksa od $T$) protiv brute forcea koji izravno broji podjele po broju dijelova; 3 velika testa s $|S| = 10^6$, $|T|$ do $10^6$ (sve isto slovo, periodični nizovi s rijetkim izmjenama) – najviše $0.4$ s uz ograničenje od $3$ s.''',
}
