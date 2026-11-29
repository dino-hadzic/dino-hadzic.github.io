# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 5: Northern – zadatak H (Shared Memory Switch)."""

PROBLEM = {
    'letter': 'H',
    'title': 'Shared Memory Switch',
    'title_hr': 'Sklopka s dijeljenom memorijom',
    'slug': 'H_shared_memory_switch',
    'tl': '2 s',
    'ml': '1024 MiB',
    'statement': r'''
<p>Tvoj je zadatak izgraditi optimalan algoritam za sklopku s dijeljenom memorijom (engl. <em>shared memory switch</em>).</p>
<p>Sklopka s dijeljenom memorijom jedna je od najjednostavnijih netrivijalnih arhitektura međuspremnika koje se proučavaju u području mrežnih algoritama. U ovom zadatku promatramo sklopku s dijeljenom memorijom s više izlaznih redova i jednolikim (jednakim) paketima. Svaki dolazni paket u ovom modelu namijenjen je jednom od nekoliko izlaznih redova, a svi redovi dijele zajednički spremnik konačne veličine $B$. Na kraju svake sekunde svaki neprazan red pošalje po jedan paket. Kad se spremnik prepuni, tvoj algoritam mora odlučiti koji će paket odbaciti. Cilj je osmisliti algoritam koji postiže najveću propusnost (ekvivalentno, odbacuje što je moguće manje paketa).</p>
<p>Zadano je $n$ upita sljedećeg oblika:</p>
<ul>
<li>$-1$: prolazi jedna sekunda.</li>
<li>$k$ ($1 \le k \le n$): u $k$-ti red stiže paket.</li>
</ul>
<p>Možeš pretpostaviti da će i svi paketi koji ostanu u spremniku nakon svih upita biti poslani ili, ekvivalentno, da nakon upita iz ulaza slijedi beskonačno mnogo upita $-1$.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalaze se dva nenegativna cijela broja $n$ i $B$ ($n, B \le 2 \cdot 10^5$): broj upita i količina memorije dostupna sklopki.</p>
<p>U drugom retku nalazi se $n$ upita u gore opisanom obliku.</p>
<h3>Izlaz</h3>
<p>U prvi redak ispiši jedan cijeli broj: broj poslanih paketa.</p>
<p>U drugi redak ispiši redne brojeve upita (brojeći od $1$) u kojima su stigli paketi koji su poslani. Te brojeve možeš ispisati bilo kojim redoslijedom.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>14 5
1 1 1 2 2 2 -1 1 -1 1 -1 1 -1 1</pre>
<p>Izlaz 1:</p>
<pre>9
3 6 8 5 10 4 12 14 2</pre>
<p>Ulaz 2:</p>
<pre>14 4
1 1 1 2 2 2 -1 1 -1 1 -1 1 -1 1</pre>
<p>Izlaz 2:</p>
<pre>8
3 6 8 5 10 4 12 14</pre>
''',
    'hints': [
        r'''
<p>Paketi su jednaki, pa je sklopki svejedno <em>koji</em> paket iz reda šalje – bitne su samo duljine redova. To znači da redoslijed slanja unutar reda smiješ odabrati kako ti odgovara za razmišljanje. Što ako svaki red uvijek šalje paket koji je stigao <strong>zadnji</strong>? Možeš li tada za svaki paket unaprijed reći u kojoj će sekundi otići, neovisno o tome što se odbacuje?</p>
''',
        r'''
<p>Pusti najprije sklopku s beskonačnim spremnikom (ništa se ne odbacuje) i takvim slanjem „zadnji stigao, prvi otišao”. Svaki paket $p$ dobije sekundu slanja $e_p$ i u memoriji boravi od dolaska do $e_p$. Problem je sada: odaberi što više takvih <em>vremenskih intervala</em> tako da ih se u svakom trenutku preklapa najviše $B$. Prepoznaješ li taj klasični zadatak?</p>
''',
        r'''
<p>Pohlepno: prolazi upite redom i primaj svaki paket. Kad ih u spremniku bude $B+1$, izbaci onaj koji bi otišao <strong>najkasnije</strong> (najveći $e_p$) – on će memoriju zauzimati dulje od svih ostalih, a vrijedi jednako. Kojom strukturom podataka brzo nalaziš paket s najvećim $e_p$ i kako bez simulacije redova znaš koliko paketa odlazi u pojedinoj sekundi?</p>
''',
    ],
    'tips': [
        r'''<strong>Jednaki objekti – slobodan izbor oznaka.</strong> Kad su objekti nerazlučivi (jednaki paketi, jednake kuglice), smiješ sam odabrati tko je „prvi na redu”. Dobar izbor (ovdje LIFO umjesto prirodnog FIFO) može učiniti da sudbina svakog objekta više ne ovisi o tvojim odlukama, pa se problem pretvori u statički.''',
        r'''<strong>Najviše $B$ intervala istovremeno.</strong> Najveći podskup intervala u kojem se u svakom trenutku preklapa najviše $B$ njih dobiva se pohlepno: obrađuj po početku i, kad ih je $B+1$ aktivnih, izbaci onaj s najkasnijim krajem. Dokaz je zamjena (engl. <em>exchange argument</em>) – isto kao kod raspoređivanja predavanja u $B$ dvorana.''',
        r'''<strong>Prvo riješi verziju bez ograničenja.</strong> Simulacija s beskonačnim resursom često daje brojeve (ovdje trenutke slanja) koji služe kao prioriteti u pravoj, ograničenoj verziji.''',
        r'''Kad se iz gomile vadi samo najveći element, a „zastarjeli” elementi su uvijek manji od svih živih, ne treba ih ni brisati – lijeno brisanje dolazi besplatno. Uvijek provjeri može li zastarjeli element uopće doći na vrh.''',
    ],
    'solution': r'''
<p>Treba konstruirati optimalan algoritam za sklopku s dijeljenom memorijom.</p>
<p>Najprije pokrenemo algoritam s beskonačnim $B$ i za svaki paket izračunamo trenutak u kojem je poslan. (Kao u radu na koji se autori pozivaju, pritom red šalje pakete u redoslijedu LIFO – najprije onaj koji je stigao zadnji; paketi su jednaki pa to ne mijenja duljine redova. Upravo tim redoslijedom ispisani su i službeni primjeri.)</p>
<p>Zatim simulaciju pokrenemo drugi put, sa stvarnim $B$, i svaki put kad moramo izbaciti paket, biramo paket s najkasnijim trenutkom slanja. To je uvijek paket na kraju nekog reda (onaj koji će iz svog reda otići zadnji), pa kandidate možemo držati u gomili (engl. <em>heap</em>). Složenost je $O(n \log n)$.</p>
<p>Taj se algoritam zove <strong>LateQD</strong>. Dokaz njegove optimalnosti razmjerno je dug (ali ne nužno pretežak) i detaljno je zapisan u radu <a href="https://arxiv.org/abs/1907.04399"><em>New Competitiveness Bounds for the Shared Memory Switch</em></a>.</p>
<p>Taj je algoritam omogućio dobivanje novih donjih ograda kompetitivnosti <em>online</em> pravila LQD (<em>Longest Queue Drop</em>), koje pri svakom izbacivanju bira najdulji red.</p>
''',
    'detailed': r'''
<h3>1. Što zapravo biramo</h3>
<p>Za razliku od stvarne sklopke, mi cijeli niz upita znamo unaprijed (algoritam je <em>offline</em>, „vidovit”). Tražimo najveći skup paketa koji se može poslati.</p>
<p>Paketi su jednaki, pa je stanje sklopke opisano samo <em>duljinama</em> redova. Dvije jednostavne posljedice:</p>
<ul>
<li>Paket koji ćemo ionako izbaciti možemo odbiti odmah pri dolasku – time je spremnik u svakom trenutku samo prazniji. Zato je rješenje jednostavno skup $S$ <em>primljenih</em> paketa, i svi primljeni budu poslani.</li>
<li>Skup $S$ je <strong>izvediv</strong> ako, kad primamo samo pakete iz $S$, ukupan broj paketa u spremniku nikad ne prijeđe $B$. Broj paketa raste samo pri dolasku, pa je dovoljno provjeravati stanje neposredno nakon svakog dolaska.</li>
</ul>
<p>Tražimo izvediv $S$ s najviše elemenata. Teškoća je u tome što odluka „primiti ili ne” utječe na to kada će otići <em>ostali</em> paketi istog reda: ako odbijemo paket ispred, oni iza njega odlaze sekundu ranije. Sljedeći korak uklanja tu ovisnost.</p>

<h3>2. Trik: red šalje paket koji je stigao zadnji (LIFO)</h3>
<p>Budući da su paketi jednaki, smijemo sami odabrati koji paket red šalje. Dogovorimo se da svaki red radi kao <strong>stog</strong>: novi paket dolazi na vrh, a na kraju sekunde šalje se paket s vrha (LIFO, engl. <em>last in, first out</em>). Duljine redova time se ne mijenjaju, samo oznake.</p>
<p>Sekunde brojimo $1, 2, 3, \dots$; $s$-ti upit $-1$ je kraj sekunde $s$, a nakon ulaza sekunde teku dalje. Pokrenimo sklopku s <strong>beskonačnim spremnikom</strong> (ništa se ne odbacuje) i LIFO slanjem. Za svaki paket $p$ zabilježimo:</p>
<ul>
<li>$b_p$ – broj sekundi proteklih do njegova dolaska (paket stiže „tijekom sekunde $b_p+1$”),</li>
<li>$e_p$ – sekundu na čijem je kraju poslan; uvijek je $e_p \ge b_p + 1$.</li>
</ul>
<p>Paket $p$ u toj simulaciji zauzima memoriju od svog dolaska do kraja sekunde $e_p$. Taj vremenski raspon zovemo <strong>interval paketa</strong> $p$. Kako nakon ulaza slijedi beskonačno mnogo sekundi, svaki $e_p$ je konačan (najviše broj sekundi u ulazu plus broj paketa).</p>
<p><strong>Primjer 1.</strong> Paketi stižu u upitima $1,2,3$ (red 1) i $4,5,6$ (red 2). Na kraju sekunde $1$ s vrhova odlaze paketi $3$ i $6$. Zatim stiže paket $8$ u red 1; u sekundi $2$ odlaze $8$ i $5$. U sekundi $3$ odlaze $10$ i $4$, u sekundi $4$ paket $12$, u sekundi $5$ paket $14$, a nakon ulaza u sekundi $6$ paket $2$ i u sekundi $7$ paket $1$. Dakle $e_1 = 7$, $e_2 = 6$, $e_3 = e_6 = 1$, $e_5 = e_8 = 2$, $e_4 = e_{10} = 3$, $e_{12} = 4$, $e_{14} = 5$. Primijeti da je službeni izlaz ispisan upravo tim redoslijedom slanja.</p>

<h3>3. Svođenje na odabir intervala</h3>
<p>Za skup paketa $S$ i trenutak $t$ neka je <strong>opterećenje</strong> broj paketa iz $S$ čiji interval sadrži $t$ (stigli su, a sekunda $e_p$ još nije završila). Kažemo da je $S$ <em>intervalno izvediv</em> ako opterećenje nikad ne prelazi $B$. Tvrdimo da je najveći izvediv skup jednako velik kao najveći intervalno izvediv skup, i da se jedan pretvara u drugi. To su dvije leme.</p>
<p><strong>Lema 1 (intervalno izvediv $\Rightarrow$ izvediv).</strong> Neka je $S$ bilo koji skup paketa. Ako stvarna sklopka prima točno pakete iz $S$, onda je u svakom trenutku duljina svakog reda najviše jednaka broju paketa iz $S$ tog reda čiji interval sadrži taj trenutak.</p>
<p><em>Dokaz.</em> Promatrajmo jedan red; neka je $r$ njegova stvarna duljina, a $v$ broj njegovih paketa iz $S$ čiji je interval u tijeku. Indukcijom po događajima pokazujemo $r \le v$. Na početku $r = v = 0$. Dolazak paketa iz $S$ poveća oba broja za $1$, a dolazak paketa izvan $S$ ne mijenja nijedan. Na kraju sekunde $v$ se smanji najviše za $1$ (u beskonačnoj simulaciji red šalje jedan paket po sekundi), a $r$ se smanji za $1$ kad god je $r \gt 0$. Ako je $r = 0$, nejednakost ostaje jer je $v \ge 0$. Ako je $r \gt 0$, novi $r$ je $r - 1 \le v - 1 \le$ novi $v$. $\blacksquare$</p>
<p>Zbrajanjem po redovima: stvarna popunjenost spremnika $\le$ opterećenje. Dakle svaki intervalno izvediv skup je izvediv i smijemo ga ispisati.</p>
<p><strong>Lema 2 (izvediv $\Rightarrow$ postoji jednako velik intervalno izvediv).</strong> Neka neki algoritam pošalje $m$ paketa i nikad ne prepuni spremnik. Tada postoji intervalno izvediv skup od $m$ paketa.</p>
<p><em>Dokaz.</em> Neka je $\ell_k(t)$ duljina reda $k$ u tom algoritmu, a $L_k(t)$ duljina istog reda u beskonačnoj simulaciji. Očito je $\ell_k(t) \le L_k(t)$ (beskonačna sklopka prima sve). Preimenujmo pakete algoritma: proglasimo da se u redu $k$ u svakom trenutku nalazi <em>gornjih</em> $\ell_k(t)$ paketa stoga beskonačne simulacije. To je dosljedno sa svim događajima: kad algoritam primi paket, novi paket dolazi na vrh; kad ga odbije, novi ipak dolazi na vrh, a „ispada” najdonji od označenih (duljina ostaje ista); na kraju sekunde oba stoga šalju isti paket s vrha. Zato je svaki poslani paket $p$ poslan točno u sekundi $e_p$ i do tada je cijelo vrijeme od svog dolaska bio među označenima. Neka je $S$ skup tako poslanih paketa, $|S| = m$. U svakom trenutku svi paketi iz $S$ čiji je interval u tijeku leže u spremniku algoritma, pa je opterećenje skupa $S$ najviše popunjenost spremnika, dakle najviše $B$. $\blacksquare$</p>
<p>Zaključak: dovoljno je naći <strong>najveći skup intervala u kojem se u svakom trenutku preklapa najviše $B$ intervala</strong>. Intervali su sada fiksni – ne ovise o našim odlukama – i u tome je sva korist LIFO dogovora.</p>

<h3>4. Pohlepni algoritam LateQD</h3>
<p>Upite obrađujemo redom i održavamo skup $G$ zadržanih paketa:</p>
<ol>
<li>Kad stigne paket $p$, dodamo ga u $G$.</li>
<li>Ako sada u $G$ ima $B+1$ paketa čiji je interval u tijeku, iz $G$ izbacimo onaj među njima s <strong>najvećim $e$</strong> (ako ih je više, bilo koji). To može biti i upravo pristigli paket.</li>
</ol>
<p>Intuicija: svi paketi vrijede jednako, a onaj s najkasnijim krajem zauzimat će mjesto dulje od svih ostalih, pa je najmanja šteta odreći se njega. Ime LateQD dolazi od <em>Latest Queue Drop</em>. Budući da u stogu dublji paket odlazi kasnije, izbačeni paket uvijek je najstariji paket svog reda; zato službeno rješenje kaže da je to „zadnji element reda”.</p>
<p><strong>Primjer 1, $B = 5$.</strong> Nakon upita $1$–$5$ spremnik je pun. Stiže paket $6$, pa ih je šest; najveći $e$ ima paket $1$ ($e_1 = 7$) i njega izbacujemo. Dalje se spremnik više ne prepunjava: poslano je $9$ paketa, svi osim paketa $1$. <strong>Primjer 2, $B = 4$.</strong> Pri dolasku paketa $5$ izbacujemo paket $1$, a pri dolasku paketa $6$ paket $2$ ($e_2 = 6$); poslano je $8$ paketa.</p>

<h3>5. Dokaz optimalnosti</h3>
<p>Neka je $P_i$ skup prvih $i$ pristiglih paketa, a $G_i$ skup $G$ nakon obrade $i$-tog. Dva opažanja o $G$:</p>
<ul>
<li><em>$G$ je intervalno izvediv.</em> Opterećenje raste samo pri dolasku, a nakon svakog dolaska korak 2 vraća ga na najviše $B$ (prije dolaska bilo je najviše $B$, pa je dovoljno jedno izbacivanje). Kasnija izbacivanja starija opterećenja mogu samo smanjiti.</li>
<li><em>$G$ samo gubi stare pakete:</em> $G_i \cap P_j \subseteq G_j$ za $j \le i$.</li>
</ul>
<p><strong>Tvrdnja.</strong> Za svaki $i$ postoji najveći intervalno izvediv skup $O$ takav da je $O \cap P_i \subseteq G_i$ (pohlepni algoritam još nije izbacio ništa što $O$ treba).</p>
<p><em>Dokaz indukcijom po $i$.</em> Za $i = 0$ tvrdnja je trivijalna. Neka vrijedi za $i$ sa skupom $O$ i neka stiže paket $p$.</p>
<p><em>Nema izbacivanja.</em> Tada je $G_{i+1} = G_i \cup \{p\}$ i isti $O$ zadovoljava tvrdnju.</p>
<p><em>Izbačen je paket $r$.</em> Neka je $W$ skup onih $B+1$ paketa iz $G_i \cup \{p\}$ čiji je interval u tijeku; $r$ ima najveći $e$ u $W$. Ako $r \notin O$, opet isti $O$ zadovoljava tvrdnju. Neka je zato $r \in O$. Skup $O$ je intervalno izvediv, pa u ovom trenutku sadrži najviše $B$ paketa iz $W$; postoji dakle $w \in W$, $w \notin O$, i vrijedi $e_w \le e_r$. Definiramo</p>
$$O' = (O \setminus \{r\}) \cup \{w\}.$$
<p>Vrijedi $|O'| = |O|$. Pokažimo da je $O'$ intervalno izvediv:</p>
<ul>
<li><em>Trenuci od sada nadalje.</em> I $r$ i $w$ su sada u tijeku, a $w$ završava najkasnije kad i $r$. U svakom budućem trenutku u kojem je $w$ u tijeku, bio je i $r$, pa opterećenje skupa $O'$ nije veće od opterećenja skupa $O$, dakle najviše je $B$.</li>
<li><em>Raniji trenuci.</em> Neka je $t$ trenutak neposredno nakon dolaska $j$-tog paketa, $j \le i$. Paketi iz $O'$ koji su tada u tijeku pripadaju skupu $O' \cap P_j$. Kako je $O \cap P_i \subseteq G_i$ i $w \in G_i \cup \{p\}$, vrijedi $O' \cap P_j \subseteq G_i \cap P_j \subseteq G_j$. Skup $G_j$ je u trenutku $t$ imao opterećenje najviše $B$, pa ga ima i $O'$.</li>
</ul>
<p>Dakle $O'$ je također najveći intervalno izvediv skup, a $O' \cap P_{i+1} \subseteq (G_i \cup \{p\}) \setminus \{r\} = G_{i+1}$. $\blacksquare$</p>
<p>Na kraju (kad su obrađeni svi paketi) dobivamo najveći skup $O \subseteq G$. Kako je i $G$ intervalno izvediv, $|G| \le |O|$, dakle $G = O$: pohlepni skup je najveći. Po lemi 2 nijedan algoritam ne šalje više od $|G|$ paketa, a po lemi 1 skup $G$ je stvarno izvediv. Dokaz ujedno pokazuje da je kod jednakih $e$ svejedno koji paket izbacimo.</p>

<h3>6. Implementacija</h3>
<p><strong>Prvi prolaz (računanje $e_p$).</strong> Za svaki red držimo stog indeksa paketa i popis redova čiji stog nije prazan. Na upit $-1$ prođemo popisom, svakom redu skinemo vrh i zapišemo mu $e$ = tekuća sekunda; redove koji su se ispraznili maknemo s popisa. Svaki posjet reda pošalje jedan paket, pa je ukupan posao $O(n)$ – ne smijemo na svaki $-1$ prolaziti svih $n$ redova. Nakon ulaza preostale stogove praznimo od vrha: ako je proteklo $c$ sekundi, paketi redom od vrha dobivaju $e = c+1, c+2, \dots$</p>
<p><strong>Drugi prolaz (LateQD).</strong> Redove više ne trebamo simulirati. Po lemi 2 (preimenovanje) zadržani paket odlazi točno u sekundi $e_p$, pa je dovoljno pamtiti:</p>
<ul>
<li><code>uSpremniku</code> – broj zadržanih paketa čiji je interval u tijeku;</li>
<li><code>salje[s]</code> – koliko zadržanih paketa ima $e_p = s$; na upit $-1$ koji završava sekundu $s$ smanjimo <code>uSpremniku</code> za <code>salje[s]</code>;</li>
<li>najveću gomilu (<code>priority_queue</code>) parova $(e_p, p)$ zadržanih paketa.</li>
</ul>
<p>Pri dolasku paketa ubacimo ga u gomilu i povećamo brojače; ako je <code>uSpremniku</code> $\gt B$, skinemo vrh gomile, označimo taj paket izbačenim i smanjimo brojače. U gomili ostaju i paketi koji su već poslani, ali oni ne smetaju: poslani paketi imaju $e \le$ tekuća sekunda, a svi koji su još u spremniku $e \gt$ tekuća sekunda. Kad je spremnik prepunjen, u njemu je bar jedan paket, pa je vrh gomile sigurno paket iz spremnika. Na kraju ispišemo sve pakete koji nisu izbačeni.</p>

<h3>7. Rubni slučajevi</h3>
<ul>
<li>$B = 0$: svaki paket je odmah izbačen, odgovor je $0$ i prazan drugi redak.</li>
<li>$n = 0$ ili nema dolazaka: odgovor je $0$.</li>
<li>Paketi koji ostanu nakon zadnjeg upita također se broje (slijedi beskonačno mnogo sekundi), pa $e_p$ može biti veći od broja sekundi u ulazu; polje <code>salje</code> treba veličinu (broj sekundi) $+$ (broj paketa) $+ 1$.</li>
<li>Oznake redova idu do $n$, ali nepraznih redova ima najviše koliko i paketa.</li>
<li>Ispisani skup ne mora biti jednak skupu iz službenog izlaza – važno je da je izvediv i iste veličine (provjerava se checkerom). Za službene primjere naš se skup poklapa sa službenim.</li>
</ul>

<h3>8. Složenost</h3>
<p>Prvi prolaz je $O(n)$, drugi $O(n \log n)$ zbog gomile (svaki paket jednom uđe i najviše jednom izađe). Memorija je $O(n)$.</p>
''',
    'verified': r'''uzorci 2/2 (dobiveni skup jednak je službenom); 3000 slučajnih malih testova ($n \le 22$, do $16$ paketa, $B \le 6$, uključujući $n = 0$ i $B = 0$) protiv brute forcea koji isprobava sve podskupove paketa, uz checker koji provjerava veličinu i izvedivost ispisanog skupa; 6 velikih testova s $n = 2 \cdot 10^5$ (najviše $0.04$ s uz ograničenje $2$ s).''',
}
