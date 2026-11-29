# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 5: Northern – F. Forever Young"""

PROBLEM = {
    'letter': 'F',
    'title': 'Forever Young',
    'title_hr': 'Zauvijek Young',
    'slug': 'F_forever_young',
    'tl': '2 s',
    'ml': '1024 MiB',
    'statement': r'''
<p>Mali Miša igra se beskonačnim nizovima koji se sastoje od nenegativnih cijelih brojeva. Takav niz zovemo <em>dobrim</em> ako je nerastući.</p>
<p>U jednom koraku Miša smije jedan broj u dobrom nizu povećati ili smanjiti za $1$, ako niz i nakon te operacije ostaje dobar.</p>
<p>Na početku je Miša imao niz $A$. Napravio je $k$ koraka i dobio niz $B$. Na koliko je načina to mogao učiniti?</p>
<h3>Ulaz</h3>
<p>U prvom je retku cijeli broj $n$ ($0 \le n \le 60$): broj elemenata niza $A$ različitih od nule. U drugom je retku $n$ cijelih brojeva odvojenih razmacima: $60 \ge a_1 \ge a_2 \ge \dots \ge a_n \gt 0$, sami ti elementi. Svi ostali elementi niza $A$ jednaki su nuli.</p>
<p>Sljedeća dva retka sadrže opis niza $B$ u istom formatu.</p>
<p>Dodatno, zajamčeno je da vrijedi $0 \le \sum a_i \le 60$ i $0 \le \sum b_i \le 60$.</p>
<p>U posljednjem je retku jedini cijeli broj $k$ ($0 \le k \le 10^6$).</p>
<h3>Izlaz</h3>
<p>Ispišite traženi broj načina modulo prostog broja $998\,244\,353$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>3
3 2 1
3
3 2 1
2</pre>
<p>Izlaz 1:</p>
<pre>7</pre>
<p>Ulaz 2:</p>
<pre>3
3 2 1
3
3 2 1
1111</pre>
<p>Izlaz 2:</p>
<pre>0</pre>
<h3>Napomena</h3>
<p>U prvom primjeru načini su:</p>
<ul>
<li>$\{3, 2, 1\} \to$ $\{4, 2, 1\} \to$ $\{3, 2, 1\}$,</li>
<li>$\{3, 2, 1\} \to$ $\{3, 3, 1\} \to$ $\{3, 2, 1\}$,</li>
<li>$\{3, 2, 1\} \to$ $\{3, 2, 2\} \to$ $\{3, 2, 1\}$,</li>
<li>$\{3, 2, 1\} \to$ $\{3, 2, 1, 1\} \to$ $\{3, 2, 1\}$,</li>
<li>$\{3, 2, 1\} \to$ $\{2, 2, 1\} \to$ $\{3, 2, 1\}$,</li>
<li>$\{3, 2, 1\} \to$ $\{3, 1, 1\} \to$ $\{3, 2, 1\}$,</li>
<li>$\{3, 2, 1\} \to$ $\{3, 2\} \to$ $\{3, 2, 1\}$.</li>
</ul>
<p>U drugom primjeru nije moguće dobiti drugi niz iz prvog u $1111$ koraka.</p>
''',
    'hints': [
        r'''
<p>Nerastući niz nacrtaj kao Youngov dijagram (redak $i$ ima $a_i$ ćelija). Korak je dodavanje ili brisanje jedne ćelije. Prebroji za proizvoljan dijagram: na koliko mjesta se ćelija može dodati, a na koliko obrisati? Kako su ta dva broja povezana?</p>
''',
        r'''
<p>Usporedi dva načina da se u dva koraka od dijagrama $X$ dođe do dijagrama $Y$ iste veličine: „dodaj pa obriši” i „obriši pa dodaj”. Pokaži da se ti brojevi razlikuju samo kad je $X = Y$, i to točno za $1$. Što to znači za šetnju u kojoj negdje stoje susjedni koraci „dodaj, obriši”?</p>
''',
        r'''
<p>Ponavljanjem zamjene „dodaj, obriši” $\to$ „obriši, dodaj” (uz dodatni pribrojnik u kojem ta dva koraka nestanu) sve se svodi na šetnje koje prvo samo brišu, a zatim samo dodaju. Takve je šetnje lako prebrojiti DP-jem po poddijagramima od $A$ i $B$ (ukupno najviše $60$ ćelija!). Preostaje naći koeficijent uz svaki oblik: koliko se parova koraka „pokratilo” i na koliko načina?</p>
''',
    ],
    'tips': [
        r'''Kad dva „operatora” (ovdje: dodaj ćeliju, obriši ćeliju) zadovoljavaju jednostavnu relaciju zamjene poput $DU = UD + 1$, svaki se produkt može dovesti u normalni oblik (svi $U$ prije svih $D$), a koeficijenti imaju kombinatorno značenje (sparivanja). Ista relacija vrijedi za deriviranje i množenje s $x$.''',
        r'''Youngova rešetka je <em>diferencijalni parcijalno uređeni skup</em>: svaki dijagram ima točno jedno mjesto za dodavanje više nego za brisanje. Iz toga slijede i klasični identiteti poput $\sum_{\lambda \vdash n} (f^\lambda)^2 = n!$.''',
        r'''Golem broj koraka ($k \le 10^6$) uz sićušne objekte (najviše $60$ ćelija) signal je da se ovisnost o $k$ mora pojaviti samo kroz zatvorenu formulu (faktorijeli, potencije), a „prava” dinamika živi na malom skupu stanja.''',
        r'''Broj poddijagrama Youngova dijagrama s $60$ ćelija je malen (reda $10^5$), pa je DP po svim poddijagramima s hash-tablicom sasvim izvediv.''',
    ],
    'solution': r'''
<p>Promatramo graf čiji su vrhovi Youngovi dijagrami, a brid spaja dva dijagrama koji se razlikuju u jednoj ćeliji. Treba izračunati broj šetnji zadane duljine od jednog vrha do drugog.</p>
<p>Kažemo da brid ide <em>gore</em> ($U$) ako smanjuje broj ćelija, a inače <em>dolje</em> ($D$). Glavno opažanje: za svaki vrh broj bridova prema gore za $1$ je manji od broja bridova prema dolje. Štoviše, ako dva različita vrha imaju zajedničkog susjeda, onda imaju i zajedničkog gornjeg i zajedničkog donjeg susjeda.</p>
<p><em>Potpis</em> je niz slova $U$ i $D$. Šetnja zadovoljava potpis ako na mjestu slova $U$ ide gore, a na mjestu slova $D$ dolje. Neka je $F(S)$ broj šetnji s potpisom $S$. Ako potpis sadrži dva susjedna slova $DU$ tim redom, tj. $S = S_1\,DU\,S_2$, vrijedi</p>
<p>$$F(S_1\,DU\,S_2) = F(S_1\,UD\,S_2) + F(S_1 S_2).$$</p>
<p>Tako se svaki $F(S)$ može izraziti kao linearna kombinacija vrijednosti $F(UU\dots U\,DD\dots D)$; koeficijenti imaju kombinatorni smisao. Zato se i zbroj svih $F(S)$ po potpisima duljine $k$ (a to je odgovor) može prikazati kao linearna kombinacija vrijednosti $F(U\dots U D\dots D)$, a koeficijenti se mogu naći eksplicitno: uz potpis $U^d D^u$ koeficijent je $\dfrac{k!}{2^j\, j!\, d!\, u!}$, gdje je $j = (k-d-u)/2$ broj „pokraćenih” parova.</p>
<p>Vrijednosti svih $F(U\dots U D\dots D)$ nalazimo dinamičkim programiranjem čija su stanja Youngovi poddijagrami jednog od dvaju zadanih dijagrama. Složenost je $O(k + \text{broj poddijagrama zadanih dijagrama})$, što je dovoljno malo.</p>
''',
    'detailed': r'''
<h3>1. Preformulacija: šetnja po Youngovoj rešetki</h3>
<p>Dobar niz ima konačno mnogo elemenata različitih od nule (to vrijedi za $A$, a svaki korak mijenja jedan element). Nerastući niz $a_1 \ge a_2 \ge \dots$ crtamo kao <strong>Youngov dijagram</strong>: lijevo poravnate retke ćelija, pri čemu redak $i$ ima $a_i$ ćelija. Povećanje $a_i$ za $1$ dodaje ćeliju na kraj retka $i$, a dopušteno je točno kad je $i = 1$ ili $a_{i-1} \gt a_i$ (inače bi redak $i$ postao dulji od retka iznad). Smanjenje $a_i$ briše zadnju ćeliju retka $i$ i dopušteno je točno kad je $a_i \gt a_{i+1}$. Veličinu dijagrama $X$ (broj ćelija, tj. zbroj niza) označavamo $|X|$.</p>
<p>Zamislimo graf čiji su vrhovi svi Youngovi dijagrami, a bridovi spajaju dijagrame koji se razlikuju u jednoj ćeliji (to je tzv. <em>Youngova rešetka</em>). Tražimo broj šetnji duljine $k$ od $A$ do $B$. Graf je beskonačan, a $k$ ide do $10^6$, pa izravna simulacija ne dolazi u obzir; iskoristit ćemo posebnu strukturu grafa.</p>
<p>Kao u službenom rješenju, korak koji <strong>briše</strong> ćeliju zovemo korak <em>gore</em> i označavamo $U$, a korak koji <strong>dodaje</strong> ćeliju korak <em>dolje</em>, $D$ (prazan dijagram je „na vrhu”).</p>
<h3>2. Dva svojstva Youngove rešetke</h3>
<p><strong>Tvrdnja 1.</strong> Svaki dijagram ima točno jedan korak $D$ (dodavanje) više nego koraka $U$ (brisanje).</p>
<p><em>Dokaz.</em> Grupirajmo retke po duljini; neka ima $t$ različitih pozitivnih duljina. Ćelija se može obrisati samo na kraju <em>zadnjeg</em> retka svake grupe (ispod njega je strogo kraći redak), što daje $t$ mogućnosti. Dodati se može na kraj <em>prvog</em> retka svake grupe (iznad njega je strogo dulji redak ili ništa), što daje $t$ mogućnosti, te još kao novi redak duljine $1$ ispod svih. Ukupno $t + 1$. Za prazan dijagram: $0$ brisanja i $1$ dodavanje. $\blacksquare$</p>
<p><strong>Tvrdnja 2.</strong> Neka su $X \ne Y$ dijagrami iste veličine. Tada postoji najviše jedan dijagram $Z$ koji iz oba nastaje dodavanjem jedne ćelije i najviše jedan dijagram $W$ koji iz oba nastaje brisanjem jedne ćelije; pritom $Z$ postoji ako i samo ako postoji $W$.</p>
<p><em>Dokaz.</em> Ako je $Z = X + x = Y + y$ (ćelije $x \ne y$ jer $X \ne Y$), onda je $Z$ unija ćelija od $X$ i $Y$, dakle jedinstven, a $X = Z - x$, $Y = Z - y$. Ćelije $x$ i $y$ su dvije različite ćelije koje se smiju obrisati iz $Z$; one su krajevi različitih redaka iz različitih grupa, pa brisanje jedne ne utječe na uvjet za drugu. Zato je $W = Z - x - y$ ispravan dijagram, a $W = X - y = Y - x$. Obrnuto, ako je $W = X - y = Y - x$, onda je $W$ presjek od $X$ i $Y$ (jedinstven), a $x$ i $y$ su dvije različite ćelije koje se smiju dodati u $W$; one su u različitim recima različitih grupa, pa se smiju dodati obje i $Z = W + x + y$ $= X + x = Y + y$ je ispravan dijagram. $\blacksquare$</p>
<h3>3. Pravilo zamjene $DU = UD + 1$</h3>
<p><em>Potpis</em> je riječ od slova $U$ i $D$; šetnja zadovoljava potpis ako joj je $i$-ti korak brisanje kad je $i$-to slovo $U$, a dodavanje kad je $D$. Za potpis $S$ i dijagrame $X, Y$ neka je $F_S(X, Y)$ broj šetnji od $X$ do $Y$ s potpisom $S$. Šetnja s potpisom $S T$ je šetnja s potpisom $S$ do nekog međudijagrama $M$ pa šetnja s potpisom $T$, dakle</p>
<p>$$F_{ST}(X, Y) = \sum_M F_S(X, M)\, F_T(M, Y).$$</p>
<p>To je množenje matrica (beskonačnih, ali u svakom retku ima konačno mnogo elemenata različitih od nule, pa su svi zbrojevi konačni). Zato potpise smijemo shvatiti kao produkte matrica $U$ i $D$, i s njima računati algebarski: zbrajati ih, množiti slijeva i zdesna.</p>
<p><strong>Tvrdnja 3.</strong> $F_{DU}(X, Y) =$ $F_{UD}(X, Y) + [X = Y]$, tj. kao matrice $DU = UD + I$ ($I$ je jedinična matrica, potpis prazne šetnje).</p>
<p><em>Dokaz.</em> Ako je $X = Y$: „dodaj pa obriši istu ćeliju” može se na onoliko načina koliko ima dodavanja, a „obriši pa vrati” na onoliko koliko ima brisanja; po tvrdnji 1 razlika je $1$. Ako je $X \ne Y$ (iste veličine, inače su oba broja $0$): $F_{DU}(X, Y)$ je broj zajedničkih „većih” susjeda $Z$, a $F_{UD}(X, Y)$ broj zajedničkih „manjih” susjeda $W$; po tvrdnji 2 oba su broja $0$ ili su oba $1$. $\blacksquare$</p>
<p>Množenjem slijeva sa $S_1$ i zdesna sa $S_2$ dobivamo pravilo iz službenog rješenja:</p>
<p>$$F(S_1\,DU\,S_2) = F(S_1\,UD\,S_2) + F(S_1 S_2).$$</p>
<p>Riječima: par susjednih koraka „dodaj, obriši” smijemo zamijeniti parom „obriši, dodaj”, uz dodatni pribrojnik u kojem su ta dva koraka izbačena. Svaka primjena ili smanjuje duljinu riječi ili pomiče jedno $U$ ulijevo, pa postupak završava kad više nema susjednih $DU$, tj. kad su sve riječi oblika $U^a D^b$ (prvo sva brisanja, zatim sva dodavanja). Takav oblik zovemo <em>normalnim</em>.</p>
<h3>4. Koeficijenti: normalni oblik od $(U + D)^k$</h3>
<p>Odgovor je zbroj $F_S(A, B)$ po svih $2^k$ potpisa duljine $k$, tj. element $(A, B)$ matrice $(U + D)^k$. Trebamo njezin normalni oblik.</p>
<p><strong>Lema.</strong> $D^b U = U D^b + b\, D^{b-1}$ za $b \ge 1$.</p>
<p><em>Dokaz</em> indukcijom: za $b = 1$ to je tvrdnja 3. Korak:</p>
<p>$$D^{b} U = D^{b-1}(UD + I) = (D^{b-1} U) D + D^{b-1}$$</p>
<p>$$= \big(U D^{b-1} + (b-1) D^{b-2}\big) D + D^{b-1} = U D^b + b\, D^{b-1}. \ \blacksquare$$</p>
<p>Označimo „binomni” normalni izraz</p>
<p>$$P_m = \sum_{a + b = m} \binom{m}{a} U^a D^b .$$</p>
<p>(Kad bi $U$ i $D$ komutirali, to bi bilo $(U+D)^m$.) Pogledajmo što se dogodi kad na kraj dodamo još jedan korak. Dodavanje slova $D$ daje $\sum \binom{m}{a} U^a D^{b+1}$. Dodavanje slova $U$, po lemi, daje</p>
<p>$$\sum_{a+b=m} \binom{m}{a} U^{a+1} D^{b} + \sum_{a+b=m} \binom{m}{a}\, b\; U^a D^{b-1}.$$</p>
<p>Prva dva zbroja zajedno daju $P_{m+1}$ (Pascalovo pravilo $\binom{m}{a} + \binom{m}{a-1} = \binom{m+1}{a}$), a u trećem je $\binom{m}{a} b = m \binom{m-1}{a}$, pa je on jednak $m P_{m-1}$. Dakle</p>
<p>$$P_m (U + D) = P_{m+1} + m\, P_{m-1}.$$</p>
<p><strong>Tvrdnja 4.</strong> Neka je $c(k, j)$ broj načina da se među $k$ označenih predmeta odabere $j$ međusobno disjunktnih parova: $c(k, j) = \dfrac{k!}{2^j\, j!\, (k - 2j)!}$. Tada je</p>
<p>$$(U + D)^k = \sum_{j = 0}^{\lfloor k/2 \rfloor} c(k, j)\, P_{k - 2j}.$$</p>
<p><em>Dokaz</em> indukcijom po $k$. Za $k = 0$ obje su strane $I$. Množenjem pretpostavke zdesna s $(U + D)$ i primjenom gornje formule, koeficijent uz $P_{k+1-2j}$ postaje</p>
<p>$$c(k, j) + (k - 2j + 2)\, c(k, j - 1).$$</p>
<p>To je upravo $c(k+1, j)$: $(k+1)$-vi predmet ili nije ni u jednom paru (preostaje odabrati $j$ parova među prvih $k$), ili je u paru – tada odaberemo $j - 1$ parova među prvih $k$ predmeta, a partnera među $k - 2(j-1)$ nesparenih. Formula za $c$: poredamo predmete na $k!$ načina, prvih $2j$ čitamo kao $j$ parova; svaki izbor brojimo $2^j$ (poredak unutar para) $\cdot\, j!$ (poredak parova) $\cdot\, (k-2j)!$ (poredak ostalih) puta. $\blacksquare$</p>
<p>Kombinatorni smisao: svaki od $j$ parova je jedan „dodaj … obriši” par koraka koji se pri sređivanju pokratio; ostalih $k - 2j$ koraka preživi i čini šetnju u normalnom obliku.</p>
<h3>5. Konačna formula</h3>
<p>U članu $U^d D^u$ šetnja prvo briše $d$ ćelija, zatim dodaje $u$ ćelija. Da bi od $A$ stigla do $B$, mora biti $u - d = |B| - |A|$. Uz $d + u = k - 2j$ slijedi da su za zadani $d$ određeni $u = d + |B| - |A|$ i $j = (k - d - u)/2$; član postoji samo ako je $u \ge 0$, $k - d - u \ge 0$ i paran. Koeficijent je</p>
<p>$$c(k, j) \binom{k - 2j}{d} = \frac{k!}{2^j\, j!\, d!\, u!}.$$</p>
<p>Označimo $G(d) = F_{U^d D^u}(A, B)$. Tada je</p>
<p>$$\text{odgovor} = \sum_{d = 0}^{|A|} \frac{k!}{2^j\, j!\, d!\, u!}\; G(d).$$</p>
<p>Budući da je $d \le |A| \le 60$, zbroj ima najviše $61$ pribrojnik. Posebno, ako $k$ i $|A| + |B|$ nisu iste parnosti, odgovor je $0$ (primjer 2: $k = 1111$ je neparan, a $|A| + |B| = 12$).</p>
<h3>6. Računanje $G(d)$ dinamikom po poddijagramima</h3>
<p>Šetnja s potpisom $U^d D^u$ od $A$ do $B$ ima jedinstvenu „najvišu točku” $C$ (dijagram nakon $d$ brisanja). $C$ je poddijagram od $A$, a kako se od njega samo dodavanjem stiže do $B$, i poddijagram od $B$. Drugi dio šetnje, čitan unatrag, je niz brisanja od $B$ do $C$. Neka je $r_A(C)$ broj načina da se $A$ uzastopnim brisanjem po jedne ćelije svede na $C$ (i analogno $r_B$). Tada je</p>
<p>$$G(d) = \sum_{\substack{C \subseteq A,\ C \subseteq B \\ |C| = |A| - d}} r_A(C)\; r_B(C).$$</p>
<p>Vrijednosti $r_A$ računamo po slojevima: sloj $0$ sadrži samo $A$ s vrijednošću $1$; iz svakog dijagrama sloja $t$ isprobamo sva dopuštena brisanja i pribrojimo njegovu vrijednost dobivenom dijagramu u sloju $t + 1$. Dijagram pamtimo kao niz duljina redaka (ključ u hash-tablici). Isto napravimo za $B$, a zatim za svaki $d$ prođemo sloj $d$ od $A$ i potražimo iste dijagrame u sloju $u$ od $B$.</p>
<p>Broj stanja je broj poddijagrama zadanog dijagrama. Za dijagram s najviše $60$ ćelija on je malen: npr. „stepenice” $10, 9, \dots, 1$ imaju $58\,786$ poddijagrama (Catalanov broj $C_{11}$), a najgori oblik koji smo našli računalnim pretraživanjem oko $2{,}2 \cdot 10^5$. Svako stanje ima najviše $11$ prijelaza (broj različitih duljina redaka $t$ zadovoljava $1 + 2 + \dots + t \le 60$, pa $t \le 10$; u kodu jednostavno prođemo sve retke).</p>
<h3>7. Provjera na primjeru 1</h3>
<p>$A = B = (3, 2, 1)$, $k = 2$, pa je $u = d$ i $j = 1 - d$.</p>
<ul>
<li>$d = 0$, $j = 1$: koeficijent $\frac{2!}{2 \cdot 1! \cdot 0! \cdot 0!} = 1$, $G(0) = 1$ (prazna šetnja). Doprinos $1$.</li>
<li>$d = 1$, $j = 0$: koeficijent $\frac{2!}{1 \cdot 1 \cdot 1! \cdot 1!} = 2$, $G(1) = 3$ (tri ćelije koje se mogu obrisati, svaka se zatim vrati). Doprinos $6$.</li>
</ul>
<p>Ukupno $7$. Izravno: „obriši pa vrati” $3$ načina, „dodaj pa obriši” $4$ načina – a formula je ta $4$ načina zapisala kao $3 + 1$ po tvrdnji 3.</p>
<h3>8. Implementacija i rubni slučajevi</h3>
<ul>
<li>Faktorijele i inverzne faktorijele modulo $p = 998\,244\,353$ računamo do $k$ ($k \lt p$, pa su svi inverzi definirani); $2^{-j}$ brzim potenciranjem broja $(p+1)/2$.</li>
<li>$n = 0$: dijagram je prazan, a drugi redak opisa je prazan; čitanje brojeva formatiranim ulazom to rješava samo od sebe. Prazan dijagram ima jedan sloj i $G(0)$ je $1$ ako je i drugi dijagram dosegnut samim dodavanjem.</li>
<li>$k = 0$: odgovor je $1$ ako je $A = B$, inače $0$ – formula to daje bez posebnog slučaja ($d = u = j = 0$, $G(0) = [A = B]$).</li>
<li>Uvjet $u \le |B|$ je automatski nužan (iz $B$ se ne može obrisati više ćelija nego što ih ima); u kodu ga provjeravamo da ne izađemo iz polja slojeva.</li>
<li>Nema rekurzije; memorija je nekoliko stotina tisuća kratkih stringova.</li>
</ul>
<h3>9. Složenost</h3>
<p>$O(k)$ za faktorijele i $O(N \cdot r)$ očekivano za dinamiku, gdje je $N$ broj poddijagrama od $A$ i $B$ (reda $10^5$), a $r \le 60$ broj redaka. Ukupno $O(k + N r)$, u praksi oko $0{,}2$ s za najgore ulaze.</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova (dijagrami s najviše $13$ ćelija, uključujući prazne, $k \le 19$) protiv brute forcea koji izravno simulira $k$ koraka DP-jem po svim dijagramima; 6 velikih testova s $k \approx 10^6$ i dijagramima od oko $60$ ćelija s mnogo poddijagrama (stepenice, oblik s $\approx 2{,}2 \cdot 10^5$ poddijagrama): najviše 0.18 s uz ograničenje 2 s.''',
}
