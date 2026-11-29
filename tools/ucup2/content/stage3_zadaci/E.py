# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 3: Binjiang, zadatak E (Robot Experiment)."""

PROBLEM = {
    'letter': 'E',
    'title': 'Robot Experiment',
    'title_hr': 'Pokus s robotom',
    'slug': 'E_robot_experiment',
    'tl': '1 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Razvijaš vrstu robota za istraživanje Mjeseca. Robot se trenutno ispituje na velikom polju.</p>
<p>Polje možemo promatrati kao beskonačnu dvodimenzionalnu ravninu. Na početku se robot nalazi u točki $(0, 0)$. Zatim redom izvršava $n$ naredbi. Svaka naredba zadana je jednim velikim slovom engleske abecede:</p>
<ul>
<li>„<code>L</code>”: pomak iz $(x, y)$ u $(x - 1, y)$.</li>
<li>„<code>R</code>”: pomak iz $(x, y)$ u $(x + 1, y)$.</li>
<li>„<code>D</code>”: pomak iz $(x, y)$ u $(x, y - 1)$.</li>
<li>„<code>U</code>”: pomak iz $(x, y)$ u $(x, y + 1)$.</li>
</ul>
<p>Na polju se nalaze neke prepreke, ali ne i u ishodištu $(0, 0)$. Kad se robot pokušava pomaknuti na sljedeći položaj, provjerit će nalazi li se na ciljnim koordinatama prepreka. Ako se ondje nalazi prepreka, robot ostaje na trenutnom položaju, označava trenutnu naredbu kao izvršenu i nastavlja s izvršavanjem sljedećih naredbi.</p>
<p>Robotu si poslao $n$ naredbi, ali nažalost, zbog nekih grešaka u programu, karta polja i položaj robota ne mogu ti biti poslani. Pretpostavi da je robot završio s izvršavanjem svih $n$ naredbi. Prije odlaska na polje pitaš se na kojim bi sve mjestima mogao pronaći robota. Napiši program koji pronalazi sve moguće položaje na kojima će se robot na kraju nalaziti.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se cijeli broj $n$ ($1 \le n \le 20$), broj naredbi.</p>
<p>U drugom retku nalazi se niz znakova $s$ duljine $n$ ($s_i \in \{$„<code>L</code>”, „<code>R</code>”, „<code>D</code>”, „<code>U</code>”$\}$); $i$-to slovo označava $i$-tu naredbu poslanu robotu.</p>
<h3>Izlaz</h3>
<p>Najprije ispiši redak s cijelim brojem $k$, brojem mogućih položaja. Zatim ispiši $k$ redaka; svaki sadrži dva cijela broja $x$ i $y$ koji označavaju da se robot na kraju može nalaziti u $(x, y)$. Ako je $k \ge 2$, odgovore ispiši uzlazno po $x$, a u slučaju jednakih $x$ uzlazno po $y$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>2
RU</pre>
<p>Izlaz 1:</p>
<pre>4
0 0
0 1
1 0
1 1</pre>
<p>Ulaz 2:</p>
<pre>4
LRUD</pre>
<p>Izlaz 2:</p>
<pre>4
0 -1
0 0
1 -1
1 0</pre>
''',
    'hints': [
        r'''
<p>Karata polja ima beskonačno mnogo, ali robot od karte „vidi” jako malo. Koliko najviše polja može ispitati tijekom $n \le 20$ naredbi i što o svakom od njih sazna?</p>
''',
        r'''
<p>Umjesto da nagađaš kartu unaprijed, odlučuj tek u trenutku kad robot prvi put pokuša stupiti na neko polje: ili je slobodno ili je na njemu prepreka. Koliko različitih nizova takvih odluka postoji?</p>
''',
        r'''
<p>Pazi na dosljednost: ako robot drugi put pokuša stupiti na isto polje, odgovor mora biti jednak kao prvi put, a ishodište je sigurno slobodno. Zato za vrijeme pretrage pamti što se o kojem polju već zna – granaš se samo na poljima o kojima se još ništa ne zna.</p>
''',
    ],
    'tips': [
        r'''<strong>Odluku donesi tek kad zatreba.</strong> Kad je nepoznati dio ulaza golem (ovdje cijela karta), a postupak od njega „pročita” samo nekoliko podataka, ne nabrajaj sve moguće ulaze nego sve moguće <em>odgovore na upite</em> koje postupak postavi. Ista ideja stoji iza protivničkih (adversary) argumenata i pretrage s lijenim određivanjem nepoznanica.''',
        r'''<strong>Ograničenje $n \le 20$ gotovo uvijek znači $O(2^n)$.</strong> Tada je obično dovoljna najjednostavnija rekurzija s vraćanjem unatrag; važno je samo da se svako grananje obavi u $O(1)$ i da se stanje nakon povratka vrati na staro.''',
        r'''<strong>Dosljednost s ranijim odlukama.</strong> Kod pretrage po „skrivenim” podacima najčešća je greška grananje na nečemu što je već određeno. Drži pregledno stanje (ovdje: nepoznato / slobodno / prepreka) i granaj se isključivo na „nepoznatom”.''',
        r'''Negativne koordinate najjednostavnije se spremaju u obično polje s pomakom ($x + 20$, $y + 20$); prolazak po tom polju ujedno daje sortiran ispis bez posebnog sortiranja i uklanjanja duplikata.''',
    ],
    'solution': r'''
<p>Naredbe simuliramo redom. Pri obradi svake naredbe, ako ciljno polje još nije ispitano, nastaju dvije grane: na polju je prepreka ili je nema. Ako je polje već ispitano (ili je to ishodište), ishod naredbe je određen. Tako nastaje najviše $O(2^n)$ slučajeva i za svaki izračunamo završne koordinate; različite završne koordinate ispišemo sortirano.</p>
''',
    'detailed': r'''
<h3>1. Zašto ne možemo nabrajati karte</h3>
<p>Karta polja je nepoznata: na svakom polju cjelobrojne rešetke (osim ishodišta) može, ali ne mora biti prepreka. Traži se skup svih točaka u kojima robot može završiti za <em>barem jednu</em> kartu. Karata ima beskonačno mnogo, a i ako se ograničimo na polja do kojih robot uopće može doći (sva polja s $|x| + |y| \le n$, njih $2n^2 + 2n + 1 = 841$ za $n = 20$), broj karata je $2^{840}$. Karte dakle ne možemo isprobavati jednu po jednu.</p>
<h3>2. Što robot zapravo sazna o karti</h3>
<p>Robot kartu „čita” samo na jedan način: kad izvršava naredbu, pogleda <strong>jedno</strong> polje – ono na koje se pokušava pomaknuti (zovimo ga <em>ciljno polje</em>) – i sazna je li na njemu prepreka. Ako prepreke nema, pomakne se; ako je ima, ostane na mjestu. U $n$ naredbi robot tako postavi najviše $n$ „upita”, a o svim ostalim poljima karte ne zna ništa i ona ni na koji način ne utječu na njegovo kretanje.</p>
<p>Zato umjesto karata nabrajamo <em>nizove odgovora</em> na te upite. Svaki odgovor je jedan bit (slobodno / prepreka), pa nizova odgovora ima najviše $2^n \le 2^{20} = 1\,048\,576$, što je posve izvedivo.</p>
<h3>3. Koji su nizovi odgovora mogući</h3>
<p>Nije svaki niz od $n$ bitova moguć, jer se karta tijekom pokusa ne mijenja. Niz odgovora zovemo <strong>dosljednim</strong> ako vrijedi:</p>
<ul>
<li>za ishodište $(0,0)$ odgovor je uvijek „slobodno” (tako piše u zadatku);</li>
<li>ako se isto polje ispituje više puta, svaki put dobije se isti odgovor.</li>
</ul>
<p><strong>Tvrdnja.</strong> Robot može proći nekim nizom odgovora ako i samo ako je taj niz dosljedan.</p>
<p><em>Dokaz.</em> ($\Rightarrow$) Ako niz odgovora potječe od stvarne karte, odgovor za polje je svojstvo karte, pa je za isto polje uvijek isti, a u ishodištu prepreke nema. ($\Leftarrow$) Neka je niz dosljedan. Sagradimo kartu: prepreku stavimo točno na ona polja za koja je odgovor bio „prepreka”, a sva ostala polja ostavimo slobodna. Zbog dosljednosti nijedno polje nije istodobno označeno i slobodnim i preprekom, a ishodište nije prepreka, pa je karta ispravna. Indukcijom po broju naredbi vidimo da se robot na toj karti kreće upravo po zadanom nizu: prije $i$-te naredbe nalazi se na istom mjestu kao u našem nizu, ispituje isto ciljno polje i karta mu daje upravo odgovor iz niza, pa je i nakon $i$-te naredbe na istom mjestu. $\blacksquare$</p>
<p>Primijeti i ovo: svako polje na kojem je robot ikad stajao sigurno je slobodno. Na početku stoji u ishodištu, a na svako drugo polje stupio je tek nakon odgovora „slobodno”. Zato je i takvo polje „već ispitano” i za njega vrijedi drugi uvjet dosljednosti.</p>
<p>Iz tvrdnje slijedi: skup mogućih završnih položaja jednak je skupu završnih položaja po svim dosljednim nizovima odgovora.</p>
<h3>4. Pretraga s vraćanjem unatrag</h3>
<p>Dosljedne nizove nabrajamo rekurzivno, naredbu po naredbu. Uz trenutni položaj robota za svako polje pamtimo jedno od tri stanja: <em>nepoznato</em>, <em>slobodno</em>, <em>prepreka</em>. Na početku je ishodište slobodno, a sve ostalo nepoznato. Funkcija <code>pretrazi(i, x, y)</code> obrađuje naredbe od $i$-te nadalje ako je robot na $(x, y)$:</p>
<ul>
<li>Ako je $i = n$, sve su naredbe izvršene: $(x, y)$ je mogući završni položaj i zabilježimo ga.</li>
<li>Inače izračunamo ciljno polje $(x', y')$ naredbe $s_i$ i pogledamo njegovo stanje:
<ul>
<li><em>slobodno</em> – robot se pomiče, pozivamo <code>pretrazi(i+1, x', y')</code>;</li>
<li><em>prepreka</em> – robot ostaje, pozivamo <code>pretrazi(i+1, x, y)</code>;</li>
<li><em>nepoznato</em> – polje se ispituje prvi put, pa su moguća oba odgovora. Najprije ga označimo slobodnim i pozovemo <code>pretrazi(i+1, x', y')</code>, zatim ga označimo preprekom i pozovemo <code>pretrazi(i+1, x, y)</code>, i na kraju mu vratimo stanje <em>nepoznato</em>.</li>
</ul></li>
</ul>
<p>Posljednji korak (vraćanje stanja) je <em>vraćanje unatrag</em> (engl. <em>backtracking</em>): oznaka polja vrijedi samo unutar grane u kojoj je odluka donesena. Kad se rekurzija vrati na raniju naredbu i krene drugim putem, to polje u novoj grani možda uopće nije ispitano ili je ispitano s drugim odgovorom, pa stara oznaka ne smije ostati.</p>
<p><strong>Točnost.</strong> Svaki put od korijena do lista rekurzije je jedan niz odgovora. Grananje radimo samo na nepoznatim poljima, a na poznatima ponavljamo raniji odgovor, pa je svaki takav niz dosljedan. Obratno, svaki dosljedan niz pojavljuje se kao neki put: na nepoznatom polju isprobavamo oba odgovora, a na poznatom dosljedan niz ionako nema izbora. Po tvrdnji iz 3. odjeljka listovi rekurzije daju točno sve moguće završne položaje.</p>
<h3>5. Primjer</h3>
<p>Za $s = $ <code>LRUD</code> stablo pretrage izgleda ovako (S = slobodno, P = prepreka):</p>
<ul>
<li><code>L</code>: polje $(-1,0)$ je nepoznato.
<ul>
<li>S: robot je u $(-1,0)$. <code>R</code> cilja $(0,0)$, koje je poznato slobodno – nema grananja, robot je u $(0,0)$.</li>
<li>P: robot ostaje u $(0,0)$. <code>R</code> cilja nepoznato polje $(1,0)$: uz S robot je u $(1,0)$, uz P ostaje u $(0,0)$.</li>
</ul></li>
<li>Nakon <code>LR</code> robot je dakle u $(0,0)$ ili u $(1,0)$. <code>U</code> cilja nepoznato polje iznad robota: uz P robot ostaje gdje jest i <code>D</code> cilja nepoznato polje ispod, pa završava na polaznom polju ili jedno polje niže; uz S robot se popne, a <code>D</code> ga vraća na polje s kojeg je došao – ono je sigurno slobodno jer je robot na njemu stajao.</li>
</ul>
<p>Završni položaji su $(0,-1)$, $(0,0)$, $(1,-1)$, $(1,0)$, kao u drugom primjeru. Položaji $(0,1)$ i $(1,1)$ <em>nisu</em> mogući: da bi se robot popeo, polje ispod njega mora biti ono na kojem je upravo stajao, pa ga naredba <code>D</code> sigurno vraća. Rješenje koje bi se granalo na svakoj naredbi (bez pamćenja stanja polja) ovdje bi pogrešno ispisalo i te položaje.</p>
<h3>6. Detalji izvedbe i rubni slučajevi</h3>
<ul>
<li><strong>Koordinate.</strong> Nakon najviše $20$ pomaka vrijedi $|x|, |y| \le 20$, pa i ciljna polja imaju koordinate u $[-20, 20]$. Stanja držimo u polju $41 \times 41$ s pomakom $20$ (indeks $x + 20$, $y + 20$).</li>
<li><strong>Ishodište.</strong> Na početku ga označimo slobodnim. Bez toga bi se rješenje pri povratku u $(0,0)$ granalo i na „prepreku u ishodištu”, što zadatak zabranjuje.</li>
<li><strong>Ponovni udarac u istu prepreku.</strong> Za <code>RR</code>, ako je $(1,0)$ prepreka, druga naredba cilja isto polje i robot opet ostaje; mogući položaji su samo $(0,0)$, $(1,0)$ i $(2,0)$.</li>
<li><strong>Duplikati i poredak.</strong> Do istog položaja može se doći u više grana. Zato završne položaje ne ispisujemo odmah, nego ih bilježimo u logičkom polju $41 \times 41$; na kraju polje prođemo uzlazno po $x$ pa po $y$, čime dobivamo i broj $k$ i traženi poredak. Uvjet „ako je $k \ge 2$” u tekstu zadatka samo kaže da kod jednog položaja nema što sortirati; uvijek je $k \ge 1$.</li>
<li><strong>Dubina rekurzije</strong> je najviše $n \le 20$, pa nema opasnosti od prepunjenja stoga.</li>
</ul>
<h3>7. Složenost</h3>
<p>Svaki poziv funkcije radi $O(1)$ posla i poziva se najviše dvaput za sljedeću naredbu. Na dubini $i$ ima dakle najviše $2^i$ poziva, pa je ukupan broj poziva najviše</p>
$$1 + 2 + 4 + \dots + 2^n = 2^{n+1} - 1 \le 2\,097\,151.$$
<p>To je gruba gornja granica; stvarni je broj poziva znatno manji, jer se grananje događa samo na nepoznatim poljima. Na primjer, ako robot s istog mjesta dvaput zaredom udari u prepreku, ponovljena naredba u istom smjeru više ne donosi nikakvo grananje, a naredba suprotna prethodnom uspješnom pomaku uvijek cilja poznato slobodno polje. Za $s = $ <code>RURU…RU</code> ($n = 20$) pretraga ima samo $28\,656$ listova i $75\,001$ poziv. Vremenska složenost je $O(2^n)$, a memorijska $O(n^2)$ za polje stanja (i $O(n)$ za stog rekurzije). Program se izvršava u nekoliko milisekundi.</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($n \le 9$) protiv brute forcea koji isprobava sve karte prepreka u pravokutniku dohvatljivih polja (do $2^{25}$ karata) i svaku doslovno simulira; 3 velika testa s $n = 20$ (najviše 0.01 s uz ograničenje 1 s).''',
}
