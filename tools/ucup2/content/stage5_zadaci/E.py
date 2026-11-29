# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 5: Northern – E "Elimination Race"."""

PROBLEM = {
    'letter': 'E',
    'title': 'Elimination Race',
    'title_hr': 'Utrka na ispadanje',
    'slug': 'E_elimination_race',
    'tl': '0.7 s',
    'ml': '1024 MiB',
    'statement': r'''
<p>Sudjeluješ na prvenstvu u utrkama na ispadanje. Na prvenstvu nastupa $n$ natjecatelja kojima su dodijeljeni brojevi od $1$ do $n$, a sastoji se od $n - 1$ utrka na različitim stazama. Nakon svake utrke ispada natjecatelj koji je na cilj stigao posljednji. Nakon svih utrka jedini preostali natjecatelj proglašava se prvakom.</p>
<p>Kao iskusan natjecatelj znaš koliko brzo svaki automobil može voziti na svakoj stazi, pa možeš predvidjeti ishod svake utrke. Međutim, redoslijed staza još nije određen. Tvoj je zadatak za svakog natjecatelja odrediti postoji li permutacija staza koja mu donosi pobjedu.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se jedan cijeli broj $n$ ($2 \le n \le 500$): broj natjecatelja.</p>
<p>Svaki od sljedećih $n - 1$ redaka opisuje jednu stazu i sadrži permutaciju brojeva od $1$ do $n$: redoslijed kojim natjecatelji na toj stazi stižu na cilj, od najbržeg do najsporijeg.</p>
<h3>Izlaz</h3>
<p>Treba ispisati $n$ odgovora. $i$-ti odgovor ima sljedeći oblik.</p>
<p>Ako $i$-ti natjecatelj može osvojiti prvenstvo, u prvi redak ispiši „<code>Yes</code>” (bez navodnika, velika i mala slova se ne razlikuju). U drugi redak ispiši permutaciju cijelih brojeva od $1$ do $n - 1$: redoslijed staza koji $i$-tom natjecatelju donosi pobjedu. Staze su označene brojevima redom kako su zadane u ulazu.</p>
<p>Inače ispiši „<code>No</code>” u jednom retku.</p>
<p>Ako postoji više odgovora, ispiši bilo koji.</p>
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>4
1 2 3 4
2 1 3 4
4 3 1 2</pre>
<p>Izlaz:</p>
<pre>Yes
3 2 1
No
No
No</pre>
''',
    'hints': [
        r'''
<p>Fiksiraj natjecatelja $p$ kojem želiš pobjedu. U svakoj utrci ispada točno jedan od ostalih $n - 1$ natjecatelja, a utrka je također $n - 1$. Što mora vrijediti za par (utrka, natjecatelj koji je u njoj ispao) u odnosu na $p$? Kakav objekt čine svi ti parovi zajedno?</p>
''',
        r'''
<p>Natjecatelj koji ispada u utrci $r$ sigurno je u toj utrci sporiji od $p$. Dakle, pobjeda od $p$ daje savršeno sparivanje u bipartitnom grafu „utrke – ostali natjecatelji” s bridom $(r, q)$ kad je $p$ u utrci $r$ brži od $q$. Vrijedi li i obrat? Pokušaj iz sparivanja složiti redoslijed: što ako u nekoj utrci spareni natjecatelj nije zadnji među preostalima?</p>
''',
        r'''
<p>Ako ni u jednoj utrci spareni natjecatelj nije zadnji, povuci strelicu od sparenog natjecatelja do zadnjeg u toj utrci. Svaki natjecatelj ima točno jednu izlaznu strelicu, pa postoji ciklus – duž ciklusa sparivanje možeš „zarotirati” tako da svaka utrka ciklusa bude sparena upravo sa svojim zadnjim natjecateljem. Za brzinu: $n$ sparivanja u gustom grafu traži Kuhnov algoritam s bitsetovima i/ili ponovnu uporabu sparivanja prethodnog natjecatelja.</p>
''',
    ],
    'tips': [
        r'''„Svaki događaj uklanja točno jedan objekt” gotovo uvijek znači bipartitno sparivanje događaja i objekata; nužan uvjet (sparivanje postoji) često je i dovoljan, a dokaz dovoljnosti obično je ujedno i algoritam konstrukcije.''',
        r'''Tehnika najmanjeg protuprimjera + funkcijski graf: ako svaki vrh ima točno jedan izlazni brid, postoji ciklus, a „rotacija” sparivanja duž ciklusa popravlja lokalno loš izbor. Šetnja sa stogom nalazi takve cikluse u ukupno linearnom vremenu.''',
        r'''Kuhnov algoritam na gustom grafu ubrzava se bitsetovima: retke matrice susjedstva čuvaj kao bitove, a „sljedećeg neposjećenog susjeda” traži operacijom <code>redak &amp; neposjećeni</code> – složenost pada s $O(VE)$ na $O(V^3 / w)$, a u praksi je još mnogo brža.''',
        r'''Kad rješavaš mnogo sličnih problema sparivanja, kreni od prethodnog sparivanja (izbaci bridove koji više ne vrijede) umjesto od praznog – svako valjano djelomično sparivanje dobar je početak za povećavajuće putove.''',
    ],
    'solution': r'''
<p>Prijevod službenog rješenja (SPb SU LOUD Enough Contest 2).</p>
<p>Zadani su rezultati utrka; smijemo im promijeniti redoslijed, a u svakoj ispada zadnji natjecatelj. Za svakog natjecatelja treba odrediti može li pobijediti i kako.</p>
<p>Riješimo zadatak za prvog natjecatelja. Promotrimo bipartitni graf između utrka i natjecatelja različitih od prvog, u kojem brid postoji ako i samo ako prvi natjecatelj u toj utrci pobjeđuje tog natjecatelja (brži je od njega). <strong>Odgovor postoji ako i samo ako taj graf ima savršeno sparivanje.</strong></p>
<p>Jedan smjer je očit: svaku utrku sparimo s natjecateljem koji je u njoj ispao.</p>
<p>Za drugi smjer promotrimo najmanji protuprimjer. Ako postoji utrka sparena s natjecateljem koji je u njoj zadnji, protuprimjer nije najmanji (tu utrku odvozimo prvu). Inače za svaku utrku povucimo usmjereni brid od sparenog natjecatelja do zadnjeg natjecatelja u toj utrci. Dobili smo graf na natjecateljima u kojem svaki vrh ima izlazni stupanj $1$, pa on sadrži ciklus. Sparivanje možemo zamijeniti duž tog ciklusa i dobiti kontradikciju.</p>
<p>Taj dokaz ujedno daje algoritam kojim se iz sparivanja gradi permutacija; uz pažljivu implementaciju to se može napraviti čak i u linearnom vremenu.</p>
<p>Ukupna složenost je $O(n \cdot \mathrm{Matching}(n, n^2))$. Poznate gornje ograde za Kuhnov algoritam nisu tijesne (najbolja poznata donja ograda za $|E| \approx |V|^2$ je $\Omega\!\left(\frac{|V|^3}{\log |V|}\right)$), pa se ovdje oslanjamo na znanje o tome koliko brzo on radi u praksi. Ipak, dvije su optimizacije ključne:</p>
<ol>
<li>Kuhnov algoritam s bitsetovima, što daje složenost $O\!\left(\frac{n^4}{w}\right)$.</li>
<li>Ponovna uporaba djelomičnog sparivanja jednog natjecatelja pri računanju odgovora za sljedećeg.</li>
</ol>
<p>Bilo koja od njih može biti dovoljna za prolaz, a s obje kod stane u trećinu vremenskog ograničenja. Za bolje teorijske ograde može se koristiti i Dinicov algoritam.</p>
''',
    'detailed': r'''
<h3>1. Preformulacija za jednog natjecatelja</h3>
<p>Fiksirajmo natjecatelja $p$ i pitajmo se može li on biti prvak. Ostalih natjecatelja ima $n - 1$, utrka također $n - 1$, i u svakoj utrci ispada točno jedan natjecatelj. Dakle, u svakom redoslijedu u kojem $p$ pobjeđuje, svaki od ostalih natjecatelja ispada u točno jednoj utrci i svaka utrka izbacuje točno jednog od njih.</p>
<p>Označimo s $\mathrm{pos}_r(x)$ mjesto natjecatelja $x$ na stazi $r$ (manje = brži). Definiramo <em>bipartitni graf</em> $G_p$ (graf čiji su vrhovi podijeljeni u dvije skupine, a bridovi idu samo između skupina): lijevo su utrke $1, \ldots, n - 1$, desno natjecatelji različiti od $p$, a brid $(r, q)$ postoji točno kad je</p>
$$\mathrm{pos}_r(p) \lt \mathrm{pos}_r(q),$$
<p>tj. kad je $p$ na stazi $r$ brži od $q$. <em>Sparivanje</em> je skup bridova bez zajedničkih vrhova; <em>savršeno</em> je ako pokriva sve vrhove (ovdje: svih $n - 1$ utrka i svih $n - 1$ natjecatelja).</p>
<p><strong>Teorem.</strong> Natjecatelj $p$ može pobijediti ako i samo ako $G_p$ ima savršeno sparivanje.</p>
<h3>2. Nužnost</h3>
<p>Neka $p$ pobjeđuje uz neki redoslijed. Svaku utrku $r$ sparimo s natjecateljem $q$ koji je u njoj ispao. U trenutku te utrke i $p$ i $q$ su još u igri, a $q$ je zadnji među preostalima, pa je $p$ brži od $q$ na stazi $r$ – brid $(r, q)$ postoji. Različite utrke izbacuju različite natjecatelje i svi osim $p$ ispadnu, pa je to savršeno sparivanje.</p>
<h3>3. Dovoljnost (i konstrukcija redoslijeda)</h3>
<p>Neka je $M$ savršeno sparivanje i neka je $m(r)$ natjecatelj sparen s utrkom $r$. Dokazujemo indukcijom po broju preostalih utrka općenitiju tvrdnju: <em>ako je u nekom trenutku skup preostalih utrka savršeno sparen sa skupom preostalih natjecatelja različitih od $p$ (bridovima iz $G_p$), preostale utrke mogu se poredati tako da $p$ ne ispadne.</em> Ako utrka nema, tvrdnja je trivijalna.</p>
<p>Za preostalu utrku $r$ neka je $z(r)$ natjecatelj koji je na stazi $r$ zadnji <em>među preostalima</em> – on bi ispao kad bismo $r$ odvozili sada. Uočimo: $z(r) \ne p$, jer je $m(r)$ još u igri i sporiji je od $p$ na stazi $r$. Štoviše, $p$ je brži od $z(r)$ na stazi $r$, pa brid $(r, z(r))$ postoji u $G_p$.</p>
<p><strong>Slučaj A: postoji utrka s $m(r) = z(r)$.</strong> Odvozimo je sada. Ispada $m(r)$, a ostale utrke ostaju sparene s ostalim natjecateljima (iz sparivanja smo uklonili jedan brid s oba njegova kraja). Pretpostavka indukcije vrijedi za manji problem.</p>
<p><strong>Slučaj B: za svaku utrku je $m(r) \ne z(r)$.</strong> Nacrtajmo usmjereni graf $F$ na preostalim natjecateljima različitima od $p$: za svaku utrku $r$ strelica $m(r) \to z(r)$. Budući da je $M$ savršeno, svaki je natjecatelj $m(r)$ za točno jednu utrku, pa iz svakog vrha izlazi točno jedna strelica (takav graf zovemo <em>funkcijski graf</em>). Krenemo li iz bilo kojeg vrha i slijedimo strelice, nakon konačno mnogo koraka moramo ponoviti vrh – dakle postoji ciklus</p>
$$q_1 \to q_2 \to \cdots \to q_k \to q_1,$$
<p>gdje je $q_i = m(r_i)$ i $z(r_i) = q_{i+1}$ (indeksi ciklički). Sada <em>zarotiramo</em> sparivanje duž ciklusa: utrku $r_i$ umjesto s $q_i$ sparimo s $q_{i+1} = z(r_i)$. To su valjani bridovi (vidi gore: brid $(r, z(r))$ uvijek postoji), a skup sparenih natjecatelja ostao je isti $\{q_1, \ldots, q_k\}$, pa je novo sparivanje opet savršeno. U njemu utrka $r_1$ ima $m(r_1) = z(r_1)$ i nalazimo se u slučaju A. $\square$</p>
<p>(Službeni dokaz to izriče kao „najmanji protuprimjer”: u najmanjem protuprimjeru ne može nastupiti slučaj A, a slučaj B se rotacijom svodi na A – kontradikcija.)</p>
<h3>4. Konstrukcija u $O(n^2)$ po natjecatelju</h3>
<p>Naivno ponavljanje dokaza (svaki put iznova tražiti ciklus) bilo bi presporo. Dva opažanja daju brz postupak.</p>
<p><strong>Opažanje 1: cijeli ciklus se odvozi odjednom.</strong> Nakon rotacije <em>svaka</em> utrka ciklusa $r_i$ sparena je sa svojim zadnjim natjecateljem $q_{i+1}$. Odvozimo li $r_1$, ispada $q_2$; to ne mijenja zadnjeg natjecatelja utrke $r_2$ (to je $q_3 \ne q_2$) itd. Zato utrke $r_1, r_2, \ldots, r_k$ možemo odvoziti redom i pritom ispadaju $q_2, q_3, \ldots, q_k, q_1$. Ciklus duljine $1$ (petlja $m(r) = z(r)$) upravo je slučaj A.</p>
<p><strong>Opažanje 2: šetnja sa stogom.</strong> Držimo stog natjecatelja $s_1, s_2, \ldots, s_t$ koji čine put u $F$: $s_i \to s_{i+1}$. Ponavljamo:</p>
<ul>
<li>ako je stog prazan, stavimo na njega bilo kojeg preostalog natjecatelja $\ne p$;</li>
<li>neka je $v$ vrh stoga i $r$ utrka sparena s $v$; izračunamo $u = z(r)$;</li>
<li>ako $u$ nije na stogu, stavimo ga na stog;</li>
<li>ako je $u = s_j$ na stogu, pronašli smo ciklus $s_j \to \cdots \to s_t \to s_j$. Na izlaz redom dodamo utrke sparene sa $s_j, s_{j+1}, \ldots, s_t$, sve te natjecatelje označimo kao ispale i skinemo ih sa stoga.</li>
</ul>
<p>Zašto ostatak stoga ostaje valjan put? Za $i \lt j - 1$ strelica $s_i \to s_{i+1}$ pokazuje na natjecatelja koji je još u igri, pa se nije promijenila. Jedino je strelica iz $s_{j-1}$ pokazivala na upravo ispalog $s_j$, ali $s_{j-1}$ je sada vrh stoga i njegovu strelicu ionako računamo iznova. Sparivanje preostalih utrka i natjecatelja nije dirano (uklonjene su utrke i natjecatelji ciklusa, koji su međusobno spareni), pa invarijanta iz dokaza i dalje vrijedi.</p>
<p>Svaki natjecatelj jednom dolazi na stog i jednom s njega silazi, pa je koraka $O(n)$. Vrijednost $z(r)$ računamo pokazivačem $\mathrm{ptr}_r$ koji kreće sa zadnjeg mjesta staze $r$ i pomiče se prema naprijed dok pokazuje na ispalog natjecatelja; ispali se ne vraćaju, pa se pokazivač nikad ne vraća i ukupno napravi najviše $n$ pomaka po utrci. Konstrukcija stoga traje $O(n^2)$ po natjecatelju, tj. linearno u veličini ulaza.</p>
<h3>5. Savršeno sparivanje: Kuhnov algoritam</h3>
<p><em>Kuhnov algoritam</em> gradi sparivanje utrku po utrku. Za još nesparenu utrku $r$ traži <em>povećavajući put</em>: put koji kreće iz $r$, naizmjence ide bridom izvan sparivanja (utrka → natjecatelj) i bridom sparivanja (natjecatelj → njegova utrka), a završava u nesparenom natjecatelju. Zamjenom bridova duž takvog puta sparivanje dobiva jedan brid više, a sve dotad sparene utrke ostaju sparene. Put tražimo DFS-om: iz utrke $r$ obilazimo susjedne natjecatelje $q$ koje u ovom DFS-u još nismo posjetili; ako je $q$ slobodan, gotovi smo, inače rekurzivno pokušavamo utrci $m^{-1}(q)$ naći drugog partnera.</p>
<p><strong>Tvrdnja.</strong> Ako iz nesparene utrke $r$ nema povećavajućeg puta, savršeno sparivanje ne postoji – odmah ispisujemo <code>No</code>.</p>
<p><em>Dokaz.</em> Pretpostavimo da savršeno sparivanje $M^*$ postoji i promotrimo bridove koji su u točno jednom od $M$ (trenutno) i $M^*$. Svaki vrh ima najviše jedan takav brid iz $M$ i jedan iz $M^*$, pa ti bridovi čine putove i cikluse na kojima se $M$ i $M^*$ izmjenjuju. Utrka $r$ nije sparena u $M$, a jest u $M^*$, pa je kraj jednog takvog puta. Slijedimo ga: u natjecatelja dolazimo bridom iz $M^*$; ako on nema brid iz $M$, slobodan je i našli smo povećavajući put. Ako ima, njime dolazimo u utrku, koja u $M^*$ sigurno ima partnera (jer je $M^*$ savršeno) i put se nastavlja. Put je konačan, pa mora završiti u slobodnom natjecatelju – to je povećavajući put iz $r$, a DFS obilazi sve vrhove dostižne izmjeničnim putovima pa bi ga našao. Kontradikcija. $\square$</p>
<h3>6. Dvije optimizacije</h3>
<p>Graf $G_p$ je gust (do $n^2 / 2$ bridova), a treba nam $n$ sparivanja. Običan Kuhn ima ogradu $O(VE) = O(n^3)$ po natjecatelju, tj. $O(n^4) \approx 6 \cdot 10^{10}$ ukupno, što je previše za $0.7$ s.</p>
<p><strong>Bitsetovi.</strong> Skup natjecatelja prikazujemo kao niz od $\lceil n / 64 \rceil = 8$ strojnih riječi, jedan bit po natjecatelju ($w = 64$ je duljina riječi). Susjedi utrke $r$ u $G_p$ su svi natjecatelji na mjestima iza $p$ na stazi $r$. Zato unaprijed izračunamo</p>
$$\mathrm{suf}[r][i] = \{\text{natjecatelji na mjestima } \gt i \text{ na stazi } r\},$$
<p>pa je redak susjedstva jednostavno $\mathrm{suf}[r][\mathrm{pos}_r(p)]$ – nikakva izgradnja grafa po natjecatelju nije potrebna. Tablica ima $(n-1) \cdot n$ bitsetova, oko $16$ MiB, a puni se u $O(n^3 / w)$ jer se $\mathrm{suf}[r][i]$ dobiva iz $\mathrm{suf}[r][i+1]$ dodavanjem jednog bita. U DFS-u držimo bitset <code>unvis</code> neposjećenih natjecatelja i bitset <code>freeP</code> slobodnih. Prvo provjerimo <code>redak &amp; freeP</code> (ima li slobodnog susjeda – tada odmah sparujemo), a inače sljedećeg neposjećenog susjeda nalazimo kao najniži postavljeni bit u <code>redak &amp; unvis</code>. Tako u jednom DFS-u svaku utrku obradimo u $O(n / w)$ plus broj stvarno posjećenih susjeda, a svaki se natjecatelj posjeti najviše jednom: jedan DFS stoji $O(n^2 / w)$, sparivanje $O(n^3 / w)$, sve zajedno $O(n^4 / w) \approx 10^9$ jednostavnih operacija u najgorem slučaju – a u praksi neusporedivo manje, jer većina DFS-ova završi nakon nekoliko koraka.</p>
<p><strong>Ponovna uporaba sparivanja.</strong> Kuhnov algoritam smije krenuti od bilo kojeg valjanog djelomičnog sparivanja. Pri prelasku s natjecatelja $p$ na $p'$ zadržimo svaki brid $(r, q)$ starog sparivanja koji postoji i u $G_{p'}$, tj. za koji je $\mathrm{pos}_r(p') \lt \mathrm{pos}_r(q)$ (to automatski izbacuje i $q = p'$), a povećavajuće putove tražimo samo za utrke koje su ostale nesparene. Zadržani bridovi i dalje nemaju zajedničkih vrhova, pa je početno stanje valjano; rezultat (postoji li savršeno sparivanje) ne ovisi o početku, prema tvrdnji iz odjeljka 5.</p>
<h3>7. Primjer</h3>
<p>Staze: $1$: $(1, 2, 3, 4)$, $2$: $(2, 1, 3, 4)$, $3$: $(4, 3, 1, 2)$.</p>
<ul>
<li>$p = 1$: susjedi utrka su $\{2, 3, 4\}$, $\{3, 4\}$, $\{2\}$. Savršeno sparivanje: $1 \mapsto 3$, $2 \mapsto 4$, $3 \mapsto 2$. Šetnja: na stogu je $2$, njegova utrka je $3$ i u njoj je zadnji upravo $2$ – petlja, vozimo utrku $3$, ispada $2$. Na stogu je $3$ (utrka $1$), zadnji preostali na stazi $1$ je $4$ – stavljamo $4$; njegova utrka je $2$, zadnji je $4$ – petlja, vozimo utrku $2$, ispada $4$. Na stogu je opet $3$, zadnji preostali na stazi $1$ sada je $3$ – vozimo utrku $1$. Redoslijed $3, 2, 1$, kao u primjeru.</li>
<li>$p = 2$ i $p = 4$: zadnji su na stazi $3$, odnosno na stazama $1$ i $2$, pa ta utrka nema nijedan brid – <code>No</code>.</li>
<li>$p = 3$: utrke $1$ i $2$ imaju jedinog susjeda $4$, pa ne mogu obje biti sparene – <code>No</code>.</li>
</ul>
<h3>8. Složenost i zamke</h3>
<ul>
<li>Vrijeme: $O(n^4 / w)$ u najgorem slučaju za sparivanja (u praksi daleko manje) i $O(n^3)$ za sve konstrukcije redoslijeda; memorija $O(n^3 / w)$ riječi. Ispis ima do $n(n-1) \approx 2.5 \cdot 10^5$ brojeva – skupi ga u jedan međuspremnik.</li>
<li>Natjecatelj koji je na nekoj stazi zadnji nikad ne može pobijediti (ta utrka nema bridova); algoritam to otkriva sam, bez posebnog slučaja.</li>
<li>Za „zadnjeg” u utrci gledaju se samo natjecatelji koji su još u igri – zato pokazivač, a ne fiksno zadnje mjesto.</li>
<li>Nakon rotacije ciklusa nije potrebno stvarno prepisivati sparivanje: natjecatelji ciklusa odmah ispadaju, pa je dovoljno ispisati utrke ciklusa redom.</li>
<li>Dubina rekurzije Kuhnova DFS-a je najviše $n - 1 \lt 500$, pa stog nije problem; šetnja po funkcijskom grafu je iterativna.</li>
<li>$n = 2$: jedna utrka, pobjeđuje onaj tko je u njoj prvi.</li>
</ul>
''',
    'verified': r'''uzorci 1/1; 300 slučajnih malih testova ($n \le 7$; slučajne, gotovo sortirane, ciklički pomaknute, blokovske i „jaki–slabi” permutacije) protiv brute forcea koji isprobava sve permutacije utrka, uz checker koji simulira svaki ispisani redoslijed; 3 velika testa s $n = 500$ (najviše $0.07$ s uz ograničenje $0.7$ s). Dodatno: još 1500 malih testova i 16 velikih testova svih oblika generatora (najviše $0.09$ s), a ispisi velikih testova s $250$ odgovora <code>Yes</code> provjereni su checkerom.''',
}
