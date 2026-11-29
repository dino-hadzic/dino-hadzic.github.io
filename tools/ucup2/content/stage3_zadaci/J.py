# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 3: Binjiang, zadatak J "Find the Gap"."""

PROBLEM = {
    'letter': 'J',
    'title': 'Find the Gap',
    'title_hr': 'Pronađi procjep',
    'slug': 'J_find_the_gap',
    'tl': '1 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Zadano je $n$ točaka u trodimenzionalnom prostoru. Pronađi dvije paralelne ravnine takve da se svih $n$ točaka nalazi unutar procjepa između tih dviju paralelnih ravnina, a da je širina procjepa (udaljenost između ravnina) najmanja moguća.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se jedan cijeli broj $n$ ($1 \le n \le 50$), broj točaka.</p>
<p>U svakom od sljedećih $n$ redaka nalaze se tri cijela broja $x_i$, $y_i$ i $z_i$ ($1 \le x_i, y_i, z_i \le 10\,000$) koji opisuju točku $(x_i, y_i, z_i)$. Zajamčeno je da su svih $n$ točaka međusobno različite.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s jednim realnim brojem: najmanju moguću širinu procjepa, s apsolutnom ili relativnom pogreškom od najviše $10^{-9}$.</p>
<p>Preciznije, neka je tvoj odgovor $a$, a odgovor žirija $b$. Tvoj odgovor smatra se točnim ako i samo ako vrijedi $$\frac{|a-b|}{\max\{1, |b|\}} \le 10^{-9}.$$</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>8
1 1 1
1 1 2
1 2 1
1 2 2
2 1 1
2 1 2
2 2 1
2 2 2</pre>
<p>Izlaz 1:</p>
<pre>1.000000000000000</pre>
<p>Ulaz 2:</p>
<pre>5
1 1 1
1 2 1
1 1 2
1 2 2
2 1 1</pre>
<p>Izlaz 2:</p>
<pre>0.707106781186548</pre>
''',
    'hints': [
        r'''
<p>Kad su ravnine paralelne, bitan je samo njihov zajednički smjer – normala $\vec u$. Ako je normala zadana, kolika je najmanja širina procjepa koji sadrži sve točke? (Pogledaj projekcije točaka na pravac smjera $\vec u$.) Koji su ulazi toliko „plosnati” da je odgovor $0$?</p>
''',
        r'''
<p>Smjerova ima beskonačno mnogo, pa treba pronaći konačan skup kandidata. Zamisli optimalan par ravnina koji „stišće” točke. Ako svaka ravnina dodiruje samo jednu točku, možeš li ravnine malo zakrenuti tako da procjep postane uži? Što ako jedna ravnina dodiruje dvije točke, a druga jednu?</p>
''',
        r'''
<p>U optimalnom položaju ili jedna ravnina sadrži tri nekolinearne točke, ili svaka ravnina sadrži po dvije točke (dva „brida” koji nisu paralelni). U oba slučaja normala je okomita na dva nekolinearna vektora oblika $P_j - P_i$. Koja operacija daje vektor okomit na dva zadana vektora i koliko takvih parova vektora ima za $n \le 50$?</p>
''',
    ],
    'tips': [
        r'''<strong>Optimum neprekidnog geometrijskog problema traži među „zaglavljenim” položajima.</strong> Ako se objekt (pravac, ravnina, kružnica) može malo pomaknuti ili zakrenuti bez gubitka, optimum možemo gurati dok ne zapne o dovoljno točaka. Tako od beskonačno mnogo položaja ostaje konačno mnogo kandidata određenih s nekoliko ulaznih točaka.''',
        r'''<strong>Širina skupa točaka u smjeru $\vec u$</strong> je razlika najveće i najmanje vrijednosti $\vec u \cdot P_i$ podijeljena s $|\vec u|$. Ista formula vrijedi u svakoj dimenziji i temelj je tehnike „rotirajućih šestara” (<em>rotating calipers</em>) u ravnini.''',
        r'''Kad je $n$ malen, ne treba graditi konveksnu ljusku u 3D: dovoljno je isprobati sve kandidate. Suvišni kandidati (normale koje ne odgovaraju nijednoj strani ljuske) ne štete, jer svaki kandidat daje <em>valjan</em> par ravnina, dakle nikad manje od optimuma.''',
        r'''Drži geometriju u cijelim brojevima što dulje: vektorski i skalarni produkt ovdje stanu u 64 bita, pa se realni brojevi pojavljuju tek u jednom završnom dijeljenju i korijenu. Tako je tražena točnost $10^{-9}$ dostižna bez ikakvog $\varepsilon$.''',
    ],
    'solution': r'''
<p>Najprije posebno obradimo slučajeve jedne točke, svih točaka na jednom pravcu i svih točaka u jednoj ravnini: u svima njima odgovor je $0$.</p>
<p>U općem slučaju, u optimalnom položaju ili svaka od dviju ravnina „zapinje” o po dvije točke, ili jedna zapinje o jednu točku, a druga o tri. Unaprijed izračunamo $O(n^2)$ vektora između parova točaka, zatim pobrojimo sve parove nekolinearnih vektora $\vec A, \vec B$; njihov vektorski produkt $\vec C = \vec A \times \vec B$ je normala ravnina. Pronađemo točke s najvećom i najmanjom projekcijom na tu normalu; razlika tih projekcija je udaljenost između dviju ravnina. Odgovor je najmanja takva udaljenost.</p>
<p>Vremenska složenost je $O(n^5)$.</p>
''',
    'detailed': r'''
<h3>1. Preformulacija: širina u zadanom smjeru</h3>
<p>Dvije paralelne ravnine imaju zajedničku <em>normalu</em> – vektor $\vec u \ne \vec 0$ okomit na obje. Ravnina s normalom $\vec u$ je skup točaka $X$ za koje je skalarni produkt $\vec u \cdot X$ jednak nekoj konstanti. Točke $P_1, \dots, P_n$ leže između ravnina $\vec u \cdot X = c_1$ i $\vec u \cdot X = c_2$ (uključujući same ravnine – prvi primjer, kocka s odgovorom $1$, pokazuje da točke smiju ležati na ravninama) točno kad je $c_1 \le \vec u \cdot P_i \le c_2$ za svaki $i$. Udaljenost tih ravnina je $(c_2 - c_1)/|\vec u|$, pa je za zadanu normalu najbolje uzeti $c_1 = \min_i \vec u \cdot P_i$ i $c_2 = \max_i \vec u \cdot P_i$. Najmanji procjep s normalom $\vec u$ zato ima širinu</p>
$$w(\vec u) = \frac{M(\vec u) - m(\vec u)}{|\vec u|},$$
<p>gdje je $M(\vec u) = \max_i \vec u \cdot P_i$ najveća, a $m(\vec u) = \min_i \vec u \cdot P_i$ najmanja projekcija.</p>
<p>Geometrijski: sve točke okomito projiciramo na pravac smjera $\vec u$ i gledamo duljinu najkraćeg intervala koji pokriva projekcije. Vrijednost $w$ ne ovisi o duljini ni o predznaku vektora $\vec u$, samo o njegovu smjeru. Zadatak je dakle: <strong>pronađi smjer $\vec u$ za koji je $w(\vec u)$ najmanji</strong>. Minimum postoji jer je $w$ neprekidna funkcija na skupu jediničnih vektora (sferi), koji je zatvoren i omeđen.</p>
<p>Korisno je $w$ zapisati i preko parova točaka. Za jedinični $\vec u$ vrijedi</p>
$$w(\vec u) = \max_{i,j}\ \vec u \cdot (P_j - P_i),$$
<p>jer se najveća razlika projekcija postiže kad je $P_j$ točka s najvećom, a $P_i$ točka s najmanjom projekcijom.</p>
<h3>2. Degenerirani slučajevi</h3>
<p>Ako sve točke leže u jednoj ravnini (posebno: ako je $n \le 3$, ili ako su sve na jednom pravcu), obje ravnine procjepa možemo staviti upravo u tu ravninu i odgovor je $0$. Obratno, ako je odgovor $0$, sve točke leže u jednoj ravnini. U nastavku dokaza pretpostavljamo da točke <em>nisu</em> komplanarne (ne leže sve u istoj ravnini), pa je optimalna širina $w^* \gt 0$. Vidjet ćemo da algoritam degenerirane slučajeve rješava sam, bez posebnog grananja.</p>
<h3>3. Ključna tvrdnja: optimalne ravnine „zapinju”</h3>
<p>Neka je $\vec u$ jedinični vektor optimalnog smjera, $H_1$ ravnina $\vec u \cdot X = \min_i \vec u \cdot P_i$ i $H_2$ ravnina $\vec u \cdot X = \max_i \vec u \cdot P_i$. Neka je $S_1$ skup zadanih točaka koje leže na $H_1$, a $S_2$ skup onih na $H_2$ (oba su neprazna, a kako je $w^* \gt 0$, disjunktna su).</p>
<p><strong>Tvrdnja.</strong> Vrijedi barem jedno od sljedećeg:</p>
<ul>
<li><strong>(a)</strong> $S_1$ ili $S_2$ sadrži tri nekolinearne točke (jedna ravnina leži na „strani”, tj. dodiruje tri točke, a druga barem jednu);</li>
<li><strong>(b)</strong> $S_1$ sadrži dvije različite točke $A, B$, a $S_2$ dvije različite točke $C, D$ takve da vektori $B - A$ i $D - C$ nisu paralelni (svaka ravnina dodiruje po jedan „brid”).</li>
</ul>
<p><strong>Dokaz.</strong> Pretpostavimo suprotno: ne vrijedi ni (a) ni (b). Pokazat ćemo da se ravnine mogu malo zakrenuti tako da procjep postane strogo uži, što proturječi optimalnosti.</p>
<p><em>Korak 1: što se događa pri malom zakretanju.</em> Uzmimo bilo koji vektor $\vec v \ne \vec 0$ okomit na $\vec u$ i promotrimo smjer $\vec u_t = \vec u + t\vec v$ za mali $t \gt 0$. Njegova duljina je $\sqrt{1 + t^2|\vec v|^2}$ (Pitagorin poučak, jer je $\vec v \perp \vec u$). Nazovimo par točaka $(P_i, P_j)$ <em>aktivnim</em> ako je $P_i \in S_1$ i $P_j \in S_2$; to su točno parovi za koje je $\vec u \cdot (P_j - P_i) = w^*$. Za sve ostale parove ta je vrijednost strogo manja od $w^*$, a parova je konačno mnogo, pa za dovoljno mali $t$ oni ostaju manji od aktivnih i ne utječu na maksimum. Stoga za dovoljno mali $t \gt 0$ vrijedi</p>
$$w(\vec u_t) = \frac{w^* + t \cdot M}{\sqrt{1 + t^2 |\vec v|^2}},$$
<p>gdje je $M$ najveća vrijednost izraza $\vec v \cdot (P_j - P_i)$ po svim aktivnim parovima $(P_i, P_j)$.</p>
<p>Ako bi za neki $\vec v$ vrijedilo $\vec v \cdot (P_j - P_i) \le 0$ za <em>sve</em> aktivne parove, brojnik bi bio najviše $w^*$, a nazivnik strogo veći od $1$, pa bi bilo $w(\vec u_t) \lt w^*$ – proturječje. Dakle:</p>
<p style="margin-left:1em"><strong>(*)</strong> za svaki $\vec v \ne \vec 0$ okomit na $\vec u$ postoji aktivan par s $\vec v \cdot (P_j - P_i) \gt 0$.</p>
<p>Primijeti da poboljšanje dobivamo čak i kad zakretanje u prvom redu ništa ne mijenja (kad je $M = 0$): tada brojnik ostaje $w^*$, a nazivnik $\sqrt{1+t^2|\vec v|^2}$ je strogo veći od $1$.</p>
<p><em>Korak 2: ako ne vrijedi ni (a) ni (b), postoji $\vec v$ koji krši (*).</em> Kako ne vrijedi (a), točke skupa $S_1$ leže na jednom pravcu (ili je to jedna točka), a isto vrijedi za $S_2$. Kako ne vrijedi (b), ako oba skupa imaju barem dvije točke, njihovi su pravci paralelni. Zato postoji vektor $\vec e \ne \vec 0$, okomit na $\vec u$ (jer leži u ravnini $H_1$ ili $H_2$), takav da su sve točke skupa $S_1$ oblika $A + s\vec e$, a sve točke skupa $S_2$ oblika $C + s'\vec e$, za neke fiksne $A \in S_1$, $C \in S_2$ i realne brojeve $s, s'$. (Ako su oba skupa jednočlana, $\vec e$ je bilo koji vektor okomit na $\vec u$; ako je samo jedan jednočlan, $\vec e$ je smjer pravca drugoga.) Svaki aktivan par tada zadovoljava</p>
$$P_j - P_i = (C - A) + (s' - s)\vec e.$$
<p>Odaberimo $\vec v \ne \vec 0$ okomit i na $\vec u$ i na $\vec e$ (npr. $\vec v = \pm\,\vec u \times \vec e$), s predznakom takvim da je $\vec v \cdot (C - A) \le 0$. Tada je za svaki aktivan par</p>
$$\begin{aligned}\vec v \cdot (P_j - P_i) &= \vec v \cdot (C - A)\\ &\ + (s'-s)\,\vec v \cdot \vec e\\ &= \vec v \cdot (C - A) \le 0,\end{aligned}$$
<p>što proturječi (*). Time je tvrdnja dokazana. $\blacksquare$</p>
<p>Slikovito: ako obje ravnine dodiruju samo po jednu točku ili po jedan brid, a bridovi su paralelni, cijela se konstrukcija može „zaljuljati” oko osi paralelne s tim bridovima i procjep se suzi. Ljuljanje je nemoguće tek kad jedna ravnina leži na trokutu ili kad su dva dodirna brida mimosmjerna (neparalelna).</p>
<h3>4. Od tvrdnje do konačnog skupa kandidata</h3>
<p><em>Vektorski produkt</em> $\vec A \times \vec B$ je vektor okomit i na $\vec A$ i na $\vec B$:</p>
$$\vec A \times \vec B = \begin{pmatrix} A_yB_z - A_zB_y\\ A_zB_x - A_xB_z\\ A_xB_y - A_yB_x \end{pmatrix}.$$
<p>Jednak je nul-vektoru točno kad su $\vec A$ i $\vec B$ kolinearni (paralelni, ili je neki od njih nul-vektor). Ako nisu kolinearni, svi vektori okomiti na oba su višekratnici vektora $\vec A \times \vec B$.</p>
<ul>
<li>U slučaju (a) ravnina sadrži nekolinearne točke $A, B, C$, pa je njezina normala okomita na $B - A$ i $C - A$: $\vec u \parallel (B - A) \times (C - A)$.</li>
<li>U slučaju (b) normala je okomita na $B - A$ (obje točke su na $H_1$) i na $D - C$ (obje su na $H_2$), a ti vektori nisu paralelni: $\vec u \parallel (B - A) \times (D - C)$.</li>
</ul>
<p>U oba slučaja <strong>optimalna normala je vektorski produkt dvaju nekolinearnih vektora oblika $P_j - P_i$</strong>. Neka je $V$ skup svih vektora $P_j - P_i$ za $i \lt j$ (suprotni vektor $P_i - P_j$ daje istu normalu do na predznak, pa je dovoljan jedan po paru); ima ih $m = n(n-1)/2 \le 1225$. Kandidati su svi $\vec C = \vec A \times \vec B \ne \vec 0$ za $\vec A, \vec B \in V$, i odgovor je</p>
$$\min_{\substack{\vec A, \vec B \in V\\ \vec A \times \vec B \ne \vec 0}} w(\vec A \times \vec B).$$
<p>Zašto je to točno, a ne samo gornja ili donja ograda?</p>
<ul>
<li>Svaki kandidat $\vec C$ je neki smjer, a $w(\vec C)$ širina <em>valjanog</em> procjepa s tom normalom, pa je $w(\vec C) \ge w^*$. Zato ne smeta što među kandidatima ima mnogo „besmislenih” (npr. parovi bridova koji uopće nisu na rubu skupa točaka): oni samo ne mogu biti bolji od optimuma.</li>
<li>Prema tvrdnji, optimalni smjer je među kandidatima, pa je minimum $\le w^*$.</li>
</ul>
<p>Ne moramo razlikovati slučajeve (a) i (b), niti provjeravati dodiruju li ravnine doista te točke – projekcije svih $n$ točaka same odrede širinu.</p>
<h3>5. Degenerirani slučajevi u algoritmu</h3>
<ul>
<li><strong>Sve točke na jednom pravcu</strong> (uključujući $n = 1$ i $n = 2$): svi vektori iz $V$ su međusobno kolinearni (ili je $V$ prazan), pa nema nijednog kandidata. Tada ispisujemo $0$.</li>
<li><strong>Sve točke u jednoj ravnini, ali ne na pravcu:</strong> postoje dva nekolinearna vektora u $V$; oba leže u toj ravnini, pa je njihov vektorski produkt upravo njezina normala. Sve točke imaju istu projekciju na nju i taj kandidat daje širinu $0$, što je i točan odgovor.</li>
</ul>
<p>Dakle dovoljno je: „ako nema kandidata, odgovor je $0$; inače minimum po kandidatima”. Posebna provjera komplanarnosti iz službenog rješenja nije potrebna (ali ne šteti).</p>
<h3>6. Računanje bez gubitka točnosti</h3>
<p>Traži se pogreška najviše $10^{-9}$, pa vrijedi paziti na aritmetiku. Sve osim završnog koraka radimo u cijelim brojevima:</p>
<ul>
<li>komponente vektora $P_j - P_i$ su po apsolutnoj vrijednosti manje od $10^4$;</li>
<li>komponente vektorskog produkta $\vec C$ su razlike dvaju umnožaka, dakle manje od $2 \cdot 10^8$;</li>
<li>projekcija $\vec C \cdot P_i$ je zbroj triju umnožaka, manja od $3 \cdot 2 \cdot 10^8 \cdot 10^4 = 6 \cdot 10^{12}$;</li>
<li>$|\vec C|^2$ je zbroj triju kvadrata, manji od $3 \cdot (2 \cdot 10^8)^2$ $= 1{,}2 \cdot 10^{17}$.</li>
</ul>
<p>Sve to stane u 64-bitni cijeli broj (do $\approx 9{,}2 \cdot 10^{18}$), pa su i $M(\vec C) - m(\vec C)$ i $|\vec C|^2$ <em>točni</em>. Realni brojevi pojavljuju se tek u izrazu</p>
$$w(\vec C) = \frac{M(\vec C) - m(\vec C)}{\sqrt{|\vec C|^2}},$$
<p>koji računamo u tipu <code>long double</code>; relativna pogreška jednog korijena i jednog dijeljenja je reda $10^{-19}$, daleko ispod tražene. Pritom $\vec C$ ne normiramo unaprijed (to bi unijelo pogrešku u svaku projekciju), nego dijelimo tek na kraju.</p>
<h3>7. Algoritam i složenost</h3>
<ol>
<li>Učitaj točke i izgradi popis $V$ svih $m = n(n-1)/2$ vektora $P_j - P_i$, $i \lt j$.</li>
<li>Za svaki par $\vec A, \vec B \in V$ izračunaj $\vec C = \vec A \times \vec B$; ako je $\vec C = \vec 0$, preskoči ga.</li>
<li>U $O(n)$ pronađi najmanju i najveću vrijednost $\vec C \cdot P_i$ i izračunaj $w(\vec C)$.</li>
<li>Ispiši najmanji $w(\vec C)$, odnosno $0$ ako kandidata nije bilo.</li>
</ol>
<p>Parova vektora ima $m(m-1)/2 = O(n^4)$, najviše oko $7{,}5 \cdot 10^5$, a za svaki radimo $O(n)$ posla: ukupno $O(n^5)$, tj. oko $3{,}7 \cdot 10^7$ skalarnih produkata za $n = 50$, što je daleko unutar ograničenja od $1$ s. Memorija je $O(n^2)$.</p>
<p>Napomena: postoji i brže rješenje (izgraditi konveksnu ljusku u 3D i gledati samo njezine strane i parove bridova), ali za $n \le 50$ to je nepotrebna komplikacija – gruba sila po kandidatima je kraća i sigurnija.</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($n \le 7$, koordinate do $10$, uključujući kolinearne i komplanarne ulaze) protiv brute forcea koji minimum računa egzaktno u razlomcima po trojkama točaka i parovima bridova te dodatno numeričkim pretraživanjem po svim smjerovima provjerava da ne postoji uži procjep; usporedba checkerom s tolerancijom $10^{-9}$; 3 velika testa s $n = 50$ i koordinatama do $10^4$ (najviše 0.11 s uz ograničenje 1 s).''',
}
