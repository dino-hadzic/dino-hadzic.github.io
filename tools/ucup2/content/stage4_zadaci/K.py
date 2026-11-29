# -*- coding: utf-8 -*-
"""2nd Universal Cup, Stage 4: Taipei – zadatak K (Keychain)."""

PROBLEM = {
    'letter': 'K',
    'title': 'Keychain',
    'title_hr': 'Privjesak za ključeve',
    'slug': 'K_keychain',
    'tl': '10 s',
    'ml': '256 MiB',
    'statement': r'''
<p>Promatramo dvodimenzionalnu ravninu i $n$ točaka $p_1, \dots, p_n$ u njoj. Promatramo $n$ kružnica $C_1, C_2, \dots, C_n$: $i$-ta kružnica ima središte u točki $p_i$. Polumjeri svih $n$ kružnica jednaki su $R$.</p>
<p>Odredi najmanju vrijednost $R$ za koju se može nacrtati još jedna poopćena kružnica $\Gamma$ koja siječe svih $n$ kružnica. Pronađi i jednu takvu $\Gamma$.</p>
<ul>
<li>Kružnica $C$ polumjera $r$ sadrži sve točke čija je euklidska udaljenost od središta kružnice točno $r$.</li>
<li>Poopćena kružnica je ili kružnica ili pravac.</li>
<li>Kažemo da se dva objekta $A$ i $B$ sijeku ako imaju zajedničku točku.</li>
</ul>
<h3>Ulaz</h3>
<p>U prvom je retku cijeli broj $n$ ($1 \le n \le 3000$). U svakom od sljedećih $n$ redaka nalaze se dva cijela broja $x_i$ i $y_i$, koordinate točke $p_i$ ($0 \le x_i, y_i \le 10^5$). Zajamčeno je da se nikoje dvije zadane točke ne podudaraju.</p>
<h3>Izlaz</h3>
<p>U prvi redak ispiši optimalni odgovor $R_{opt}$.</p>
<p>Tvoj ispis mora zadovoljavati $0 \le R_{opt} \le 10^5$.</p>
<p>Može se dokazati da najmanja vrijednost postoji i da je u tom rasponu.</p>
<p>Neka $\Gamma_{opt}$ siječe sve kružnice $C_1, \dots, C_n$ kad je $R = R_{opt}$.</p>
<p>Može se pokazati da se, uz ograničenja ovog zadatka, $\Gamma_{opt}$ može odabrati tako da bude ili kružnica sa središtem racionalnih koordinata ili pravac s cjelobrojnim koeficijentima.</p>
<ul>
<li>U slučaju kružnice ispiši „<code>C X Y Z r</code>”, što znači da je polumjer $r$, a središte kružnice je $O = (X/Z, Y/Z)$.<br>
Vrijednosti $X$, $Y$, $Z$ moraju biti cijeli brojevi apsolutne vrijednosti najviše $10^{18}$. Vrijednost $r$ mora biti nenegativan realan broj ne veći od $10^{18}$.</li>
<li>U slučaju pravca ispiši „<code>L a b c</code>”, što znači da pravac $L$ zadovoljava jednadžbu $ax + by = c$.<br>
Vrijednosti $a$, $b$, $c$ moraju biti cijeli brojevi apsolutne vrijednosti najviše $10^{18}$.</li>
</ul>
<p>Pri provjeri tvog odgovora žiri će najprije provjeriti siječe li $\Gamma_{opt}$ svaku od kružnica $C_i$. To se provjerava ovako:</p>
<ul>
<li>u slučaju kružnice: vrijedi li
$$|R - r| - \varepsilon \le d(O, p_i) \le R + r + \varepsilon$$
($d(O, p_i)$ je euklidska udaljenost točaka $p_i$ i $O$),</li>
<li>u slučaju pravca: vrijedi li $d(L, p_i) \le R + \varepsilon$ ($d(L, p_i)$ je udaljenost točke $p_i$ od pravca $L$).</li>
</ul>
<p>Ovdje je $\varepsilon = 10^{-6}$.</p>
<p>Nakon toga će se tvoj odgovor smatrati točnim ako apsolutna ili relativna pogreška između tvog $R_{opt}$ i $R_{opt}$ žirija nije veća od $10^{-6}$.</p>
<p><em>Napomena prevoditelja:</em> u izvorniku je uvjet za pravac otisnut kao „$R \le d(L, p_i) + \varepsilon$”, što je očita tiskarska pogreška (pravac siječe kružnicu upravo kad je udaljenost središta od pravca najviše $R$); gore je naveden smisleni oblik.</p>
<h3>Primjeri</h3>
<p><strong>Ulaz 1</strong></p>
<pre style="overflow-x:auto">4
2 1
1 3
2 4
7 2</pre>
<p><strong>Izlaz 1</strong></p>
<pre style="overflow-x:auto">0.27069063257455492223
C 1152 720 288 2.77069063257455492234</pre>
<p><strong>Ulaz 2</strong></p>
<pre style="overflow-x:auto">7
26919 7739
85584 91359
47712 21058
13729 26355
16636 96528
88747 93023
46770 1150</pre>
<p><strong>Izlaz 2</strong></p>
<pre style="overflow-x:auto">9663.87959749101919015857
C 3605577680770432 5873755742321056 96368792608 50864.33205303458045065668</pre>
<p><strong>Ulaz 3</strong></p>
<pre style="overflow-x:auto">10
756 624
252 208
504 416
378 312
203 287
329 391
0 0
707 703
126 104
581 599</pre>
<p><strong>Izlaz 3</strong></p>
<pre style="overflow-x:auto">46.05915288207108030175
L -1248 1512 90300</pre>
<h3>Napomena</h3>
<p>U izvorniku su ovdje nacrtana prva dva primjera: zadane točke, male kružnice polumjera $R_{opt}$ oko njih i velika kružnica $\Gamma_{opt}$ koja svaku od malih kružnica dodiruje (neke iznutra, neke izvana). U prvom primjeru $\Gamma_{opt}$ ima središte $(4,\ 2.5)$ i polumjer približno $2.77$.</p>
<p>Pazi na preljev. Razmisli o upotrebi tipova <code>long double</code> ili <code>__int128</code>.</p>
''',
    'hints': [
        r'''
<p>Zamisli da je središte $O$ kružnice $\Gamma$ već odabrano. Kružnica oko $p_i$ polumjera $R$ siječe $\Gamma$ polumjera $r$ točno kad je $|R - r| \le d(O, p_i) \le R + r$. Koji je polumjer $r$ najbolji i koliki je tada najmanji $R$? Odgovor ovisi samo o dvije točke: onoj najbližoj i onoj najdaljoj od $O$.</p>
''',
        r'''
<p>Treba dakle naći točku $O$ koja minimizira $\max_i d(O, p_i) - \min_i d(O, p_i)$. Podijeli ravninu prema tome <em>koja</em> je točka najbliža (Voronoijev dijagram) i <em>koja</em> je najdalja (dijagram najdalje točke). Unutar jednog područja funkcija je $d(O, p_{far}) - d(O, p_{near})$ za dvije fiksne točke – kako izgledaju njezine razinske krivulje? A čemu odgovara pravac? (Kružnica čije središte bježi u beskonačnost.)</p>
''',
        r'''
<p>Razinske krivulje su grane hiperbole, a skupovi $\{O : d(O, p_{far}) - d(O, p_{near}) \ge D\}$ su konveksni. Zato se na konveksnom području minimum postiže u vrhu (ili „u beskonačnosti”, što je slučaj pravca: polovica širine skupa točaka, rotirajuća šestila). Vrhovi područja su vrhovi jednog od dvaju dijagrama ili sjecišta brida jednog s bridom drugog – a takvih je kandidata $O(n^2)$.</p>
''',
    ],
    'tips': [
        r'''Kad se optimizira „po svim kružnicama”, najprije fiksiraj središte: često se optimalni polumjer i vrijednost izraze zatvorenom formulom (ovdje preko najbliže i najdalje točke), pa ostaje optimizacija po jednoj točki ravnine.''',
        r'''Funkciju oblika „max minus min” razbij na područja u kojima su i max i min fiksni (ovdje presjek ćelija Voronoijeva dijagrama i dijagrama najdalje točke). Ako su nadrazinski skupovi funkcije na području konveksni (kvazikonkavnost), minimum je u vrhu područja – dovoljno je pregledati vrhove.''',
        r'''Pravac je granični slučaj kružnice sa središtem u beskonačnosti. Neomeđene dijelove područja zato ne treba posebno analizirati: njihov limes pokriva zaseban, jednostavniji problem (širina skupa točaka).''',
        r'''Razliku dvaju velikih korijena računaj kao $\dfrac{a^2 - b^2}{a + b}$ s egzaktnim brojnikom; u geometriji s cjelobrojnim ulazom sve predikate (s koje je strane pravca sjecište dvaju pravaca) računaj egzaktno u <code>__int128</code>, a pomični zarez ostavi samo za završni ispis.''',
    ],
    'solution': r'''
<p>Zadano je $N$ središta $p_1, \dots, p_N$ kružnica jednakog polumjera $r$; traži se najmanji $r$ za koji postoji poopćena kružnica $\Gamma$ koja siječe svih $N$ kružnica.</p>
<p><strong>Ključna ideja.</strong> Ako je središte kružnice $\Gamma$ fiksirano u točki $O$, optimalni polumjer od $\Gamma$ je $\frac12\bigl(\max_i d(p_i, O) + \min_i d(p_i, O)\bigr)$, a pripadni najmanji polumjer zadanih kružnica je $\frac12\bigl(\max_i d(p_i, O) - \min_i d(p_i, O)\bigr)$. Treba dakle naći točku $O$ za koju je razlika udaljenosti do najdalje i do najbliže točke najmanja.</p>
<p>Najprije nabrojimo svih $O(n^2)$ parova točaka u ulozi najdalje i najbliže, $p_{far}$ i $p_{near}$. Područje $\{O \mid d(p_{near}, O) \le d(p_i, O)\ \forall i\}$ je presjek $n - 1$ poluravnina određenih simetralama; slično za najdalju točku. Zato je područje $C$ u kojem je $p_{far}$ najdalja, a $p_{near}$ najbliža točka konveksno (ali možda neomeđeno).</p>
<p><strong>Tvrdnja.</strong> Minimum
$$\min_{O \in C}\ \{ d(O, p_{far}) - d(O, p_{near}) \}$$
postiže se u vrhu područja $C$ ili kao limes prema beskonačnosti duž neomeđenog brida (infimum). Skica: za fiksni $D$ krivulja $d(O, p_{far}) - d(O, p_{near}) = D$ je grana hiperbole (za $D = 0$ simetrala točaka $p_{far}$ i $p_{near}$). $C$ cijelo leži s jedne strane simetrale (one bliže $p_{near}$). Povećavamo $D$ dok hiperbola ne dotakne $C$: ili dotakne neki vrh, ili je asimptota paralelna neomeđenom bridu.</p>
<p>Neomeđeni slučaj odgovara pravcu i rješava se gradnjom konveksne ljuske i rotirajućim šestilima (<em>rotating calipers</em>).</p>
<p>Vrhovi područja $C$ po svim parovima $(p_{far}, p_{near})$ zapravo su vrhovi presjeka Voronoijeva dijagrama (VD) i dijagrama najdalje točke (FPVD). Svaki je dijagram podjela ravnine; Eulerovom formulom za planarne grafove dokazuje se da oba imaju linearan broj bridova. Nabrojimo parove ćelija VD-a i FPVD-a i za svaki vrh njihova presjeka izračunamo razliku u $O(1)$. Svaka je ćelija opisana poluravninama, pa ako presjek ćelije s $A$ bridova i ćelije s $B$ bridova izračunamo u $O(A + B)$ (poluravnine su unaprijed sortirane po kutu i samo se spajaju), ukupna je složenost $O(n^2)$.</p>
<p><strong>Gradnja dijagrama.</strong> Oba se dijagrama mogu izgraditi presjekom poluravnina u $O(n^2 \log n)$. Brže: VD u $O(n \log n)$ poznat je geometrijski predložak; u FPVD-u sudjeluju samo točke konveksne ljuske, pa se može izgraditi u $O(n^2)$ ($O(n)$ presjeka poluravnina bez sortiranja, jer poredak simetrala po kutu slijedi iz poretka ljuske), a postoji i randomizirani inkrementalni algoritam linearnog vremena (Chew, 1990.).</p>
<p><strong>Detalji implementacije.</strong> Oprez s degeneriranim slučajevima: $n = 1$, sve točke kolinearne itd. Uobičajena implementacija presjeka poluravnina traži granični okvir da presjek ne bude neomeđen. Neomeđeni je slučaj riješen šestilima, ali okvir mora biti dovoljno velik da obuhvati sva sjecišta: koordinate sjecišta dviju simetrala mogu biti mnogo veće od koordinata točaka ($C = 10^5$), pa treba vrlo velik okvir i pažljivu implementaciju bez preljeva.</p>
''',
    'detailed': r'''
<h3>1. Fiksiramo središte: zadatak postaje „prsten najmanje širine”</h3>
<p>Dvije kružnice, jedna sa središtem $p_i$ i polumjerom $R$, druga sa središtem $O$ i polumjerom $r$, imaju zajedničku točku točno onda kad udaljenost središta $d_i = d(O, p_i)$ zadovoljava $|R - r| \le d_i \le R + r$ (nisu ni predaleko jedna od druge, ni jedna duboko unutar druge). To je upravo uvjet koji provjerava i žiri.</p>
<p>Neka je $O$ fiksirano, $d_{max} = \max_i d_i$ i $d_{min} = \min_i d_i$. Iz $d_{max} \le R + r$ i $d_{min} \ge |R - r| \ge r - R$ oduzimanjem slijedi $d_{max} - d_{min} \le 2R$, dakle</p>
<p>$$R \ge \frac{d_{max} - d_{min}}{2}.$$</p>
<p>Ta se granica postiže: uzmimo $r = \frac{d_{max} + d_{min}}{2}$ i $R = \frac{d_{max} - d_{min}}{2}$. Tada je $r \ge R$, $R + r = d_{max}$ i $|R - r| = r - R = d_{min}$, pa za svaki $i$ vrijedi $|R - r| \le d_i \le R + r$. Geometrijski: sve točke moraju ležati u kružnom vijencu (prstenu) oko $O$ između polumjera $r - R$ i $r + R$, a mi tražimo najuži takav prsten. Definirajmo</p>
<p>$$h(O) = \max_i d(O, p_i) - \min_i d(O, p_i).$$</p>
<p>Ako je $\Gamma$ kružnica, najmanji mogući $R$ je $\frac12 \min_O h(O)$.</p>
<h3>2. Pravac: polovica širine skupa točaka</h3>
<p>Pravac $L$ siječe kružnicu oko $p_i$ točno kad je $d(L, p_i) \le R$. Sve točke moraju dakle ležati u traci širine $2R$ kojoj je $L$ srednjica. <em>Širina</em> skupa točaka $W$ je širina najuže trake (područja između dvaju paralelnih pravaca) koja sadrži sve točke; za pravac je zato najmanji $R$ jednak $W/2$.</p>
<p>Širina se računa na konveksnoj ljusci. Poznata je činjenica da najuža traka ima jedan rub koji sadrži cijelu stranicu ljuske (ako nijedan rub ne sadrži stranicu, traku možemo malo zakrenuti oko dvaju dodirnih vrhova i pritom je suziti). Za svaku stranicu $(u, v)$ treba dakle naći vrh ljuske najdalji od pravca $uv$. Kad stranice obilazimo redom, najdalji se vrh pomiče samo unaprijed – to je tehnika <em>rotirajućih šestila</em> (dva pokazivača po ljusci), ukupno $O(h)$ za ljusku s $h$ vrhova. Udaljenost vrha $w$ od pravca $uv$ je $\frac{(v - u) \times (w - u)}{|v - u|}$, gdje je $\times$ vektorski umnožak u ravnini.</p>
<p>Pravac koji ispisujemo je srednjica trake. Ako je $(d_x, d_y) = v - u$, normala je $(-d_y, d_x)$ i funkcija $s(p) = -d_y x + d_x y$ je konstantna na pravcima paralelnima sa stranicom. Srednjica je $s(p) = \frac{s(u) + s(w)}{2}$; da koeficijenti budu cijeli, sve množimo s $2$: $a = -2 d_y$, $b = 2 d_x$, $c = s(u) + s(w)$.</p>
<h3>3. Dvije podjele ravnine</h3>
<p><strong>Voronoijev dijagram (VD)</strong> skupa točaka dijeli ravninu na <em>ćelije</em>: ćelija točke $p_a$ je skup svih $O$ kojima je $p_a$ najbliža zadana točka. Uvjet $d(O, p_a) \le d(O, p_j)$ kaže da je $O$ s $p_a$-ove strane simetrale dužine $p_a p_j$, a to je poluravnina. Ćelija je presjek $n - 1$ poluravnina, dakle konveksan mnogokut (možda neomeđen). Raspisano u koordinatama:</p>
<p>$$2\,(p_j - p_a) \cdot O \ \le\ |p_j|^2 - |p_a|^2 .$$</p>
<p><strong>Dijagram najdalje točke (FPVD)</strong> je isto to s obrnutom nejednakošću: ćelija točke $p_c$ je skup svih $O$ kojima je $p_c$ najdalja. I ona je presjek poluravnina, dakle konveksna. Neprazne ćelije imaju samo vrhovi konveksne ljuske: skup točaka udaljenih od $O$ najviše $\rho$ je krug, dakle konveksan skup, pa ako sadrži sve vrhove ljuske, sadrži i sve ostale točke – najdalja točka od $O$ uvijek je (i) neki vrh ljuske. Zato FPVD gradimo samo od $h$ vrhova ljuske.</p>
<p>Za par $(p_{near}, p_{far})$ neka je $C$ presjek VD-ćelije točke $p_{near}$ i FPVD-ćelije točke $p_{far}$. $C$ je konveksno, sva takva područja zajedno pokrivaju ravninu, a na $C$ vrijedi</p>
<p>$$h(O) = f(O) := d(O, p_{far}) - d(O, p_{near}) \ge 0 .$$</p>
<h3>4. Ključna tvrdnja: minimum je u vrhu</h3>
<p><strong>Lema 1.</strong> Za $D \ge 0$ i dvije točke $F$, $N$ skup $S_D = \{O : d(O, F) - d(O, N) \ge D\}$ je konveksan.</p>
<p><em>Dokaz.</em> Uvjet glasi $d(O, N) + D \le d(O, F)$. Lijeva je strana udaljenost od $O$ do najdalje točke kruga $B$ sa središtem $N$ i polumjerom $D$ (najdalja točka kruga leži „iza” središta, na udaljenosti $d(O, N) + D$). Zato je $O \in S_D$ ako i samo ako za <em>svaku</em> točku $Q \in B$ vrijedi $d(O, Q) \le d(O, F)$. Za fiksni $Q$ taj uvjet opisuje poluravninu (stranu simetrale dužine $QF$ na kojoj je $Q$; za $Q = F$ cijelu ravninu). $S_D$ je presjek (beskonačno mnogo) poluravnina, a presjek konveksnih skupova je konveksan. $\blacksquare$</p>
<p>Rub skupa $S_D$ je grana hiperbole sa žarištima $F$ i $N$ – to je slika iz službenog rješenja: kako $D$ raste, grana se „stišće” oko $N$.</p>
<p><strong>Lema 2.</strong> Ako su $A, B \in C$ i $O$ leži na dužini $AB$, onda je $f(O) \ge \min(f(A), f(B))$.</p>
<p><em>Dokaz.</em> Neka je $D = \min(f(A), f(B))$. Na $C$ je $f \ge 0$, pa je $D \ge 0$. Točke $A$ i $B$ leže u $S_D$, koji je po Lemi 1 konveksan, pa je i $O \in S_D$, tj. $f(O) \ge D$. $\blacksquare$ (Funkcije s tim svojstvom zovu se <em>kvazikonkavne</em>.)</p>
<p><strong>Omeđeno područje.</strong> Ako je $C$ omeđen konveksan mnogokut, svaka njegova točka leži na dužini između dviju točaka ruba, a svaka točka ruba na bridu između dvaju vrhova. Dvostrukom primjenom Leme 2 slijedi $f(O) \ge \min_{\text{vrhovi } V} f(V)$ za svaki $O \in C$.</p>
<p><strong>Neomeđeno područje.</strong> Neomeđeno konveksno područje koje ne sadrži cijeli pravac sastoji se od točaka oblika $V + t u$, gdje je $V$ konveksna kombinacija vrhova, $u$ jedinični vektor smjera u kojem područje „bježi” u beskonačnost, a $t \ge 0$; cijela zraka $V + s u$, $s \ge 0$, leži u $C$. Po Lemi 2, za svaki $s \gt t$ vrijedi $f(V + tu) \ge \min\bigl(f(V),\ f(V + su)\bigr)$, pa puštanjem $s \to \infty$</p>
<p>$$f(V + tu) \ \ge\ \min\Bigl(f(V),\ \lim_{s \to \infty} f(V + su)\Bigr).$$</p>
<p>Koliki je taj limes? Za daleku točku $O = V + su$ vrijedi $d(O, p) = s + u \cdot (V - p) + o(1)$ (udaljenost do daleke točke je, do na zanemarivu pogrešku, projekcija na smjer $u$). Zato $d(O, p) - d(O, q) \to u \cdot (q - p)$. Na zraci je $p_{far}$ najdalja točka: $d(O, p_i) - d(O, p_{far}) \le 0$ za sve $i$, pa u limesu $u \cdot p_{far} \le u \cdot p_i$, tj. $p_{far}$ ima najmanju projekciju na $u$. Jednako tako $p_{near}$ ima najveću projekciju. Dakle</p>
<p>$$\lim_{s \to \infty} f(V + su) = \max_i\, u \cdot p_i - \min_i\, u \cdot p_i ,$$</p>
<p>a to je širina najuže trake okomite na $u$ koja sadrži sve točke – broj koji je barem $W$. Limes u beskonačnosti nikad nije bolji od pravca, a pravac (odjeljak 2) postiže točno $W/2$. To je precizno značenje rečenice „neomeđeni slučaj odgovara pravcu”.</p>
<p><strong>Područja koja sadrže cijeli pravac.</strong> Ako $C$ sadrži pravac smjera $u$, gornji zaključak vrijedi i za $u$ i za $-u$: $p_{far}$ ima i najmanju i najveću projekciju na $u$, pa sve točke imaju istu projekciju, tj. sve su kolinearne. Taj slučaj rješavamo zasebno (odgovor $0$). Ako točke nisu kolinearne, svako neprazno područje $C$ ima barem jedan vrh.</p>
<p><strong>Zaključak.</strong> Ako točke nisu kolinearne,</p>
<p>$$R_{opt} = \frac12 \min\Bigl(W,\ \min_{V} h(V)\Bigr),$$</p>
<p>gdje $V$ prolazi vrhovima svih područja $C$. Kandidata je konačno mnogo, pa minimum postoji.</p>
<h3>5. Koji su to vrhovi</h3>
<p>$C$ je presjek dvaju konveksnih mnogokuta (VD-ćelije i FPVD-ćelije). Vrh presjeka dvaju mnogokuta je ili vrh jednog od njih ili točka u kojoj se brid jednog siječe s bridom drugog. Zato je dovoljno pregledati tri vrste kandidata i za svakog izračunati $h$:</p>
<ol>
<li><strong>Vrhovi VD-a.</strong> Najbliža je točka poznata (bilo koja od točaka čije se ćelije tu sastaju), a najdalju nađemo prolaskom po vrhovima ljuske: $O(h)$ po vrhu.</li>
<li><strong>Vrhovi FPVD-a.</strong> Najdalja je točka poznata, najbližu nađemo prolaskom po svim točkama: $O(n)$ po vrhu.</li>
<li><strong>Sjecišta brida VD-a i brida FPVD-a.</strong> Brid VD-a između ćelija točaka $a$ i $b$ dio je simetrale dužine $ab$ i na njemu je $a$ (i $b$) najbliža točka; brid FPVD-a između ćelija $c$ i $d$ dio je simetrale dužine $cd$ i na njemu je $c$ najdalja. U sjecištu je zato $h(O) = d(O, c) - d(O, a)$, što se računa u $O(1)$.</li>
</ol>
<p>Smijemo pregledati i više točaka nego što je nužno: za svakog kandidata računamo pravu vrijednost $h$, a ona nikad nije manja od optimuma.</p>
<p><strong>Koliko ima bridova?</strong> VD je planaran graf; njegov dual (Delaunayeva triangulacija) ima $n$ vrhova, pa po Eulerovoj formuli najviše $3n - 6$ bridova, a VD najviše $2n - 5$ vrhova. FPVD je stablo s najviše $2h - 3$ bridova i $h - 2$ vrha. Za $n = 3000$ to je najviše oko $9000 \cdot 6000 = 5.4 \cdot 10^7$ parova bridova.</p>
<h3>6. Gradnja dijagrama presjekom poluravnina</h3>
<p>Svaku ćeliju gradimo izravno iz definicije, kao presjek poluravnina (službeno rješenje navodi da je to dovoljno brzo). Standardni algoritam: poluravnine sortiramo po kutu normale; među onima istog smjera zadržimo najstrožu; zatim ih redom dodajemo u red s dva kraja. Prije dodavanja nove poluravnine s kraja (i s početka) reda izbacujemo pravce čije sjecište sa susjedom u redu nije strogo unutar nove poluravnine – taj pravac više ne sudjeluje u rubu. Na kraju još krajeve reda „očistimo” jedan o drugi. Složenost je $O(m \log m)$ za $m$ poluravnina.</p>
<p>Algoritam pretpostavlja omeđen presjek, a rubne ćelije su neomeđene. Zato dodajemo četiri poluravnine okvira $|x|, |y| \le 10^{17}$. Dio brida koji okvir odsiječe nije važan: sva sjecišta dviju simetrala imaju koordinate manje od $8 \cdot 10^{15}$ (vidi odjeljak 8), dakle duboko unutar okvira, a vrhove na samom okviru ne uzimamo kao kandidate – beskonačnost pokriva pravac.</p>
<p>Iz reda na kraju čitamo ćeliju: $k$-ti pravac nosi jedan brid, omeđen prethodnim i sljedećim pravcem u redu, a sjecište dvaju uzastopnih pravaca je vrh. Brid pamtimo kao trojku (pravac, prethodna poluravnina, sljedeća poluravnina) – točka pravca leži na bridu točno kad je unutar obje susjedne poluravnine. Svaki brid pripada dvjema ćelijama, a vrh trima ili više; da ih ne obrađujemo više puta, bilježimo ih samo u ćeliji točke s najmanjim indeksom.</p>
<p><strong>Degeneracije.</strong> Koordinate su cijeli brojevi, pa su četiri ili više točaka na istoj kružnici česta pojava (npr. vrhovi pravokutnika). Tada više simetrala prolazi istom točkom, a neke ćeliju samo dodiruju u vrhu. Budući da iz reda izbacujemo i pravce čije je sjecište <em>na rubu</em> nove poluravnine (ne samo izvan nje), takvi suvišni pravci nestaju i ne nastaju bridovi duljine nula. Za to je nužno da se položaj sjecišta ispituje egzaktno.</p>
<h3>7. Sjecišta bridova</h3>
<p>Službeno rješenje za svaki par (VD-ćelija, FPVD-ćelija) računa presjek u vremenu proporcionalnom zbroju broja bridova, što ukupno daje $O(n^2)$. Naša implementacija do istih kandidata dolazi jednostavnije: za svaki par (brid VD-a, brid FPVD-a) izračuna sjecište njihovih pravaca i provjeri leži li ono na oba brida (četiri ispitivanja poluravnina). Parova je $O(n \cdot h) = O(n^2)$, dakle ista asimptotika, bez spajanja sortiranih popisa. Paralelne parove preskačemo: ako se dva brida preklapaju, krajevi preklapanja su vrhovi dijagrama, a oni su već pokriveni.</p>
<h3>8. Egzaktna aritmetika i veličina brojeva</h3>
<p>Pravac simetrale ima cjelobrojne koeficijente $a x + b y = c$ s $|a|, |b| \le 2 \cdot 10^5$ i $|c| \le 2 \cdot 10^{10}$. Sjecište dvaju pravaca je, po Cramerovu pravilu,</p>
<p>$$O = \Bigl(\frac{X}{Z}, \frac{Y}{Z}\Bigr),\quad Z = a_1 b_2 - a_2 b_1,$$</p>
<p>$$X = c_1 b_2 - c_2 b_1,\quad Y = a_1 c_2 - a_2 c_1 .$$</p>
<p>Vrijedi $|Z| \le 8 \cdot 10^{10}$ i $|X|, |Y| \le 8 \cdot 10^{15}$: sve stane u 64 bita i zadovoljava ograničenje ispisa $10^{18}$, a to je ujedno razlog zašto se optimalno središte može zapisati racionalno. (Drugi službeni primjer ispisuje upravo takve brojeve.) Kako je $|Z| \ge 1$, i same su koordinate manje od $8 \cdot 10^{15}$. Središte može biti zaista daleko: tri gotovo kolinearne točke imaju golemu opisanu kružnicu.</p>
<p>Ispitivanje „je li $O$ u poluravnini $a x + b y \le c$” svodi se na predznak izraza $aX + bY - cZ$ (uz $Z \gt 0$), koji doseže oko $10^{21}$, a s pravcima okvira oko $10^{28}$ – previše za 64 bita, ali udobno za <code>__int128</code>. Sve odluke (sortiranje po kutu, izbacivanje iz reda, pripadnost sjecišta bridu, traženje najdalje i najbliže točke) donose se egzaktno. Za najdalju/najbližu točku uspoređujemo $Z\,|p|^2 - 2\,(X x_p + Y y_p)$, što je $|O - p|^2$ pomnoženo sa $Z$ i umanjeno za član koji ne ovisi o $p$.</p>
<p><strong>Stabilan račun vrijednosti.</strong> Kad je središte daleko, $d_{max}$ i $d_{min}$ su golemi i gotovo jednaki, pa bi izravno oduzimanje dvaju korijena izgubilo sve značajne znamenke. Koristimo</p>
<p>$$d_{max} - d_{min} = \frac{d_{max}^2 - d_{min}^2}{d_{max} + d_{min}},$$</p>
<p>a brojnik je</p>
<p>$$|O - p_c|^2 - |O - p_a|^2 = (p_a - p_c) \cdot (2O - p_a - p_c),$$</p>
<p>tj. cijeli broj</p>
<p>$$(p_a - p_c) \cdot \bigl(2X - (x_a + x_c) Z,\ 2Y - (y_a + y_c) Z\bigr)$$</p>
<p>podijeljen sa $Z$. Brojnik računamo egzaktno, a tek dijeljenja i korijene u <code>long double</code>, pa je relativna pogreška reda $10^{-18}$.</p>
<h3>9. Rubni slučajevi</h3>
<ul>
<li><strong>Sve točke kolinearne</strong> (uključujući $n = 1$ i $n = 2$): pravac kroz njih siječe sve kružnice već za $R = 0$. Prepoznajemo ih po tome što konveksna ljuska ima manje od $3$ vrha; ispisujemo pravac kroz dvije krajnje točke (za $n = 1$ bilo koji pravac kroz tu točku). Dijagrami se tada uopće ne grade.</li>
<li><strong>Kolinearne točke na rubu ljuske</strong>: u ljusku uzimamo samo prave vrhove; točke u unutrašnjosti stranice nikad nisu strogo najdalje.</li>
<li><strong>Izjednačenje pravca i kružnice</strong>: ispisujemo pravac; oba su odgovora valjana.</li>
<li><strong>Polumjer $r$</strong>: ispisujemo $r = \frac{d_{max} + d_{min}}{2}$; tada je $R + r = d_{max}$ i $r - R = d_{min}$, pa su uvjeti žirija zadovoljeni s jednakošću za najdalju i najbližu točku, a s rezervom za ostale.</li>
</ul>
<h3>10. Složenost</h3>
<p>Konveksna ljuska i šestila: $O(n \log n)$. VD: $n$ presjeka po $n$ poluravnina, $O(n^2 \log n)$; FPVD: $O(h^2 \log h)$. Vrhovi: $O(n)$ vrhova puta $O(n)$. Parovi bridova: $O(n \cdot h)$, najviše oko $5.4 \cdot 10^7$ jednostavnih ispitivanja. Ukupno $O(n^2 \log n)$ vremena i $O(n)$ memorije; za $n = 3000$ program radi oko $1$–$2$ sekunde uz ograničenje od $10$ sekundi. Službeno rješenje napominje da se gradnja dijagrama može spustiti na $O(n^2)$ ili niže, no parovi ćelija ionako traže $\Theta(n^2)$ u najgorem slučaju.</p>
''',
    'verified': r'''uzorci 3/3 (checker: valjanost ispisane $\Gamma$ uz $\varepsilon = 10^{-6}$ i usporedba $R$); 300 slučajnih malih testova ($n \le 7$; slučajne, kolinearne, kocikličke i gotovo kolinearne točke, dva paralelna pravca, male rešetke) protiv brute forcea koji u egzaktnim razlomcima ispituje sjecišta svih parova simetrala i sve smjerove pravaca, te još 2000 takvih testova uz strožu toleranciju $10^{-11}$; brute force je dodatno na 200 testova uspoređen s numeričkim lokalnim pretraživanjem po središtu (nijedno bolje središte nije nađeno); 3 velika testa preko <code>stress.py</code> i ukupno 6 vrsta velikih testova s $n = 3000$ (slučajne točke, sve točke u konveksnom položaju, rešetka $55 \times 55$, mnogokut s unutarnjim točkama, gotovo kolinearne točke, točke uz kružnicu): najviše 2.2 s uz ograničenje 10 s, a svaki je ispis potvrđen checkerom.''',
}
