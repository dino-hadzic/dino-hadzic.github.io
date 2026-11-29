# -*- coding: utf-8 -*-
PROBLEM = {
    'letter': 'C',
    'title': 'Many Many Cycles',
    'title_hr': 'Mnogo, mnogo ciklusa',
    'slug': 'C_many_many_cycles',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Promatramo neusmjereni graf $G$. Odredi najveći broj $d$ takav da su duljine svih jednostavnih ciklusa djeljive s $d$. Ako takav broj ne postoji, ispiši $0$.</p>
<h3>Ulaz</h3>
<p>U prvom su retku dva cijela broja $n$ i $m$: broj vrhova i broj bridova ($1 \le n \le 5000$, $0 \le m \le 10\,000$). U svakom od sljedećih $m$ redaka su tri cijela broja $a$, $b$ i $c$, koji znače da između vrhova $a$ i $b$ postoji dvosmjerni brid duljine $c$ ($1 \le a, b \le n$, $1 \le c \le 10^9$). Zajamčeno je da graf ne sadrži petlje ni višestruke bridove.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan cijeli broj: odgovor na zadatak.</p>
<h3>Primjeri</h3>
<p>Ulaz:</p>
<pre>4 4
1 2 1
2 3 1
3 4 1
4 1 1</pre>
<p>Izlaz:</p>
<pre>4</pre>
<p>Ulaz:</p>
<pre>4 5
1 2 1
1 3 2
1 4 1
2 3 1
3 4 1</pre>
<p>Izlaz:</p>
<pre>4</pre>
''',
    'hints': [
        r'''
<p>Traženi $d$ je najveći zajednički djelitelj duljina svih jednostavnih ciklusa (a $0$ ako ciklusa nema). Ciklusa može biti eksponencijalno mnogo, pa treba naći mali skup ciklusa čiji gcd već određuje odgovor. Izgradi razapinjuće stablo: koji su ciklusi „najjednostavniji” u odnosu na njega?</p>
''',
        r'''
<p>Svaki brid $e$ izvan stabla zatvara točno jedan <em>osnovni ciklus</em> (brid $e$ + put u stablu između njegovih krajeva). Jesu li osnovni ciklusi dovoljni? Pogledaj dva ciklusa duljine $4$ koji dijele jedan brid duljine $1$: treći ciklus ima duljinu $4 + 4 - 2\cdot 1 = 6$. Što se, dakle, osim duljina osnovnih ciklusa mora pojaviti u gcd-u?</p>
''',
        r'''
<p>Svaki je ciklus XOR (simetrična razlika) osnovnih ciklusa svojih bridova izvan stabla. Duljinu XOR-a izrazi formulom uključivanja–isključivanja: pojavljuju se duljine osnovnih ciklusa i <em>dvostruke</em> duljine presjeka putova u stablu. Presjek više putova u stablu uvijek je presjek neka dva od njih – zato je dovoljno pogledati sve cikluse s najviše dva brida izvan stabla, tj. sve parove bridova izvan stabla.</p>
''',
    ],
    'tips': [
        r'''<strong>Prostor ciklusa.</strong> Uz fiksno razapinjuće stablo svaki je ciklus XOR osnovnih ciklusa svojih bridova izvan stabla. Tvrdnje o „svim ciklusima” (parnost, gcd, XOR težina…) gotovo se uvijek svode na $m - n + 1$ osnovnih ciklusa i njihove međusobne presjeke.''',
        r'''<strong>Parnost kao polinom.</strong> Indikator „$c$ je neparan” jednak je $\frac{1-(1-2)^c}{2}=\sum_{j\ge 1}\binom{c}{j}(-2)^{j-1}$. Tako se duljina simetrične razlike skupova zapisuje preko duljina presjeka, a svi presjeci dvaju ili više skupova dolaze s parnim koeficijentom.''',
        r'''<strong>DFS stablo umjesto proizvoljnog.</strong> U DFS stablu neusmjerenog grafa svaki brid izvan stabla spaja vrh s njegovim pretkom, pa su svi putovi „okomiti”, a presjeci se računaju običnim oduzimanjem dubina – bez opće LCA strukture.''',
        r'''<strong>Gcd mnogo brojeva.</strong> Gcd se može promijeniti samo $O(\log)$ puta (svaki put se barem prepolovi), pa je dovoljno za svaki novi broj provjeriti <code>x % g != 0</code> i tek tada zvati Euklidov algoritam.''',
    ],
    'solution': r'''
<p>Treba naći gcd duljina svih ciklusa u grafu.</p>
<p>Zadatak ima dokazano determinističko rješenje (koje ovdje opisujemo), ali se može riješiti i raznim randomizacijama koje autori ne znaju ni dokazati ni srušiti.</p>
<p>Sam algoritam je jednostavan: izgradimo razapinjuće stablo i izračunamo gcd duljina svih ciklusa koji imaju <strong>najviše dva brida izvan stabla</strong>. To je odgovor.</p>
<p>Neka je $g$ broj koji algoritam nađe. On očito ne može biti „manji” od pravog odgovora (u ovom kontekstu $0$ igra ulogu beskonačnosti), pa treba dokazati samo da nije veći, tj. da $g$ dijeli duljinu svakog ciklusa.</p>
<p>Nazovimo ciklus <em>osnovnim</em> ako sadrži najviše jedan brid izvan stabla. Uvjet koji provjeravamo kaže da su duljine svih osnovnih ciklusa djeljive s $g$ te da je i dvostruka duljina presjeka svaka dva osnovna ciklusa djeljiva s $g$. Primijetimo da je presjek bilo kojeg broja osnovnih ciklusa zapravo presjek neka dva od njih.</p>
<p>Svaki se ciklus može prikazati kao XOR nekoliko osnovnih ciklusa, pa je njegova duljina cjelobrojna linearna kombinacija duljina tih ciklusa i dvostrukih duljina njihovih presjeka. Svi su pribrojnici djeljivi s $g$, pa $g$ dijeli i duljinu tog ciklusa.</p>
<p>Implementacija: u DFS stablu svaki brid izvan stabla spaja vrh s pretkom, pa se duljina presjeka dvaju putova računa u $O(1)$ iz težinskih dubina. Uz $k \le m - n + 1$ bridova izvan stabla ukupna je složenost $O(k\,(n + k))$.</p>
''',
    'detailed': r'''
<h3>1. Što se zapravo traži</h3>
<p><em>Jednostavan ciklus</em> je ciklus koji nijedan vrh ne posjećuje dvaput; njegova je duljina zbroj duljina bridova. Broj $d$ dijeli duljine svih ciklusa ako i samo ako dijeli njihov najveći zajednički djelitelj (gcd), pa je najveći takav $d$ upravo taj gcd. Ako graf nema nijedan ciklus (šuma), uvjet zadovoljava svaki $d$, najveći ne postoji i ispisujemo $0$ – što se lijepo slaže s dogovorom da je gcd praznog skupa $0$ i da je $\gcd(0, x) = x$.</p>
<p>Problem je što ciklusa može biti eksponencijalno mnogo. Cilj je naći malen skup brojeva čiji je gcd jednak gcd-u svih ciklusa.</p>

<h3>2. Razapinjuće stablo i osnovni ciklusi</h3>
<p>Odaberimo <em>razapinjuću šumu</em> $T$: u svakoj komponenti povezanosti stablo koje sadrži sve njezine vrhove (dalje radi kratkoće govorimo „stablo”). Bridove grafa koji nisu u $T$ zovemo <em>vanjski</em>; ima ih $k = m - n + (\text{broj komponenti})$.</p>
<p>Za vanjski brid $e = (u, v)$ neka je $P_e$ jedinstveni put u stablu od $u$ do $v$. Brid $e$ zajedno s $P_e$ čini <em>osnovni ciklus</em> $C_e$ duljine $$L_e = c(e) + |P_e|,$$ gdje $|X|$ označava zbroj duljina bridova skupa $X$. (Službeni editorial takve cikluse zove „simple”; mi kažemo „osnovni” da ih ne brkamo s jednostavnim ciklusima iz teksta zadatka.)</p>
<p>Sami osnovni ciklusi nisu dovoljni. Primjer: vrhovi $1,2,3,4$ u krugu s bridovima duljina $1,1,1,1$ te „dijagonala” $1$–$3$ duljine $2$ daju gcd $4$ (drugi primjer). No promijenimo li dijagonalu u duljinu $1$ i stranice u $1,2,1,2$ tako da dva „mala” ciklusa imaju duljinu $4$ i dijele brid duljine $1$, veliki ciklus ima duljinu $4 + 4 - 2 \cdot 1 = 6$ i odgovor je $2$, a ne $4$. Presjeci osnovnih ciklusa su bitni.</p>

<h3>3. Tvrdnja</h3>
<p>Neka je $g$ gcd sljedećih brojeva:</p>
<ul>
<li>$L_e$ za svaki vanjski brid $e$;</li>
<li>$2\,|P_e \cap P_f|$ za svaki par vanjskih bridova $e \ne f$ (presjek se gleda kao skup bridova; ako je prazan, broj je $0$ i ne utječe na gcd).</li>
</ul>
<p><strong>Tvrdnja.</strong> $g$ je odgovor. Uz to je $g$ jednak gcd-u duljina svih ciklusa s najviše dva vanjska brida, kako piše u službenom rješenju.</p>
<p>Dokaz ima dva smjera: pravi odgovor $d$ dijeli $g$ (odjeljak 4) i $g$ dijeli duljinu svakog ciklusa, pa $g$ dijeli $d$ (odjeljci 5–7).</p>

<h3>4. Ciklusi s dva vanjska brida: $d$ dijeli $g$</h3>
<p>Osnovni ciklusi su jednostavni ciklusi, pa $d \mid L_e$. Preostaje pokazati $d \mid 2|P_e \cap P_f|$ kad presjek nije prazan.</p>
<p><strong>Presjek dvaju putova u stablu je put.</strong> Ako dva puta u stablu imaju zajedničke vrhove $x$ i $y$, onda oba sadrže jedinstveni put u stablu od $x$ do $y$; zato je presjek povezan, a povezani dio puta opet je put. Neka je dakle $Q = P_e \cap P_f$ put od $a$ do $b$, $a \ne b$.</p>
<p><strong>$C_e \oplus C_f$ je jednostavan ciklus.</strong> Označimo krajeve $e = (u_1, u_2)$ i $f = (x_1, x_2)$ tako da $P_e$ ide $u_1 \to a \to b \to u_2$, a $P_f$ ide $x_1 \to a \to b \to x_2$. Promotrimo obilazak $$u_1 \xrightarrow{P_e} a \xrightarrow{P_f} x_1 \xrightarrow{f} x_2 \xrightarrow{P_f} b \xrightarrow{P_e} u_2 \xrightarrow{e} u_1 .$$ On koristi točno bridove $e$, $f$ i bridove putova $P_e$, $P_f$ izvan $Q$. Četiri dijela putova međusobno se ne sijeku u vrhovima (osim u zajedničkim krajevima $a$, odnosno $b$): kad bi npr. dijelovi $u_1 \to a$ i $x_1 \to a$ imali još jedan zajednički vrh $z$, oba bi sadržavala put od $z$ do $a$, pa bi $P_e$ i $P_f$ imali zajednički brid izvan $Q$; a kad bi dio $u_1 \to a$ dijelio vrh $z$ s dijelom $b \to x_2$, postojala bi dva različita puta u stablu od $z$ do $b$ (jedan kroz $a$, drugi ne). Dakle obilazak je jednostavan ciklus duljine $$L_e + L_f - 2|Q| .$$</p>
<p>Budući da $d$ dijeli $L_e$, $L_f$ i $L_e + L_f - 2|Q|$, dijeli i $2|Q|$. Time $d$ dijeli sve brojeve iz definicije $g$, pa $d \mid g$. Usput vidimo i drugu rečenicu tvrdnje: ciklus s točno dva vanjska brida $e, f$ nužno je $C_e \oplus C_f$ (vidi odjeljak 5), a to je ciklus samo kad je $Q$ neprazan; gcd brojeva $L_e$, $L_f$, $L_e + L_f - 2|Q|$ jednak je gcd-u brojeva $L_e$, $L_f$, $2|Q|$.</p>

<h3>5. Svaki ciklus je XOR osnovnih ciklusa</h3>
<p>Neka je $C$ bilo koji jednostavan ciklus i $e_1, \dots, e_r$ njegovi vanjski bridovi ($r \ge 1$ jer stablo nema ciklusa). Kraće pišemo $P_i = P_{e_i}$, $L_i = L_{e_i}$.</p>
<p><strong>Lema 1.</strong> Brid stabla $x$ pripada ciklusu $C$ ako i samo ako se nalazi na neparno mnogo putova $P_1, \dots, P_r$.</p>
<p><em>Dokaz.</em> Uklonimo $x$ iz stabla: njegova se komponenta raspada na dva dijela, $A$ i $B$. Ciklus se uvijek vraća na stranu s koje je krenuo, pa između $A$ i $B$ prelazi paran broj puta. Bridovi ciklusa koji spajaju $A$ i $B$ su: sam $x$ (ako je u $C$) i oni vanjski bridovi $e_i$ čiji su krajevi na različitim stranama – a to su točno oni za koje put $P_i$ prolazi bridom $x$. Dakle $[x \in C] + \#\{i : x \in P_i\}$ je paran broj. $\blacksquare$</p>
<p>Drugim riječima, $C = C_{e_1} \oplus \dots \oplus C_{e_r}$, gdje je $\oplus$ simetrična razlika skupova bridova (brid ostaje ako je u neparno mnogo skupova).</p>

<h3>6. Duljina XOR-a preko presjeka</h3>
<p>Za cijeli broj $c \ge 0$ vrijedi (binomni teorem za $(1-2)^c = (-1)^c$): $$[c \text{ neparan}] = \frac{1 - (1-2)^c}{2} = \sum_{j \ge 1} \binom{c}{j} (-2)^{j-1} .$$ Neka je $c(x)$ broj putova $P_i$ koji sadrže brid stabla $x$. Po lemi 1 je $$|C| = \sum_{i} c(e_i) + \sum_{x \in T} w(x) \sum_{j \ge 1} \binom{c(x)}{j} (-2)^{j-1},$$ gdje je $w(x)$ duljina brida $x$. Broj $\binom{c(x)}{j}$ broji $j$-člane skupove indeksa $S$ takve da $x$ leži na svim putovima iz $S$. Zamjenom redoslijeda zbrajanja (prvo po $S$, onda po bridovima u presjeku) dobivamo $$|C| = \sum_{i=1}^{r} L_i \; + \sum_{|S| \ge 2} (-2)^{|S|-1}\, \Bigl|\bigcap_{i \in S} P_i\Bigr| .$$ Članovi s $|S| = 1$ dali su $\sum |P_i|$, što smo s $\sum c(e_i)$ spojili u $\sum L_i$. Svaki preostali član je cjelobrojni višekratnik broja $2\,\bigl|\bigcap_{i \in S} P_i\bigr|$.</p>

<h3>7. Presjek više putova je presjek neka dva</h3>
<p><strong>Lema 2.</strong> Neka je $S$ skup od barem dva puta u stablu čiji je zajednički presjek $Q$ neprazan (ima barem jedan brid). Tada postoje dva puta $P_i, P_j$ iz $S$ s $P_i \cap P_j = Q$.</p>
<p><em>Dokaz.</em> $Q$ je put (isti argument kao u odjeljku 4) s krajevima $a$ i $b$. Svaki put iz $S$ sadrži $Q$, pa u vrhu $a$ ili završava ili se nastavlja jednim bridom izvan $Q$; isto u $b$. Reći ćemo da se dva puta <em>slažu</em> u $a$ ako se oba nastavljaju istim bridom. Presjek $P_i \cap P_j$ je put koji sadrži $Q$; veći je od $Q$ jedino ako se produljuje preko $a$ ili preko $b$, tj. ako se $P_i$ i $P_j$ slažu u $a$ ili u $b$. Treba dakle naći par koji se ne slaže ni u $a$ ni u $b$.</p>
<p>Ne mogu se svi putovi nastavljati iz $a$ istim bridom (taj bi brid bio u $Q$), pa postoje $i, j$ koji se ne slažu u $a$. Ako se ne slažu ni u $b$, gotovi smo. Inače se oba iz $b$ nastavljaju istim bridom $y$; postoji put $P_l$ koji se ne nastavlja bridom $y$, dakle ne slaže se u $b$ ni s $P_i$ ni s $P_j$. U vrhu $a$ put $P_l$ ne može se slagati s oba (tada bi se i $P_i$ i $P_j$ nastavljali istim bridom), pa se s jednim od njih ne slaže ni u $a$ ni u $b$. $\blacksquare$</p>
<p><strong>Završetak dokaza.</strong> U formuli iz odjeljka 6 svaki $L_i$ je djeljiv s $g$. Za $|S| \ge 2$ presjek je ili prazan (član je $0$) ili je po lemi 2 jednak $P_i \cap P_j$ za neka dva vanjska brida, a $2|P_i \cap P_j|$ je djeljiv s $g$ po definiciji. Dakle $g \mid |C|$ za svaki ciklus $C$, tj. $g \mid d$. Zajedno s $d \mid g$ slijedi $g = d$. (Ako nema vanjskih bridova, nema ni ciklusa i $g = 0$.)</p>

<h3>8. Kako to izračunati</h3>
<p>Vanjskih bridova je $k \le m - n + 1$ (za povezan graf), dakle do oko $10^4$, a parova do oko $5 \cdot 10^7$. Treba nam duljina presjeka dvaju putova u $O(1)$.</p>
<p><strong>DFS stablo.</strong> Stablo gradimo pretraživanjem u dubinu. Poznato svojstvo: u DFS stablu neusmjerenog grafa svaki vanjski brid spaja vrh s njegovim <em>pretkom</em>. (Kad DFS prvi put dođe u raniji od dva kraja brida, drugi kraj još nije posjećen i bit će posjećen prije nego što se DFS vrati iz prvog – dakle unutar njegova podstabla.) Zato je svaki $P_e$ „okomit”: ide od donjeg kraja $u$ prema gore do pretka $v$. Za svaki vrh pamtimo <em>težinsku dubinu</em> $wd[x]$ = zbroj duljina bridova od korijena do $x$. Tada je $$L_e = wd[u] - wd[v] + c(e).$$</p>
<p><strong>Presjek dvaju okomitih putova.</strong> Neka je $e = (u, v)$ i $f = (x, y)$, s donjim krajevima $u$, $x$ i gornjim $v$, $y$. Brid od vrha $z$ prema roditelju leži na $P_e$ ako i samo ako je $z$ predak vrha $u$ (ili sam $u$) i strogo je ispod $v$. Zajednički bridovi stoga odgovaraju vrhovima $z$ koji su preci i od $u$ i od $x$ – dakle preci vrha $\ell = \mathrm{lca}(u, x)$ (najnižeg zajedničkog pretka) ili sam $\ell$ – i koji su strogo ispod $v$ i $y$. Svi ti vrhovi leže na jednom lancu od korijena, a duljine bridova su pozitivne, pa je $$|P_e \cap P_f| = \max\bigl(0,\; wd[\ell] - \max(wd[v],\, wd[y])\bigr).$$ Ako su $u$ i $x$ u različitim komponentama, presjek je prazan.</p>
<p><strong>LCA bez posebne strukture.</strong> Za fiksni $e$ označimo sve pretke vrha $u$ (i sam $u$). Zatim prođemo sve vrhove redoslijedom kojim ih je DFS otkrio (roditelj uvijek prije djeteta) i računamo $wl[x] = wd[\mathrm{lca}(u, x)]$: ako je $x$ označen, $wl[x] = wd[x]$; inače $wl[x] = wl[\text{roditelj}(x)]$; za korijen koji nije označen (druga komponenta) stavimo $wl = -1$, pa razlika ispadne negativna. To je $O(n)$ po vanjskom bridu, nakon čega je svaki par $(e, f)$ jedno oduzimanje.</p>
<p><strong>Gcd.</strong> Zvati Euklidov algoritam $5 \cdot 10^7$ puta bilo bi sporo. No kad se $g$ promijeni, postaje pravi djelitelj prijašnje vrijednosti, dakle barem se prepolovi; to se može dogoditi samo $O(\log(\text{najveća duljina}))$, oko $45$ puta. Zato za svaki par samo provjerimo <code>len % g != 0</code> i tek tada računamo novi gcd.</p>
<p><strong>Iterativni DFS.</strong> Dubina stabla može biti $n$; u kodu je DFS napisan s eksplicitnim stogom i pokazivačem „dokle smo došli” u listi susjeda svakog vrha.</p>

<h3>9. Primjer</h3>
<p>Drugi primjer: bridovi $1$–$2$ $(1)$, $1$–$3$ $(2)$, $1$–$4$ $(1)$, $2$–$3$ $(1)$, $3$–$4$ $(1)$. Neka je DFS stablo lanac $1 - 2 - 3 - 4$, s $wd = 0, 1, 2, 3$. Vanjski bridovi: $e = (3, 1)$ s $L_e = 2 - 0 + 2 = 4$ i $f = (4, 1)$ s $L_f = 3 - 0 + 1 = 4$. Presjek: $\ell = \mathrm{lca}(3, 4) = 3$, duljina $wd[3] - 0 = 2$, pa u gcd ulazi $2 \cdot 2 = 4$. Ukupno $g = \gcd(4, 4, 4) = 4$. Provjera: treći ciklus $1 - 3 - 4 - 1$ ima duljinu $2 + 1 + 1 = 4 = L_e + L_f - 2 \cdot 2$.</p>

<h3>10. Rubni slučajevi</h3>
<ul>
<li>$m = 0$ ili šuma: nema vanjskih bridova, ispisujemo $0$.</li>
<li>Nepovezan graf: DFS pokrećemo iz svakog neposjećenog vrha; parovi iz različitih komponenti daju prazan presjek.</li>
<li>Duljine: put ima najviše $n - 1$ bridova, pa su duljine do $5 \cdot 10^{12}$, a dvostruki presjek do $10^{13}$ – potreban je 64-bitni tip.</li>
<li>Samo jedan vanjski brid u komponenti: odgovor je duljina tog jedinog ciklusa (odnosno gcd takvih po komponentama).</li>
</ul>

<h3>11. Složenost</h3>
<p>DFS je $O(n + m)$. Za svaki od $k$ vanjskih bridova trošimo $O(n)$ za niz $wl$ i $O(k)$ za parove, ukupno $O(k\,(n + k))$. Kako je $k \le m - n + 1$, to je najviše oko $5 \cdot 10^7$ parova (za mali $n$ i $m = 10^4$), odnosno $2.5 \cdot 10^7$ koraka za $n = 5000$, uz još $O(\log)$ poziva Euklidova algoritma. Memorija je $O(n + m)$.</p>
''',
    'verified': r'''uzorci 2/2; 3000 slučajnih malih testova ($n \le 8$, razne raspodjele težina, bipartitni i nepovezani grafovi) protiv brute forcea koji nabraja sve jednostavne cikluse; 6 velikih testova ($n = 5000$, $m = 10^4$ slučajan graf i put s tetivama; gusti grafovi s $n = 142$ i $n = 200$, $m = 10^4$; težine do $10^9$) – najsporiji $0.22$ s uz ograničenje $2$ s.''',
}
