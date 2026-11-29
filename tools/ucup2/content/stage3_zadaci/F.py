# -*- coding: utf-8 -*-
"""2nd Universal Cup, Stage 3: Binjiang – F. Flying Ship Story."""

PROBLEM = {
    'letter': 'F',
    'title': 'Flying Ship Story',
    'title_hr': 'Priča o letećem brodu',
    'slug': 'F_flying_ship_story',
    'tl': '1 s',
    'ml': '4 MiB',
    'statement': r'''
<p><strong>Memorijsko ograničenje ovog zadatka ($4$ megabajta) je neuobičajeno!</strong></p>
<p>Bajtovski ocean razdvaja mnogo otoka. Pametni ljudi izumili su leteći brod kojim mogu putovati u druge zemlje. Danas su se milijuni trgovaca okupili u Bytelandu kako bi proslavili godišnji međunarodni trgovački sajam. Ti ondje održavaš trgovačku bazu podataka. Baza je na početku prazna, a zatim će se dogoditi $q$ događaja; svaki je jedne od sljedećih dviju vrsta:</p>
<ul>
<li>„<code>1 x y w</code>” ($1 \le x, y, w \le 10^9$): u prodaju dolazi nova roba. Ona potječe s $x$-tog otoka, vrsta joj ima oznaku $y$, a cijena joj je $w$. Primijeti da dvije robe mogu biti iste vrste, a potjecati s različitih otoka.</li>
<li>„<code>2 x y</code>” ($1 \le x, y \le 10^9$): ovo je upit. Trgovac s $x$-tog otoka koji ima robu vrste $y$ traži robu drugih vrsta s drugih otoka. Trebaš ispisati cijenu najskuplje robe koja nije s $x$-tog otoka i čija vrsta nije $y$. Ako takve robe nema, ispiši „<code>0</code>”. Ovo je samo pretraživanje: pronađena roba ne briše se iz baze.</li>
</ul>
<p>Zbog niske razine tehnologije u Bytelandu prostor za bazu podataka vrlo je ograničen, no bazu ipak moraš održavati učinkovito.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se jedan cijeli broj $q$ ($1 \le q \le 1\,000\,000$), broj događaja.</p>
<p>Svaki od sljedećih $q$ redaka opisuje jedan događaj u gore opisanom obliku, osim što su neki parametri šifrirani kako bi se nametnula obrada u stvarnom vremenu (<em>online</em>).</p>
<p>Neka je $last$ posljednja cijena koju si ispisao kao odgovor. Na početku ulaza $last$ treba postaviti na $0$. U svakom su događaju $x$, $y$ i $w$ šifrirani: njihove su stvarne vrijednosti $x \oplus last$, $y \oplus last$ i $w \oplus last$, gdje „$\oplus$” označava bitovnu operaciju isključivo ili (XOR). Ograničenja navedena u opisu događaja vrijede za parametre tek nakon dešifriranja; šifrirane vrijednosti ne moraju ih zadovoljavati.</p>
<h3>Izlaz</h3>
<p>Za svaki upit ispiši jedan redak s jednim cijelim brojem: cijenom pronađene robe, ili nulom ako takve robe nema.</p>
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>5
1 2 3 1
1 4 5 2
2 2 2
2 3 7
2 3 4</pre>
<p>Izlaz:</p>
<pre>2
1
0</pre>
''',
    'hints': [
        r'''
<p>Nacrtaj robu kao točku $(x, y)$ u ravnini, s cijenom kao težinom. Upit $(x, y)$ „ne vidi” točno one točke koje leže na okomitom pravcu kroz $x$ ili na vodoravnom pravcu kroz $y$. U $4$ MB ne stane ni popis svih roba – mora li se zaista pamtiti sve? Koliko je roba ikad uopće moglo biti odgovor na neki upit?</p>
''',
        r'''
<p>Idi po robama od najskuplje prema najjeftinijoj. Najskuplja roba $(a, b)$ odgovor je na svaki upit osim onih s $x = a$ ili $y = b$. Koji upiti ostaju neodgovoreni nakon prve robe? A nakon druge, ako je na istom otoku, iste vrste ili ni jedno ni drugo?</p>
''',
        r'''
<p>Skup upita koji još nemaju odgovor redom je: cijela ravnina, „križ” (pravac $x = a$ i pravac $y = b$), jedan pravac ili dva polja, jedno polje, prazan skup. Roba koja taj skup ne smanji nikad nije odgovor ni na što. Koliko se najviše puta skup može smanjiti? Toliko roba je dovoljno pamtiti – pri svakom dodavanju ponovi cijeli postupak nad zapamćenima i novom robom.</p>
''',
    ],
    'tips': [
        r'''<strong>Majušno memorijsko ograničenje je naputak, a ne samo prepreka.</strong> Ako ne stane ni sam ulaz, rješenje mora pamtiti $O(1)$ podataka, pa se pitanje svodi na: koji je najmanji skup „svjedoka” koji daje iste odgovore kao cijeli skup? Traži dokaz da je takvih svjedoka ograničeno mnogo.''',
        r'''<strong>Obrada po padajućoj vrijednosti.</strong> Kod upita „najveći element koji zadovoljava uvjet” zamisli da elemente dodaješ od najvećeg: svaki element daje odgovor svim upitima koji ga još nemaju. Element koji ne dâ odgovor nijednom novom upitu možeš izbaciti zauvijek.''',
        r'''<strong>Prati skup „još neriješenih” upita umjesto skupa podataka.</strong> Ovdje je to presjek križeva, koji ima samo nekoliko mogućih oblika; kratak lanac oblika odmah daje i gornju granicu na broj korisnih elemenata.''',
        r'''Kad je memorija kritična, ulaz čitaj i izlaz piši kroz vlastite male međuspremnike (<code>fread</code>/<code>fwrite</code>, nekoliko desetaka kB) i izbjegavaj <code>iostream</code> – i brže je i potrošnja je predvidljiva.''',
    ],
    'solution': r'''
<p>Svaku robu promatramo kao točku u ravnini. Neka je težina polja $(x, y)$, u oznaci $f(x, y)$, najveća cijena robe kojoj se <em>obje</em> koordinate razlikuju od $(x, y)$. Na početku su sve težine $0$.</p>
<p>Robe obrađujemo redom od najskuplje prema najjeftinijoj. Kad dođemo do robe $(a, b, w)$, ona svim poljima težine $0$ koja nisu na pravcu $x = a$ ni na pravcu $y = b$ postavlja težinu na $w$. Ako roba pritom ne promijeni nijedno polje, ona je beskorisna i možemo je odmah obrisati. U suprotnom se skup polja težine $0$ smanji, a on može imati samo sljedeće oblike: cijela ravnina, križ, vodoravni pravac, okomiti pravac, dva polja, jedno polje, prazan skup.</p>
<p>Prijelazi među tim stanjima su očiti, a iz njih slijedi da je dovoljno čuvati najviše $4$ korisne robe. Pri svakom dodavanju nove robe tih najviše $5$ roba sortiramo silazno po cijeni, redom održavamo skup polja težine $0$ i izbacujemo beskorisne robe. Za upit grubom silom provjerimo najviše $4$ robe.</p>
<p>Vremenska složenost svake operacije je $O(1)$, a memorijska složenost je $O(1)$.</p>
''',
    'detailed': r'''
<h3>1. Geometrijska slika zadatka</h3>
<p>Robu s otoka $x$, vrste $y$ i cijene $w$ zamislimo kao točku $(x, y)$ na golemoj ploči $10^9 \times 10^9$, s upisanom cijenom $w$. Upit „<code>2 x y</code>” traži najskuplju robu $(a, b, w)$ za koju vrijedi $a \ne x$ <strong>i</strong> $b \ne y$. Drugim riječima, upit ne vidi robe u svom stupcu ($a = x$) ni u svom retku ($b = y$), a sve ostale vidi.</p>
<p>Uvedimo dva pojma koja ćemo stalno koristiti:</p>
<ul>
<li><strong>Križ</strong> robe $(a, b)$, u oznaci $K(a, b)$, je skup svih polja $(x, y)$ s $x = a$ ili $y = b$ – cijeli stupac i cijeli redak te robe. To su točno upiti koji tu robu <em>ne</em> vide.</li>
<li><strong>Težina</strong> polja, $f(x, y)$, je točan odgovor na upit $(x, y)$ za trenutačni skup roba: $$f(x, y) = \max\{\, w : (a, b, w) \text{ je roba},\ (x, y) \notin K(a, b) \,\},$$ a $0$ ako takve robe nema.</li>
</ul>
<p>Zadatak je dakle: uz dodavanje roba odgovarati na pitanja „koliki je $f(x, y)$?”.</p>
<h3>2. Zašto ne smijemo pamtiti sve</h3>
<p>Roba može biti do $10^6$, a svaka ima tri broja do $10^9$ – to je barem $12$ MB, tri puta više od dopuštena $4$ MB. Usto su upiti šifrirani prethodnim odgovorom, pa ih ne možemo unaprijed učitati i obraditi nekim drugim redom: na svaki moramo odgovoriti prije nego što uopće možemo pročitati sljedeći događaj. Preostaje jedino pamtiti <em>mali</em> dio roba koji daje iste odgovore kao cijela baza. Pokazat ćemo da su uvijek dovoljne najviše $4$ robe.</p>
<h3>3. Misaoni pokus: robe od najskuplje prema najjeftinijoj</h3>
<p>Zamislimo na trenutak da je skup roba fiksan i da želimo odrediti $f$ za sva polja odjednom. Poredajmo robe silazno po cijeni i obrađujmo ih tim redom. Sva su polja na početku „neobojena”. Roba $(a, b, w)$ kad dođe na red oboji brojem $w$ sva <em>još neobojena</em> polja izvan svog križa $K(a, b)$.</p>
<p><strong>Tvrdnja 1.</strong> Na kraju je svako obojeno polje obojeno upravo brojem $f(x, y)$, a neobojena su točno polja s $f(x, y) = 0$.</p>
<p><em>Dokaz.</em> Polje $(x, y)$ oboji prva roba u poretku čiji križ ne sadrži $(x, y)$, tj. prva roba koju upit $(x, y)$ vidi. Kako je poredak silazan po cijeni, ta roba ima najveću cijenu među svim robama koje upit vidi, a to je po definiciji $f(x, y)$. Ako upit ne vidi nijednu robu, polje ostaje neobojeno i $f(x, y) = 0$. Sve su cijene barem $1$, pa obojeno polje nikad nema težinu $0$. $\blacksquare$</p>
<p>Neka je $Z$ skup neobojenih polja u nekom trenutku postupka. Polje je neobojeno točno onda kad leži u križu svake dosad obrađene robe, pa je $$Z = K(a_1, b_1) \cap K(a_2, b_2) \cap \dots \cap K(a_k, b_k),$$ gdje su $(a_i, b_i)$ dosad obrađene robe. Obrada nove robe $(c, d)$ znači $Z \leftarrow Z \cap K(c, d)$.</p>
<p>Robu zovemo <strong>korisnom</strong> ako pri svojoj obradi oboji barem jedno polje, tj. ako se $Z$ strogo smanji; inače je <strong>beskorisna</strong>. Beskorisna roba nije odgovor ni na jedan upit kojem već nije odgovorila neka skuplja (ili jednako skupa) roba, pa je možemo izbaciti, a da se nijedna težina ne promijeni.</p>
<h3>4. Koje oblike može imati $Z$</h3>
<p>Ključno je opažanje da presjek križeva ne može biti bilo kakav skup. Prođimo sve slučajeve; u svakome je $(c, d)$ sljedeća roba.</p>
<ul>
<li><strong>Cijela ravnina</strong> (nijedna roba još nije obrađena). Presjek s $K(c, d)$ je sam <strong>križ</strong> $K(c, d)$. Prva roba je uvijek korisna.</li>
<li><strong>Križ</strong> $K(a, b)$, tj. uvjet „$x = a$ ili $y = b$”. Presjek s „$x = c$ ili $y = d$”:
<ul>
<li>$c = a$ i $d = b$: isti križ, ništa se ne mijenja – roba je beskorisna (roba na istom otoku i iste vrste, a nije skuplja).</li>
<li>$c = a$, $d \ne b$: uvjet „($x = a$ ili $y = b$) i ($x = a$ ili $y = d$)” vrijedi ako je $x = a$, a inače bi moralo biti $y = b$ i $y = d$ istodobno, što je nemoguće. Ostaje <strong>okomiti pravac</strong> $x = a$.</li>
<li>$c \ne a$, $d = b$: simetrično ostaje <strong>vodoravni pravac</strong> $y = b$.</li>
<li>$c \ne a$, $d \ne b$: polje mora zadovoljiti po jedan uvjet iz svakog križa. „$x = a$ i $x = c$” te „$y = b$ i $y = d$” su nemogući, pa ostaju „$x = a$ i $y = d$” te „$y = b$ i $x = c$”, dakle točno <strong>dva polja</strong> $(a, d)$ i $(c, b)$.</li>
</ul></li>
<li><strong>Okomiti pravac</strong> $x = a$. Ako je $c = a$, cijeli je pravac unutar $K(c, d)$ i roba je beskorisna. Ako je $c \ne a$, s pravca preživi samo polje s $y = d$: ostaje <strong>jedno polje</strong> $(a, d)$.</li>
<li><strong>Vodoravni pravac</strong> $y = b$. Simetrično: za $d = b$ roba je beskorisna, inače ostaje <strong>jedno polje</strong> $(c, b)$.</li>
<li><strong>Dva polja ili jedno polje.</strong> Za svako polje $(p, r)$ iz $Z$ jednostavno provjerimo vrijedi li $p = c$ ili $r = d$; polja koja ne zadovoljavaju uvjet ispadaju. Ostaju dva, jedno ili nijedno polje.</li>
<li><strong>Prazan skup.</strong> Sva su polja obojena; svaka je daljnja roba beskorisna.</li>
</ul>
<p>Dakle $Z$ je uvijek jednog od sedam oblika: cijela ravnina, križ, okomiti pravac, vodoravni pravac, dva polja, jedno polje, prazan skup. Svaki se opisuje s najviše četiri broja.</p>
<p><strong>Tvrdnja 2.</strong> Korisnih roba ima najviše $4$.</p>
<p><em>Dokaz.</em> Oblicima pridružimo razinu: cijela ravnina $0$, križ $1$, pravac ili dva polja $2$, jedno polje $3$, prazan skup $4$. Iz gornjeg popisa vidi se da svaka korisna roba prebacuje $Z$ u oblik strogo veće razine (ravnina $\to$ križ; križ $\to$ pravac ili dva polja; pravac $\to$ jedno polje; dva polja $\to$ jedno ili nijedno; jedno polje $\to$ prazan skup). Razina ne može prijeći $4$, pa se $Z$ može smanjiti najviše četiri puta. $\blacksquare$</p>
<p>Granica se i dostiže: robe $(1,1)$, $(1,2)$, $(2,3)$, $(3,1)$ s padajućim cijenama redom daju križ $K(1,1)$, pravac $x = 1$, polje $(1, 3)$ i prazan skup, pa su sve četiri korisne.</p>
<h3>5. Od misaonog pokusa do online algoritma</h3>
<p>Postupak iz 3. odjeljka pretpostavlja da robe znamo unaprijed, a one stižu jedna po jedna, proizvoljnim redom cijena. Zato održavamo skup $P$ zapamćenih roba (najviše $4$) uz sljedeću invarijantu:</p>
<p style="text-align:center"><em>za svako polje $(x, y)$ težina izračunata samo iz roba u $P$ jednaka je težini izračunatoj iz svih dosad dodanih roba.</em></p>
<p>Označimo te dvije težine s $f_P$ i $f_S$ ($S$ su sve dosadašnje robe). Na početku su oba skupa prazna i invarijanta vrijedi. Kad stigne nova roba $g = (a, b, w)$:</p>
<ol>
<li>Dodamo je u $P$. Invarijanta ostaje: za polja u $K(a, b)$ ni jedna se težina ne mijenja, a za ostala je $$f_{S \cup \{g\}} = \max(f_S, w) = \max(f_P, w) = f_{P \cup \{g\}}.$$</li>
<li>Skup $P \cup \{g\}$ (najviše $5$ roba) sortiramo silazno po cijeni i nad njim provedemo postupak bojenja: krenemo od $Z$ = cijela ravnina i redom presijecamo s križevima. Svaku robu koja ne smanji $Z$ izbacimo. Po Tvrdnji 1 izbacivanje beskorisne robe ne mijenja nijednu težinu: polja izvan njezina križa već su bila obojena robama koje su prije nje u poretku (dakle cijene veće ili jednake), a te robe ostaju u skupu. Dakle novi $P$ daje iste težine kao $P \cup \{g\}$, a po Tvrdnji 2 ima najviše $4$ robe.</li>
</ol>
<p>Važno je da se u 2. koraku $Z$ računa <em>ispočetka</em>, a ne nastavlja od prošlog stanja: nova roba može biti skuplja od zapamćenih, pa dolazi ranije u poretku, a roba koja je dosad bila korisna može postati beskorisna (npr. nova, skuplja roba na istom otoku i iste vrste). Obrnuto se ne može dogoditi – jednom izbačena roba nikad više ne treba: invarijanta kaže da preostale robe same daju sve točne odgovore, a dodavanjem novih roba težine samo rastu.</p>
<p>Kod jednakih cijena poredak među njima je proizvoljan: u dokazu Tvrdnje 1 koristili smo samo da nijedna kasnija roba nije skuplja od ranije.</p>
<h3>6. Upit</h3>
<p>Po invarijanti je odgovor na upit $(x, y)$ najveća cijena robe iz $P$ kojoj su obje koordinate različite od upita. Budući da $P$ držimo sortiran silazno, prođemo kroz najviše $4$ robe i vratimo cijenu prve koja zadovoljava $a \ne x$ i $b \ne y$, a $0$ ako takve nema.</p>
<h3>7. Primjer</h3>
<p>U primjeru iz teksta prve su dvije robe $(2, 3)$ s cijenom $1$ i $(4, 5)$ s cijenom $2$ (do prvog upita $last = 0$, pa nisu šifrirane). Silazno po cijeni: $(4, 5)$ daje križ $K(4, 5)$, zatim $(2, 3)$ ima obje koordinate različite, pa ostaju dva polja $(4, 3)$ i $(2, 5)$; obje su robe korisne.</p>
<ul>
<li>Upit „<code>2 2 2</code>” je $(2, 2)$: roba $(4, 5)$ ima $4 \ne 2$ i $5 \ne 2$, odgovor je $2$; sada je $last = 2$.</li>
<li>Upit „<code>2 3 7</code>” dešifriramo u $(3 \oplus 2, 7 \oplus 2) = (1, 5)$: roba $(4, 5)$ je iste vrste pa otpada, roba $(2, 3)$ odgovara, odgovor je $1$; sada je $last = 1$.</li>
<li>Upit „<code>2 3 4</code>” dešifriramo u $(2, 5)$: to je upravo jedno od dvaju neobojenih polja – $(4, 5)$ dijeli vrstu, $(2, 3)$ dijeli otok – pa je odgovor $0$.</li>
</ul>
<h3>8. Implementacija i rubni slučajevi</h3>
<ul>
<li><strong>Prikaz skupa $Z$.</strong> Dovoljna je oznaka oblika (sve, križ, okomiti pravac, vodoravni pravac, popis polja) i nekoliko brojeva. „Dva polja”, „jedno polje” i „prazan skup” isti su oblik – popis od $2$, $1$ ili $0$ polja. Funkcija <code>presijeci</code> u kodu izravno je popis slučajeva iz 4. odjeljka i vraća je li se skup smanjio.</li>
<li><strong>Sortiranje.</strong> Zapamćene su robe već sortirane, pa novu samo umetnemo na pravo mjesto (kao jedan korak sortiranja umetanjem).</li>
<li><strong>Dešifriranje.</strong> I kod dodavanja i kod upita sve parametre osim vrste događaja treba XOR-ati s posljednjim ispisanim odgovorom; nakon upita s odgovorom $0$ je $last = 0$. Šifrirane vrijednosti mogu biti veće od $10^9$ (ali manje od $2^{30}$), pa stanu u $32$-bitni tip.</li>
<li><strong>Više roba na istom polju.</strong> Ista roba (isti otok i vrsta) može se pojaviti više puta s raznim cijenama; druga po cijeni tada ima isti križ kao skuplja i automatski ispada kao beskorisna.</li>
<li><strong>Memorija.</strong> Sam algoritam treba nekoliko desetaka bajtova. Paziti treba samo na ulaz i izlaz: ne smijemo učitati cijeli ulaz (do oko $30$ MB) niti skupljati cijeli izlaz u memoriji. Kod čita i piše kroz dva međuspremnika od $32$ kB.</li>
</ul>
<h3>9. Složenost</h3>
<p>Dodavanje robe je umetanje u niz od najviše $4$ elementa i najviše $5$ presijecanja, od kojih svako radi konstantan broj usporedbi; upit pregleda najviše $4$ robe. Ukupno je vrijeme $O(q)$ s malom konstantom, a memorija $O(1)$.</p>
''',
    'verified': r'''uzorak 1/1; 300 slučajnih malih testova ($q \le 40$, koordinate iz skupa od $2$–$6$ vrijednosti, puno jednakih cijena, šifrirani ulaz) protiv brute forcea koji pamti sve robe; 3 velika testa s $q = 10^6$ (slučajne i „vruće” koordinate, oko pola događaja su dodavanja), čiji su odgovori dodatno uspoređeni s neovisnim izračunom: najviše $0{,}18$ s i $1{,}4$ MB memorije (ograničenja $1$ s i $4$ MB).''',
}
