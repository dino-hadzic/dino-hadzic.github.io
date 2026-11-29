# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 2: SPb – zadatak M (Hardcore String Counting)."""

PROBLEM = {
    'letter': 'M', 'title': 'Hardcore String Counting', 'title_hr': 'Hardcore brojanje riječi', 'slug': 'M_hardcore_string_counting',
    'tl': '8 s', 'ml': '512 MiB',
    'statement': r'''
<p>Zadana je neprazna riječ $s$ sastavljena od malih slova engleske abecede. Riječ $w$ sastavljena od malih slova engleske abecede je <em>dobra</em> ako nijedan pravi prefiks riječi $w$ ne sadrži $s$ kao podriječ (uzastopni podniz znakova), a sama riječ $w$ je sadrži.</p>
<p>Odredi broj dobrih riječi duljine $m$. Budući da taj broj može biti vrlo velik, ispiši ga modulo prostog broja $998\,244\,353 = 2^{23} \cdot 119 + 1$.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalaze se dva cijela broja: $n$, duljina riječi $s$, i $m$, duljina riječi koje treba prebrojiti ($1 \le n \le 10^5$, $n \le m \le 10^9$). U drugom retku nalazi se riječ $s$ koja se sastoji od $n$ malih slova engleske abecede.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan nenegativan cijeli broj: broj dobrih riječi duljine $m$ modulo $998\,244\,353$.</p>
<h3>Primjeri</h3>
<p>Ulaz:</p>
<pre>6 7
aaaaaa</pre>
<p>Izlaz:</p>
<pre>25</pre>
<p>Ulaz:</p>
<pre>3 5
aba</pre>
<p>Izlaz:</p>
<pre>675</pre>
''',
    'hints': [
        r'''
<p>Dobra riječ je riječ koja ne sadrži $s$, a zatim se „završi” pojavljivanjem riječi $s$. Uz broj $g_k$ dobrih riječi duljine $k$ uvedi i broj $h_k$ riječi duljine $k$ koje uopće ne sadrže $s$. Što dobiješ ako riječi bez $s$ dopišeš jedno slovo? Time dobivaš prvu vezu između $g$ i $h$.</p>
''',
        r'''
<p>Uzmi riječ duljine $k-n$ koja ne sadrži $s$ i dopiši joj cijelu riječ $s$. Dobivena riječ završava na $s$, ali ne mora biti dobra: $s$ se možda prvi put pojavio ranije i preklapa se s dopisanim primjerkom. Kako izgledaju moguća preklapanja dvaju primjeraka iste riječi? (Prisjeti se prefiks-funkcije i rubova riječi.) Razvrstaj riječi po mjestu prvog pojavljivanja – to je druga veza između $g$ i $h$.</p>
''',
        r'''
<p>Iz dviju veza eliminiraj $h$: dobiješ linearnu rekurziju za $g$ reda $n$ s konstantnim koeficijentima. Njezin $m$-ti član za $m \le 10^9$ računa se kao $x^{m-1}$ modulo karakteristični polinom, binarnim potenciranjem. Uvijek se dijeli istim polinomom – koliko se toga može izračunati unaprijed, samo jednom?</p>
''',
    ],
    'tips': [
        r'''<strong>Prvo pojavljivanje + rubovi.</strong> Kad brojiš riječi u kojima se uzorak pojavljuje (prvi put) na određenom mjestu, uvedi par nizova „završava prvim pojavljivanjem” i „ne sadrži uzorak” te razvrstaj po prvom pojavljivanju. Preklapanja dvaju primjeraka uzorka su točno njegovi rubovi, pa se sve izrazi preko <em>autokorelacijskog polinoma</em> $C(x)$; ista ideja daje i očekivano vrijeme čekanja uzorka (Conwayev algoritam) i vjerojatnosti u igri Penney.''',
        r'''<strong>$k$-ti član linearne rekurzije reda $n$</strong> je $x^{k}$ modulo karakteristični polinom: $O(n \log n \log k)$ umjesto $O(n^3 \log k)$ potenciranja matrice. Čim vidiš rekurziju s konstantnim koeficijentima i golem indeks, razmišljaj o polinomima, ne o matricama.''',
        r'''<strong>Ako se više puta dijeli istim polinomom, inverz se računa jednom</strong> (Barrettova redukcija za polinome): nakon toga je svako dijeljenje s ostatkom samo dva obična množenja. Isto vrijedi za brojeve i fiksni modul.''',
        r'''Pametan izbor početnih uvjeta štedi posao: pomakom indeksa tako da su početni članovi $0, \dots, 0, 1$ odgovor postaje jedan jedini koeficijent ostatka, pa početne članove niza uopće ne treba računati.''',
    ],
    'solution': r'''
<p>Oznake: $g_k$ je broj dobrih riječi duljine $k$, $h_k$ broj riječi duljine $k$ koje ne sadrže $s$, $A = 26$ veličina abecede, $n = |s|$.</p>
<p>Sve dobre riječi dobivaju se ovako: uzmemo riječ koja ne sadrži $s$ i dopišemo joj $s$. No nisu sve tako dobivene riječi dobre: problem nastaje kad zadnjih $n$ slova nije prvo pojavljivanje riječi $s$. Razvrstajmo po prvom pojavljivanju. <em>Rub</em> (engl. border) riječi je riječ koja joj je istovremeno prefiks i sufiks. Dobivamo
$$g_k = h_{k-n} - \sum_{p \text{ rub od } s} g_{k-n+|p|},$$
gdje se zbraja po svim nepraznim pravim rubovima $p$.</p>
<p>Nadalje vrijedi $A h_{k-1} - h_k = g_k$. Gornju jednakost napišemo za $k-1$ i pomnožimo s $A$:
$$A g_{k-1} = A h_{k-n-1} - \sum_{p} A\, g_{k-n-1+|p|},$$
pa je oduzmemo od prve. Svi $h$ nestaju jer je $h_{k-n} - A h_{k-n-1} = -g_{k-n}$. Rezultat je linearna rekurzija za $g$ s $n + O(1)$ članova.</p>
<p>Njezin $m$-ti član računamo standardnim algoritmom složenosti $O(n \log n \log m)$ ($x^{m-1}$ modulo karakteristični polinom, binarnim potenciranjem). Svaki put računamo ostatak pri dijeljenju istim polinomom, pa inverz reda ne treba računati više od jednom. Imamo $O(\log m)$ iteracija, svaka u $O(n \log n)$, ali to $O(n \log n)$ dolazi od običnog množenja polinoma, a ne od skupljeg invertiranja.</p>
<p>Postoji i još brži način dijeljenja baš ovim polinomom: koristi činjenicu da se duljine rubova raspadaju na $O(\log n)$ aritmetičkih nizova. Za rješavanje zadatka to nije bilo potrebno.</p>
''',
    'detailed': r'''
<h3>1. Oznake i dva pomoćna niza</h3>
<p>Neka je $n = |s|$ i $A = 26$. Sve riječi su nad abecedom od $A$ malih slova. Uvodimo dva niza:</p>
<ul>
<li>$g_k$ – broj <em>dobrih</em> riječi duljine $k$, tj. riječi u kojima se $s$ pojavljuje točno na kraju i nigdje ranije (prvo pojavljivanje riječi $s$ završava na zadnjem slovu). Traži se $g_m$.</li>
<li>$h_k$ – broj riječi duljine $k$ koje <em>ne sadrže</em> $s$.</li>
</ul>
<p>Očito je $g_k = 0$ za $k \lt n$ (prekratka riječ ne može sadržavati $s$), $g_n = 1$ (jedina dobra riječ duljine $n$ je sama $s$) i $h_0 = 1$ (prazna riječ). Izravno brojanje je beznadno ($m \le 10^9$), pa tražimo veze između $g$ i $h$ iz kojih ćemo dobiti rekurziju.</p>

<h3>2. Prva veza: dopisivanje jednog slova</h3>
<p>Uzmimo bilo koju riječ duljine $k-1$ koja ne sadrži $s$ i dopišimo joj jedno od $A$ slova; takvih je riječi $A \cdot h_{k-1}$. To su točno riječi duljine $k$ čiji prefiks duljine $k-1$ ne sadrži $s$. Svaka od njih ili i dalje ne sadrži $s$ (njih je $h_k$) ili sadrži $s$ – a tada, jer nijedan pravi prefiks ne sadrži $s$, riječ je dobra (njih je $g_k$). Dakle za svaki $k \ge 1$:
$$A\,h_{k-1} = h_k + g_k. \qquad (1)$$</p>

<h3>3. Rubovi riječi</h3>
<p><em>Rub</em> riječi $s$ je riječ koja je istovremeno prefiks i sufiks od $s$. Zanimaju nas <em>pravi neprazni</em> rubovi, tj. duljine $b$ s $1 \le b \le n-1$ za koje je $s[1..b] = s[n-b+1..n]$. Primjeri: riječ <code>aba</code> ima jedan rub (<code>a</code>, duljina $1$); <code>aaaaaa</code> ima rubove svih duljina $1, \dots, 5$; <code>abc</code> nema nijedan.</p>
<p>Rubovi opisuju sve načine na koje se dva primjerka riječi $s$ mogu preklapati: ako jedan primjerak završava $n-b$ mjesta prije drugog ($1 \le b \le n-1$), zajedničkih $b$ slova su ujedno sufiks prvog i prefiks drugog primjerka, pa je $b$ duljina ruba – i obratno.</p>
<p>Sve duljine rubova dobivamo <em>prefiks-funkcijom</em> (KMP): $\pi[i]$ je duljina najduljeg pravog ruba prefiksa $s[1..i]$, cijeli niz $\pi$ računa se u $O(n)$, a rubovi cijele riječi su $\pi[n],\ \pi[\pi[n]],\ \dots$ dok ne dođemo do $0$ (svaki rub ruba je opet rub, i svaki kraći rub je rub najduljeg ruba).</p>

<h3>4. Druga veza: dopisivanje cijele riječi $s$</h3>
<p>Neka je $k \ge n$. Uzmimo riječ $u$ duljine $k-n$ koja ne sadrži $s$ i dopišimo joj $s$; takvih riječi $w = u s$ ima $h_{k-n}$. Riječ $w$ sigurno sadrži $s$ (na kraju), pa pogledajmo gdje završava <strong>prvo</strong> pojavljivanje riječi $s$ u $w$, recimo na poziciji $j$.</p>
<ul>
<li>Ne može biti $j \le k-n$, jer bi tada $u$ sadržavao $s$.</li>
<li>Ako je $j = k$, riječ $w$ je dobra.</li>
<li>Inače je $k-n \lt j \lt k$. Prvo pojavljivanje (pozicije $j-n+1..j$) i dopisani primjerak (pozicije $k-n+1..k$) preklapaju se u $b = j-(k-n)$ slova, $1 \le b \le n-1$, pa je po odjeljku 3 $b$ duljina ruba. Prefiks $w[1..j]$ je dobra riječ duljine $j = k-n+b$.</li>
</ul>
<p>Tvrdimo da je ovo pridruživanje <em>bijekcija</em> između riječi $w$ s prvim pojavljivanjem na poziciji $j = k-n+b$ i dobrih riječi duljine $k-n+b$. U jednom smjeru riječi $w$ pridružujemo prefiks $w[1..j]$; $w$ se iz njega jednoznačno obnavlja jer je ostatak $w[j+1..k]$ upravo zadnjih $n-b$ slova riječi $s$. U drugom smjeru: neka je $v$ bilo koja dobra riječ duljine $k-n+b$, gdje je $b$ duljina ruba, i dopišimo joj zadnjih $n-b$ slova riječi $s$. Zadnjih $b$ slova riječi $v$ su sufiks od $s$ duljine $b$, a to je (jer je $b$ rub) ujedno prefiks od $s$ duljine $b$; zajedno s dopisanih $n-b$ slova čine cijeli $s$. Dakle nova riječ ima duljinu $k$ i završava na $s$. Njezin prefiks duljine $k-n$ je pravi prefiks dobre riječi $v$ (jer je $k-n \lt k-n+b$), pa ne sadrži $s$. Prvo pojavljivanje u novoj riječi završava upravo na poziciji $k-n+b$, jer je $v$ dobra. Time smo dobili riječ oblika $u s$ iz gornjeg skupa, s prvim pojavljivanjem na pravom mjestu.</p>
<p>Zbrajanjem po svim mogućnostima za prvo pojavljivanje dobivamo, za svaki $k \ge n$:
$$h_{k-n} = g_k + \sum_{b} g_{k-n+b}, \qquad (2)$$
gdje $b$ prolazi duljinama svih pravih nepraznih rubova riječi $s$. To je upravo formula iz službenog rješenja, $g_k = h_{k-n} - \sum_b g_{k-n+b}$.</p>
<p><strong>Provjera na primjeru.</strong> $s = $ <code>aba</code>, $k = 5$, jedini rub ima duljinu $b = 1$: $h_2 = g_5 + g_3$. Sve riječi duljine $2$ su bez $s$, pa je $h_2 = 26^2 = 676$, a $g_3 = 1$; dakle $g_5 = 675$, što je odgovor drugog primjera. Riječ koja „otpada” je <code>ababa</code>: dobivena je kao <code>ab</code> + <code>aba</code>, ali se $s$ u njoj prvi put pojavljuje već na pozicijama $1..3$.</p>

<h3>5. Eliminacija niza $h$: linearna rekurzija za $g$</h3>
<p>Napišimo (2) za $k$ i za $k-1$ (potrebno je $k-1 \ge n$), drugu pomnožimo s $A$ i oduzmimo:
$$h_{k-n} - A h_{k-n-1} = g_k - A g_{k-1} + \sum_b \bigl(g_{k-n+b} - A\,g_{k-n+b-1}\bigr).$$
Lijeva strana je po (1), primijenjenoj na indeks $k-n \ge 1$, jednaka $-g_{k-n}$. Dakle za svaki $k \ge n+1$:
$$g_k - A g_{k-1} + \sum_b \bigl(g_{k-n+b} - A\,g_{k-n+b-1}\bigr) + g_{k-n} = 0. \qquad (3)$$
Svi indeksi su između $k-n$ i $k$, pa je ovo linearna rekurzija reda $n$ s konstantnim koeficijentima.</p>
<p>Zapišimo je preglednije. Neka je
$$C(x) = 1 + \sum_b x^{\,n-b}$$
(tzv. autokorelacijski polinom riječi $s$; stupanj mu je manji od $n$) i
$$D(x) = x^n + (1 - A x)\,C(x) = \sum_{j=0}^{n} D_j x^j.$$
Tada (3) glasi točno
$$\sum_{j=0}^{n} D_j\, g_{k-j} = 0 \quad (k \ge n+1),$$
jer član $1$ u $C$ daje $g_k - A g_{k-1}$, član $x^{n-b}$ daje $g_{k-n+b} - A g_{k-n+b-1}$, a $x^n$ daje $g_{k-n}$. Uoči da je $D_0 = 1$, pa se $g_k$ doista izražava preko prethodnih $n$ članova. Početni uvjeti su $g_1 = \dots = g_{n-1} = 0$, $g_n = 1$. (Ekvivalentno: funkcija izvodnica je $\sum_k g_k x^k = x^n / D(x)$.)</p>
<p><strong>Primjeri.</strong> Za <code>aba</code>: $C = 1 + x^2$, $D = 1 - 26x + x^2 - 25x^3$, tj. $g_k = 26 g_{k-1} - g_{k-2} + 25 g_{k-3}$; iz $g_1 = g_2 = 0$, $g_3 = 1$ slijedi $g_4 = 26$, $g_5 = 26 \cdot 26 - 1 = 675$. Za <code>aaaaaa</code>: $C = 1 + x + \dots + x^5$, $D = 1 - 25(x + \dots + x^5) - 25x^6$, pa je $g_7 = 25 g_6 = 25$.</p>

<h3>6. $m$-ti član rekurzije preko polinoma</h3>
<p>Red rekurzije je do $10^5$, a indeks do $10^9$, pa potenciranje matrice ($O(n^3 \log m)$) ne dolazi u obzir. Koristimo standardnu tehniku s <em>karakterističnim polinomom</em>
$$R(x) = x^n D(1/x) = \sum_{i=0}^{n} D_{n-i}\, x^i,$$
tj. $D$ s koeficijentima u obrnutom redoslijedu. Vodeći koeficijent mu je $D_0 = 1$.</p>
<p><strong>Tvrdnja.</strong> Ako je ostatak pri dijeljenju $x^{m-1}$ s $R(x)$ jednak
$$r(x) = r_0 + r_1 x + \dots + r_{n-1} x^{n-1},$$
onda je $g_m = r_{n-1}$.</p>
<p><strong>Dokaz.</strong> Svakom polinomu $P(x) = \sum_i p_i x^i$ pridružimo broj $\varphi(P) = \sum_i p_i\, g_{i+1}$. Preslikavanje $\varphi$ je linearno i $\varphi(x^{e}) = g_{e+1}$. Za svaki $t \ge 0$ vrijedi
$$\varphi\bigl(x^t R(x)\bigr) = \sum_{i=0}^{n} D_{n-i}\, g_{t+i+1} = \sum_{j=0}^{n} D_j\, g_{(t+n+1)-j} = 0,$$
jer je to rekurzija za indeks $k = t+n+1 \ge n+1$. Po linearnosti $\varphi$ poništava svaki višekratnik $Q(x) R(x)$. Kako je $x^{m-1} = Q(x) R(x) + r(x)$, slijedi
$$g_m = \varphi(x^{m-1}) = \varphi(r) = \sum_{i=0}^{n-1} r_i\, g_{i+1} = r_{n-1},$$
jer je $g_1 = \dots = g_{n-1} = 0$ i $g_n = 1$. $\blacksquare$</p>
<p>Zgodna posljedica izbora indeksa: ne trebamo računati nikakve početne članove niza, odgovor je jedan koeficijent ostatka.</p>
<p>$x^{m-1} \bmod R$ računamo <em>binarnim potenciranjem</em>: krećemo od polinoma $1$ i čitamo bitove broja $m-1$ od najvišeg; za svaki bit trenutni ostatak $a(x)$ kvadriramo i reduciramo modulo $R$, a ako je bit $1$, još ga pomnožimo s $x$ i reduciramo. To je najviše $30$ kvadriranja. Množenje s $x$ je jeftino: koeficijenti se pomaknu za jedno mjesto, a ako se pojavi član $c\,x^n$, zamijenimo ga s $-c\,(R(x) - x^n)$, sve u $O(n)$.</p>

<h3>7. Brzo kvadriranje modulo $R$: jedan inverz za sva dijeljenja</h3>
<p>Kvadrat $t = a^2$ polinoma stupnja manjeg od $n$ računamo NTT-om (brza Fourierova transformacija nad poljem ostataka; modul $998\,244\,353 = 2^{23} \cdot 119 + 1$ ima primitivni korijen $3$ i dopušta transformacije duljine do $2^{23}$) u $O(n \log n)$. Stupanj mu je najviše $2n-2$. Treba naći ostatak pri dijeljenju s $R$, tj. polinome $q$ (stupnja $\le n-2$) i $r$ (stupnja $\le n-1$) s $t = qR + r$.</p>
<p>Trik je <em>obrtanje koeficijenata</em>. Uvrstimo $1/x$ umjesto $x$ i pomnožimo s $x^{2n-2}$:
$$x^{2n-2}\, t(1/x) = x^{n-2} q(1/x) \cdot x^{n} R(1/x) + x^{n-1} \cdot x^{n-1} r(1/x).$$
Svaki faktor je polinom: $\tilde t(x) = x^{2n-2} t(1/x)$ i $\tilde q(x) = x^{n-2} q(1/x)$ su $t$ i $q$ s obrnutim koeficijentima, a $x^n R(1/x)$ je upravo naš $D(x)$. Zadnji pribrojnik je djeljiv s $x^{n-1}$, pa
$$\tilde t(x) \equiv \tilde q(x)\, D(x) \pmod{x^{n-1}} \quad\Longrightarrow\quad \tilde q(x) \equiv \tilde t(x) \cdot D(x)^{-1} \pmod{x^{n-1}}.$$
Ovdje je $D(x)^{-1}$ <em>inverz reda</em>: polinom $I(x)$ s $D(x) I(x) \equiv 1 \pmod{x^{n-1}}$; postoji jer je $D_0 = 1 \ne 0$. Kako $\tilde q$ ima najviše $n-1$ koeficijenata, kongruencija ga određuje u potpunosti.</p>
<p>Polinom $I$ <strong>ne ovisi o $t$</strong> – ovisi samo o $D$. Zato ga izračunamo jednom, prije potenciranja, i to je ono na što misli službeno rješenje kad kaže da inverz ne treba računati više od jednom. Nakon toga je svaka redukcija samo:</p>
<ol>
<li>prvih $n-1$ koeficijenata polinoma $\tilde t$ pomnožimo s $I$ i zadržimo prvih $n-1$ koeficijenata umnoška – to je $\tilde q$ (jedno množenje);</li>
<li>$r = t - qR$, od čega nam treba samo prvih $n$ koeficijenata – drugo množenje.</li>
</ol>
<p>Transformacije polinoma $I$ i $R$ također izračunamo unaprijed, pa jedan korak potenciranja stoji $6$ transformacija duljine $L$, gdje je $L$ najmanja potencija broja $2$ koja je $\ge 2n-1$ (za $n = 10^5$: $L = 2^{18}$).</p>
<p><strong>Inverz reda Newtonovom iteracijom.</strong> Krećemo od $B = D_0^{-1} = 1$, što je inverz modulo $x^1$. Ako je $D B \equiv 1 \pmod{x^{\ell}}$, tj. $DB = 1 + x^{\ell} E$, onda za $B' = B\,(2 - DB)$ vrijedi
$$D B' = (1 + x^{\ell}E)(1 - x^{\ell}E) = 1 - x^{2\ell}E^2 \equiv 1 \pmod{x^{2\ell}},$$
pa se točnost u svakom koraku udvostruči. Koraci stoje $O(\ell \log \ell)$ za $\ell = 1, 2, 4, \dots$, što je ukupno $O(n \log n)$.</p>

<h3>8. Rubni slučajevi</h3>
<ul>
<li>$m = n$: eksponent je $n-1$ i $x^{n-1} \bmod R = x^{n-1}$, pa je odgovor $1$ (jedina dobra riječ je $s$).</li>
<li>$n = 1$: nema rubova, $D = 1 - 25x$, $R = x - 25$; ostaci su konstante, kvocijent u Barrettovu koraku je prazan i kvadriranje ne traži redukciju. Odgovor je $25^{m-1}$ (prvih $m-1$ slova različito od $s$, zadnje jednako). U kodu je to posebna grana.</li>
<li>Riječ bez rubova (npr. sva slova različita): $C = 1$, $D = 1 - 26x + x^n$, tj. $g_k = 26 g_{k-1} - g_{k-n}$.</li>
<li>Koeficijenti $D$ mogu biti negativni ($-26$, $-25$): sve računamo modulo $998\,244\,353$.</li>
<li>Rubove čitamo samo iz $\pi[n]$ (lanac $\pi[n], \pi[\pi[n]], \dots$), ne iz svih vrijednosti prefiks-funkcije.</li>
</ul>

<h3>9. Složenost</h3>
<p>Prefiks-funkcija i izgradnja $D$: $O(n)$. Inverz reda: $O(n \log n)$, jednom. Potenciranje: $\lfloor \log_2 (m-1) \rfloor + 1 \le 30$ koraka, svaki $O(n \log n)$ (šest NTT-ova duljine $L \le 2^{18}$ i $O(n)$ za množenje s $x$). Ukupno $O(n \log n \log m)$ vremena, oko $180$ transformacija duljine $2^{18}$, što je daleko ispod ograničenja od $8$ sekundi; memorija je $O(n)$.</p>
<p>Službeno rješenje napominje da se dijeljenje baš ovim polinomom može i dodatno ubrzati, jer se duljine rubova raspadaju na $O(\log n)$ aritmetičkih nizova (pa je $C(x)$ zbroj malog broja geometrijskih redova); za ovaj zadatak to nije potrebno.</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($n \le 10$, $m \le 300$, periodične i slučajne riječi nad malim i punim abecedama) protiv brute forcea (DP po duljini i stanju „najdulji sufiks koji je prefiks od $s$”, s naivno izračunatim prijelazima); 3 velika testa s $n = 10^5$, $m \approx 10^9$ (riječ od samih <code>a</code>, periodična riječ, slučajna riječ): najviše 1.02 s uz ograničenje od 8 s.''',
}
