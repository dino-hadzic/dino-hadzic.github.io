# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 4: Taipei – zadatak F: Fun on Tree."""

PROBLEM = {
    'letter': 'F',
    'title': 'Fun on Tree',
    'title_hr': 'Zabava na stablu',
    'slug': 'F_fun_on_tree',
    'tl': '7 s',
    'ml': '256 MiB',
    'statement': r'''
<p>Beitou, poznat po ljepoti koja oduzima dah i po obilju toplih izvora, privlači bezbrojne turiste željne opuštanja i okrepe. To se područje može pohvaliti iznimnom gustoćom toplih izvora i toplica, zbog čega je svjetsko žarište takvog uživanja. Dolina Beitou, nekoć slikovito mjestašce u kojem je lokalno stanovništvo tražilo utjehu u prirodnim toplim izvorima, izrasla je u prostrano područje u kojem se danas nalazi više od trideset luksuznih odmarališta.</p>
<p>Topli izvori tradicionalno dozivaju slike vulkanske aktivnosti i nezamjenjiv miris sumpora. Nekima je, međutim, taj miris prilično neugodan. Ti si među onima koji su osjetljivi na miris sumpora, što nas dovodi do tvoje trenutačne nevolje.</p>
<p>Trenutačno si u posjetu Beitouu i nabavio si kartu tog čarobnog mjesta, koja ga prikazuje kao ukorijenjeno stablo. Valja napomenuti da mistična aura Beitoua dopušta nekonvencionalna mjerenja, pa su čak moguće i negativne udaljenosti između čvorova. Osim toga, svakom je čvoru na karti pridružena vrijednost sadržaja sumpora.</p>
<p>Neočekivano otkriće dovelo te u sumnju oko točnosti sadržaja sumpora pridruženog pojedinim mjestima. Da bi to ispravio, tvoj je zadatak uskladiti sadržaj sumpora s novopridobivenim informacijama. Uz to, došao si do podataka o položaju najvećeg vulkana u blizini. Budući da su ti sigurnost i dobrobit na prvom mjestu, tvoj je krajnji cilj pronaći mjesto koje je najdalje od tog vulkana, a ima najmanji sadržaj sumpora. Mjera kojom ocjenjuješ pogodnost svakog čvora dana je formulom $d_i - a_i$, gdje je $d_i$ udaljenost između čvora $i$ i najvećeg vulkana, a $a_i$ pripadna vrijednost sadržaja sumpora.</p>
<p>Svaku novu informaciju koju dobiješ možemo opisati trima cijelim brojevima $x_i$, $y_i$ i $v_i$. Ona znači da cijelo podstablo čvora $y_i$ sada ima $v_i$ više sumpora (ako je $v_i$ negativan, vrijednost sadržaja sumpora se smanjuje). Osim toga, saznaješ i da se najveći vulkan zapravo nalazi u čvoru $x_i$.</p>
<p>Primijeti da su promjene vrijednosti sumpora trajne: kad dobiješ sljedeću novu informaciju, promjene sumpora iz prethodnih informacija i dalje vrijede.</p>
<h3>Ulaz</h3>
<p>U prvom su retku dva cijela broja $n$ i $q$ ($2 \le n \le 2 \cdot 10^5$ i $0 \le q \le 2 \cdot 10^5$): veličina stabla i broj upita.</p>
<p>U drugom je retku $n$ cijelih brojeva $a_1, a_2, \ldots, a_n$ ($|a_i| \le 10^9$): vrijednost sadržaja sumpora svakog čvora.</p>
<p>Slijedi $n - 1$ redaka. U $i$-tom od njih su dva cijela broja $p_{i+1}$ i $w_{i+1}$ ($1 \le p_{i+1} \le i$ i $|w_{i+1}| \le 10^9$): roditelj čvora $i + 1$ i udaljenost između čvorova $p_{i+1}$ i $i + 1$.</p>
<p>Na kraju slijedi $q$ redaka. U svakom su tri cijela broja $x_i$, $y_i$ i $v_i$ ($1 \le x_i, y_i \le n$ i $|v_i| \le 10^9$): nova informacija koju si dobio.</p>
<h3>Izlaz</h3>
<p>Za svaku novu informaciju ispiši redak s dva cijela broja $s_i$ i $d_i$: indeks čvora s najvećom pogodnošću i samu tu pogodnost.</p>
<p>Ako ima više odgovora, ispiši onaj s najmanjim indeksom čvora.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>6 6
1 1 4 5 1 4
1 5
2 0
3 2
4 1
5 6
3 2 -100000
1 2 100000
1 1 0
2 2 66
3 1 5
4 4 -3</pre>
<p>Izlaz 1:</p>
<pre>6 100005
6 10
6 10
1 4
1 -1
1 1</pre>
<p>Ulaz 2:</p>
<pre>5 6
-10 0 2 -4 8
1 7
1 1
2 2
2 -2
1 1 100
2 1 -100
1 1 0
4 3 10
2 5 3
5 2 2</pre>
<p>Izlaz 2:</p>
<pre>4 -87
1 17
4 13
1 19
1 17
1 15</pre>
<p>Ulaz 3:</p>
<pre>6 3
0 0 0 0 0 0
1 10
1 10
1 -100
4 10
4 11
1 1 0
4 1 0
1 4 1000</pre>
<p>Izlaz 3:</p>
<pre>2 10
6 11
2 10</pre>
''',
    'hints': [
        r'''
<p>Neka je $D_u$ udaljenost od korijena do čvora $u$. Udaljenost između $x$ i $j$ možeš zapisati pomoću $D_x$, $D_j$ i dubine njihova najnižeg zajedničkog pretka. Koji dio izraza $d_{x,j} - a_j$ tada ovisi samo o $j$, a koji o paru $(x, j)$? Koji čvorovi uopće mogu biti najniži zajednički predak od $x$ i nekog $j$?</p>
''',
        r'''
<p>Ako je najniži zajednički predak sam $x$, čvor $j$ je u podstablu od $x$ i dovoljno je segmentno stablo nad Eulerovim obilaskom koje pamti $D_j - a_j$ (zbrajanje na podstablu, maksimum na podstablu). Ako je to pravi predak $u$ od $x$, čvor $j$ je u podstablu od $u$, ali <em>izvan</em> podstabla onog djeteta od $u$ koje vodi prema $x$. Predaka može biti $\Theta(n)$ – kako izbjeći da za svakog posebno pitaš segmentno stablo?</p>
''',
        r'''
<p>Rastavi stablo na teške lance (HLD). U svakom čvoru $u$ unaprijed zapamti najbolju vrijednost po svim $j$ iz podstabla od $u$ <em>bez podstabla teškog djeteta</em>, umanjenu za $2D_u$. Dok se penješ od $x$ prema korijenu, za sve pretke do kojih dolaziš teškim bridom ta je spremljena vrijednost upravo ono što trebaš (maksimum na dijelu lanca), a lakih bridova na putu ima samo $O(\log n)$ – njih obradi izravno. Koje se spremljene vrijednosti mijenjaju kad se promijeni podstablo od $y$?</p>
''',
    ],
    'tips': [
        r'''Udaljenost u stablu rastavi kao $d_{x,j} = D_x + D_j$ $- 2D_{\mathrm{lca}(x,j)}$ i grupiraj kandidate po najnižem zajedničkom pretku: time se „dio koji ovisi o $j$” odvoji od „dijela koji ovisi o pretku”, a upit postaje šetnja po putu do korijena.''',
        r'''Standardni HLD trik za upite tipa „podstablo pretka bez grane prema meni”: u svakom čvoru održavaj agregat po svemu <em>osim teškog djeteta</em>. Na teškim bridovima taj je agregat gotov odgovor (upit na dijelu lanca), a lake bridove, kojih je $O(\log n)$ na putu do korijena, i pri upitu i pri promjeni obradiš izravno.''',
        r'''Kad težine mogu biti negativne (ili čvorovi imaju vlastite težine), ne vrijede uobičajeni prečaci za „najdalji čvor” – npr. da je najdalji čvor uvijek kraj promjera stabla. Prije nego što posegneš za takvom činjenicom, provjeri oslanja li se njezin dokaz na nenegativnost.''',
        r'''Ako se traži i <em>koji</em> element postiže maksimum (uz pravilo najmanjeg indeksa), u segmentnom stablu čuvaj par (vrijednost, indeks) s jednom funkcijom usporedbe; zbrajanje na intervalu mijenja samo vrijednost, pa lijena propagacija ostaje ista.''',
    ],
    'solution': r'''
<p>Zadano je ukorijenjeno stablo s (moguće negativnim) težinama na čvorovima i bridovima. Svaka promjena dodaje $v_i$ svim čvorovima podstabla od $y_i$, a nakon nje treba ispisati $\arg\max_j (d_{x_i,j} - a_j)$ i $\max_j (d_{x_i,j} - a_j)$, gdje je $d_{x_i,j}$ udaljenost između $x_i$ i $j$.</p>
<p>Promotrimo sve moguće najniže zajedničke pretke (LCA) čvorova $x_i$ i $j$: to je ili $x_i$ ili neki predak od $x_i$.</p>
<p><strong>Slučaj 1: LCA je $x_i$</strong> (tj. $j$ je u podstablu od $x_i$). Tada je odgovor $\max_j (d_{1,j} - a_j) - d_{1,x_i}$. Održavamo segmentno stablo s vrijednostima $d_{1,j} - a_j$; i promjena i upit su zbrajanje, odnosno maksimum na intervalu podstabla.</p>
<p><strong>Slučaj 2: LCA je pravi predak od $x_i$.</strong> Odgovor se može naći u $O(\log^2 N)$. Napravimo rastav stabla na teške lance (HLD). Za svaki čvor $u$ pamtimo $\max_j (d_{1,j} - a_j) - 2d_{1,u}$, gdje $j$ prolazi podstablima od $u$ osim onog u kojem je teško dijete od $u$, i nad lancima gradimo (drugo) segmentno stablo. Za upit se penjemo stablom od $x_i$ do korijena $1$:</p>
<ul>
<li>ako je brid težak, prethodno spremljena vrijednost upravo je ono što tražimo, pa odgovor dobivamo upitom u drugo segmentno stablo;</li>
<li>ako je brid lak i spaja $p_o$ i $o$, na upit odgovaramo segmentnim stablom iz slučaja 1 (podstablo od $p_o$ bez podstabla od $o$).</li>
</ul>
<p>Promjena drugog segmentnog stabla radi se na sličan način: unutar podstabla od $y_i$ to je zbrajanje na intervalu, a iznad njega treba paziti samo na lake bridove na putu do korijena, gdje spremljenu vrijednost ponovno izračunamo segmentnim stablom iz slučaja 1.</p>
<p>Ukupna složenost je $O((n + q)\log^2 n)$. (U službenim slajdovima piše $\min$ umjesto $\max$; riječ je o tipfeleru, traži se maksimum.)</p>
''',
    'detailed': r'''
<h3>1. Preformulacija</h3>
<p>Neka je $D_u = d_{1,u}$ zbroj težina bridova na putu od korijena $1$ do čvora $u$ („dubina”; može biti negativna). Za dva čvora $x$ i $j$ neka je $\ell = \mathrm{lca}(x, j)$ njihov <em>najniži zajednički predak</em> – najdublji čvor koji je predak (ili jednak) i od $x$ i od $j$. Jedini put između $x$ i $j$ ide od $x$ gore do $\ell$ pa dolje do $j$, a dio od korijena do $\ell$ zajednički je objema dubinama, pa je</p>
<p>$$d_{x,j} = (D_x - D_\ell) + (D_j - D_\ell) = D_x + D_j - 2D_\ell.$$</p>
<p>To vrijedi i uz negativne težine jer je riječ o običnom zbroju po bridovima puta. Uvedimo $f(j) = D_j - a_j$. Pogodnost čvora $j$ za vulkan u $x$ tada je</p>
<p>$$d_{x,j} - a_j = D_x + \bigl(f(j) - 2D_{\mathrm{lca}(x,j)}\bigr).$$</p>
<p>$D_x$ je konstanta upita. Promjena „$a_j \mathrel{+}= v$ na podstablu od $y$” znači $f(j) \mathrel{-}= v$ na tom podstablu; dubine $D$ se nikad ne mijenjaju. I sam $j = x$ je dopušten kandidat ($d_{x,x} = 0$).</p>
<h3>2. Grupiranje po najnižem zajedničkom pretku</h3>
<p>$\mathrm{lca}(x, j)$ je uvijek $x$ ili predak od $x$. Neka su $x = u_0, u_1, \ldots, u_k = 1$ čvorovi na putu od $x$ do korijena. Za koji je $j$ najniži zajednički predak baš $u_i$?</p>
<ul>
<li>$\mathrm{lca}(x,j) = u_0 = x$ točno kad je $j$ u podstablu od $x$;</li>
<li>za $i \ge 1$: $\mathrm{lca}(x,j) = u_i$ točno kad je $j$ u podstablu od $u_i$, ali nije u podstablu od $u_{i-1}$ (djeteta od $u_i$ koje vodi prema $x$). Naime, ako je $j$ u podstablu od $u_{i-1}$, tada je $u_{i-1}$ dublji zajednički predak; inače se putovi od $u_i$ prema $x$ i prema $j$ razilaze već u $u_i$.</li>
</ul>
<p>Ti skupovi $S_0, S_1, \ldots, S_k$ međusobno su disjunktni i zajedno čine sve čvorove. Odgovor na upit je dakle</p>
<p>$$D_x + \max_{0 \le i \le k}\Bigl(\max_{j \in S_i} f(j) - 2D_{u_i}\Bigr).$$</p>
<p><strong>Zašto moramo biti točni?</strong> Primamljivo je umjesto $S_i$ uzeti cijelo podstablo od $u_i$ (jedan interval). No za $j$ čiji je pravi LCA neki dublji čvor $\ell$ tada bismo oduzeli $2D_{u_i}$ umjesto $2D_\ell$, tj. čvoru $j$ pripisali duljinu šetnje $x \to u_i \to j$ koja dvaput prolazi bridove između $\ell$ i $u_i$. Uz pozitivne težine takav je kandidat precijenjen, pa bi maksimum bio pogrešan; uz negativne može biti i precijenjen i podcijenjen. Zato računamo točno po skupovima $S_i$. Problem: put do korijena može imati $\Theta(n)$ čvorova, pa ne možemo za svaki $u_i$ posebno postavljati upit.</p>
<h3>3. Rastav na teške lance (HLD)</h3>
<p>Neka je $\mathrm{vel}(u)$ broj čvorova u podstablu od $u$. <em>Teško dijete</em> čvora $u$ je njegovo dijete s najvećim podstablom (pri izjednačenju bilo koje); brid prema njemu je <em>težak</em>, a bridovi prema ostaloj djeci su <em>laki</em>. Teški bridovi tvore disjunktne silazne putove – <em>lance</em>; svaki čvor pripada točno jednom lancu, a $\mathrm{vrh}(u)$ je najviši čvor njegova lanca.</p>
<p><strong>Lema (laki bridovi).</strong> Na putu od bilo kojeg čvora do korijena ima najviše $\log_2 n$ lakih bridova.</p>
<p><em>Dokaz.</em> Ako je brid $(p, c)$ lak, $p$ ima dijete $h$ s $\mathrm{vel}(h) \ge \mathrm{vel}(c)$, pa je</p>
<p>$$\mathrm{vel}(p) \ge 1 + \mathrm{vel}(h) + \mathrm{vel}(c) \gt 2\,\mathrm{vel}(c).$$</p>
<p>Svaki prelazak lakog brida prema gore barem udvostručuje veličinu podstabla, a ona ne može premašiti $n$. $\blacksquare$</p>
<p>Čvorove numeriramo obilaskom u dubinu koji iz svakog čvora <em>prvo</em> ide u teško dijete. Neka je $\mathrm{poz}(u)$ redni broj čvora u tom obilasku. Tada vrijedi:</p>
<ul>
<li>podstablo od $u$ zauzima uzastopne pozicije od $\mathrm{poz}(u)$ do $\mathrm{poz}(u) + \mathrm{vel}(u) - 1$;</li>
<li>čvorovi jednog lanca zauzimaju uzastopne pozicije, od vrha prema dnu;</li>
<li>ako je $h$ teško dijete od $u$, podstablo od $h$ zauzima pozicije od $\mathrm{poz}(u)+1$ do $\mathrm{poz}(u)+\mathrm{vel}(h)$, pa „podstablo od $u$ bez teškog podstabla” čine pozicija $\mathrm{poz}(u)$ i pozicije od $\mathrm{poz}(u)+\mathrm{vel}(h)+1$ do $\mathrm{poz}(u)+\mathrm{vel}(u)-1$.</li>
</ul>
<p>Budući da je u ulazu $p_{i+1} \le i$ (roditelj ima manji indeks od djeteta), ništa od ovoga ne zahtijeva rekurziju: dubine računamo petljom po rastućim indeksima, veličine podstabala petljom po padajućim, a pozicije opet po rastućim (svaki čvor pamti sljedeću slobodnu poziciju za svoje lako dijete). To je važno jer stablo može biti put od $2 \cdot 10^5$ čvorova.</p>
<h3>4. Prvo segmentno stablo $T_1$: vrijednosti $f(j)$</h3>
<p>$T_1$ na poziciji $\mathrm{poz}(j)$ čuva $f(j) = D_j - a_j$ i podržava zbrajanje na intervalu (lijena propagacija) i maksimum na intervalu. Promjena $(y, v)$ je zbrajanje $-v$ na intervalu podstabla od $y$. Skup $S_0$ (podstablo od $x$) jedan je interval, pa je doprinos slučaja „LCA $= x$” jedan upit u $T_1$ umanjen za $2D_x$.</p>
<p>Isto tako, za bilo koji brid $(p, c)$ skup „podstablo od $p$ bez podstabla od $c$” čine najviše dva intervala pozicija: od $\mathrm{poz}(p)$ do $\mathrm{poz}(c)-1$ te od $\mathrm{poz}(c)+\mathrm{vel}(c)$ do $\mathrm{poz}(p)+\mathrm{vel}(p)-1$. Dakle svaki pojedini $S_i$ možemo dobiti s dva upita u $T_1$ – ali to si smijemo priuštiti samo $O(\log n)$ puta po upitu.</p>
<h3>5. Drugo segmentno stablo $T_2$: unaprijed spremljeni odgovori za teške bridove</h3>
<p>Za svaki čvor $u$ definiramo njegov <em>laki dio</em> $L(u)$: podstablo od $u$ bez podstabla njegova teškog djeteta (sadrži sam $u$ i sva laka podstabla). Spremamo</p>
<p>$$g(u) = \max_{j \in L(u)} f(j) - 2D_u.$$</p>
<p>Ključno opažanje: ako put od $x$ prema korijenu u čvor $u_i$ ulazi <strong>teškim</strong> bridom (tj. $u_{i-1}$ je teško dijete od $u_i$), tada je $S_i = L(u_i)$ i traženi doprinos je upravo $g(u_i)$. $T_2$ na poziciji $\mathrm{poz}(u)$ čuva $g(u)$; kako su čvorovi lanca uzastopni, maksimum od $g$ po svim precima na istom lancu <em>jedan</em> je upit na intervalu.</p>
<h3>6. Upit</h3>
<p>Krećemo s $u = x$ i kandidatom iz slučaja $S_0$ (upit u $T_1$ na podstablu od $x$, minus $2D_x$). Zatim ponavljamo:</p>
<ol>
<li>Neka je $t = \mathrm{vrh}(u)$. Svi čvorovi lanca strogo iznad $u$, tj. pozicije od $\mathrm{poz}(t)$ do $\mathrm{poz}(u)-1$, pretci su od $x$ u koje put ulazi teškim bridom. Uzmi maksimum iz $T_2$ na tom intervalu (ako je $u = t$, interval je prazan).</li>
<li>Ako je $t$ korijen, gotovi smo. Inače je brid $(p, t)$, $p = \mathrm{rod}(t)$, lak: u $p$ put ulazi lakim bridom, pa $g(p)$ <em>nije</em> ono što trebamo. Umjesto toga izravno izračunaj $\max f$ po podstablu od $p$ bez podstabla od $t$ (dva upita u $T_1$) i oduzmi $2D_p$.</li>
<li>Postavi $u = p$ i ponovi.</li>
</ol>
<p>Svaki predak od $x$ obrađen je točno jednom: ili unutar intervala u koraku 1 (teški ulazni brid) ili u koraku 2 (laki ulazni brid). Na kraju najboljem kandidatu dodamo $D_x$. Po lemi ima $O(\log n)$ ponavljanja, svako s $O(1)$ upita složenosti $O(\log n)$ – ukupno $O(\log^2 n)$ po upitu.</p>
<h3>7. Promjena</h3>
<p>Promjena $(y, v)$ smanjuje $f(j)$ za $v$ za sve $j$ u podstablu od $y$. U $T_1$ je to jedno zbrajanje na intervalu. Koje se vrijednosti $g(u)$ mijenjaju?</p>
<ul>
<li><strong>$u$ je u podstablu od $y$</strong> (uključujući $u = y$): cijeli $L(u)$ leži u podstablu od $y$, pa se svi $f(j)$ iz definicije smanje za $v$, dakle i $g(u)$ se smanji za točno $v$. To je zbrajanje $-v$ na intervalu podstabla od $y$ u $T_2$.</li>
<li><strong>$u$ je pravi predak od $y$ i put prema $y$ izlazi iz $u$ teškim bridom:</strong> podstablo od $y$ leži u teškom podstablu od $u$, koje nije dio $L(u)$ – $g(u)$ se ne mijenja.</li>
<li><strong>$u$ je pravi predak od $y$ i put prema $y$ izlazi iz $u$ lakim bridom:</strong> dio čvorova iz $L(u)$ se promijenio, a dio nije, pa novi maksimum ne možemo dobiti zbrajanjem. Ponovno ga izračunamo iz (već ažuriranog) $T_1$ – pozicija $\mathrm{poz}(u)$ plus interval lakih podstabala – i upišemo u $T_2$ postavljanjem jedne pozicije. Takvih je čvorova najviše $\log_2 n$: to su roditelji vrhova lanaca na putu od $y$ do korijena.</li>
<li><strong>$u$ nije ni u podstablu ni predak od $y$:</strong> podstabla su disjunktna, ništa se ne mijenja.</li>
</ul>
<p>Dakle promjena košta $O(\log n)$ operacija nad segmentnim stablima, tj. $O(\log^2 n)$. $T_2$ uz zbrajanje na intervalu treba i postavljanje jedne pozicije; ono se spušta do lista gurajući lijene oznake pred sobom, pa se s njima ne sukobljava.</p>
<p>Redoslijed je bitan: u svakoj se informaciji <em>prvo</em> primijeni promjena, a zatim odgovara na upit (u prvom primjeru prva informacija smanjuje sumpor čvora $6$ za $100000$ i odgovor je već $100005$).</p>
<h3>8. Koji čvor i izjednačenja</h3>
<p>Osim vrijednosti treba ispisati čvor, i to najmanji indeks među najboljima. Oba segmentna stabla zato čuvaju parove (vrijednost, indeks čvora $j$), a „bolji” je par s većom vrijednošću, odnosno s manjim indeksom pri jednakoj vrijednosti. U $T_2$ je indeks onaj $j \in L(u)$ koji postiže $g(u)$. Zbrajanje na intervalu svim vrijednostima u čvoru segmentnog stabla dodaje isto, pa ne mijenja koji je par najbolji – lijena propagacija radi bez izmjena. Budući da su skupovi $S_i$ disjunktni i pokrivaju sve čvorove, a u svakom uzimamo najbolji par po istom pravilu, konačni par je globalno najbolji.</p>
<h3>9. Primjer</h3>
<p>Treći primjer: čvorovi $2, 3, 4$ djeca su korijena s bridovima $10, 10, -100$, a $5$ i $6$ djeca su čvora $4$ s bridovima $10$ i $11$; svi $a_j = 0$. Dubine su redom $0, 10, 10,$ $-100, -90, -89$ i $f = D$.</p>
<ul>
<li>Upit $x = 1$: sve je u podstablu korijena, $\max f = 10$ postižu čvorovi $2$ i $3$; ispisujemo manji indeks: „$2\ 10$”.</li>
<li>Upit $x = 4$: $S_0 = \{4, 5, 6\}$ daje $\max f - 2D_4$ $= -89 + 200 = 111$ (čvor $6$); $S_1 = \{1, 2, 3\}$ daje $10 - 0 = 10$. Odgovor je $D_4 + 111 = 11$, čvor $6$ (zaista $d_{4,6} = 11$).</li>
<li>Treća informacija dodaje $1000$ sumpora podstablu čvora $4$, pa za $x = 1$ ponovno pobjeđuje čvor $2$ s $10$.</li>
</ul>
<h3>10. Složenost i zamke</h3>
<ul>
<li>Izgradnja: $O(n)$ za HLD, $O(n \log n)$ za početne $g(u)$ (dva upita u $T_1$ po čvoru). Svaka informacija: $O(\log^2 n)$. Ukupno $O((n + q)\log^2 n)$ vremena i $O(n)$ memorije; HLD u praksi ima vrlo malu konstantu.</li>
<li>Veličine: $|D_u| \le 2 \cdot 10^{14}$, a $|a_j|$ nakon svih promjena također može biti oko $2 \cdot 10^{14}$, pa su sve vrijednosti reda $10^{15}$ – nužan je 64-bitni tip.</li>
<li>Prazni intervali (čvor na vrhu lanca, čvor bez lakih podstabala, podstablo od $t$ na samom rubu podstabla od $p$) moraju vraćati „neutralni” par koji gubi od svakog pravog.</li>
<li>Čest previd je zaboraviti da se $g(u)$ ne smije koristiti za pretka u kojeg se ulazi lakim bridom (tada bi se pogrešno uključilo podstablo iz kojeg dolazimo, a izostavilo teško), kao i zaboraviti zbrajanje na $T_2$ unutar podstabla od $y$.</li>
</ul>
''',
    'verified': r'''uzorci 3/3; 300 slučajnih malih testova ($n \le 9$, $q \le 8$, šest oblika stabla, težine iz malih raspona radi izjednačenja ili do $10^9$) protiv brute forcea koji za svaku informaciju doslovno mijenja podstablo i računa sve udaljenosti; veliki testovi s $n = q = 2 \cdot 10^5$ i težinama do $10^9$ (potpuno binarno stablo, binarno stablo s razvučenim bridovima, put, slučajno, duboko i zvjezdasto stablo): najviše 1.69 s uz ograničenje od 7 s.''',
}
