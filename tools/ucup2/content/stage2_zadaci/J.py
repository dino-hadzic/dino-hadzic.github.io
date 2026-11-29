# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 2: SPb – J Transport Pluses."""

PROBLEM = {
    'letter': 'J',
    'title': 'Transport Pluses',
    'title_hr': 'Prijevozni plusevi',
    'slug': 'J_transport_pluses',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Cambeet živi u ravnini. Želi otputovati od svoje kuće, koja se nalazi u točki $(x_h, y_h)$, do izložbe, koja se nalazi u točki $(x_e, y_e)$. U ravnini se može putovati na dva načina i svaki od njih troši energiju.</p>
<p>Prvo, može se kretati po dužini između dviju točaka. Energija potrebna za takvo putovanje jednaka je duljini dužine: kretanje od točke $(x_a, y_a)$ do točke $(x_b, y_b)$ troši $$\sqrt{|x_b - x_a|^2 + |y_b - y_a|^2}$$ jedinica energije.</p>
<p>Drugo, u ravnini postoji $n$ prijevoznih pluseva, označenih cijelim brojevima od $1$ do $n$. Plus $i$ ima središte u točki $(x_i, y_i)$ i povezuje sve točke kojima je $x = x_i$ ili $y = y_i$: iz bilo koje takve točke može se trenutačno otputovati u bilo koju drugu takvu točku, dovoljno je upisati koordinate u mobilnu aplikaciju. Svako korištenje bilo kojeg plusa troši $t$ jedinica energije.</p>
<p>Cambeet se može služiti objema vrstama putovanja u bilo kojem redoslijedu. Pomozi mu pronaći put koji zahtijeva najmanju ukupnu količinu energije.</p>
<h3>Ulaz</h3>
<p>Prvi redak sadrži dva cijela broja $n$ i $t$: broj prijevoznih pluseva i energiju koju troši svako korištenje plusa ($0 \le n, t \le 100$). Drugi redak sadrži dva cijela broja $x_h$ i $y_h$: koordinate Cambeetove kuće ($0 \le x_h, y_h \le 100$). Treći redak sadrži dva cijela broja $x_e$ i $y_e$: koordinate izložbe ($0 \le x_e, y_e \le 100$). Svaki od sljedećih $n$ redaka sadrži dva cijela broja $x_i$ i $y_i$: koordinate središta $i$-tog plusa ($0 \le x_i, y_i \le 100$).</p>
<p>Svi ulazni podaci su cijeli brojevi. Ipak, Cambeet slobodno može putovati i u točke s bilo kojim realnim koordinatama.</p>
<h3>Izlaz</h3>
<p>U prvi redak ispiši realan broj: ukupnu potrošenu energiju. U drugi redak ispiši cijeli broj $k$: broj poteza na putu ($0 \le k \le 10\,000$). U svaki od sljedećih $k$ redaka ispiši tri broja $p_j$, $x_j$ i $y_j$: broj plusa koji se koristi i koordinate sljedećeg odredišta. Vrijednost $p_j$ može biti nula, što znači kretanje po dužini, ili cijeli broj od $1$ do $n$, što znači korištenje plusa s tim brojem. Koordinate mogu biti bilo koji realni brojevi od $0$ do $100$. Kad se koristi plus, taj plus mora povezivati trenutačni položaj i sljedeće odredište. Put mora završiti u točki $(x_e, y_e)$.</p>
<p>Smiješ ispisati bilo koji put koji zahtijeva najmanju ukupnu količinu energije. Odgovor će se smatrati točnim ako se ukupna potrošena energija razlikuje od najmanje moguće za najviše $10^{-3}$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>1 2
1 1
5 3
6 2</pre>
<p>Izlaz 1:</p>
<pre>4.000000
4
0 1 1.67
0 1 2
1 5 2
0 5 3</pre>
<p>Ulaz 2:</p>
<pre>2 1
1 1
6 1
1 3
6 3</pre>
<p>Izlaz 2:</p>
<pre>2.0
2
1 5 3
2 6 1</pre>
<h3>Napomena</h3>
<p>Uz primjere su u izvornom tekstu nacrtane ilustracije putova. U prvom primjeru Cambeet hoda od $(1, 1)$ ravno gore do točke $(1, 2)$ na vodoravnom pravcu plusa $1$ (usput zastane u $(1, 1.67)$, što je dopušteno), plusom se preveze u $(5, 2)$ i hoda do $(5, 3)$: energija je $1 + 2 + 1 = 4$. U drugom primjeru kuća leži na okomitom pravcu plusa $1$, a izložba na okomitom pravcu plusa $2$; plusom $1$ odlazi u točku $(5, 3)$, koja leži i na plusu $2$, pa plusom $2$ na izložbu: energija je $1 + 1 = 2$.</p>
''',
    'hints': [
        r'''
<p>Plus $i$ je unija dvaju pravaca: okomitog $x = x_i$ i vodoravnog $y = y_i$. Koliko je točka $(x, y)$ udaljena od najbliže točke tog plusa? I mogu li dva plusa uopće biti „razdvojena”, tj. bez zajedničke točke?</p>
''',
        r'''
<p>Okomiti pravac jednog plusa uvijek siječe vodoravni pravac drugog. Dakle, s bilo kojeg plusa na bilo koji drugi prelazi se bez ijednog koraka pješice. Ako neki put koristi pet pluseva zaredom, što se događa s cijenom ako zadržiš samo prvi i zadnji?</p>
''',
        r'''
<p>Preostaju samo tri oblika puta: bez pluseva, s točno jednim plusom, ili s točno dva plusa (prvi biraš samo prema kući, drugi samo prema izložbi). Za svaki napiši formulu cijene i uzmi najmanju; pješice se do plusa i od plusa ide okomito na bliži od njegova dva pravca.</p>
''',
    ],
    'tips': [
        r'''<strong>Prije pretrage ograniči oblik optimalnog rješenja.</strong> Kad su „prijelazi” između nekih objekata besplatni ili imaju stalnu cijenu (ovdje: svaka dva plusa se sijeku), sredina puta se može izbaciti i ostaje konstantan broj slučajeva – nije potreban nikakav najkraći put u grafu.''',
        r'''Izraz oblika $\min_{i,j}\,(f(i) + g(j))$ rastavlja se na $\min_i f(i) + \min_j g(j)$: dvostruka petlja postaje dvije jednostruke.''',
        r'''Kad zadatak traži i <em>konstrukciju</em> (put), a ne samo vrijednost, pazi na degenerirane poteze i na ograničenja ispisa (ovdje koordinate u $[0, 100]$). Projekcija točke iz dopuštenog pravokutnika na pravac koji prolazi kroz taj pravokutnik ostaje u njemu.''',
        r'''Geometriju drži u cijelim brojevima dokle god možeš: ovdje je jedina realna veličina izravna udaljenost $|AB|$, a sve ostale cijene i sve ispisane koordinate su cijeli brojevi, pa nema problema s preciznošću.''',
    ],
    'solution': r'''
<p>Treba doći od točke $A$ (kuća) do točke $B$ (izložba). Promotrimo neki put: malo hodanja, korištenje plusa, opet hodanje, drugi plus i tako dalje.</p>
<p>Svaka dva plusa su povezana (sijeku se). Zato, ako koristimo barem dva plusa, možemo preskočiti sve između prvog i zadnjeg plusa: s prvog se izravno prebacimo na zadnji.</p>
<p>Od točke do plusa $i$ (i obrnuto) idemo okomito do pravca $x = x_i$ ili do pravca $y = y_i$, ovisno o tome koji je bliži; udaljenost je $\min(|x - x_i|, |y - y_i|)$.</p>
<p>Ostaje mali broj slučajeva koji mogu biti optimalni:</p>
<ol>
<li><strong>Izravno putovanje</strong> od $A$ do $B$. Provjera u $O(1)$.</li>
<li><strong>Jedan plus:</strong> dođemo do plusa, iskoristimo ga, dođemo do odredišta. Provjera u $O(n)$.</li>
<li><strong>Dva plusa:</strong> dođemo do jednog plusa, prijeđemo na drugi, njime se približimo odredištu i ostatak prijeđemo pješice. Provjera u $O(n^2)$, ili u $O(n)$ ako unaprijed izračunamo udaljenosti od $A$ i od $B$ do svakog plusa (prvi plus biramo kao najbliži točki $A$, drugi kao najbliži točki $B$).</li>
</ol>
<p>Ispišemo najjeftiniji od tih putova; on ima najviše četiri poteza.</p>
''',
    'detailed': r'''
<h3>1. Oznake i model</h3>
<p>Neka je $A = (x_h, y_h)$ kuća, a $B = (x_e, y_e)$ izložba. <em>Plus</em> $i$ je skup točaka $$P_i = \{(x, y) : x = x_i\}$$ $$\cup\ \{(x, y) : y = y_i\},$$ dakle unija okomitog i vodoravnog pravca kroz središte $(x_i, y_i)$ – otuda ime (izgleda kao znak $+$). Put je niz poteza dviju vrsta: <em>hodanje</em> po dužini (cijena = duljina dužine) i <em>vožnja</em> plusom $i$ iz bilo koje točke skupa $P_i$ u bilo koju drugu točku skupa $P_i$ (cijena $t$, bez obzira na udaljenost). Tražimo put najmanje ukupne cijene i moramo ga ispisati.</p>
<p>Ograničenja su sićušna ($n \le 100$), pa težina zadatka nije u brzini, nego u tome da se uvjerimo kako optimalan put ima jedan od svega nekoliko jednostavnih oblika. Točaka u ravnini ima beskonačno mnogo, pa „najkraći put u grafu” ne možemo pokrenuti dok ne znamo koje su točke uopće važne.</p>
<h3>2. Udaljenost točke od plusa</h3>
<p>Za točku $T = (x, y)$ označimo s $d(T, i)$ najmanju duljinu hodanja kojom se iz $T$ može doći do neke točke plusa $i$.</p>
<p><strong>Tvrdnja 1.</strong> Udaljenost $d(T, i)$ jednaka je $$\min(|x - x_i|,\ |y - y_i|).$$</p>
<p><em>Dokaz.</em> Svaka točka okomitog pravca ima apscisu $x_i$, pa je od $T$ udaljena barem $|x - x_i|$ (udaljenost dviju točaka nije manja od razlike njihovih apscisa). Ta se vrijednost postiže u točki $(x_i, y)$ – okomitoj projekciji točke $T$ na taj pravac. Jednako tako, najbliža točka vodoravnog pravca je $(x, y_i)$ na udaljenosti $|y - y_i|$. Plus je unija ta dva pravca, pa je najbliža točka plusa bliža od tih dviju projekcija. $\blacksquare$</p>
<p>Zapamtimo i <em>gdje</em> se minimum postiže: u $(x_i, y)$ ako je $|x - x_i| \le |y - y_i|$, inače u $(x, y_i)$. Kako su svi ulazni brojevi cijeli, i ta je točka cjelobrojna, a $d(T, i)$ je cijeli broj.</p>
<h3>3. Svaka dva plusa se sijeku</h3>
<p><strong>Tvrdnja 2.</strong> Za bilo koja dva plusa $i$ i $j$ točka $(x_i, y_j)$ leži na oba.</p>
<p><em>Dokaz.</em> Apscisa joj je $x_i$, pa leži na okomitom pravcu plusa $i$; ordinata joj je $y_j$, pa leži na vodoravnom pravcu plusa $j$. $\blacksquare$</p>
<p>Posljedica: iz bilo koje točke plusa $i$ u bilo koju točku plusa $j$ stiže se s dvije vožnje i bez hodanja – plusom $i$ do $(x_i, y_j)$, zatim plusom $j$ do cilja – za cijenu točno $2t$.</p>
<h3>4. Donja ograda za svaki put</h3>
<p>Uzmimo proizvoljan put od $A$ do $B$ i neka on ukupno $k$ puta koristi pluseve.</p>
<p><strong>Ako je $k = 0$</strong>, put je izlomljena crta od $A$ do $B$. Po nejednakosti trokuta (izlomljena crta nije kraća od dužine između svojih krajeva) cijena mu je barem $|AB|$.</p>
<p><strong>Ako je $k \ge 1$</strong>, neka je $i$ plus prve vožnje, a $j$ plus zadnje vožnje (za $k = 1$ to je ista vožnja, pa je $i = j$). Prije prve vožnje put samo hoda, od $A$ do neke točke $S \in P_i$ u kojoj ulazi u plus. To hodanje dugo je barem $|AS|$ (opet nejednakost trokuta), a $|AS| \ge d(A, i)$ po definiciji udaljenosti do plusa. Simetrično, nakon zadnje vožnje put samo hoda od neke točke $E \in P_j$ do $B$, što stoji barem $d(B, j)$. Same vožnje stoje $k \cdot t$, a sve ostalo hodanje je nenegativno. Zato je $$\text{cijena} \ \ge\ d(A, i) + k \cdot t$$ $$+\ d(B, j).$$</p>
<p>Sada razlikujemo dva podslučaja.</p>
<ul>
<li>$k = 1$: tada je $i = j$ i cijena je barem $d(A, i) + t + d(B, i)$.</li>
<li>$k \ge 2$: budući da je $t \ge 0$, vrijedi $k \cdot t \ge 2t$, pa je cijena barem $d(A, i) + 2t + d(B, j)$. Ovdje koristimo da je cijena vožnje nenegativna – s negativnim $t$ isplatilo bi se voziti beskonačno i zadatak ne bi imao smisla.</li>
</ul>
<h3>5. Tri kandidata i formula</h3>
<p>Definirajmo tri veličine:</p>
$$C_1 = |AB|,$$
$$C_2 = \min_{i}\ \bigl(d(A, i) + d(B, i)\bigr)$$ $$\qquad +\ t,$$
$$C_3 = \min_{i} d(A, i) + \min_{j} d(B, j)$$ $$\qquad +\ 2t.$$
<p>(Za $n = 0$ postoji samo $C_1$.) Iz 4. odjeljka slijedi da je cijena <em>svakog</em> puta barem $\min(C_1, C_2, C_3)$: put bez vožnji stoji barem $C_1$, put s jednom vožnjom barem $C_2$, a put s barem dvije vožnje barem $d(A, i) + 2t + d(B, j) \ge C_3$, jer je $d(A, i)$ barem najmanja udaljenost od $A$ do nekog plusa, a $d(B, j)$ barem najmanja udaljenost od $B$ do nekog plusa.</p>
<p>Obratno, svaka od tih triju vrijednosti <strong>postiže se</strong> stvarnim putom:</p>
<ul>
<li>$C_1$: hodamo ravno od $A$ do $B$.</li>
<li>$C_2$ (za plus $i$ koji daje minimum): hodamo od $A$ do najbliže točke $S$ plusa $i$, vozimo se plusom $i$ do točke $E$ plusa $i$ najbliže točki $B$, hodamo od $E$ do $B$. Cijena je $d(A, i) + t + d(B, i)$.</li>
<li>$C_3$ (za plus $i$ najbliži točki $A$ i plus $j$ najbliži točki $B$): hodamo od $A$ do najbliže točke $S$ plusa $i$, vozimo se plusom $i$ do sjecišta $(x_i, y_j)$, vozimo se plusom $j$ do točke $E$ plusa $j$ najbliže točki $B$, hodamo od $E$ do $B$. Po Tvrdnji 2 sjecište leži na oba plusa, pa su obje vožnje dopuštene, a cijena je $d(A, i) + 2t + d(B, j)$.</li>
</ul>
<p>Dakle, odgovor je točno $$\min(C_1,\ C_2,\ C_3).$$ To je i formalni smisao rečenice iz službenog rješenja „ako koristimo barem dva plusa, možemo preskočiti sve između prvog i zadnjeg”: sredina puta se zamijeni jednim prelaskom preko sjecišta, što ne može biti skuplje.</p>
<p><strong>Zašto je $C_3$ rastavljen na dva minimuma.</strong> Kod dva plusa trošak $d(A, i) + 2t + d(B, j)$ nema nijedan član koji ovisi istodobno o $i$ i o $j$, pa se $i$ i $j$ biraju neovisno: $$\min_{i, j}\bigl(d(A, i) + d(B, j)\bigr)$$ $$= \min_i d(A, i) + \min_j d(B, j).$$ Zato umjesto $O(n^2)$ parova dovoljan je jedan prolaz kroz pluseve. (Uz $n \le 100$ prošla bi i dvostruka petlja.)</p>
<p><strong>Što ako je u $C_3$ ispalo $i = j$?</strong> Tada je $$C_3 = d(A, i) + 2t + d(B, i)$$ $$\ge d(A, i) + t + d(B, i) \ge C_2,$$ pa $C_3$ nije strogo najbolji i formula ostaje točna. U kodu put s dva plusa biramo samo kad je $C_3 \lt C_2$, a tada je sigurno $i \ne j$.</p>
<p><strong>Jesu li dva plusa ikad potrebna?</strong> Jesu – drugi primjer: $A = (1, 1)$ leži na plusu $1$, $B = (6, 1)$ na plusu $2$, $t = 1$. Izravno je $C_1 = 5$; s jednim plusom $C_2 = 0 + 1 + 2 = 3$; s dva $C_3 = 0 + 2 + 0 = 2$.</p>
<h3>6. Konstrukcija puta i rubni slučajevi</h3>
<p>Put ispisujemo kao najviše četiri poteza: hodanje do $S$, jedna ili dvije vožnje, hodanje do $B$. Na što treba paziti:</p>
<ul>
<li><strong>Koordinate u $[0, 100]$.</strong> Točke $S$ i $E$ su projekcije oblika $(x_i, y)$ ili $(x, y_i)$, a sjecište je $(x_i, y_j)$; svaka koordinata je neka od ulaznih koordinata, dakle cijeli broj iz $[0, 100]$. Ispis je zato egzaktan.</li>
<li><strong>Potezi duljine nula.</strong> Ako $A$ već leži na odabranom plusu ($S = A$) ili $B$ leži na njemu ($E = B$), hodanje duljine $0$ jednostavno ne ispisujemo. Tako u drugom primjeru nastaju samo dva poteza.</li>
<li><strong>$A = B$.</strong> Tada je $C_1 = 0$ i ispisujemo $k = 0$ poteza. Općenito, kod izjednačenja dajemo prednost putu s manje vožnji ($C_1$ pred $C_2$ pred $C_3$).</li>
<li><strong>$n = 0$.</strong> Jedini kandidat je $C_1$.</li>
<li><strong>$t = 0$.</strong> Vožnje su besplatne; formula i dalje vrijedi (u 4. odjeljku trebalo je samo $t \ge 0$).</li>
<li><strong>Preciznost.</strong> $C_2$ i $C_3$ su cijeli brojevi, a $C_1$ je korijen cijelog broja ne većeg od $2 \cdot 100^2$; tip <code>double</code> je više nego dovoljan za traženu točnost $10^{-3}$.</li>
</ul>
<p>Zašto pri izjednačenju biramo manje vožnji: tako izbjegavamo besmislene vožnje „iz točke u istu točku”. Na primjer, ako bi u putu s jednim plusom bilo $S = E$, tada bi hodanje $A \to S \to B$ stajalo najviše $C_2 - t \le C_2$ i bilo barem $|AB|$, pa je $C_1 \le C_2$ i taj put uopće ne biramo.</p>
<h3>7. Algoritam</h3>
<ol>
<li>Izračunaj $C_1 = |AB|$.</li>
<li>Jednim prolazom po plusevima izračunaj $d(A, i)$ i $d(B, i)$ te zapamti: plus s najmanjim $d(A, i) + d(B, i)$ (za $C_2$), plus najbliži točki $A$ i plus najbliži točki $B$ (za $C_3$).</li>
<li>Odaberi najmanju od $C_1, C_2, C_3$ i ispiši pripadni put iz 5. odjeljka, preskačući hodanja duljine $0$.</li>
</ol>
<h3>8. Složenost</h3>
<p>Vrijeme $O(n)$, memorija $O(n)$ (samo za spremanje ulaza). Put ima najviše $4$ poteza, daleko ispod dopuštenih $10\,000$.</p>
''',
    'verified': r'''uzorci 2/2 (checkerom); 300 slučajnih malih testova (koordinate do $1$–$100$, $n \le 10$, uključujući $n = 0$, $t = 0$, $A = B$ i točke na plusevima) protiv brute forcea – Dijkstre po svim cjelobrojnim točkama pravokutnika, koja ne pretpostavlja ništa o obliku puta; <code>check.py</code> simulira ispisani put (valjanost svake vožnje, granice koordinata, kraj u $B$) i uspoređuje stvarnu i ispisanu energiju s optimumom uz toleranciju $10^{-3}$; 3 velika testa s $n = 100$ i koordinatama do $100$ (najviše $0.00$ s uz ograničenje $2$ s).''',
}
