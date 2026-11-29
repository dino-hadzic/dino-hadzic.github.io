# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 2: SPb – zadatak D "Bishops"."""

PROBLEM = {
    'letter': 'D',
    'title': 'Bishops',
    'title_hr': 'Lovci',
    'slug': 'D_bishops',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Šahovski lovac napada svako polje koje s njim dijeli dijagonalu.</p>
<p>Postavi najveći mogući broj lovaca na šahovsku ploču dimenzija $n \times m$ tako da se nikoja dva međusobno ne napadaju.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalaze se dva cijela broja $n$ i $m$: dimenzije šahovske ploče ($1 \le n, m \le 10^5 + 1$).</p>
<h3>Izlaz</h3>
<p>U prvi redak ispiši cijeli broj $k$: najveći mogući broj lovaca na ploči $n \times m$ takvih da se međusobno ne napadaju. U svaki od sljedećih $k$ redaka ispiši dva cijela broja: koordinate lovaca. Prva koordinata mora biti u rasponu $[1, n]$, a druga u rasponu $[1, m]$. Ako postoji više mogućih odgovora, ispiši bilo koji od njih.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>2 5</pre>
<p>Izlaz 1:</p>
<pre>6
2 5
1 5
2 3
1 1
1 3
2 1</pre>
<p>Ulaz 2:</p>
<pre>5 5</pre>
<p>Izlaz 2:</p>
<pre>8
1 1
1 2
5 4
1 3
5 3
1 4
5 2
1 5</pre>
''',
    'hints': [
        r'''
<p>Svako polje $(i, j)$ leži na točno dvije dijagonale: na jednoj je stalan zbroj $i + j$, a na drugoj razlika $i - j$. Što uvjet „lovci se ne napadaju” znači izražen preko tih dviju vrsta dijagonala? Kojem poznatom problemu na grafovima to odgovara ako su dijagonale vrhovi, a polja bridovi?</p>
''',
        r'''
<p>Traži se najveće sparivanje u bipartitnom grafu (zbrojne dijagonale, razlikovne dijagonale). Opći algoritmi su prespori za $2 \cdot 10^5$ vrhova i do $10^{10}$ bridova, ali graf je vrlo pravilan: pogledaj koje razlikovne dijagonale siječe jedna zbrojna dijagonala. Čine li one nešto „uzastopno” (pazi na parnost – bijela i crna polja su neovisna)?</p>
''',
        r'''
<p>Svaka zbrojna dijagonala susjedna je <em>segmentu</em> razlikovnih dijagonala iste parnosti. Sparivanje segmenata s točkama rješava se pohlepno: obradi segmente po rastućem desnom kraju i svakome dodijeli najmanju još slobodnu točku unutar njega. Najmanju slobodnu točku brzo nalazi struktura unija-pronađi (ili <code>std::set</code>).</p>
''',
    ],
    'tips': [
        r'''Figure koje napadaju po pravcima (topovi, lovci) često se modeliraju bipartitnim grafom „pravci jedne vrste – pravci druge vrste” u kojem je polje brid; skup figura koje se ne napadaju je tada sparivanje.''',
        r'''Ako je u bipartitnom grafu svaki vrh jedne strane susjedan <em>segmentu</em> vrhova druge strane, najveće sparivanje ne traži protoke: dovoljan je pohlepni algoritam „po desnom kraju, uzmi najmanju slobodnu točku” u $O(N \log N)$.''',
        r'''„Najmanji slobodni indeks $\ge x$” uz samo zauzimanje (bez oslobađanja) najlakše se održava unijom-pronađi u kojoj zauzeti indeks pokazuje na sljedećeg kandidata; skok može biti i $2$ ako nas zanimaju samo indeksi iste parnosti.''',
        r'''Kod konstruktivnih zadataka isplati se brute forceom ispisati optimume za male ulaze: iz tablice se odmah vidi formula za odgovor, kojom se zatim može provjeriti i rješenje na velikim ulazima.''',
    ],
    'solution': r'''
<p>Treba postaviti najveći broj lovaca na ploču $n \times m$ tako da se međusobno ne napadaju. Postoji općenit način rješavanja i mnoštvo eksplicitnih konstrukcija.</p>
<p><strong>Općenit način.</strong> Promotrimo bipartitni graf čiji su vrhovi dijagonale (jedna strana su dijagonale jednog smjera, druga strana dijagonale drugog smjera), a bridovi njihova sjecišta, tj. polja ploče. Bijela i crna polja možemo promatrati neovisno, a u tom grafu treba naći najveće sparivanje. Uočimo da je svaki vrh jedne strane povezan sa <em>segmentom</em> vrhova druge strane. Sparivanje u grafu s tim svojstvom nalazi se lako: sortiramo sve segmente po desnom kraju i za svaki pohlepno odaberemo najljeviji prikladan (još slobodan) vrh.</p>
<p><strong>Eksplicitna konstrukcija.</strong> Zakrenimo ploču tako da bude položena (šira nego viša), a zatim postavljajmo lovce na polja sljedećim prioritetom, preskačući svako polje koje je već napadnuto:</p>
<ol>
<li>lijevi rub ploče,</li>
<li>desni rub ploče,</li>
<li>jedan ili dva (ovisno o parnosti dimenzija ploče) srednja retka, slijeva nadesno.</li>
</ol>
<p>Primjeri za ploče $5 \times 5$, $5 \times 11$ i $4 \times 14$ (<code>L</code> je lovac):</p>
<pre>L....
L...L
L...L
L...L
L....

L.........L
L.........L
L..LLLLL..L
L.........L
L.........L

L............L
L..L.L.L.L...L
L..L.L.L.L...L
L............L</pre>
''',
    'detailed': r'''
<p>Razrađujemo prvi, općeniti način iz službenog rješenja (sparivanje dijagonala pohlepnim algoritmom) jer se on može u potpunosti dokazati; njega implementira i priloženi kod. Eksplicitnu konstrukciju komentiramo na kraju.</p>

<h3>1. Dijagonale kao brojevi</h3>
<p>Polje u retku $i$ i stupcu $j$ označimo s $(i, j)$, $1 \le i \le n$, $1 \le j \le m$. Lovac se kreće dijagonalno, pa s polja $(i, j)$ napada polja $(i + t, j + t)$ i polja $(i + t, j - t)$ za sve cijele $t \ne 0$ (dok su unutar ploče). Na prvima je stalna razlika $i - j$, a na drugima zbroj $i + j$. Zato uvodimo dvije vrste dijagonala:</p>
<ul>
<li><strong>zbrojna dijagonala</strong> $s$: sva polja s $i + j = s$, za $s = 2, 3, \dots, n + m$ (ima ih $n + m - 1$);</li>
<li><strong>razlikovna dijagonala</strong> $d$: sva polja s $i - j = d$, za $d = 1 - m, \dots, n - 1$ (također $n + m - 1$).</li>
</ul>
<p>Dva lovca na različitim poljima napadaju se točno onda kad leže na istoj zbrojnoj ili na istoj razlikovnoj dijagonali. (Između njih ne može stajati ništa što bi „zaklonilo” napad a da i samo nije lovac na istoj dijagonali, pa zaklanjanje ne mijenja uvjet: ako dva lovca dijele dijagonalu, neka dva susjedna na njoj sigurno se napadaju.)</p>
<p>Polje je jednoznačno određeno parom $(s, d)$: iz $i + j = s$ i $i - j = d$ slijedi</p>
$$i = \frac{s + d}{2}, \qquad j = \frac{s - d}{2}.$$
<p>Odavde se vidi i da $s$ i $d$ uvijek imaju <em>istu parnost</em> (jer je $s - d = 2j$). Polja s parnim $s$ su jedne boje, a s neparnim druge; lovac nikad ne mijenja boju polja, pa su dvije boje potpuno neovisne.</p>

<h3>2. Prevođenje na sparivanje u bipartitnom grafu</h3>
<p><em>Bipartitni graf</em> je graf čiji su vrhovi podijeljeni u dvije strane, a svaki brid spaja vrh jedne strane s vrhom druge. <em>Sparivanje</em> je skup bridova od kojih nikoja dva nemaju zajednički vrh; <em>najveće sparivanje</em> je ono s najviše bridova.</p>
<p>Napravimo bipartitni graf: lijeva strana su zbrojne dijagonale, desna razlikovne, a svako polje $(i, j)$ je brid između $s = i + j$ i $d = i - j$. Skup lovaca u kojem se nikoja dva ne napadaju je skup polja od kojih nikoja dva ne dijele ni $s$ ni $d$ – dakle upravo skup bridova bez zajedničkih vrhova, tj. sparivanje. Vrijedi i obrat. Zato je:</p>
<p style="text-align:center"><strong>najveći broj lovaca = veličina najvećeg sparivanja</strong>,</p>
<p>a bridovi sparivanja izravno daju polja na koja stavljamo lovce.</p>
<p>Graf ima oko $2 \cdot 10^5$ vrhova i $n \cdot m$ bridova (do $10^{10}$), pa opći algoritmi za sparivanje (Kuhn, Hopcroft–Karp) ne dolaze u obzir – ne smijemo bridove ni ispisati. Treba iskoristiti posebnu građu grafa.</p>

<h3>3. Susjedi zbrojne dijagonale čine segment</h3>
<p>Fiksirajmo zbrojnu dijagonalu $s$. Njezina su polja $(i, s - i)$ za sve retke $i$ za koje je i stupac $s - i$ unutar ploče: $1 \le i \le n$ i $1 \le s - i \le m$, tj.</p>
$$lo = \max(1,\ s - m) \ \le\ i\ \le\ \min(n,\ s - 1) = hi.$$
<p>Polje u retku $i$ leži na razlikovnoj dijagonali $d = i - (s - i) = 2i - s$. Kad $i$ prolazi redom $lo, lo + 1, \dots, hi$, vrijednost $d$ prolazi</p>
$$2\,lo - s,\ \ 2\,lo - s + 2,\ \ \dots,\ \ 2\,hi - s,$$
<p>dakle <strong>sve</strong> brojeve iste parnosti kao $s$ iz segmenta $[L_s, R_s] = [2\,lo - s,\ 2\,hi - s]$. Unutar jedne boje (jedne parnosti) razlikovne dijagonale poredane po $d$ možemo zamisliti kao točke na pravcu, a svaka zbrojna dijagonala je susjedna točno točkama jednog segmenta. Problem je time postao:</p>
<p><em>Zadani su segmenti i točke. Svakom segmentu smijemo dodijeliti najviše jednu točku unutar njega, a svaku točku najviše jednom segmentu. Dodijeli što više.</em></p>
<p>Uvjet parnosti ne treba posebno obrađivati: $L_s$ ima parnost od $s$, pa je dovoljno da se pri traženju slobodne točke krećemo u koracima po $2$ počevši od $L_s$.</p>

<h3>4. Pohlepni algoritam</h3>
<p>Obrađujemo segmente redom po rastućem desnom kraju $R$ (izjednačene bilo kojim redom). Za trenutni segment $[L, R]$ nađemo <strong>najmanju još slobodnu točku</strong> $p \ge L$ (odgovarajuće parnosti). Ako je $p \le R$, sparimo segment s $p$ i točku označimo zauzetom; inače segment ostaje nesparen.</p>
<p><strong>Tvrdnja.</strong> Dobiveno sparivanje je najveće.</p>
<p><em>Dokaz.</em> Indukcijom po broju obrađenih segmenata dokazujemo: <em>postoji najveće sparivanje koje se slaže sa svim dosad donesenim odlukama</em> (svaki obrađeni segment u njemu je sparen s istom točkom kao kod nas, odnosno nesparen ako je kod nas nesparen). Prije prvog koraka tvrdnja vrijedi trivijalno. Neka je $M$ takvo najveće sparivanje prije obrade segmenta $I = [L, R]$ i neka je $p$ najmanja slobodna točka $\ge L$. Točke koje smo dosad zauzeli zauzete su istim segmentima i u $M$, pa $I$ u $M$ može biti sparen samo s točkom koja je kod nas slobodna.</p>
<ul>
<li><strong>Nema slobodne točke u $I$</strong> ($p \gt R$ ili $p$ ne postoji). Tada $I$ ni u $M$ ne može biti sparen, a mi ga ostavljamo nesparenim – $M$ se i dalje slaže s nama.</li>
<li><strong>$M$ sparuje $I$ s $p$.</strong> Nema se što mijenjati.</li>
<li><strong>$M$ sparuje $I$ s točkom $q \ne p$.</strong> Točka $q$ je slobodna i u $I$, pa je $q \gt p$ (jer je $p$ najmanja takva). Ako je $p$ u $M$ nesparena, u $M$ jednostavno zamijenimo par $(I, q)$ parom $(I, p)$. Ako je $p$ u $M$ sparena s nekim segmentom $J = [L', R']$, tada $J$ još nije obrađen (inače bi $p$ bila zauzeta), pa je $R' \ge R$. Vrijedi $L' \le p \lt q \le R \le R'$, dakle i $q$ leži u $J$. Zamijenimo parove $(I, q), (J, p)$ parovima $(I, p), (J, q)$: sparivanje je i dalje ispravno i iste veličine.</li>
<li><strong>$I$ je u $M$ nesparen.</strong> Ako je i $p$ u $M$ nesparena, dodavanjem para $(I, p)$ dobili bismo veće sparivanje, što proturječi tome da je $M$ najveće – ovaj slučaj nije moguć. Ako je $p$ sparena sa segmentom $J$ (koji, kao gore, još nije obrađen), par $(J, p)$ zamijenimo parom $(I, p)$: veličina ostaje ista.</li>
</ul>
<p>U svim slučajevima dobili smo najveće sparivanje koje se slaže s nama i nakon obrade segmenta $I$; pritom nismo dirali parove ranije obrađenih segmenata. Nakon posljednjeg segmenta to sparivanje je upravo naše. $\square$</p>
<p>Ključno mjesto dokaza je treći slučaj: zato što segmente obrađujemo po desnom kraju, svaki kasniji segment koji sadrži $p$ sadrži i sve točke između $p$ i $R$, pa mu ne škodi ako mu „uzmemo” $p$ i damo veću točku.</p>

<h3>5. Brzo traženje najmanje slobodne točke</h3>
<p>Razlikovne dijagonale pomaknemo za $m$ da indeksi budu pozitivni: $e = d + m \in [1, n + m - 1]$. Točke se samo zauzimaju (nikad ne oslobađaju), pa koristimo <em>uniju-pronađi</em> (engl. <em>disjoint set union</em>): za svaki indeks pamtimo pokazivač $\text{sljedeca}[e]$. Slobodna točka pokazuje na samu sebe; kad točku $e$ zauzmemo, postavimo $\text{sljedeca}[e] = e + 2$ (sljedeći kandidat iste parnosti). Funkcija $\text{nadji}(e)$ slijedi pokazivače dok ne dođe do točke koja pokazuje na sebe – to je najmanja slobodna točka $\ge e$ iste parnosti – i usput sve posjećene točke preusmjeri izravno na nju (<em>sažimanje puta</em>), zbog čega su kasniji upiti brzi. Polje ima dva dodatna elementa iza kraja (indeksi $n + m$ i $n + m + 1$) koji su uvijek „slobodni” i znače „nema više točaka”; oni su veći od svakog $R$, pa se nikad ne dodijele.</p>
<p>Funkcija je napisana iterativno (dvije petlje: prva nađe korijen, druga sažme put), jer bi rekurzija na lancu od $10^5$ zauzetih točaka mogla prepuniti stog. Umjesto unije-pronađi može se koristiti i <code>std::set</code> slobodnih točaka (posebno po parnosti) s <code>lower_bound</code>.</p>

<h3>6. Cijeli algoritam</h3>
<ol>
<li>Za svaki $s = 2, \dots, n + m$ izračunaj $lo = \max(1, s - m)$, $hi = \min(n, s - 1)$ i segment (u pomaknutim indeksima) $$[\,2\,lo - s + m,\ \ 2\,hi - s + m\,].$$</li>
<li>Sortiraj segmente po desnom kraju.</li>
<li>Za svaki segment $[L, R]$ zbrojne dijagonale $s$: $e = \text{nadji}(L)$; ako je $e \le R$, zauzmi $e$ i zapiši lovca na polju $\left(\frac{s + d}{2}, \frac{s - d}{2}\right)$, gdje je $d = e - m$.</li>
<li>Ispiši broj lovaca i polja.</li>
</ol>
<p>Obje boje obrađuju se u istom prolazu: segmenti različite parnosti nikad ne diraju iste točke, pa njihov međusobni redoslijed nije bitan, a unutar svake boje redoslijed je po desnom kraju, kako dokaz traži.</p>

<h3>7. Primjer: ploča $2 \times 5$</h3>
<p>Segmenti u nepomaknutim oznakama $d$ (u zagradi polja dijagonale):</p>
<ul>
<li>$s = 2$: $\{0\}$ (polje $(1,1)$);</li>
<li>$s = 3$: $\{-1, 1\}$ (polja $(1,2), (2,1)$);</li>
<li>$s = 4$: $\{-2, 0\}$; &nbsp; $s = 5$: $\{-3, -1\}$; &nbsp; $s = 6$: $\{-4, -2\}$;</li>
<li>$s = 7$: $\{-3\}$ (polje $(2,5)$).</li>
</ul>
<p>Po desnom kraju redoslijed je $s = 7, 6, 5$, zatim $s = 2$ i $s = 4$ (oba s desnim krajem $0$), pa $s = 3$:</p>
<ul>
<li>$s = 7$ uzima $d = -3$ → polje $(2, 5)$;</li>
<li>$s = 6$ uzima $d = -4$ → polje $(1, 5)$;</li>
<li>$s = 5$: $-3$ je zauzeto, uzima $d = -1$ → polje $(2, 3)$;</li>
<li>$s = 2$ uzima $d = 0$ → polje $(1, 1)$;</li>
<li>$s = 4$ uzima $d = -2$ → polje $(1, 3)$;</li>
<li>$s = 3$: $-1$ je zauzeto, uzima $d = 1$ → polje $(2, 1)$.</li>
</ul>
<p>Ukupno $6$ lovaca, kao u prvom primjeru. Svih $6$ zbrojnih dijagonala je spareno, pa više od toga očito nije moguće.</p>

<h3>8. Rubni slučajevi i složenost</h3>
<ul>
<li>Za $n = 1$ ili $m = 1$ svaka zbrojna dijagonala ima jedno polje i sva su na različitim razlikovnim dijagonalama – algoritam postavi lovca na svako polje (odgovor $\max(n, m)$), bez posebne obrade.</li>
<li>Za kvadratnu ploču $n = m \ge 2$ odgovor je $2n - 2$, a ne $2n - 1$: dijagonale $s = 2$ i $s = 2n$ imaju po jedno polje (dva kuta), oba na razlikovnoj dijagonali $d = 0$, pa jedna od njih ostaje nesparena. Algoritam to dobije sam.</li>
<li>Koordinate su do $10^5 + 1$, a svi međurezultati po apsolutnoj vrijednosti manji od $4 \cdot 10^5$, pa je <code>int</code> dovoljan. Ispisuje se do oko $2 \cdot 10^5$ redaka, pa treba brz ispis (<code>printf</code>).</li>
</ul>
<p>Segmenata i točaka ima po $N = n + m - 1$. Sortiranje je $O(N \log N)$, a $N$ upita unije-pronađi sa sažimanjem puta ukupno $O(N \log N)$ u najgorem slučaju (u praksi gotovo linearno). Memorija je $O(N)$. Za najveću ploču program radi nekoliko stotinki sekunde. (Sortiranje se može i izbjeći: $R_s$ raste do $s = n + 1$, a zatim pada, pa se dva sortirana dijela mogu samo spojiti – ali to ovdje nije potrebno.)</p>

<h3>9. O eksplicitnoj konstrukciji</h3>
<p>Drugi način iz službenog rješenja ne treba nikakvu strukturu podataka: ploču zakrenemo tako da je broj redaka najviše jednak broju stupaca, a zatim redom prolazimo polja lijevog ruba, desnog ruba te srednjeg retka (ako je broj redaka neparan) odnosno dvaju srednjih redaka (ako je paran) slijeva nadesno i na svako polje koje nije napadnuto već postavljenim lovcima stavimo lovca. Za to su dovoljna dva polja oznaka „dijagonala zauzeta” (jedno za $i + j$, drugo za $i - j$), pa je složenost $O(n + m)$.</p>
<p>Intuicija: lovci na lijevom i desnom rubu pokriju dijagonale koje izlaze kroz te rubove, a polja srednjih redaka pokupe dijagonale koje su preostale. Službeno rješenje ne daje dokaz optimalnosti te konstrukcije. Programom smo provjerili da za sve ploče s $n \le 39$, $m \le 79$ ona daje broj lovaca $k$ jednak sljedećoj formuli:</p>
<ul>
<li>$k = \max(n, m)$ ako je $\min(n, m) = 1$;</li>
<li>$k = 2n - 2$ ako je $n = m \ge 2$;</li>
<li>$k = n + m - 2$ ako je $n \ne m$ i oba su parna;</li>
<li>$k = n + m - 1$ inače.</li>
</ul>
<p>Tu smo formulu usporedili s potpunom pretragom na malim pločama i s gore dokazanim pohlepnim sparivanjem na velikima. Zato u kodu koristimo sparivanje, čija je točnost dokazana za sve ploče.</p>
''',
    'verified': r'''uzorci 2/2 (uz checker, jer je točnih rasporeda više); 300 slučajnih malih testova (ploče do $6 \times 6$ i uske do $3 \times 10$) te sve ploče $n, m \le 7$ protiv brute forcea (potpuna pretraga po dijagonalama) – checker provjerava da je broj lovaca optimalan i jednak zatvorenoj formuli, da su polja unutar ploče i da nikoja dva lovca ne dijele dijagonalu; 6 velikih testova <code>stress.py</code> ($n, m$ oko $10^5 + 1$: kvadratna, gotovo kvadratna, uska i slučajna ploča), najviše $0.06$ s uz ograničenje $2$ s, te 10 ručno zadanih velikih ploča (npr. $100001 \times 100001$, $1 \times 100001$, $3 \times 100000$) čiji je izlaz prošao checker.''',
}
