# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 4: Taipei, zadatak J (Joining Cats)."""

PROBLEM = {
    'letter': 'J',
    'title': 'Joining Cats',
    'title_hr': 'Spajanje mačaka',
    'slug': 'J_joining_cats',
    'tl': '2 s',
    'ml': '256 MiB',
    'statement': r'''
<p>Suzukaze Aoba ima čarobnu lepezu. Na pravcu sjedi $n$ mačaka. Aoba se pita može li sve mačke spojiti u jednu tako da čarobnu lepezu upotrijebi $k$ puta.</p>
<p>$i$-to aktiviranje lepeze stvara nalet vjetra snage točno $s_i$.</p>
<p>Za svaki nalet vjetra Aoba bira njegov početni položaj i smjer (prema istoku ili prema zapadu). Nalet vjetra se zatim počinje neprekidno gibati u tom smjeru stalnom brzinom. Aoba u bilo kojem trenutku može odlučiti ugasiti lepezu, i tada vjetar nestaje.</p>
<p>Kad nalet vjetra naiđe na mačku: ako je težina mačke strogo veća od snage vjetra, lepeza se automatski gasi. U suprotnom vjetar mačku neprekidno gura u smjeru u kojem puše.</p>
<p>Kad se dvije mačke susretnu, spajaju se u jednu mačku čija je težina jednaka zbroju njihovih težina. Navedena pravila zatim vrijede i za novu, spojenu mačku.</p>
<p>Odredi je li moguće spojiti sve mačke koristeći lepezu najviše $k$ puta.</p>
<h3>Ulaz</h3>
<p>U prvom su retku dva cijela broja $n$ i $k$ ($1 \le n, k \le 5000$).</p>
<p>U drugom je retku $n$ cijelih brojeva $w_1, \ldots, w_n$ ($1 \le w_i \le 10^9$) – početne težine mačaka slijeva nadesno. Nikoje dvije mačke na početku ne sjede na istom mjestu.</p>
<p>U trećem je retku $k$ cijelih brojeva $s_1, \ldots, s_k$ ($1 \le s_i \le 10^9$).</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s jednom riječi (pazi na velika i mala slova): „<code>Yes</code>” ako je moguće sve mačke spojiti u jednu koristeći čarobnu lepezu najviše $k$ puta, a inače „<code>No</code>”.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>5 2
1 1 1 1 1
2 2</pre>
<p>Izlaz 1:</p>
<pre>Yes</pre>
<p>Ulaz 2:</p>
<pre>6 7
3 2 1 1 2 3
2 2 2 2 2 2 2</pre>
<p>Izlaz 2:</p>
<pre>No</pre>
<p>Ulaz 3:</p>
<pre>7 4
1 2 3 4 3 2 1
3 3 3 3</pre>
<p>Izlaz 3:</p>
<pre>Yes</pre>
<p>Ulaz 4:</p>
<pre>5 1
5 4 3 2 1
10</pre>
<p>Izlaz 4:</p>
<pre>Yes</pre>
''',
    'hints': [
        r'''
<p>Pogledaj treći primjer: prvo se u najtežu mačku uguraju njezini susjedi, a tek onda vanjske mačke. Može li se uvijek pretpostaviti da jedna mačka cijelo vrijeme miruje, a sve ostale se doguravaju do nje? Što tada točno radi jedan nalet vjetra i koliki mu je „trošak”?</p>
''',
        r'''
<p>Ako je mirna mačka $c$ poznata, jedan vjetar snage $s$ u nagomilanu skupinu oko $c$ dogura blok uzastopnih mačaka koje su tik do skupine (slijeva ili zdesna), a zbroj težina tog bloka mora biti najviše $s$. To daje DP „nakon $i$ vjetrova spojeno je $j$ mačaka slijeva – koliko ih je najviše spojeno zdesna?”, ali ga treba ponoviti za svaki $c$. Koji dio tog DP-a zaista ovisi o $c$?</p>
''',
        r'''
<p>Okreni vrijeme. Zadnji vjetar dogura blok koji počinje na samom rubu niza (mačka $1$ ili mačka $n$), pretposljednji blok koji počinje na rubu onoga što je ostalo, i tako dalje. Gledano unatrag, uvijek krećemo od cijelog intervala $[1, n]$ i režemo mu rubove – početno stanje je samo jedno, pa mirnu mačku više ne treba pogađati: ona je ono što na kraju ostane.</p>
''',
    ],
    'tips': [
        r'''Kad DP unaprijed treba pogađati početno stanje (ovdje: mačku koja miruje), a završno stanje je jedinstveno, probaj okrenuti vrijeme: isti prijelazi unatrag kreću iz jednog stanja i faktor $n$ nestaje.''',
        r'''Stanje „interval $[l, r]$” s monotonošću (manji interval je uvijek jednako dobar ili bolji) ne treba pamtiti kao tablicu $n \times n$: dovoljno je za svaki $l$ pamtiti najbolji $r$. Tako se „DP po intervalima i vremenu” s $O(n^2 k)$ stanja svodi na $O(nk)$.''',
        r'''Fizikalni opis (položaji, brzine, trenutak gašenja) najprije svedi na kombinatoriku: ovdje je bitan samo poredak mačaka i to koje su praznine između susjeda već zatvorene. Dokaz da je model točan najlakše ide indukcijom po zadnjem potezu.''',
        r'''Funkcije oblika „najdalji indeks do kojeg zbroj ne prelazi $s$” monotone su po početku, pa se za sve početke odjednom računaju metodom dvaju pokazivača u $O(n)$, bez binarnog pretraživanja.''',
    ],
    'solution': r'''
<p>Prvo zapažanje: uvijek možemo učvrstiti položaj jedne mačke i pustiti da se ostale mačke spajaju s njom.</p>
<p>Ako isprobamo svaku mačku kao tu središnju, dobivamo spor DP. Neka je $dp[i][j]$ najveći broj mačaka desno od središta koje možemo spojiti sa središtem ako smo iskoristili prvih $i$ naleta vjetra i sa središtem spojili $j$ mačaka slijeva. Svih prijelaza ima $O(n^2)$, pa je ukupna složenost $O(n^3)$.</p>
<p>Ako zadatak promatramo obrnutim redoslijedom (od zadnjeg vjetra prema prvom), dobivamo sličan DP, ali više ne moramo isprobavati mačku u središtu: dovoljno je provjeriti vrijedi li za neki $j$ da je $dp[i][j] + j \ge n - 1$. Tako dobivamo rješenje složenosti $O(n^2)$ (točnije $O(nk)$).</p>
''',
    'detailed': r'''
<h3>1. Što jedan nalet vjetra zapravo radi</h3>
<p>Mačke nikad ne mijenjaju poredak, pa su točni položaji nebitni. Bitne su samo <em>praznine</em>: praznina $g$ ($1 \le g \le n-1$) je razmak između početnih mačaka $g$ i $g+1$. Praznina je <em>zatvorena</em> kad su te dvije mačke dio iste spojene mačke. Cilj je zatvoriti svih $n-1$ praznina. Oznaka: $W(a, b) = w_a + w_{a+1} + \dots + w_b$.</p>
<p>Vjetar krene iz odabrane točke, recimo prema istoku. Prva mačka na koju naiđe ili je preteška (lepeza se gasi i ništa se nije dogodilo) ili je vjetar gura. Gurana mačka stigne do sljedeće, spoje se (zatvori se jedna praznina), i pravilo se ponovno primjenjuje na spojenu mačku: ako je i dalje dovoljno lagana, gura se dalje do sljedeće, itd. Vjetar ne može „preskočiti” mačku. Zato vrijedi:</p>
<ul>
<li>jedan vjetar zatvara nekoliko <strong>uzastopnih</strong> praznina $a, a+1, \dots, b$ (moguće nijednu), redom u smjeru puhanja;</li>
<li>neposredno prije zatvaranja praznine $j$ gurana je mačka koja sadrži početnu mačku $j$ (za istočni smjer; za zapadni mačku $j+1$) i njezina je težina najviše $s_i$ – inače bi se lepeza već ugasila.</li>
</ul>
<p>Aoba smije vjetar ugasiti kad želi, pa smije stati i točno u trenutku nekog spajanja.</p>
<h3>2. Kombinatorni model: intervali koji rastu</h3>
<p>Neka je $G_i$ skup intervala $[l, r]$ definiran ovako: $G_0$ čine svi intervali od jedne mačke $[c, c]$, a $[l, r]$ pripada $G_i$ ako vrijedi barem jedno od sljedećeg:</p>
<ul>
<li>$[l, r] \in G_{i-1}$ (vjetar $i$ ne koristimo);</li>
<li>postoji $l'$, $l \lt l' \le r$, takav da je $[l', r] \in G_{i-1}$ i $W(l, l'-1) \le s_i$ (blok $l..l'-1$ doguran je slijeva);</li>
<li>postoji $r'$, $l \le r' \lt r$, takav da je $[l, r'] \in G_{i-1}$ i $W(r'+1, r) \le s_i$ (blok doguran zdesna).</li>
</ul>
<p><strong>Tvrdnja.</strong> Prvih $i$ vjetrova može zatvoriti sve praznine unutar $[l, r]$ (tj. praznine $l, \dots, r-1$) ako i samo ako je $[l, r] \in G_i$. Posebno, odgovor je „Yes” točno kad je $[1, n] \in G_k$.</p>
<p><em>Dokaz, smjer „model $\Rightarrow$ stvarnost”.</em> Indukcijom po $i$ gradimo postupak nakon kojeg su mačke $l..r$ spojene, a sve mačke izvan $[l, r]$ netaknute. Za jednu mačku nema posla. Ako je $[l', r] \in G_{i-1}$ i $W(l, l'-1) \le s_i$, prvo po pretpostavci spojimo $[l', r]$, a zatim vjetar $i$ pustimo iz točke tik lijevo od mačke $l$ prema istoku. On gura mačku $l$, ona skuplja mačke $l+1, \dots, l'-1$; težina gurane mačke uvijek je neki $W(l, j) \le W(l, l'-1) \le s_i$, pa se lepeza ne gasi. Kad gurana mačka dotakne skupinu $[l', r]$, sve je spojeno i Aoba gasi lepezu (ako se nije sama ugasila). Simetrično zdesna.</p>
<p><em>Dokaz, smjer „stvarnost $\Rightarrow$ model”.</em> Opet indukcija po $i$; za $i = 0$ zatvorene su samo praznine „praznih” intervala, tj. intervali od jedne mačke. Uzmimo bilo kakav postupak s $i$ vjetrova (s djelomičnim spajanjima, vjetrovima iz sredine, bilo čime) nakon kojeg su zatvorene sve praznine u $[l, r]$, $l \lt r$. Promotrimo zadnji, $i$-ti vjetar. Ako on ne zatvara nijednu prazninu iz $[l, r]$, sve su bile zatvorene već nakon $i-1$ vjetrova, pa je $[l, r] \in G_{i-1} \subseteq G_i$. Inače, neka puše prema istoku (zapad je simetričan) i neka je $b'$ <em>zadnja</em> praznina iz $[l, r]$ koju zatvara. Praznine koje on zatvara su uzastopne i zatvara ih slijeva nadesno, pa:</p>
<ul>
<li>praznine $b'+1, \dots, r-1$ on ne zatvara, dakle bile su zatvorene prije: prvih $i-1$ vjetrova zatvara sve praznine u $[b'+1, r]$, pa je po pretpostavci indukcije $[b'+1, r] \in G_{i-1}$;</li>
<li>u trenutku neposredno prije zatvaranja praznine $b'$ sve praznine $l, \dots, b'-1$ već su zatvorene (ranije ili ovim vjetrom), pa gurana mačka, koja sadrži mačku $b'$, sadrži i sve mačke $l..b'$. Njezina je težina zato barem $W(l, b')$, a mora biti najviše $s_i$.</li>
</ul>
<p>Dakle $W(l, b') \le s_i$ i $[b'+1, r] \in G_{i-1}$, što je upravo drugo pravilo s $l' = b'+1$. $\blacksquare$</p>
<p>Odavde odmah slijedi i službeno „prvo zapažanje”: ako odmotamo definiciju $[1, n] \in G_k$, dobivamo lanac ugniježđenih intervala koji završava jednom mačkom $[c, c]$. To je mačka koja miruje; svaki korišteni vjetar u skupinu oko nje dogura blok susjednih mačaka ukupne težine najviše $s_i$. Tako se rješava treći primjer ($1\,2\,3\,4\,3\,2\,1$, četiri vjetra snage $3$): $[4,4] \to [3,4] \to [3,5] \to [1,5] \to [1,7]$. Uoči da prvo moraju ući unutarnje mačke težine $3$ – redoslijed vjetrova je bitan.</p>
<h3>3. Spori DP unaprijed</h3>
<p>Za fiksnu mirnu mačku $c$ stanje nakon $i$ vjetrova je interval $[l, r] \ni c$. Veći interval je uvijek bolji (za buduće proširenje do nekog ruba treba dogurati manji blok), pa je dovoljno za svaki broj $j$ mačaka spojenih slijeva pamtiti najveći broj spojenih zdesna: $dp[i][j]$. To je $O(nk)$ stanja po središtu, a kako središte ne znamo, isprobavamo svih $n$: ukupno $O(n^2 k)$, previše za $n = k = 5000$.</p>
<h3>4. Okretanje vremena</h3>
<p>Problem DP-a unaprijed je $n$ mogućih početnih stanja $[c, c]$ i jedno ciljno, $[1, n]$. Zato idemo od cilja. Pitanje „je li $[l, r] \in G_i$?” zovimo <em>zahtjev</em> $(i, [l, r])$. Krećemo od zahtjeva $(k, [1, n])$. Po definiciji, zahtjev $(i, [l, r])$ je ispunjen ako je ispunjen neki od zahtjeva razine $i-1$:</p>
<ul>
<li>$[l, r]$ (vjetar preskočen),</li>
<li>$[l', r]$ za neki $l'$ s $W(l, l'-1) \le s_i$ („odrežemo” blok s lijevog ruba),</li>
<li>$[l, r']$ za neki $r'$ s $W(r'+1, r) \le s_i$ (odrežemo blok s desnog ruba).</li>
</ul>
<p>Zahtjev za interval od jedne mačke uvijek je ispunjen. Dakle: <strong>odgovor je „Yes” ako i samo ako rezanjem rubova, redom vjetrovima $s_k, s_{k-1}, \dots, s_1$, od $[1, n]$ možemo doći do intervala duljine $1$.</strong> Početno stanje je jedno, a mirna mačka je naprosto ono što ostane.</p>
<h3>5. Pohlepno rezanje i sažimanje stanja</h3>
<p><strong>Lema (manji interval je bolji).</strong> Ako je $[l_2, r_2] \subseteq [l, r]$ i iz $[l, r]$ se preostalim vjetrovima može doći do jedne mačke, može se i iz $[l_2, r_2]$.</p>
<p><em>Dokaz.</em> Oponašamo poteze. Neka veći interval jednim vjetrom snage $s$ prijeđe u $[x, r]$ (rez slijeva; $W(l, x-1) \le s$). Ako je $x \le l_2$, manji interval ne radi ništa i ostaje podinterval. Ako je $l_2 \lt x \le r_2$, manji reže do $x$: $W(l_2, x-1) \le W(l, x-1) \le s$. Ako je $x \gt r_2$, manji reže sve do $r_2$ i odmah je gotov, jer je $W(l_2, r_2 - 1) \le W(l, x-1) \le s$. U svakom slučaju manji interval ostaje podinterval većeg ili je već postao jedna mačka. $\blacksquare$</p>
<p>Dvije posljedice:</p>
<ol>
<li><strong>Uvijek režemo najviše što vjetar dopušta</strong> (i vjetar nikad ne preskačemo): rezultat je podinterval svega što bismo inače dobili.</li>
<li><strong>Za isti $l$ dovoljan je najmanji $r$.</strong> Zato stanje nije tablica intervala nego niz $dp[l] = $ najmanji $r$ takav da je $[l, r]$ dostižan (ili $\infty$).</li>
</ol>
<p>Za vjetar snage $s$ definiramo</p>
$$L(l) = \max\{\, l' \le n : W(l, l'-1) \le s \,\},$$
$$R(r) = \min\{\, r' \ge 1 : W(r'+1, r) \le s \,\}.$$
<p>Prijelaz za svaki $l$ s $dp[l] = r \lt \infty$:</p>
<ul>
<li>rez slijeva: ako je $L(l) \ge r$, ostaje jedna mačka – ispiši „Yes”; inače $novi[L(l)] \leftarrow \min(novi[L(l)], r)$;</li>
<li>rez zdesna: ako je $R(r) \le l$, ispiši „Yes”; inače $novi[l] \leftarrow \min(novi[l], R(r))$.</li>
</ul>
<p>Ako nakon svih $k$ vjetrova nismo ispisali „Yes”, odgovor je „No”. Veza sa službenim zapisom: ako je $j = l - 1$ broj mačaka odrezanih slijeva, a $dp[i][j] = n - r$ najveći broj odrezanih zdesna, uvjet „ostala je jedna mačka” glasi $dp[i][j] + j \ge n-1$.</p>
<h3>6. Dva pokazivača</h3>
<p>Uz prefiksne zbrojeve $P_j = w_1 + \dots + w_j$ vrijedi $W(a, b) = P_b - P_{a-1}$. Kad $l$ raste, $L(l)$ ne pada (kraći početak ostavlja više „mjesta”), pa pokazivač koji predstavlja $L(l)$ samo ide udesno: svih $n$ vrijednosti $L$ za jedan vjetar izračunamo u $O(n)$. Isto za $R$ s pokazivačem koji ide ulijevo. Zatim jedan prolaz po $l$ napravi sve prijelaze.</p>
<h3>7. Primjer</h3>
<p>Treći primjer, težine $1\,2\,3\,4\,3\,2\,1$, vjetrovi $3, 3, 3, 3$. Počinjemo s $dp[1] = 7$. Vjetar 4: slijeva $W(1,2) = 3 \le 3$, $W(1,3) = 6$, pa $L(1) = 3$ i dobivamo $[3, 7]$; zdesna simetrično $[1, 5]$. Vjetar 3: iz $[3, 7]$ slijeva $[4, 7]$, zdesna $[3, 5]$; iz $[1, 5]$ slijeva $[3, 5]$, zdesna $[1, 4]$. Vjetar 2: iz $[3, 5]$ slijeva $[4, 5]$. Vjetar 1: iz $[4, 5]$ zdesna $R(5) = 4 \le 4$ – „Yes”. U drugom primjeru ($3\,2\,1\,1\,2\,3$, svi vjetrovi $2$) iz $[1, 6]$ nijedan rub nije moguće odrezati jer su rubne mačke težine $3$, pa je odgovor „No” bez obzira na broj vjetrova.</p>
<h3>8. Rubni slučajevi i složenost</h3>
<ul>
<li>$n = 1$: već je jedna mačka, odgovor je „Yes”.</li>
<li>Zbrojevi težina dosežu $5000 \cdot 10^9 = 5 \cdot 10^{12}$ – prefiksni zbrojevi moraju biti 64-bitni.</li>
<li>„Najviše $k$ puta”: preskakanje vjetra nikad nije potrebno jer je pohlepni rez (pa i rez od nula mačaka) uvijek barem jednako dobar.</li>
<li>Blok mora biti težine $\le s$ (nestrogo), jer se lepeza gasi samo za <em>strogo</em> težu mačku.</li>
<li>Kod reza slijeva i reza zdesna u istom koraku oba rezultata upisujemo u $novi$, a čitamo iz starog $dp$ – jedan vjetar ne smije se upotrijebiti dvaput.</li>
</ul>
<p>Za svaki od $k$ vjetrova radimo $O(n)$ posla: ukupno $O(nk)$ vremena, najviše oko $2{,}5 \cdot 10^7$ koraka s malom konstantom, i $O(n + k)$ memorije.</p>
''',
    'verified': r'''uzorci 4/4; 300 slučajnih malih testova ($n \le 8$, $k \le 6$) protiv brute forcea koji doslovno simulira pravila zadatka nad svim dostižnim stanjima (svi početci, oba smjera, sva moguća gašenja, uključujući djelomična spajanja); 3 velika testa s $n = 5000$, $k \approx 5000$ (sve težine i snage $1$, male slučajne vrijednosti, „planina”; najviše $0.26$ s uz ograničenje $2$ s).''',
}
