# -*- coding: utf-8 -*-
"""2nd Universal Cup, Stage 5: Northern – A. Greedy Bipartite Matching"""

PROBLEM = {
    'letter': 'A',
    'title': 'Greedy Bipartite Matching',
    'title_hr': 'Pohlepno bipartitno sparivanje',
    'slug': 'A_greedy_bipartite_matching',
    'tl': '10 s',
    'ml': '1024 MiB',
    'statement': r'''
<p>Promatramo bipartitan težinski graf s $2n$ vrhova: $n$ u lijevom i $n$ u desnom dijelu. Vrhovi svakog dijela označeni su brojevima od $1$ do $n$. Sparivanje zovemo <em>pohlepnim</em> ako ima najveći mogući broj bridova težine $1$ među svim sparivanjima, najveći mogući broj bridova težine $2$ među svim sparivanjima koja maksimiziraju broj bridova težine $1$, i tako dalje.</p>
<p>Tvoj je zadatak odrediti veličinu (broj bridova) pohlepnog sparivanja u grafu koji dinamički raste.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalaze se dva nenegativna cijela broja $n$ i $q$ ($n \le 10^5$, $q \le 10^3$): broj vrhova u svakom dijelu i broj različitih težina bridova.</p>
<p>Zatim slijedi $q$ blokova. $i$-ti blok počinje nenegativnim cijelim brojem $m_i$: brojem bridova težine $i$. Svaki od sljedećih $m_i$ redaka sadrži dva cijela broja $x$ i $y$ ($1 \le x, y \le n$), koji dodaju brid između vrha $x$ lijevog dijela i vrha $y$ desnog dijela. Vrijedi $\sum_i m_i \le 2 \cdot 10^5$.</p>
<p>Između dva vrha može postojati više bridova.</p>
<h3>Izlaz</h3>
<p>Ispiši $q$ cijelih brojeva u jednom retku: odgovore na pitanje zadatka za težine najviše $1$, težine najviše $2$, …, težine najviše $q$.</p>
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>3 4
2
1 1
1 2
2
1 1
2 2
2
1 3
3 2
1
3 3</pre>
<p>Izlaz:</p>
<pre>1 2 2 3</pre>
''',
    'hints': [
        r'''
<p>Bridovi dolaze redom po težini, a lakši bridovi imaju apsolutnu prednost. Riješi prvo samo težinu $1$ (obično najveće sparivanje) i zapitaj se: što sve o konačnom pohlepnom sparivanju već sada znaš, bez obzira na to koji teži bridovi tek dolaze? Koje vrhove će ono <em>sigurno</em> spariti lakim bridovima?</p>
''',
        r'''
<p>Uz najveće sparivanje uvijek ide jednako velik <em>najmanji vršni pokrivač</em> (Kőnigov teorem). Svaki brid najvećeg sparivanja „troši” točno jedan vrh pokrivača. Što to govori o lakim bridovima kojima su oba kraja u pokrivaču? A o težim bridovima koji diraju neki vrh pokrivača?</p>
''',
        r'''
<p>Obriši lake bridove s oba kraja u pokrivaču i ne prihvaćaj teže bridove koji diraju pokrivač. Pokaži da u tako pročišćenom grafu vrijedi: veličina <em>običnog</em> najvećeg sparivanja jednaka je veličini pohlepnog. Zatim cijeli pročišćeni graf proglasi „lakim” i ponovi postupak za sljedeću težinu, nadograđujući staro sparivanje povećavajućim putovima.</p>
''',
    ],
    'tips': [
        r'''<strong>Vršni pokrivač kao „potvrda” sparivanja.</strong> Kad god zadatak traži da se zapamti <em>sve</em> što je bitno o najvećem sparivanju (a ne jedno konkretno sparivanje), sjeti se Kőnigova teorema: najmanji pokrivač $C$ kaže da svako najveće sparivanje pokriva sve vrhove iz $C$ i da svaki njegov brid ima točno jedan kraj u $C$.''',
        r'''<strong>Leksikografska optimizacija = sloj po sloj.</strong> Kriterij „prvo najviše ovoga, zatim najviše onoga…” rješava se tako da se nakon svakog sloja graf suzi na ono što je još spojivo s optimumom dosadašnjih slojeva, pa se na suženom grafu rješava običan (neleksikografski) problem.''',
        r'''<strong>Zamjena duž simetrične razlike.</strong> Tvrdnje oblika „postoji najveće sparivanje koje dodatno pokriva zadani skup vrhova” gotovo se uvijek dokazuju promatranjem simetrične razlike dvaju sparivanja: ona se raspada na putove i cikluse, pa se duž pojedinog puta sparivanje smije zamijeniti.''',
        r'''<strong>Sparivanje se ne računa ispočetka.</strong> Kad se graf mijenja tako da staro sparivanje ostaje valjano, dovoljno ga je dopuniti povećavajućim putovima; zadnja (neuspjela) pretraga usput daje i najmanji vršni pokrivač.''',
    ],
    'solution': r'''
<p>Tražimo pohlepno sparivanje u bipartitnom grafu: ono koje maksimizira broj bridova težine $1$, zatim broj bridova težine $2$ itd. Bridove dobivamo redom po rastućoj težini. Plan je riješiti zadatak najprije za bridove težine $1$, a zatim graf izmijeniti tako da rješavanje za teže bridove ništa ne pokvari.</p>
<p>Promotrimo vršni pokrivač (najmanji, veličine jednake najvećem sparivanju) na <em>lakim</em> bridovima (na početku su to bridovi težine $1$). Neka su $L_1$ i $R_1$ vrhovi pokrivača u lijevom, odnosno desnom dijelu, a $L_2$ i $R_2$ preostali vrhovi.</p>
<ul>
<li>Laki bridovi tipa $L_1$–$R_1$ nikad ne pripadaju odgovoru, pa ih brišemo.</li>
<li>Slično, teški bridovi (svi koji tek dolaze) mogu biti samo tipa $L_2$–$R_2$, pa ostale odbacujemo.</li>
<li>Svako najveće sparivanje dobivenog grafa može se pretvoriti u jednako veliko sparivanje s najvećim mogućim brojem lakih bridova.</li>
</ul>
<p>Zato je odgovor za trenutačnu težinu jednostavno veličina najvećeg sparivanja pročišćenog grafa. Postupak ponavljamo za svih $q$ težina: nakon dodavanja bridova nove težine cijeli pročišćeni graf postaje „laki” graf za sljedeći korak.</p>
<p>Za svaku težinu treba naći najveće sparivanje i obrisati neke bridove; brisanje i traženje pokrivača ukupno stoje $O(mq + nq)$. Naivna ocjena je $O(q \cdot \mathrm{Matching}(n, m) + nq)$, što izgleda previše, ali sparivanje ne treba računati ispočetka: staro sparivanje ostaje valjano, pa ga samo dopunjujemo. „Online” inačica sporog Kuhnova algoritma radi u $O(nm + nq)$ (u prvom članu više nema $q$), a optimizirani Kuhn može se shvatiti kao njezina ubrzana inačica (uz dodatnih $O(nq)$) i na natjecanju je bio dovoljan. Intuitivno je vrijeme rada $O(\mathrm{Matching}(n, m) + nq)$, ali to je teško dokazati. Tko želi sigurnu ocjenu, može upotrijebiti Dinicov (Hopcroft–Karpov) algoritam: lako se dokazuje $O(mq\sqrt{n})$, a teže $O(m\sqrt{qn})$.</p>
''',
    'detailed': r'''
<h3>1. Što se točno traži</h3>
<p><em>Sparivanje</em> je skup bridova u kojem nikoja dva nemaju zajednički vrh; vrh je <em>pokriven</em> (sparen) ako je kraj nekog brida sparivanja. Sparivanju $M$ koje koristi bridove težina $1,\dots,k$ pridružimo vektor $$v(M) = (c_1, c_2, \dots, c_k),$$ gdje je $c_i$ broj bridova težine $i$ u $M$. Sparivanje je <em>pohlepno za prefiks $k$</em> ako mu je vektor leksikografski najveći među svim sparivanjima bridova težine najviše $k$. Taj najveći vektor označimo s $g^{(k)}$; traženi $k$-ti odgovor je zbroj njegovih koordinata.</p>
<p>Oprez: pohlepno sparivanje ne mora biti najveće po broju bridova. Ako je srednji brid puta od tri brida težine $1$, a rubni težine $2$, pohlepno sparivanje ima jedan brid, iako postoji sparivanje s dva.</p>
<p><strong>Svojstvo prefiksa.</strong> Ako je $M$ pohlepno za prefiks $K$ i $k \le K$, onda su bridovi iz $M$ težine najviše $k$ pohlepno sparivanje za prefiks $k$. Zaista, kad bi neko sparivanje $M'$ bridova težine $\le k$ imalo leksikografski veći vektor na prvih $k$ koordinata, ono bi (kao sparivanje bridova težine $\le K$) bilo leksikografski veće i od $M$. Posebno, $g^{(k)}$ je početak vektora $g^{(K)}$.</p>

<h3>2. Alat: povećavajući putovi i Kőnigov teorem</h3>
<p>Neka je $M$ sparivanje. <em>Alternirajući put</em> je put čiji su bridovi naizmjence izvan $M$ i u $M$. <em>Povećavajući put</em> je alternirajući put koji počinje i završava u nesparenim vrhovima; ako duž njega zamijenimo bridove (oni izvan $M$ uđu, oni iz $M$ izađu), dobijemo sparivanje s jednim bridom više, a svi dotad spareni vrhovi ostaju spareni. Bergeov teorem kaže da je sparivanje najveće točno onda kad povećavajući put ne postoji.</p>
<p><em>Vršni pokrivač</em> je skup vrhova koji sadrži barem jedan kraj svakog brida. Svaki pokrivač ima barem onoliko vrhova koliko bilo koje sparivanje ima bridova (različiti bridovi sparivanja trebaju različite vrhove). <strong>Kőnigov teorem</strong>: u bipartitnom grafu postoji pokrivač velik točno koliko i najveće sparivanje. Konstrukcija nam treba i u kodu, pa je navodimo s dokazom.</p>
<p>Neka je $M$ najveće sparivanje, a $Z$ skup svih vrhova dosezivih alternirajućim putovima iz <em>nesparenih lijevih</em> vrhova (iz lijevog vrha idemo bilo kojim bridom, iz desnog samo njegovim bridom sparivanja). Tvrdimo da je $$C = (L \setminus Z) \cup (R \cap Z)$$ pokrivač veličine $|M|$, gdje su $L$ i $R$ lijevi i desni dio.</p>
<ul>
<li><em>$C$ je pokrivač.</em> Kad bi brid $x$–$y$ imao $x \in Z$ i $y \notin Z$: ako brid nije u $M$, iz $x$ bismo njime došli u $y$; ako jest u $M$, onda $x$ nije nesparen, pa je u $Z$ mogao ući samo iz $y$. U oba slučaja $y \in Z$, kontradikcija.</li>
<li><em>$|C| \le |M|$.</em> Svaki vrh iz $L \setminus Z$ je sparen (nespareni lijevi su u $Z$). Svaki vrh iz $R \cap Z$ je sparen (inače bismo imali povećavajući put), a njegov par je također u $Z$. Dakle svaki vrh iz $C$ leži na bridu iz $M$ i nijedan brid iz $M$ nema oba kraja u $C$.</li>
</ul>
<p>Budući da je $|C| \ge |M|$ za svaki pokrivač, vrijedi $|C| = |M|$.</p>

<h3>3. Što pokrivač govori o svim najvećim sparivanjima</h3>
<p>Neka je $C$ pokrivač grafa $H$ veličine $\nu(H)$ (tako označavamo veličinu najvećeg sparivanja) i neka je $N$ <em>bilo koje</em> najveće sparivanje. Svaki od $|C|$ bridova iz $N$ ima barem jedan kraj u $C$, a ti su krajevi različiti; kako ih je točno $|C|$, vrijedi:</p>
<ul>
<li>svaki brid iz $N$ ima <strong>točno jedan</strong> kraj u $C$,</li>
<li>$N$ pokriva <strong>sve</strong> vrhove iz $C$.</li>
</ul>
<p>To je cijela ideja rješenja za težinu $1$. Pohlepno sparivanje za bilo koji prefiks sadrži najveće sparivanje lakih bridova (svojstvo prefiksa), pa: (a) laki brid s oba kraja u $C$ nikad nije u njemu – smijemo ga obrisati; (b) svi vrhovi iz $C$ zauzeti su lakim bridovima, pa teži brid koji dira $C$ nikad nije u njemu – smijemo ga odbaciti čim stigne.</p>

<h3>4. Algoritam</h3>
<p>Održavamo graf $H$ (na početku prazan), skup <em>zabranjenih</em> vrhova $U$ (na početku prazan) i najveće sparivanje $N$ grafa $H$. Za $k = 1, 2, \dots, q$:</p>
<ol>
<li>Svaki brid težine $k$ dodamo u $H$ samo ako mu <strong>nijedan</strong> kraj nije zabranjen.</li>
<li>Sparivanje $N$ dopunimo povećavajućim putovima do najvećeg sparivanja grafa $H$. <strong>Ispišemo $|N|$.</strong></li>
<li>Odredimo najmanji vršni pokrivač $C_k$ grafa $H$ (konstrukcijom iz 2. odjeljka).</li>
<li>Sve vrhove iz $C_k$ dodamo u $U$ i iz $H$ obrišemo bridove kojima su oba kraja u $C_k$.</li>
</ol>
<p>Graf $H$ nakon 2. koraka $k$-te iteracije zovemo $H_k$. Uoči da je zabrana <strong>trajna</strong>: brid težine $w$ mora izbjeći sve pokrivače $C_1, \dots, C_{w-1}$, ne samo zadnji. To je nužno. Primjer: bridovi (lijevi–desni) $1$–$1$ težine $1$, $2$–$1$ težine $2$ i $1$–$2$ težine $3$. Nakon prve težine pokrivač je $\{\text{lijevi } 1\}$, a nakon druge (graf $\{1\text{–}1,\ 2\text{–}1\}$) pokrivač je $\{\text{desni } 1\}$. Kad bismo gledali samo zadnji pokrivač, prihvatili bismo brid $1$–$2$ i dobili sparivanje veličine $2$, a pohlepno sparivanje je samo $\{1\text{–}1\}$: lijevi vrh $1$ zauvijek je zauzet bridom težine $1$.</p>

<h3>5. Dokaz ispravnosti</h3>
<p>Indukcijom po $k$ dokazujemo dvije tvrdnje:</p>
<ul>
<li><strong>(A$_k$)</strong> Za svako $K \ge k$ i svako sparivanje $M$ pohlepno za prefiks $K$, svi bridovi iz $M$ težine $\le k$ nalaze se u $H_k$.</li>
<li><strong>(B$_k$)</strong> Veličina pohlepnog sparivanja za prefiks $k$ jednaka je $\nu(H_k)$.</li>
</ul>
<p>Iz (B$_k$) slijedi da algoritam ispisuje točan odgovor.</p>
<p><strong>Pomoćna tvrdnja.</strong> Neka vrijede (A$_j$) i (B$_j$) i neka je $M$ pohlepno za prefiks $K \ge j$. Bridovi iz $M$ težine $\le j$ čine pohlepno sparivanje za prefiks $j$ (svojstvo prefiksa); ono leži u $H_j$ po (A$_j$) i ima $\nu(H_j) = |C_j|$ bridova po (B$_j$), dakle je najveće sparivanje grafa $H_j$. Po 3. odjeljku: svaki brid iz $M$ težine $\le j$ ima točno jedan kraj u $C_j$, svi vrhovi iz $C_j$ pokriveni su takvim bridovima, pa bridovi iz $M$ težine $> j$ ne diraju $C_j$.</p>
<p><strong>Dokaz (A$_k$).</strong> Pretpostavimo tvrdnje za sve $j &lt; k$. Brid težine $w \le k$ nalazi se u $H_k$ točno ako ne dira nijedan $C_j$ za $j &lt; w$ (inače ne bi bio dodan) i nema oba kraja ni u jednom $C_j$ za $w \le j &lt; k$ (inače bi bio obrisan). Po pomoćnoj tvrdnji bridovi pohlepnog sparivanja $M$ zadovoljavaju oba uvjeta. $\blacksquare$</p>
<p><strong>Dokaz (B$_k$).</strong> Pohlepno sparivanje za prefiks $k$ leži u $H_k$ po (A$_k$), pa mu je veličina najviše $\nu(H_k)$. Treba još pokazati da u $H_k$ postoji najveće sparivanje koje je pohlepno.</p>
<p>Neka je $U = C_1 \cup \dots \cup C_{k-1}$ i neka je $P$ neko pohlepno sparivanje za prefiks $k-1$. Po pomoćnoj tvrdnji $P$ pokriva sve vrhove iz $U$ i nijedan mu brid nije obrisan, pa je $P$ sparivanje u $H_k$. Neka je $N$ bilo koje najveće sparivanje grafa $H_k$. Promotrimo simetričnu razliku $N \oplus P$ (bridovi koji su u točno jednom od ta dva sparivanja): svaki vrh ima u njoj stupanj najviše $2$, pa se ona raspada na putove i cikluse u kojima se bridovi iz $N$ i $P$ izmjenjuju.</p>
<p>Neka je $u \in U$ vrh koji $N$ ne pokriva. Njega pokriva $P$, pa je $u$ kraj jednog puta te razlike koji počinje bridom iz $P$. Kad bi taj put i završavao bridom iz $P$, bio bi povećavajući put za $N$, što je nemoguće. Dakle završava bridom iz $N$ u vrhu $v$ koji $P$ ne pokriva; zato $v \notin U$. Zamijenimo li $N$ duž tog puta, dobijemo jednako veliko sparivanje koje pokriva $u$, prestaje pokrivati samo $v$, a ostale vrhove pokriva kao i prije. Putovi za različite $u$ su disjunktni, pa sve zamjene možemo provesti odjednom. Dobili smo najveće sparivanje $N^*$ grafa $H_k$ koje pokriva sve vrhove iz $U$. (To je precizna inačica rečenice iz službenog rješenja da se svako najveće sparivanje „može pretvoriti”.)</p>
<p>Prebrojimo sada bridove u $N^*$ težine $\le j$ za $j &lt; k$. Svaki brid iz $H_k$ težine $\le j$ ima točno jedan kraj u $C_j$ (barem jedan jer je $C_j$ pokrivač grafa $H_j$, a ne oba jer bi bio obrisan), a bridovi težine $> j$ ne diraju $C_j$. Kako $N^*$ pokriva sve vrhove iz $C_j$, ima točno $|C_j|$ bridova težine $\le j$, a to je po (B$_j$) upravo $$|C_j| = \nu(H_j) = g^{(k)}_1 + \dots + g^{(k)}_j.$$ Dakle prvih $k-1$ koordinata vektora $v(N^*)$ podudara se s $g^{(k)}$, a zadnja je $t = \nu(H_k) - |C_{k-1}|$. Zbog leksikografske maksimalnosti je $g^{(k)}_k \ge t$, a iz gornje ocjene $g^{(k)}_k \le t$. Zato je $N^*$ pohlepno i ima $\nu(H_k)$ bridova. $\blacksquare$</p>
<p>Baza indukcije ($k = 1$) je isti dokaz s praznim $U$: $H_1$ su svi bridovi težine $1$.</p>

<h3>6. Staro sparivanje ostaje valjano</h3>
<p>Sparivanje $N$ s kraja 2. koraka je najveće u $H_k$, pa po 3. odjeljku nijedan njegov brid nema oba kraja u $C_k$: brisanje u 4. koraku ne dira $N$. Novi bridovi mogu samo povećati najveće sparivanje, pa u sljedećoj iteraciji $N$ samo dopunjujemo povećavajućim putovima. Ukupan broj uspješnih povećanja u cijelom programu je zato najviše $n$.</p>

<h3>7. Implementacija</h3>
<p>Za dopunjavanje koristimo „brzi Kuhn” iz službenog rješenja, organiziran u faze po uzoru na Hopcroft–Karpov (Dinicov) algoritam, i krećemo od postojećeg sparivanja. Jedna <em>faza</em>:</p>
<ol>
<li><strong>BFS</strong> iz svih nesparenih lijevih vrhova po alternirajućim putovima; lijevim vrhovima dodijeli sloj (udaljenost), a desne označi kao viđene.</li>
<li>Ako nespareni desni vrh nije viđen, sparivanje je najveće i faza završava bez promjene.</li>
<li>Inače iz svakog nesparenog lijevog vrha <strong>DFS</strong>-om tražimo put koji u svakom koraku prelazi u sljedeći sloj i završava u bilo kojem nesparenom desnom vrhu; svaki nađeni put odmah preokrenemo. Za svaki vrh pamtimo pokazivač na sljedeći neispitani brid, a vrh iz kojeg DFS nije uspio u toj fazi više ne posjećujemo, pa jedna faza stoji $O(n + m)$.</li>
</ol>
<p>Ako BFS vidi nespareni desni vrh, najkraći povećavajući put ide redom kroz slojeve, pa DFS u toj fazi nađe barem jedan put – svaka uspješna faza poveća sparivanje. Putovi nađeni u istoj fazi međusobno si ne smetaju: preokretanje puta mijenja parove samo vrhovima na tom putu, a slojevi služe isključivo tome da se pretraga ne vrti u krug.</p>
<p>DFS je napisan bez rekurzije (dva stoga: lijevi vrhovi na putu i desni vrhovi između njih), jer put može imati i $10^5$ vrhova.</p>
<p>Zadnji BFS svake iteracije nije našao povećavajući put, pa je obišao upravo skup $Z$ iz 2. odjeljka. Pokrivač zato čitamo bez dodatnog posla: lijevi vrh je u $C_k$ ako <em>nema</em> sloj, a desni ako je <em>viđen</em>. Za svaki lijevi vrh iz $C_k$ prođemo njegov popis susjeda i izbacimo viđene desne vrhove – to su točno bridovi s oba kraja u $C_k$. Zabrane pamtimo u dva polja (lijevi i desni vrhovi) koja se nikad ne brišu.</p>
<p>Ako iteracija ne doda nijedan brid, graf je isti kao nakon prethodnog brisanja i staro sparivanje je u njemu najveće, pa samo ponovimo prethodni odgovor.</p>

<h3>8. Primjer iz zadatka</h3>
<ul>
<li><strong>Težina 1</strong>: bridovi $1$–$1$, $1$–$2$. Sparivanje $\{1\text{–}1\}$, odgovor $1$. Nespareni lijevi vrhovi $2$ i $3$ nemaju bridova, pa je $Z = \{\text{lijevi } 2, 3\}$ i $C_1 = \{\text{lijevi } 1\}$. Ništa se ne briše.</li>
<li><strong>Težina 2</strong>: brid $1$–$1$ odbacujemo (lijevi $1$ je zabranjen), $2$–$2$ dodajemo. Sparivanje $\{1\text{–}1,\ 2\text{–}2\}$, odgovor $2$. $C_2 = \{\text{lijevi } 1, 2\}$.</li>
<li><strong>Težina 3</strong>: $1$–$3$ odbacujemo, $3$–$2$ dodajemo. Lijevi $3$ vidi samo desni $2$, čiji par (lijevi $2$) nema drugog susjeda: nema povećavajućeg puta, odgovor ostaje $2$. Sada je $Z = \{\text{lijevi } 2, 3;\ \text{desni } 2\}$, pa $C_3 = \{\text{lijevi } 1,\ \text{desni } 2\}$; brišemo brid $1$–$2$ i zabranjujemo desni $2$.</li>
<li><strong>Težina 4</strong>: $3$–$3$ dodajemo (ni lijevi $3$ ni desni $3$ nisu zabranjeni) i sparivanje raste na $3$.</li>
</ul>
<p>Ispis je <code>1 2 2 3</code>.</p>

<h3>9. Složenost i rubni slučajevi</h3>
<p>Neka je $m = \sum_i m_i$. Svaka iteracija ima barem jedan BFS te prolaz za pokrivač i brisanje: $O(q(n + m))$ ukupno, tj. oko $3 \cdot 10^8$ jednostavnih operacija u najgorem slučaju. Svaka uspješna faza sparivanja stoji $O(n + m)$ i poveća sparivanje barem za jedan, a sparivanje se nikad ne smanjuje, pa je uspješnih faza ukupno najviše $n$. Dokaziva ocjena za naš kod je zato $O((n + q)(n + m))$ – to je ocjena „online” Kuhna iz službenog rješenja. Kao i autori, oslanjamo se na to da je faza u praksi vrlo malo: na našim najvećim testovima otprilike jedna uspješna po težini (oko $2000$ BFS-ova ukupno). Tko želi strogu ocjenu, u DFS-u dopušta samo najkraće putove (pravi Hopcroft–Karp): tada jedna iteracija ima $O(\sqrt{n})$ faza, ukupno $O(q\sqrt{n}\,(n+m))$, a službeno rješenje navodi i bolju, teže dokazivu ocjenu $O(m\sqrt{qn})$. Memorija je $O(n + m)$.</p>
<p>Rubni slučajevi: $m_i = 0$ (odgovor se ponavlja), $q = 0$ (ispisujemo prazan redak), $n = 0$, višestruki bridovi (ne smetaju – samo se ponavljaju u popisu susjeda) i bridovi koji diraju zabranjeni vrh (pročitaju se i odbace).</p>
''',
    'verified': r'''uzorak 1/1; 2000 slučajnih malih testova ($n \le 6$, $q \le 5$, do 16 bridova, s višestrukim bridovima i praznim blokovima) protiv brute forcea koji za svaki prefiks isprobava sva sparivanja i uzima leksikografski najveći vektor; 8 velikih testova s $n = 10^5$, $q = 10^3$, $\sum m_i = 2 \cdot 10^5$ (slučajni, put, jedan veliki blok, rijetki lokalni bridovi): najsporiji 4,1 s uz ograničenje od 10 s.''',
}
