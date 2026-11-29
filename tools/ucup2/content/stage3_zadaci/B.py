# -*- coding: utf-8 -*-
PROBLEM = {
    'letter': 'B', 'title': 'Palindromic Beads', 'title_hr': 'Palindromske kuglice', 'slug': 'B_palindromic_beads',
    'tl': '2.5 s', 'ml': '512 MiB',
    'statement': r'''
<p>Spremaš se istražiti špilju punu prekrasnih kuglica. Špilja se sastoji od $n$ prostorija označenih brojevima $1, 2, \dots, n$, koje su povezane s $n - 1$ dvosmjernih tunela tako da čine stablo. U $i$-toj prostoriji nalazi se točno jedna kuglica, boje $c_i$.</p>
<p>Špilja nije tvoja, pa su ti postupci ograničeni. Prije ulaska u špilju moraš odabrati dvije prostorije $x$ i $y$ (moguće je $x = y$) i predati zahtjev vlasniku. Zatim u špilju ulaziš u prostoriji $x$ i hodaš najkraćim putem od prostorije $x$ do prostorije $y$. Svaki put kad posjetiš novu prostoriju, uključujući prvu prostoriju $x$ i posljednju prostoriju $y$, možeš odabrati hoćeš li kuglicu iz te prostorije uzeti ili ne. Na kraju sve uzete kuglice moraš nanizati u niz onim redom kojim si ih uzimao. Niz boja kuglica mora biti palindrom, inače kuglice ne smiješ odnijeti kući. Niz je palindrom ako i samo ako se jednako čita slijeva nadesno i zdesna nalijevo.</p>
<p>Želiš da palindromski niz bude što dulji. Koliko najviše kuglica možeš odnijeti?</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se cijeli broj $n$ ($1 \le n \le 200\,000$), broj prostorija.</p>
<p>U drugom retku nalazi se $n$ cijelih brojeva $c_1, c_2, \dots, c_n$ ($1 \le c_i \le n$), boje kuglica u pojedinim prostorijama. Zajamčeno je da se svaka boja pojavljuje najviše dvaput.</p>
<p>U svakom od sljedećih $n - 1$ redaka nalaze se dva cijela broja $u_i$ i $v_i$ ($1 \le u_i, v_i \le n$, $u_i \ne v_i$), koji označavaju dvosmjerni tunel između prostorija $u_i$ i $v_i$. Zajamčeno je da tuneli čine stablo.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s jednim cijelim brojem: najvećim brojem kuglica koje možeš odnijeti.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>4
1 1 2 2
1 2
2 3
2 4</pre>
<p>Izlaz 1:</p>
<pre>3</pre>
<p>Ulaz 2:</p>
<pre>5
1 3 2 2 1
1 2
2 3
3 4
4 5</pre>
<p>Izlaz 2:</p>
<pre>4</pre>
''',
    'hints': [
        r'''
<p>Svaka boja postoji najviše dvaput. Ako su u palindromu dvije kuglice na zrcalnim mjestima, one su iste boje, dakle to su <em>jedine</em> dvije kuglice te boje. Od čega se onda palindrom uopće može sastojati i kako ti parovi leže jedan prema drugome na putu od $x$ do $y$?</p>
''',
        r'''
<p>Palindrom je lanac „ugniježđenih” parova: put između dviju kuglica unutarnjeg para dio je puta između kuglica vanjskog para (plus eventualno jedna kuglica u sredini). Udaljenost kuglica u paru se prema unutra strogo smanjuje, pa parove možeš obraditi silazno po udaljenosti i računati $f_i = 2 + \max f_j$ po parovima $j$ čiji put sadrži put para $i$. Kako brzo naći taj maksimum?</p>
''',
        r'''
<p>Ukorijeni stablo i numeriraj vrhove DFS obilaskom; podstablo je tada interval. Put $(a, b)$ sadrži put $(u, v)$ točno kad je $a$ „iza” $u$, a $b$ „iza” $v$ – a to su jedno ili dva podstabla, odnosno komplement podstabla. Ako par $(a, b)$ shvatiš kao točku $(st_a, st_b)$ u ravnini, uvjet postaje pravokutnik, pa treba struktura „ubaci točku, najveća vrijednost u pravokutniku”.</p>
''',
    ],
    'tips': [
        r'''<strong>„Svaka vrijednost najviše dvaput” pretvara elemente u parove.</strong> Čim se u zadatku traži podudaranje jednakih vrijednosti (palindrom, zajednički podniz, sparivanje), a svaka se javlja najviše dvaput, objekti s kojima radiš više nisu pojedini elementi nego $O(n)$ parova, i zadatak obično postaje pitanje o međusobnom položaju tih parova (ugniježđeni, disjunktni, presijecaju se).''',
        r'''<strong>„Put sadrži put” u stablu = dva uvjeta pripadnosti podstablu.</strong> Nakon DFS numeracije podstablo je interval $[st, en]$, a komplement podstabla najviše dva intervala. Zato se uvjeti poput „put $(a,b)$ prolazi vrhom/bridom/putom” gotovo uvijek daju zapisati kao pravokutnici nad točkom $(st_a, st_b)$ – standardna redukcija na dvodimenzionalne upite.''',
        r'''Kad su sve točke poznate unaprijed, „stablo segmenata u stablu segmenata” ne treba dinamičke čvorove: u svakom vanjskom čvoru drži sortirani popis $y$-koordinata njegovih točaka i nad njim obično (iterativno) stablo segmenata. Memorija je $O(n \log n)$, a položaj u unutarnjem stablu nalazi se binarnim pretraživanjem.''',
        r'''Kad DP ide „po sadržavanju”, potraži veličinu koja se sadržavanjem strogo smanjuje (ovdje duljina puta) i sortiraj po njoj: tada su u trenutku upita u strukturi točno oni kandidati koji smiju biti prethodnici, pa struktura mora podržavati samo ubacivanje i upit.''',
    ],
    'solution': r'''
<p>Sve se boje pojavljuju najviše dvaput. Odgovor postavimo na $1$, pa preostaje promatrati palindromske podnizove duljine barem $2$. Parni palindrom nužno se sastoji od nekoliko ugniježđenih parova istobojnih kuglica; kod neparnog palindroma, osim kuglice u središtu, ostatak se također sastoji od ugniježđenih parova istobojnih kuglica. Za boju $c$ koja se pojavljuje točno dvaput neka su $u$ i $v$ položaji njezinih kuglica; u ugniježđenoj strukturi parnog palindroma $\mathrm{dis}(u, v)$ od vanjskog para prema unutarnjem pada.</p>
<p>Sortirajmo sve boje koje se pojavljuju točno dvaput silazno po $\mathrm{dis}(u, v)$. Neka je $f_i$ najveća duljina parnog palindroma u kojem se koristi samo prvih $i$ boja u tom poretku i obje su kuglice $i$-te boje uzete (kao najdublji par). Tada je $$f_i = \max\{f_j\} + 2,$$ gdje je $1 \le j \lt i$ i put između kuglica boje $i$ je dio puta između kuglica boje $j$ (ako takvog $j$ nema, $f_i = 2$). Na kraju provjerimo je li $\mathrm{dis}(u, v) \ge 2$: ako jest, na putu možemo uzeti još jedan vrh kao središte neparnog palindroma, pa odgovor popravljamo s $f_i + 1$ (inače s $f_i$).</p>
<p>Ukorijenimo stablo u bilo kojem vrhu i odredimo DFS poredak; za svaki vrh zapamtimo najmanji ($st$) i najveći ($en$) DFS broj u njegovu podstablu. Bez smanjenja općenitosti za svaki par $u, v$ vrijedi $st_u \lt st_v$. Dva su slučaja:</p>
<ul>
<li>Ako $u$ nije predak od $v$, put $(u, v)$ je dio puta $(a, b)$ ako i samo ako je $a$ u podstablu od $u$, a $b$ u podstablu od $v$, tj. $st_a \in [st_u, en_u]$ i $st_b \in [st_v, en_v]$.</li>
<li>Ako je $u$ predak od $v$, prođemo sve susjede od $u$ i nađemo prvi vrh $p$ na putu od $u$ prema $v$. Put $(u, v)$ je dio puta $(a, b)$ ako i samo ako jedan kraj nije u podstablu od $p$, a drugi je u podstablu od $v$, tj. $st_a \in [1, st_p)$ i $st_b \in [st_v, en_v]$, ili $st_a \in [st_v, en_v]$ i $st_b \in (en_p, n]$. Budući da su vrhovi $u$ međusobno različiti, traženje svih $p$ grubom silom ukupno je linearno.</li>
</ul>
<p>Ako boju shvatimo kao točku $(st_u, st_v)$ u ravnini, treba nam struktura podataka koja podržava ubacivanje točke i najveću vrijednost u pravokutniku; možemo upotrijebiti stablo segmenata u čijim su čvorovima stabla segmenata.</p>
<p>Vremenska složenost je $O(n \log^2 n)$.</p>
''',
    'detailed': r'''
<h3>1. Od čega se sastoji palindrom</h3>
<p>Neka smo na putu od $x$ do $y$ redom uzeli kuglice iz vrhova $p_1, p_2, \dots, p_k$ (to su različiti vrhovi, jer najkraći put u stablu svaki vrh posjeti najviše jednom). Niz boja je palindrom ako i samo ako za svaki $t$ vrijedi $c_{p_t} = c_{p_{k+1-t}}$. Za $t \ne k+1-t$ to su dva <em>različita</em> vrha iste boje, a kako se svaka boja pojavljuje najviše dvaput, to su jedina dva vrha te boje. Nazovimo <strong>parom</strong> dva vrha iste boje; parova je najviše $n/2$ i svaki vrh pripada najviše jednom paru.</p>
<p>Dakle palindrom duljine $k$ izgleda ovako: $\lfloor k/2 \rfloor$ parova $(p_1, p_k), (p_2, p_{k-1}), \dots$ i, ako je $k$ neparan, još jedna proizvoljna kuglica $p_{(k+1)/2}$ u sredini. Budući da vrhovi $p_1, \dots, p_k$ leže tim redom na jednom putu, put između $p_2$ i $p_{k-1}$ dio je puta između $p_1$ i $p_k$, put između $p_3$ i $p_{k-2}$ dio je puta između $p_2$ i $p_{k-1}$, i tako dalje. Parovi su <strong>ugniježđeni</strong>.</p>
<p>Označimo s $P_i$ put u stablu između dvaju vrhova para $i$, a s $d_i$ njegovu duljinu (broj bridova). Kažemo da $P_j$ <em>sadrži</em> $P_i$ ako su svi vrhovi puta $P_i$ na putu $P_j$ (tada je $P_i$ uzastopni komad puta $P_j$).</p>
<p><strong>Tvrdnja 1.</strong> Najdulji parni palindrom ima duljinu $2L$, gdje je $L$ najveća duljina lanca parova $i_1, i_2, \dots, i_L$ takvog da $P_{i_1}$ sadrži $P_{i_2}$, $P_{i_2}$ sadrži $P_{i_3}$, …</p>
<p><em>Dokaz.</em> Da svaki palindrom daje takav lanac, pokazali smo gore. Obratno, neka je zadan lanac. Hodamo putom $P_{i_1}$ od jednog njegova kraja do drugog. Svi su ostali putovi lanca komadi tog puta, pa su krajevi svih parova na njemu. Krajevi para $i_2$ razlikuju se od krajeva para $i_1$ (svaki vrh je u najviše jednom paru) i leže na $P_{i_1}$, dakle strogo između njegovih krajeva; isto vrijedi za svaki sljedeći par u odnosu na prethodni. Redom kojim ih susrećemo vrhovi su zato poredani kao $$\ell_1, \ell_2, \dots, \ell_L, r_L, \dots, r_2, r_1,$$ gdje su $\ell_t, r_t$ krajevi para $i_t$. Uzmemo točno te kuglice i dobijemo palindrom duljine $2L$. $\blacksquare$</p>
<p><strong>Neparni palindromi.</strong> Neparni palindrom duljine $2L + 1$ je parni palindrom duljine $2L$ kojem je u sredinu, između $\ell_L$ i $r_L$, dodana još jedna kuglica. Boja te kuglice nije bitna (ona je sama sebi zrcalna), ali vrh mora ležati <em>strogo između</em> krajeva najdubljeg para. Takav vrh postoji ako i samo ako je $d_{i_L} \ge 2$. Posebno, za $L = 0$ dobivamo palindrom od jedne kuglice, koji uvijek postoji – zato odgovor počinje od $1$ (uvijek je $n \ge 1$).</p>
<h3>2. Dinamičko programiranje po parovima</h3>
<p>Neka je $f_i$ najveća duljina parnog palindroma kojem je par $i$ <em>najdublji</em> (središnji) par. Prema tvrdnji 1, takav je palindrom ili sam par $i$ ili palindrom kojem je najdublji par neki $j$ čiji put sadrži $P_i$, proširen parom $i$: $$f_i = 2 + \max\bigl(0,\ \max\{\,f_j : P_j \text{ sadrži } P_i,\ j \ne i\,\}\bigr).$$ Odgovor je $$\max\Bigl(1,\ \max_i \bigl(f_i + [d_i \ge 2]\bigr)\Bigr),$$ gdje je $[d_i \ge 2]$ jednako $1$ ako se u sredinu može dodati još jedna kuglica, a inače $0$.</p>
<p><strong>Redoslijed računanja.</strong> Ako $P_j$ sadrži $P_i$ i $j \ne i$, onda je $d_j \gt d_i$: komad puta jednake duljine bio bi cijeli put, pa bi parovi imali iste krajeve, a to je nemoguće. Zato parove obrađujemo <strong>silazno po $d$</strong>: kad računamo $f_i$, svi parovi čiji put sadrži $P_i$ već su obrađeni. Parovi jednake duljine mogu ići bilo kojim redom, jer nijedan od njih ne sadrži drugoga. Vrijedi i obratno korisno opažanje: među već obrađenim parovima ne trebamo posebno paziti na duljinu – dovoljno je pitati „sadrži li $P_j$ put $P_i$”.</p>
<p>Izravno računanje provjerava sve parove $j$ za svaki $i$, što je $O(n^2)$ provjera – previše za $n = 200\,000$. Trebamo uvjet „$P_j$ sadrži $P_i$” pretvoriti u nešto što struktura podataka zna brzo pretražiti.</p>
<h3>3. Kada put sadrži put</h3>
<p>Neka je $P$ put $u = w_0, w_1, \dots, w_d = v$, $d \ge 1$. Uklonimo li iz stabla brid $(w_0, w_1)$, stablo se raspadne na dva dijela; neka je $A$ dio u kojem je $u$. Analogno, neka je $B$ dio u kojem je $v$ nakon uklanjanja brida $(w_{d-1}, w_d)$. Skupovi $A$ i $B$ su disjunktni i ne sadrže unutarnje vrhove puta $P$ (iz $u$ se do bilo kojeg od vrhova $w_1, \dots, w_d$ dolazi samo bridom $(w_0, w_1)$, pa nijedan od njih nije u $A$; simetrično za $B$).</p>
<p><strong>Tvrdnja 2.</strong> Put između $a$ i $b$ sadrži $P$ ako i samo ako je jedan od vrhova $a, b$ u $A$, a drugi u $B$.</p>
<p><em>Dokaz.</em> ($\Leftarrow$) Neka je $a \in A$, $b \in B$. Dio $A$ je povezan, pa put od $a$ do $u$ ostaje u $A$; isto tako put od $v$ do $b$ ostaje u $B$. Nadovežemo li put od $a$ do $u$, zatim $P$, zatim put od $v$ do $b$, dobijemo šetnju u kojoj se nijedan vrh ne ponavlja (tri dijela koriste međusobno disjunktne skupove vrhova, osim zajedničkih spojnih vrhova $u$ i $v$). To je dakle jedini jednostavni put između $a$ i $b$ i on sadrži $P$.</p>
<p>($\Rightarrow$) Neka put od $a$ do $b$ sadrži $P$; po potrebi zamijenimo $a$ i $b$ tako da na njemu $u$ dolazi prije $v$. Tada put odmah nakon $u$ prolazi bridom $(w_0, w_1)$, a kako jednostavan put nijedan brid ne koristi dvaput, dio od $a$ do $u$ taj brid ne koristi – dakle $a \in A$. Simetrično $b \in B$. $\blacksquare$</p>
<h3>4. Prijevod na intervale DFS poretka</h3>
<p>Ukorijenimo stablo u vrhu $1$ i obiđimo ga pretraživanjem u dubinu (DFS). Neka je $st_v$ redni broj ($1, \dots, n$) kojim je vrh $v$ prvi put posjećen, a $en_v$ najveći redni broj u njegovu podstablu. DFS cijelo podstablo obiđe prije nego što se vrati iz vrha, pa podstablo vrha $v$ čine <em>točno</em> vrhovi s rednim brojem u intervalu $[st_v, en_v]$. Posljedice: $a$ je u podstablu od $v$ ako i samo ako $st_v \le st_a \le en_v$; intervali dvaju vrhova su ili disjunktni ili je jedan unutar drugoga.</p>
<p>Svaki par zapišimo kao $(u, v)$ sa $st_u \lt st_v$. Tada $v$ nije predak od $u$ (predak ima manji redni broj), pa put $P$ u vrh $v$ ulazi od njegova roditelja; uklanjanjem brida prema roditelju odvaja se upravo podstablo, dakle uvijek je $$B = \text{podstablo od } v.$$ Za $A$ postoje dva slučaja.</p>
<p><strong>Slučaj 1: $u$ nije predak od $v$</strong> (tj. $en_u \lt st_v$). Tada i iz $u$ put kreće prema roditelju, pa je $A$ podstablo od $u$. Intervali $[st_u, en_u]$ i $[st_v, en_v]$ su disjunktni i prvi je lijevo od drugoga.</p>
<p><strong>Slučaj 2: $u$ je predak od $v$.</strong> Put iz $u$ kreće prema djetetu $p$ u čijem je podstablu $v$. Uklanjanjem brida $(u, p)$ odvaja se podstablo od $p$, a $u$ ostaje u ostatku: $A$ su svi vrhovi <em>izvan</em> podstabla od $p$, tj. vrhovi s rednim brojem u $[1, st_p - 1]$ ili u $[en_p + 1, n]$. Interval $[st_v, en_v]$ leži unutar $[st_p, en_p]$.</p>
<p><strong>Točke u ravnini.</strong> Paru $j$ s krajevima $a, b$ ($st_a \lt st_b$) pridružimo točku $(X_j, Y_j) = (st_a, st_b)$. Tvrdnja 2 kaže da $P_j$ sadrži $P_i$ kad je jedan kraj u $A$, a drugi u $B$; treba samo paziti koji od ta dva kraja ima manji redni broj, tj. koji je koordinata $X$:</p>
<ul>
<li>Slučaj 1: sve u $A$ ima manji redni broj od svega u $B$, pa je uvjet $$X_j \in [st_u, en_u],\quad Y_j \in [st_v, en_v].$$</li>
<li>Slučaj 2, kraj iz $A$ je prije podstabla od $p$: on je manji, pa $$X_j \in [1, st_p - 1],\quad Y_j \in [st_v, en_v].$$</li>
<li>Slučaj 2, kraj iz $A$ je poslije podstabla od $p$: on je veći, pa $$X_j \in [st_v, en_v],\quad Y_j \in [en_p + 1, n].$$</li>
</ul>
<p>U svakom slučaju uvjet je jedan ili dva <strong>pravokutnika</strong> usporedna s osima. Računanje $f_i$ tako postaje: nađi najveću vrijednost među već ubačenim točkama u pravokutniku (odnosno u dva pravokutnika), dodaj $2$, i zatim ubaci točku para $i$ s vrijednošću $f_i$. Sam par $i$ u tom trenutku još nije ubačen, a svi ubačeni parovi koji zadovoljavaju uvjet prema odjeljku 2 imaju strogo dulji put, pa su ispravni prethodnici.</p>
<p><strong>Kako naći $p$.</strong> Prođemo djecu vrha $u$ i uzmemo ono dijete $w$ za koje je $st_w \le st_v \le en_w$. To traje $O(\deg u)$, ali svaki je vrh u najviše jednom paru, pa je svaki vrh najviše jednom u ulozi $u$; ukupno je to $\sum \deg = O(n)$.</p>
<h3>5. Udaljenosti</h3>
<p>Za sortiranje trebamo $d_i = \mathrm{dis}(u, v)$. Ako je $dep$ dubina vrha, a $\mathrm{lca}(u, v)$ najniži zajednički predak (najdublji vrh koji je predak obaju), vrijedi $$\mathrm{dis}(u, v) = dep_u + dep_v - 2\,dep_{\mathrm{lca}(u, v)}.$$ LCA računamo <em>binarnim podizanjem</em>: za svaki vrh pamtimo $2^k$-tog pretka za sve $k \lt \log_2 n$ (tablica se puni formulom $up_k(v) = up_{k-1}(up_{k-1}(v))$). Dublji vrh najprije podignemo na dubinu plićeg, a zatim oba zajedno podižemo za potencije broja $2$ od najveće prema najmanjoj dokle god im se preci razlikuju; roditelj dobivenih vrhova je LCA. Jedan upit traje $O(\log n)$.</p>
<h3>6. Struktura: ubaci točku, najveća vrijednost u pravokutniku</h3>
<p>Sve točke znamo unaprijed (to su svi parovi), samo ih „uključujemo” jednu po jednu. Zato gradimo statičku dvorazinsku strukturu – stablo segmenata u čijem je svakom čvoru još jedno stablo segmenata:</p>
<ul>
<li><strong>Vanjsko stablo</strong> ide po koordinati $X$. Točke sortiramo po $X$ (sve su $X$ različite jer je svaki vrh u najviše jednom paru) i svakoj pridružimo rang $0, \dots, m-1$. Čvor vanjskog stabla na razini $k$ pokriva blok od $2^k$ uzastopnih rangova.</li>
<li><strong>U svakom čvoru</strong> držimo popis koordinata $Y$ njegovih točaka sortiran uzlazno (popis roditelja dobiva se spajanjem dvaju sortiranih popisa djece, kao u sortiranju spajanjem) i nad tim popisom obično stablo segmenata za maksimum, na početku ispunjeno nulama.</li>
</ul>
<p>Svaka točka pripada jednom čvoru na svakoj razini, pa je ukupna veličina svih popisa i unutarnjih stabala $O(m \log m)$ – za $m \le 10^5$ oko dvadesetak megabajta.</p>
<p><strong>Ubacivanje</strong> točke ranga $r$ s vrijednošću $f$: na svakoj razini $k$ točka je u bloku $\lfloor r / 2^k \rfloor$; binarnim pretraživanjem nađemo položaj njezina $Y$ u popisu bloka i u unutarnjem stablu popravimo maksimum na putu od tog lista do korijena. To je $O(\log m)$ razina puta $O(\log m)$.</p>
<p><strong>Upit</strong> za pravokutnik $[x_1, x_2] \times [y_1, y_2]$: binarnim pretraživanjem po sortiranim $X$ nađemo raspon rangova, rastavimo ga na $O(\log m)$ blokova vanjskog stabla (standardno rastavljanje intervala u stablu segmenata), a u svakom bloku binarnim pretraživanjem nađemo dio popisa s $Y \in [y_1, y_2]$ i upitamo unutarnje stablo za maksimum na tom dijelu. Opet $O(\log^2 m)$. Ako u pravokutniku nema ubačenih točaka, rezultat je $0$, što upravo daje $f_i = 2$.</p>
<p>Pravokutnik može biti i prazan (npr. $[en_p + 1, n]$ kad je $en_p = n$); tada upit jednostavno vraća $0$.</p>
<h3>7. Cijeli algoritam</h3>
<ol>
<li>Učitaj boje i za svaku boju koja se javlja dvaput zapamti par vrhova.</li>
<li>DFS iz vrha $1$ (iterativno, s vlastitim stogom – stablo može biti put od $200\,000$ vrhova, pa bi rekurzija mogla prepuniti sistemski stog): $st$, $en$, dubine, roditelji; zatim tablica predaka.</li>
<li>Za svaki par postavi $st_u \lt st_v$, izračunaj $d$; izgradi strukturu nad točkama $(st_u, st_v)$.</li>
<li>Parove obradi silazno po $d$: upit ili dva upita prema slučaju 1 ili 2, $f = \text{maksimum} + 2$, odgovor popravi s $f + [d \ge 2]$, ubaci točku s vrijednošću $f$.</li>
<li>Ispiši odgovor (počinje od $1$).</li>
</ol>
<p><strong>Provjera na primjerima.</strong> U prvom primjeru parovi su $(1, 2)$ boje $1$ s $d = 1$ i $(3, 4)$ boje $2$ s $d = 2$ (put $3 - 2 - 4$). Nijedan put ne sadrži drugi, pa je $f = 2$ za oba; par $(3, 4)$ ima $d \ge 2$ i daje $2 + 1 = 3$ (kuglice $3, 2, 4$: boje $2, 1, 2$). U drugom primjeru stablo je put $1 - 2 - 3 - 4 - 5$; par boje $1$ je $(1, 5)$ s $d = 4$, par boje $2$ je $(3, 4)$ s $d = 1$. Najprije $f_{(1,5)} = 2$ (kandidat $3$), zatim $f_{(3,4)} = 2 + 2 = 4$ jer put $1 \ldots 5$ sadrži put $3 - 4$; $d = 1$ pa nema srednje kuglice. Odgovor je $4$.</p>
<h3>8. Rubni slučajevi</h3>
<ul>
<li>Nema nijedne boje koja se javlja dvaput (npr. $n = 1$): odgovor je $1$.</li>
<li>Par susjednih vrhova ($d = 1$) ne dopušta srednju kuglicu, ali se smije nalaziti u sredini duljeg parnog palindroma.</li>
<li>Srednja kuglica može i sama pripadati nekom paru – to ne smeta, jer se iz tog para uzima samo ona.</li>
<li>U slučaju 2 granica drugog pravokutnika je $en_p + 1$, a ne $st_p + 1$: krajevi unutar podstabla od $p$ nisu u $A$ (put između dvaju vrhova podstabla od $p$ ne prolazi kroz $u$).</li>
</ul>
<h3>9. Složenost</h3>
<p>DFS i tablica predaka: $O(n \log n)$. Za svaki od $m \le n/2$ parova jedan LCA upit, najviše dva upita pravokutnika i jedno ubacivanje, svaki $O(\log^2 n)$; traženje vrhova $p$ ukupno $O(n)$. Ukupno $O(n \log^2 n)$ vremena i $O(n \log n)$ memorije.</p>
''',
    'verified': r'''uzorci 2/2; 1500 slučajnih malih testova ($n \le 40$; put, zvijezda, gusjenica, binarno i slučajno stablo, s ugniježđenim i slučajnim parovima boja) protiv brute forcea koji za svaki par $(x, y)$ računa najdulji palindromski podniz puta; 7 velikih testova s $n = 200\,000$ (put s $10^5$ ugniježđenih parova, duboko, binarno i slučajno stablo, gusjenica, zvijezda), najsporiji $0.44$ s uz ograničenje $2.5$ s.''',
}
