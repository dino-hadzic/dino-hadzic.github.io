# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 4: Taipei – H: Harumachi Kaze."""

PROBLEM = {
    'letter': 'H',
    'title': 'Harumachi Kaze',
    'title_hr': 'Harumachi Kaze (Vjetar koji čeka proljeće)',
    'slug': 'H_harumachi_kaze',
    'tl': '30 s',
    'ml': '256 MiB',
    'statement': r'''
<p><em>Ovo je interaktivni zadatak.</em></p>
<p>Zadana su dva niza $a$ i $b$ duljine $n$ koji se sastoje od nenegativnih cijelih brojeva.</p>
<p>Postoji skrivena permutacija cijelih brojeva od $0$ do $2^{64}-1$: $p(0), p(1), \ldots, p(2^{64}-1)$. Poznato ti je samo da je $p(0) = 0$.</p>
<p>Budući da je $p$ permutacija, definiran je i $p^{-1}$: $p^{-1}(x) = y$ kada je $p(y) = x$.</p>
<p>Zadan je i cijeli broj $B$. Pozitivan cijeli broj $x$ zovemo <em>dragim</em> (engl. <em>cute</em>) ako i samo ako vrijede sljedeća dva uvjeta:</p>
<ul>
<li>Binarni zapis broja $x$, promatran kao niz znakova duljine $B$, je palindrom.</li>
<li>Ako je neki bit u binarnom zapisu broja $x$ jednak $1$, taj bit mora biti među prvih $6$ ili među zadnjih $6$ bitova. Primjerice, za $B = 14$ dva bita u sredini moraju oba biti $0$.</li>
</ul>
<p>Treba podržati upite dviju vrsta.</p>
<p>Prva vrsta upita mijenja jedan element u jednom od nizova.</p>
<p>Druga vrsta upita traži odgovor na sljedeće pitanje: ako ispišemo $2n$ brojeva</p>
$$\begin{gathered}p(a_1),\ \ p(a_1)+p(a_2),\ \ \ldots,\\ p(a_1)+p(a_2)+\ldots+p(a_n)\end{gathered}$$
<p>i</p>
$$\begin{gathered}p(b_1),\ \ p(b_1)+p(b_2),\ \ \ldots,\\ p(b_1)+p(b_2)+\ldots+p(b_n)\end{gathered}$$
<p>te ih sortiramo u $c_1, c_2, \ldots, c_{2n}$, koliko je $p^{-1}(c_k)$? Zajamčeno je da je $k$ drag broj.</p>
<p>Na raspolaganju su ti dvije interakcijske funkcije:</p>
<ul>
<li>$\mathrm{add}(x, y)$: vraća $p^{-1}(p(x) + p(y))$.</li>
<li>$\mathrm{cmp}(x, y)$: vraća $p^{-1}(\min(p(x), p(y)))$.</li>
</ul>
<p>Pazi: poziv $\mathrm{add}(x, y)$ nije valjan ako je $p(x) + p(y) \ge 2^{64}$.</p>
<p>Da bi ti bilo lakše izbjeći nevaljane pozive, zajamčeno je da u svakom trenutku vrijedi:</p>
$$\begin{gathered}\max\bigl(p(a_1)+\ldots+p(a_n),\\ p(b_1)+\ldots+p(b_n)\bigr) \lt 2^{64}.\end{gathered}$$
<h3>Ulaz</h3>
<p>Interakciju započinješ čitanjem triju cijelih brojeva $n$, $q$, $B$ ($1 \le n \le 1.6 \cdot 10^4$; $1 \le q \le 2 \cdot 10^4$; $1 \le B \le 16$).</p>
<p>Zatim treba pročitati dva retka: prvi sadrži niz $a_1, a_2, \ldots, a_n$ ($0 \le a_i \lt 2^{64}$), a drugi niz $b_1, b_2, \ldots, b_n$ ($0 \le b_i \lt 2^{64}$).</p>
<p>Nakon toga treba pročitati svih $q$ upita.</p>
<p>U svakom od sljedećih $q$ redaka prvi cijeli broj $type$ označava vrstu upita ($1 \le type \le 2$).</p>
<ul>
<li>Ako je $type = 1$, slijede tri cijela broja $t$, $pos$, $x$ ($1 \le t \le 2$; $1 \le pos \le n$; $0 \le x \lt 2^{64}$).
<ul>
<li>Ako je $t = 1$, postavi $a_{pos} = x$.</li>
<li>Ako je $t = 2$, postavi $b_{pos} = x$.</li>
</ul></li>
<li>Ako je $type = 2$, slijedi jedan cijeli broj $k$ ($1 \le k \le \min(2^B - 1,\ 2 \cdot n)$). Zajamčeno je da je $k$ drag broj.</li>
</ul>
<p>Zajamčeno je da postoji barem $1$ i najviše $5000$ upita vrste $1$.</p>
<h3>Protokol interakcije</h3>
<p>Nakon što pročitaš cijeli ulaz, smiješ napraviti najviše $1.6 \cdot 10^6$ poziva funkcija.</p>
<p>Za svaki poziv ispiši redak oblika „<code>t x y</code>”, gdje je <code>t</code> ili „<code>A</code>” ili „<code>C</code>”, a $x$ i $y$ su cijeli brojevi ($0 \le x, y \lt 2^{64}$). Zatim isprazni izlazni međuspremnik (<em>flush</em>) i pročitaj redak s rezultatom, cijelim brojem $z$:</p>
<ul>
<li>Ako je <code>t</code> jednak „<code>A</code>”, dobit ćeš $z = p^{-1}(p(x) + p(y))$.</li>
<li>Ako je <code>t</code> jednak „<code>C</code>”, dobit ćeš $z = p^{-1}(\min(p(x), p(y)))$.</li>
</ul>
<p>Ako napraviš previše poziva ili nevaljan poziv, dobit ćeš presudu <em>Wrong Answer</em>.</p>
<p>Nakon što izračunaš odgovore na sve upite vrste $2$, ispiši dva retka. Prvi redak treba biti „<code>! m</code>”, gdje je $m$ broj upita vrste $2$. Drugi redak treba sadržavati $m$ cijelih brojeva $q_1, \ldots, q_m$: redom odgovore na upite vrste $2$. Ispis odgovora ne ubraja se u ograničenje od $1.6 \cdot 10^6$ poziva. Nakon ispisa ta dva retka program treba završiti.</p>
<h3>Primjer</h3>
<p>Ulaz (ono što program čita; prvih šest redaka je ulaz zadatka, a ostalo su odgovori na pozive):</p>
<pre>2 3 2
1 3
5 7
2 3
1 2 2 9
2 3
4
12
12
14
4</pre>
<p>Izlaz (ono što program ispisuje):</p>
<pre>A 1 3
A 5 7
C 4 12
A 5 9
C 4 14
! 2
12 4</pre>
<p>Isti razgovor redom kojim se odvija (lijevo program, desno sudac):</p>
<pre>                 2 3 2
                 1 3
                 5 7
                 2 3
                 1 2 2 9
                 2 3
A 1 3
                 4
A 5 7
                 12
C 4 12
                 12
A 5 9
                 14
C 4 14
                 4
! 2
12 4</pre>
''',
    'hints': [
        r'''
<p>Brojevi koje vidiš su samo „imena” skrivenih vrijednosti, ali s njima smiješ zbrajati i uspoređivati. Kako su sve vrijednosti $p(\cdot) \ge 0$, prefiksni zbrojevi oba niza su neopadajući. Zadatak je dakle: <em>$k$-ti najmanji element unije dvaju sortiranih nizova</em>, pri čemu je svaki element prefiksni zbroj. Koju strukturu podataka trebaš da bi prefiksne zbrojeve održavao uz promjene i koliko poziva $\mathrm{add}$ smiješ potrošiti po upitu? (Podijeli $1.6 \cdot 10^6$ s brojem upita.)</p>
''',
        r'''
<p>Riješi prvo poseban slučaj: oba niza imaju duljinu $2^t$, a traži se $k = 2^t - 1$. Usporedi „srednje” elemente $A[2^{t-1}]$ i $B[2^{t-1}]$. Što jedna jedina usporedba govori o tome koliko elemenata svakog niza ulazi među $k$ najmanjih? Na koji se potproblem svodi ostatak i kako on izgleda u stablu odsječaka čiji svi čvorovi imaju veličinu potencije broja $2$?</p>
''',
        r'''
<p>Kako proizvoljan dragi $k$ pretvoriti u $2^t - 1$? Ako ispred niza dodaš nekoliko nula, sve se pozicije u sortiranom poretku pomaknu za točno toliko (znaš da je $p(0)=0$ najmanja vrijednost). Dragi broj određen je s najviše $6$ slobodnih bitova – podijeli ih na $3 + 3$: s $8$ pomaknutih kopija niza $a$ i $8$ pomaknutih kopija niza $b$ možeš za svaki dragi $k$ postići $\text{pomak}_a + \text{pomak}_b + k = 2^t - 1$.</p>
''',
    ],
    'tips': [
        r'''<strong>„Lijepi” $k$ pojednostavljuje binarno pretraživanje po dva sortirana niza.</strong> Kad su oba prozora duljine $2h$, a traži se $(2h-1)$-vi najmanji, jedna usporedba srednjih elemenata prepolovi oba prozora i zadrži isti oblik problema. Zato se isplati problem prvo „poravnati” na potencije broja $2$.''',
        r'''<strong>Pomak ranga dodavanjem lažnih elemenata.</strong> Dodavanjem $s$ elemenata za koje se zna da su najmanji (ovdje nule) upit za $k$-ti element postaje upit za $(k+s)$-ti. Ako je skup mogućih $k$ malen i pravilan, nekoliko unaprijed pripremljenih pomaknutih kopija svede sve upite na jedan jedini, lagan slučaj.''',
        r'''<strong>Rastavi skup od $64$ vrijednosti na zbroj dvaju skupova od $8$.</strong> Kad je parametar zbroj neovisnih doprinosa (ovdje parova zrcalnih bitova), polovicu doprinosa može „pokriti” jedna struktura, a polovicu druga – umjesto $64$ kopija dovoljno je $8 + 8$ (ideja <em>meet in the middle</em>).''',
        r'''U interaktivnim zadacima s ograničenim brojem poziva <strong>prebroji pozive formulom prije kodiranja</strong> i iskoristi sve što znaš bez pitanja (ovdje: $p(0)=0$, pa zbrajanje s nulom i usporedba s nulom ne troše poziv; pozicije iza kraja niza su $+\infty$ bez usporedbe).''',
    ],
    'solution': r'''
<p>Promatramo samo najveći slučaj: $n \le 16384$ i $k \le 32767$.</p>
<p>Zbog uvjeta na brojeve $k$ u upitima možemo konstruirati brojeve $\alpha_1, \ldots, \alpha_8$ i $\beta_1, \ldots, \beta_8$ takve da za svaki $k$ iz upita postoje $i$, $j$ sa svojstvom $\alpha_i + \beta_j + k = 32767$.</p>
<p>Za svaki $i$ od $1$ do $8$ izgradimo stablo odsječaka veličine $32768$ nad nizom $a$ kojem je na početak dodano $\alpha_i$ nula; isto napravimo za niz $b$ s $\beta_j$ nula. Imamo dakle $16$ stabala, a svaka promjena mijenja $8$ od njih.</p>
<p>Za upit s $\alpha_i + \beta_j + k = 32767$ radimo samo s dva stabla: $i$-tom inačicom niza $a$ i $j$-tom inačicom niza $b$ (označimo ih $A'$ i $B'$). Sada je problem ekvivalentan upitu s $k = 32767 = 2^t - 1$, pa znamo da točno jedan od nizova $A'$, $B'$ među $k$ najmanjih daje prefiks duljine (barem) $2^{t-1}$. Koji – određujemo jednom usporedbom. Nakon toga je $k = 2^{t-1} - 1$ i u oba stabla silazimo jednu razinu niže. Budući da je veličina svakog čvora stabla potencija broja $2$, postupak se nastavlja i upit je riješen s $O(\log n)$ poziva.</p>
<p>Ukupno: $16$ stabala, svako u pretprocesiranju treba $n - 1$ poziva $\mathrm{add}$; svaka promjena troši $8 \log n$ poziva $\mathrm{add}$; svaki upit ima $\log n$ razina, a svaka stoji $2$ poziva $\mathrm{add}$ i $1$ poziv $\mathrm{cmp}$. Ukupan broj poziva je oko</p>
$$\begin{gathered}16\,n + 5000 \cdot 8 \log n\\ {}+ 15000 \cdot 3 \log n .\end{gathered}$$
<p><em>Napomena autora zadatka:</em> iz rješenja natjecatelja pokazalo se da je binarno pretraživanje po dva stabla odsječaka moguće u $O(\log n)$ poziva i za stabla proizvoljnog oblika i bez ikakvih uvjeta na $k$ – ključ je dodatna analiza slučajeva (je li trenutni $k$ prevelik ili premalen), a postupak radi i za više od dva stabla. Jedina prednost opisanog rješenja je upola manji broj poziva $\mathrm{cmp}$, uz znatno više pretprocesiranja.</p>
''',
    'detailed': r'''
<h3>1. Što zapravo imamo</h3>
<p>Brojeve iz ulaza ne smijemo shvatiti kao vrijednosti: broj $x$ je samo <em>kod</em> (ime) skrivene vrijednosti $p(x)$. S kodovima znamo raditi dvije stvari: $\mathrm{add}(x,y)$ vraća kod zbroja, a $\mathrm{cmp}(x,y)$ kod manje od dviju vrijednosti (ako vrati $x$, znamo $p(x) \le p(y)$). Jedina vrijednost koju znamo izravno je $p(0) = 0$, što je ujedno najmanja moguća vrijednost. Odgovor na upit je opet kod, $p^{-1}(c_k)$, pa samu vrijednost nikad ne moramo saznati.</p>
<p>Označimo $A[i] = p(a_1) + \ldots + p(a_i)$ i $B[i] = p(b_1) + \ldots + p(b_i)$. Kako su svi pribrojnici nenegativni, oba su niza <strong>neopadajuća</strong>. Upit vrste $2$ traži $k$-ti najmanji element unije dvaju sortiranih nizova. Svaki zbroj koji ćemo ikad tražiti je zbroj nekog uzastopnog odsječka niza $a$ ili $b$, dakle najviše ukupni zbroj niza, koji je po jamstvu manji od $2^{64}$ – nevaljan poziv $\mathrm{add}$ ne može se dogoditi.</p>
<h3>2. Koliko si poziva možemo priuštiti</h3>
<p>Upita vrste $2$ može biti do $2 \cdot 10^4$, a poziva $1.6 \cdot 10^6$, dakle <strong>oko $80$ poziva po upitu</strong>, i to uz $n = 16384 = 2^{14}$. Prefiksni zbroj uz promjene daje <em>stablo odsječaka</em> (potpuno binarno stablo u kojem list čuva jedan element, a unutarnji čvor zbroj svoje dvoje djece; ovdje čvor čuva kod zbroja dobiven pozivom $\mathrm{add}$). Jedan prefiksni zbroj tada stoji oko $\log n$ poziva. Uobičajeno traženje $k$-tog elemenata dvaju sortiranih nizova (binarno pretraživanje po tome koliko elemenata uzimamo iz $A$) treba $\log n$ koraka, a u svakom dva nova prefiksna zbroja: oko $2 \cdot 14 \cdot 14 \approx 400$ poziva po upitu – pet puta previše. Treba nam postupak koji na svakoj razini stabla potroši stalan broj poziva, tj. silazak po stablima usporedno.</p>
<h3>3. Ključni poseban slučaj: $k = 2^t - 1$</h3>
<p>Neka su $X[1..2h]$ i $Y[1..2h]$ dva neopadajuća niza iste duljine $2h$ ($h = 2^{t-1}$) i neka tražimo $k = 2h - 1$ najmanjih elemenata njihove unije. Da bi „$k$ najmanjih” bilo jednoznačno i kad ima jednakih vrijednosti, dogovorimo se da se elementi uspoređuju po vrijednosti, pri jednakim vrijednostima element iz $X$ ide prije elementa iz $Y$, a unutar istog niza po indeksu.</p>
<p><strong>Lema.</strong> Ako je $X[h] \le Y[h]$, onda među $k = 2h-1$ najmanjih ulaze svi elementi $X[1..h]$, a iz $Y$ ulazi najviše $h - 1$ elemenata (nijedan od $Y[h..2h]$). Simetrično, ako je $Y[h] \lt X[h]$, ulaze svi $Y[1..h]$ i najviše $h-1$ elemenata iz $X$.</p>
<p><em>Dokaz.</em> Neka je $X[h] \le Y[h]$. Ispred $X[h]$ u dogovorenom poretku nalazi se $h - 1$ elemenata niza $X$ te oni $Y[j]$ koji su strogo manji od $X[h]$; za njih je $Y[j] \lt X[h] \le Y[h]$, pa je $j \lt h$, dakle ima ih najviše $h-1$. Zato je $X[h]$ na mjestu najviše $(h-1)+(h-1)+1 = 2h - 1 = k$ i ulazi među $k$ najmanjih, a s njim i svi $X[1..h-1]$. S druge strane, ispred $Y[h]$ nalazi se $h-1$ elemenata niza $Y$ i svih $h$ elemenata $X[1..h]$ (jer $X[h] \le Y[h]$, a jednaki iz $X$ idu prije), pa je $Y[h]$ na mjestu barem $2h \gt k$ i ne ulazi; tim više ne ulaze $Y[h+1..2h]$. Drugi slučaj je simetričan. $\blacksquare$</p>
<p>Lema kaže: <strong>točno jedan niz daje cijelu svoju prvu polovicu, a drugi ostaje unutar svoje prve polovice</strong>, i jedna usporedba otkriva koji. Ako je pobijedio $X$, preostaje odabrati još $k - h = h - 1$ najmanjih među elementima $X[h+1..2h]$ i $Y[1..h]$. To je <em>isti problem</em> s upola manjim prozorima: dva prozora duljine $h = 2 \cdot \tfrac h2$ i $k' = h - 1$. Ponavljamo dok ne dođemo do prozora duljine $2$ i $k = 1$ (uzmemo manji od dva prva elementa), nakon čega je $k = 0$.</p>
<p>Na kraju znamo brojeve $c_X$ i $c_Y$ ($c_X + c_Y = k$): među $k$ najmanjih su točno $X[1..c_X]$ i $Y[1..c_Y]$. Traženi $k$-ti najmanji je najveći od njih, tj.</p>
$$\max\bigl(X[c_X],\ Y[c_Y]\bigr),$$
<p>uz dogovor da je „$X[0]$” $= 0$ (ako iz nekog niza nije uzet nijedan element, on ne utječe na maksimum jer su sve vrijednosti $\ge 0$). <em>Pazi:</em> odgovor nije „zadnji element koji je pobijedio u usporedbi” – ranije uzeta polovica drugog niza može završavati većim elementom, pa je na kraju potrebna još jedna usporedba.</p>
<h3>4. Isti postupak na dva stabla odsječaka</h3>
<p>Neka su oba niza spremljena u stabla odsječaka s $S = 2^T$ listova. Prozor duljine $2h$ koji počinje na granici bloka upravo je jedan čvor stabla, njegova prva polovica je lijevo dijete, a druga desno. Za svako stablo pamtimo trenutni čvor i kod $\mathit{pref}$ zbroja svih elemenata lijevo od tog čvora (na početku čvor je korijen, a $\mathit{pref} = 0$). Element $X[h]$ trenutnog prozora je prefiksni zbroj do kraja lijevog djeteta:</p>
$$X[h] = \mathit{pref} + \mathrm{zbroj}(\text{lijevo}).$$
<p>Jedna razina zato stoji: jedan $\mathrm{add}$ za $x = X[h]$, jedan $\mathrm{add}$ za $y = Y[h]$ i jedan $\mathrm{cmp}(x, y)$. Ako je pobijedio $X$, njegovo stablo ide u <em>desno</em> dijete i $\mathit{pref}_X$ postaje $x$ (već izračunat!), a stablo niza $Y$ ide u <em>lijevo</em> dijete uz nepromijenjen $\mathit{pref}_Y$. Nakon $T$ razina $\mathit{pref}_X$ i $\mathit{pref}_Y$ su upravo $X[c_X]$ i $Y[c_Y]$, pa je odgovor veći od ta dva koda (još jedan $\mathrm{cmp}$: on vraća manji, mi uzmemo onaj drugi).</p>
<p><strong>Niz kraći od $S$.</strong> Ako niz ima manje od $S$ elemenata, mjesta iza njegova kraja ponašaju se kao $+\infty$. Za to ne trebamo nikakav kod: znamo indeks elementa $X[h]$ (početak čvora $+\,h$), pa ako je on iza kraja niza, usporedbu „gubi” bez poziva. Ne može se dogoditi da su oba srednja elementa $+\infty$, jer bi po lemi jedan od njih ušao među $k$ najmanjih, a pokazat ćemo da pravih elemenata uvijek ima barem $k$. U zbrojevima čvorova ta mjesta jednostavno ostaju $0$; zbroj lijevog djeteta koristimo samo kad je cijelo lijevo dijete unutar niza.</p>
<h3>5. Svođenje općeg $k$ na $2^T - 1$: nule na početku</h3>
<p>Neka je $A'$ niz $a$ kojem je <em>ispred</em> dodano $s_a$ elemenata s kodom $0$ (vrijednost $0$), a $B'$ niz $b$ s $s_b$ nula ispred. Prefiksni zbrojevi niza $A'$ su $s_a$ nula, a zatim $A[1], \ldots, A[n]$. Nula je najmanja moguća vrijednost, pa u sortiranoj uniji prvih $s_a + s_b$ mjesta zauzimaju dodane nule (ili njima jednake vrijednosti), a iza njih slijedi sortirana unija izvornih nizova. Dakle</p>
$$\begin{gathered}k\text{-ti najmanji za } (A, B) \;=\\ (k + s_a + s_b)\text{-ti najmanji}\\ \text{za } (A', B').\end{gathered}$$
<p>Ako postignemo $k + s_a + s_b = 2^T - 1 = S - 1$, smijemo primijeniti postupak iz odjeljaka 3 i 4 na stabla veličine $S$.</p>
<p><strong>Što ako $A'$ ima više od $S$ elemenata?</strong> Element na mjestu $i \gt S$ unutar vlastitog (sortiranog) niza ima ispred sebe barem $S$ elemenata, pa nikad nije među $S - 1$ najmanjih. Zato višak smijemo jednostavno odrezati: stablo čuva samo prvih $S$ mjesta, a promjena odrezanog elementa se u tom stablu preskače.</p>
<p><strong>Pravih elemenata ima dovoljno.</strong> Broj mjesta koja nisu $+\infty$ je $\min(S, s_a + n) + \min(S, s_b + n)$. Ako je neki od minimuma jednak $S$, to je više od $S - 1$; inače je $s_a + s_b + 2n \ge s_a + s_b + k = S - 1$ jer je $k \le 2n$.</p>
<h3>6. Izbor pomaka: zašto je dovoljno $8 + 8$ stabala</h3>
<p>Za svaki par pomaka trebali bismo posebno stablo, pa pomaka mora biti malo. Tu pomaže struktura dragih brojeva. Bitove brojimo od $0$ (najniži) do $B-1$. Palindrom znači da su bitovi $i$ i $B-1-i$ jednaki, a drugi uvjet da jedinice smiju biti samo na mjestima $i \lt 6$ ili $i \ge B - 6$. Dragi broj je zato određen izborom podskupa od najviše $6$ <em>jedinica</em> (zrcalnih parova) $i = 0, \ldots, 5$ uz $i \le B-1-i$, s težinama</p>
$$w_i = 2^i + 2^{B-1-i}$$
<p>(odnosno $w_i = 2^i$ ako je $i = B-1-i$, tj. za srednji bit),</p>
<p>pa vrijedi $k = \sum_{i \in I} w_i$ za odabrani podskup $I$.</p>
<p><strong>Izbor $T$.</strong> Uzimamo $T = \min(B, 15)$ i $S = 2^T$. Za $B \le 15$ je $k \le 2^B - 1 = S - 1$. Za $B = 16$ vrijedi $k \le 2n \le 32768$, a $32768 = 2^{15}$ nije palindrom u $16$ bitova (najviši bit je $1$, najniži $0$), pa je $k \le 32767$; par $(0, 15)$ tada nikad nije odabran i izbacujemo ga iz popisa jedinica. U oba slučaja $k \le S - 1$, a stablo ima najviše $32768$ listova.</p>
<p><strong>Rastav.</strong> Neka je $W$ zbroj svih težina i $\mathit{base} = (S - 1) - W \ge 0$ (to su bitovi koji su u svakom dragom broju $0$). Tada</p>
$$(S-1) - k \;=\; \mathit{base} + \sum_{i \notin I} w_i .$$
<p>Jedinice podijelimo u dvije skupine $G_1$ i $G_2$ s najviše $3$ jedinice u svakoj. Za pomake niza $a$ uzmemo sve zbrojeve podskupova od $G_1$ (najviše $2^3 = 8$ vrijednosti), a za pomake niza $b$ broj $\mathit{base}$ uvećan za sve zbrojeve podskupova od $G_2$ (opet najviše $8$). Za zadani $k$ biramo $s_a = \sum_{i \in G_1 \setminus I} w_i$ i $s_b = \mathit{base} + \sum_{i \in G_2 \setminus I} w_i$, pa je $s_a + s_b + k = S - 1$. U kodu se jednostavno za svaki par (kopija od $a$, kopija od $b$) unaprijed zapiše koji $k$ taj par rješava.</p>
<p><em>Primjer, $B = 16$</em> ($T = 15$): jedinice su parovi $(1,14), (2,13), (3,12), (4,11), (5,10)$ s težinama $16386, 8196, 4104, 2064, 1056$; $W = 31806$, $\mathit{base} = 961$. Pomaci niza $a$ su zbrojevi podskupova od $\{16386, 8196, 4104\}$, a pomaci niza $b$ su $961$ + zbrojevi podskupova od $\{2064, 1056\}$. Za $k = 16386 + 2064 = 18450$ uzimamo $s_a = 8196 + 4104 = 12300$ i $s_b = 961 + 1056 = 2017$; zaista $18450 + 12300 + 2017 = 32767$.</p>
<h3>7. Cijeli algoritam</h3>
<ol>
<li>Pročitaj cijeli ulaz (svi upiti zadani su unaprijed, ali ih obrađujemo redom).</li>
<li>Odredi $T$, jedinice, pomake i tablicu „$k \to$ (kopija od $a$, kopija od $b$)”.</li>
<li>Za svaki pomak izgradi stablo odsječaka: list na mjestu $s + i - 1$ dobiva kod $a_i$ (ako je to mjesto manje od $S$), ostali listovi kod $0$; unutarnji čvor je $\mathrm{add}$ djece.</li>
<li>Upit vrste $1$: u svih (do $8$) stabala tog niza promijeni list i ponovno izračunaj njegove pretke.</li>
<li>Upit vrste $2$: u tablici nađi par stabala i napravi usporedni silazak iz odjeljka 4.</li>
<li>Na kraju ispiši „<code>! m</code>” i sve odgovore.</li>
</ol>
<h3>8. Štednja poziva i rubni slučajevi</h3>
<ul>
<li><strong>Nula je besplatna.</strong> Budući da je $p(0) = 0$, vrijedi $\mathrm{add}(0, y) = y$ i $\mathrm{cmp}(0, y) = 0$ – takve pozive ne šaljemo. Zato dodane nule i prazna mjesta ne stoje ništa: stablo s $r$ pravih elemenata izgradi se s najviše $r - 1$ poziva.</li>
<li><strong>Korijen ne trebamo.</strong> U silasku se koriste samo zbrojevi lijeve djece, pa se zbroj korijena nikad ne računa; promjena lista stoji najviše $T - 1$ poziva po stablu, a prva razina upita samo jednu usporedbu (jer je $\mathit{pref} = 0$).</li>
<li><strong>Jednake vrijednosti.</strong> Jednake vrijednosti imaju isti kod (jer je $p$ bijekcija), pa je svejedno koji od jednakih elemenata proglasimo $k$-tim. U silasku pri jednakosti uvijek pobjeđuje niz $A'$, što odgovara dogovoru iz odjeljka 3.</li>
<li><strong>Tipovi.</strong> Kodovi su do $2^{64}-1$: potreban je <code>unsigned long long</code>.</li>
<li>Upita vrste $2$ može biti i nula; tada se ispisuje „<code>! 0</code>” i prazan redak.</li>
</ul>
<h3>9. Broj poziva i složenost</h3>
<p>U najgorem slučaju ($n = 16384$, $T = 15$, $16$ stabala):</p>
<ul>
<li>izgradnja: najviše $16 \cdot (n-1) = 262\,128$ poziva $\mathrm{add}$;</li>
<li>promjena: $8$ stabala po najviše $T - 1 = 14$ poziva, dakle $112$;</li>
<li>upit: $2(T-1) = 28$ poziva $\mathrm{add}$, $T = 15$ usporedbi u silasku i jedna završna, dakle najviše $44$.</li>
</ul>
<p>Uz $u \le 5000$ promjena i $20000 - u$ upita ukupno je najviše</p>
$$\begin{gathered}262\,128 + 112\,u\\ {}+ 44\,(20000 - u)\\ \le\; 262\,128 + 560\,000\\ {}+ 660\,000 = 1\,482\,128,\end{gathered}$$
<p>što je ispod granice $1.6 \cdot 10^6$ (izraz raste s $u$, pa je najgori slučaj $u = 5000$). Vremenska složenost je $O(16\,n + (u \cdot 8 + q)\log n)$ uz jedan sistemski poziv po pozivu sucu, a memorija $16$ stabala po $2S$ kodova, tj. oko $8$ MiB.</p>
<h3>10. Napomena o općenitijem rješenju</h3>
<p>Autor u editorialu napominje da su natjecatelji pronašli postupak koji binarno pretražuje po dva (ili više) stabla odsječaka u $O(\log n)$ poziva za bilo koji $k$ i bilo koji oblik stabala, pa uvjet „dragih” brojeva i pomaknute kopije nisu nužni. Ovdje je razrađeno službeno rješenje; ono troši upola manje usporedbi po upitu, ali zato $16$ puta više pretprocesiranja.</p>
''',
    'verified': r'''Interaktivni zadatak, pa <code>stress.py</code> nije primjenjiv; provjera je napravljena vlastitim pokretačem <code>run.py</code> koji cijevima spaja <code>sol.cpp</code> i lokalnog suca <code>interactor.cpp</code> (skrivena permutacija je pseudoslučajna bijekcija na $64$ bita s $p(0)=0$; sudac broji pozive, odbija zbroj $\ge 2^{64}$ i provjerava sve odgovore). Službeni primjer $1/1$ (uz tablicu permutacije usklađenu s odgovorima iz teksta); $300/300$ slučajnih testova ($n \le 12$, $n \le 1500$ i $n$ do $16384$, svi $B$ od $1$ do $16$, nule i jednake vrijednosti, vrijednosti do $2^{64}/n$), pri čemu se odgovori dodatno uspoređuju s <code>brute.py</code> (sortiranje svih $2n$ prefiksnih zbrojeva); $6$ velikih testova ($n = 16384$, $q = 20000$, $5000$ promjena, $B \in \{11,\ldots,16\}$): najviše $1\,290\,819$ poziva od dopuštenih $1.6 \cdot 10^6$ i najviše oko $20$ s ukupno za rješenje i suca zajedno (ograničenje $30$ s; gotovo sve vrijeme odlazi na komunikaciju cijevima).''',
}
