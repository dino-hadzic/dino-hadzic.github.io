# -*- coding: utf-8 -*-
"""2nd Universal Cup, Stage 3: Binjiang – I. Monster Generator."""

PROBLEM = {
    'letter': 'I',
    'title': 'Monster Generator',
    'title_hr': 'Generator čudovišta',
    'slug': 'I_monster_generator',
    'tl': '1 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Igraš računalnu igru u kojoj se boriš protiv čudovišta. Da bi postao majstor igre, odlučio si trenirati danas i sljedećih $m$ dana uz pomoć generatora čudovišta.</p>
<p>Generator za trening svakog dana stvori $n$ čudovišta. Pretpostavimo da je sada $k$-ti dan ($0 \le k \le m$). Prije borbe s čudovištima moraš si dodijeliti $s_k$ bodova zdravlja (HP). Zatim moraš pobijediti svih $n$ čudovišta koja je generator stvorio. S čudovištima se smiješ boriti proizvoljnim redoslijedom, kako god želiš. Tijekom borbe s $i$-tim čudovištem igrač gubi $a_i + \Delta a_i \times k$ HP-a. Kad igrač napokon pobijedi to čudovište, bit će nagrađen s $b_i + \Delta b_i \times k$ HP-a. Pazi: ako HP postane negativan ($\lt 0$), trening propada, zato to nikad ne smiješ dopustiti. Također, bez obzira na to koliko HP-a imaš na kraju dana, na početku treninga sljedećeg dana početni HP moraš dodijeliti iznova.</p>
<p>Što ti manje početnog HP-a treba, to si vještiji. Koliki je najmanji mogući ukupni početni HP</p>
$$s_0 + s_1 + s_2 + \dots + s_{m-1} + s_m\,?$$
<h3>Ulaz</h3>
<p>U prvom su retku dva cijela broja $n$ i $m$ ($1 \le n \le 100$, $0 \le m \le 10^{18}$).</p>
<p>U svakom od sljedećih $n$ redaka nalaze se četiri cijela broja $a_i$, $\Delta a_i$, $b_i$ i $\Delta b_i$ ($1 \le a_i, \Delta a_i, b_i, \Delta b_i \le 10^{15}$) koji opisuju jedno čudovište.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s jednim cijelim brojem: najmanji ukupni početni HP. Odgovor može biti iznimno velik, zato ga ispiši modulo $2^{64}$.</p>
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>3 5&#10;3 1 5 2&#10;4 2 1 3&#10;1 9 100 1</pre>
<p>Izlaz:</p>
<pre>113</pre>
''',
    'hints': [
        r'''
<p>Zaboravi na trenutak da ima više dana. Za <em>jedan</em> dan imaš $n$ parova $(a, b)$: „plati $a$, zatim dobij $b$”. Kojim redoslijedom treba ići da potreban početni HP bude što manji? Podijeli čudovišta na ona nakon kojih HP ne pada ($a \le b$) i ona nakon kojih pada ($a \gt b$) i razmisli o svakoj skupini posebno (druga je skupina „zrcalna slika” prve ako film borbe pustiš unatrag).</p>
''',
        r'''
<p>Optimalni redoslijed dobiva se sortiranjem, dakle ovisi samo o ishodima usporedbi $a_i \le b_i$, $a_i \lt a_j$ i $b_i \gt b_j$. Sve su te veličine linearne funkcije dana $k$. Koliko se puta ishod jedne takve usporedbe može promijeniti dok $k$ raste od $0$ do $m$? Koliko dakle ima „zanimljivih” dana?</p>
''',
        r'''
<p>Između dvaju susjednih zanimljivih dana redoslijed $p_1, \dots, p_n$ je fiksan, a potreban HP je $\max_i\bigl(\sum_{j \le i} a_{p_j} - \sum_{j \lt i} b_{p_j}\bigr)$. Svaki izraz pod maksimumom je pravac u ovisnosti o $k$. Kako brzo zbrojiti maksimum $n+1$ pravaca po svim cijelim $k$ iz intervala koji može imati i $10^{18}$ točaka?</p>
''',
    ],
    'tips': [
        r'''<strong>„Plati $a$, dobij $b$” s proizvoljnim redoslijedom</strong> klasičan je pohlepni obrazac: najprije poslovi s dobitkom ($a \le b$) po rastućem $a$, zatim poslovi s gubitkom po padajućem $b$. Drugi dio ne treba posebno dokazivati – dobije se puštanjem vremena unatrag, pri čemu $a$ i $b$ zamijene uloge.''',
        r'''<strong>Parametar koji se mijenja linearno (kinetički pristup).</strong> Kad odgovor ovisi samo o ishodima usporedbi linearnih funkcija parametra, ishod svake usporedbe mijenja se najviše jednom. Dovoljno je pronaći svih $O(n^2)$ trenutaka promjene i obraditi svaki odsječak između njih kao cjelinu, koliko god dug bio.''',
        r'''<strong>Maksimum pravaca po cijelim točkama</strong> zbraja se preko gornje ovojnice: na svakom dijelu ovojnice zbraja se jedan pravac, a to je aritmetički niz. Granice dijelova računaj cjelobrojnim dijeljenjem s zaokruživanjem nadolje, nikako u pomičnom zarezu.''',
        r'''<strong>„Ispiši modulo $2^{64}$” ne znači da se smije računati u <code>unsigned long long</code> od početka do kraja.</strong> Usporedbe (sortiranje, ovojnica) moraju se raditi nad pravim vrijednostima – ovdje su one do $10^{33}$, pa treba <code>__int128</code> – a po modulu se smije samo zbrajati i množiti.''',
    ],
    'solution': r'''
<p>Za fiksan dan zadatak se rješava klasičnim pohlepnim algoritmom. Čudovišta dijelimo u dvije skupine:</p>
<ul>
<li>čudovišta s $a \le b$: nakon borbe HP se ne smanjuje;</li>
<li>čudovišta s $a \gt b$: nakon borbe HP se smanjuje.</li>
</ul>
<p>Da bismo u borbe ulazili sa što više HP-a, optimalno je najprije pobijediti sva čudovišta prve skupine, a zatim ona iz druge. Za prvu skupinu ($a \le b$) optimalan je redoslijed po rastućem $a$, jer je HP potreban za izazivanje čudovišta upravo $a$. Druga skupina ($a \gt b$) je zrcalni problem: ako cijeli tijek borbi okrenemo unatrag, ona postaje slučaj prve skupine, pa je optimalan redoslijed po padajućem $b$. Sortiranjem usporedbama optimalan se redoslijed dobiva u $O(n \log n)$.</p>
<p>Iz tih pravila usporedbe slijedi da se optimalan redoslijed može promijeniti samo u tri vrste trenutaka:</p>
<ul>
<li>dan u kojem $a$ i $b$ nekog čudovišta postanu jednaki;</li>
<li>dan u kojem $a$ neka dva čudovišta postanu jednaki;</li>
<li>dan u kojem $b$ neka dva čudovišta postanu jednaki.</li>
</ul>
<p>Prolaskom po svim parovima čudovišta izračunamo svih $O(n^2)$ trenutaka u kojima se optimalan redoslijed može promijeniti i sortiramo ih uzlazno. Za sve dane između dvaju susjednih trenutaka optimalan je redoslijed isti. Sortiranjem dobijemo taj redoslijed $p_1 \to p_2 \to \dots \to p_n$; najmanji potreban HP tada je</p>
$$\max\Bigl\{0,\ \sum_{j=1}^{i} a_{p_j} - \sum_{j=1}^{i-1} b_{p_j}\Bigr\} \quad (1 \le i \le n).$$
<p>Taj se izraz može zapisati kao maksimum $n+1$ pravaca $y = kx + b$, gdje je $x$ dan, a $y$ potreban HP. Odgovor je zbroj najvećeg $y$ po svim cijelim $x$; izračunamo konveksnu ljusku (gornju ovojnicu) pravaca i zbrajamo dio po dio.</p>
<p>Vremenska složenost je $O(n^3 \log n)$.</p>
''',
    'detailed': r'''
<h3>1. Jedan dan: koliko HP-a treba za zadani redoslijed</h3>
<p>Promatrajmo jedan fiksan dan. Tada je svako čudovište par brojeva $(a, b)$: da bismo se s njim borili, HP mora biti barem $a$ (tijekom borbe gubimo $a$ i ne smijemo pasti ispod nule), a nakon pobjede dobivamo $b$. Neka je redoslijed borbi $p_1, p_2, \dots, p_n$ i neka krećemo sa $s$ HP-a. Neposredno prije $i$-te borbe imamo $s - \sum_{j \lt i} a_{p_j} + \sum_{j \lt i} b_{p_j}$ HP-a, a to mora biti barem $a_{p_i}$. Uvjet za $i$-tu borbu je dakle</p>
$$s \ \ge\ \sum_{j=1}^{i} a_{p_j} - \sum_{j=1}^{i-1} b_{p_j}.$$
<p>Najmanji $s$ koji zadovoljava sve uvjete je najveća od tih $n$ desnih strana (i uz to $s \ge 0$, što je ovdje automatski ispunjeno jer je već prva desna strana $a_{p_1} \ge 1$). Taj ćemo broj zvati <em>cijena redoslijeda</em>. Za jedan dan tražimo redoslijed najmanje cijene.</p>

<h3>2. Jedan dan: pohlepni redoslijed</h3>
<p>Tvrdimo da je optimalan sljedeći redoslijed:</p>
<ol>
<li>najprije sva čudovišta s $a \le b$ („dobitna” – nakon njih HP ne pada), poredana po <strong>rastućem $a$</strong>;</li>
<li>zatim sva čudovišta s $a \gt b$ („gubitna”), poredana po <strong>padajućem $b$</strong>.</li>
</ol>
<p>Dokaz ide <em>argumentom zamjene susjeda</em>: pokažemo da zamjena dvaju susjednih čudovišta koja su „u krivom poretku” ne povećava cijenu. Neka su $x$ i $y$ susjedni, $x$ neposredno prije $y$, i neka je $h$ HP neposredno prije njih. Zamjena ne utječe na borbe prije njih (isti $h$), a ni na borbe poslije njih (nakon oba čudovišta HP je u oba slučaja $h - a_x + b_x - a_y + b_y$). Mijenja se samo uvjet za taj par:</p>
$$\text{poredak } x, y:\quad h \ge \max(a_x,\ a_x - b_x + a_y),$$
$$\text{poredak } y, x:\quad h \ge \max(a_y,\ a_y - b_y + a_x).$$
<p>Označimo desne strane s $C_{xy}$ i $C_{yx}$. Ako je $C_{yx} \le C_{xy}$, zamjena ne povećava cijenu redoslijeda. Tri su slučaja „krivog poretka”:</p>
<ul>
<li><strong>Gubitno $x$ ispred dobitnog $y$</strong> ($a_x \gt b_x$, $a_y \le b_y$). Tada je $a_y \lt a_y + (a_x - b_x)$ i $a_y - b_y + a_x \le a_x$, pa su oba člana od $C_{yx}$ najviše $C_{xy}$.</li>
<li><strong>Oba dobitna, a $a_x \ge a_y$.</strong> Tada je $a_y \le a_x$ i $a_y - b_y + a_x \le a_x$ (jer je $a_y \le b_y$), pa je $C_{yx} \le a_x \le C_{xy}$.</li>
<li><strong>Oba gubitna, a $b_x \le b_y$.</strong> Tada je $a_y \lt a_x - b_x + a_y$ (jer je $a_x \gt b_x$) i $a_y - b_y + a_x \le a_x - b_x + a_y$ (to je upravo $b_x \le b_y$), pa je $C_{yx} \le a_x - b_x + a_y \le C_{xy}$.</li>
</ul>
<p>Uzmimo sada bilo koji optimalan redoslijed i sortirajmo ga mjehuričastim sortiranjem (<em>bubble sort</em>) u pohlepni: svaki korak zamjenjuje dva susjeda u krivom poretku, a to prema gornjem ne povećava cijenu. Na kraju dobivamo pohlepni redoslijed čija cijena nije veća od optimalne, dakle je optimalan. Drugi i treći slučaj dokazani su i za jednake ključeve ($a_x = a_y$, odnosno $b_x = b_y$), pa zamjena dvaju čudovišta s jednakim ključem ne povećava cijenu ni u jednom smjeru: <strong>svi redoslijedi koji su ispravno sortirani imaju istu cijenu</strong>, kako god razriješili izjednačenja.</p>
<p>Zašto baš padajući $b$ u drugoj skupini? Pustimo film borbi unatrag: krećemo sa završnim HP-om, „borba unatrag” traži da imamo barem $b$ i vraća nam $a$. Gubitna čudovišta ($a \gt b$) u obrnutom su filmu dobitna s ulogama $a$ i $b$ zamijenjenima, pa ih u obrnutom filmu treba redati po rastućem $b$, tj. u pravom filmu po padajućem $b$.</p>

<h3>3. Više dana: kada se redoslijed može promijeniti</h3>
<p>Dana $k$ čudovište $i$ ima $A_i(k) = a_i + \Delta a_i k$ i $B_i(k) = b_i + \Delta b_i k$. Dana ima do $10^{18}+1$, pa ih ne možemo obrađivati jedan po jedan. Ključno opažanje: pohlepni redoslijed ovisi isključivo o ishodima usporedbi triju vrsta:</p>
<ul>
<li>$A_i(k)$ prema $B_i(k)$ (u kojoj je skupini čudovište $i$) – $n$ usporedbi;</li>
<li>$A_i(k)$ prema $A_j(k)$ – $\binom{n}{2}$ usporedbi;</li>
<li>$B_i(k)$ prema $B_j(k)$ – $\binom{n}{2}$ usporedbi.</li>
</ul>
<p>Svaka usporedba pita za predznak razlike dviju linearnih funkcija, a to je opet linearna funkcija $f(k) = c + dk$. Ako je $d = 0$, predznak se nikad ne mijenja. Inače $f$ ima točno jednu nultočku $t_0 = -c/d$ (općenito razlomak): za $k \lt t_0$ predznak je jedan, za $k \gt t_0$ suprotan, a za $k = t_0$ (ako je $t_0$ cijeli) vrijednosti su jednake. Zanimaju nas samo $t_0 \ge 0$.</p>
<p>Cijele dane $0, 1, \dots, m$ želimo podijeliti na odsječke uzastopnih dana tako da unutar odsječka nijedna usporedba ne promijeni ishod. Za svaku nultočku $t_0$ zato proglasimo da novi odsječak <strong>počinje</strong> u danima $\lceil t_0 \rceil$ i $\lfloor t_0 \rfloor + 1$ (ako su u rasponu $[1, m]$):</p>
<ul>
<li>ako $t_0$ nije cijeli, oba su broja jednaka $\lceil t_0 \rceil$: dani manji od $t_0$ ostaju u jednom odsječku, veći u drugom;</li>
<li>ako je $t_0$ cijeli, dan $t_0$ postaje vlastiti odsječak duljine $1$ (počinje u $t_0$, sljedeći počinje u $t_0+1$), pa je dan izjednačenja odvojen od dana prije i poslije.</li>
</ul>
<p>Skupimo sve početke (uz dan $0$), sortiramo ih i izbacimo duplikate. Ima ih najviše $2\bigl(n + 2\binom{n}{2}\bigr) + 1 = 2n^2 + 1 \approx 2 \cdot 10^4$. Za odsječak $[L, R]$ (od jednog početka do dana prije sljedećeg) vrijedi: svaka od $O(n^2)$ razlika je na cijelom odsječku ili stalno pozitivna, ili stalno negativna, ili stalno nula (kad je $d = 0$ i $c = 0$), osim ako je odsječak jedan jedini dan. Zato je redoslijed dobiven sortiranjem za dan $L$ ispravno sortiran i za svaki drugi dan odsječka, a prema točki 2 svaki je ispravno sortiran redoslijed optimalan. <strong>Jedan redoslijed vrijedi za cijeli odsječak.</strong></p>
<p>Nultočke računamo cjelobrojno: $c$ i $d$ su razlike ulaznih brojeva, po apsolutnoj vrijednosti manje od $10^{15}$, i $t_0 \ge 0$ vrijedi točno kad su $c$ i $d$ suprotnih predznaka ili je $c = 0$. Tada je $\lfloor t_0 \rfloor = \lfloor |c| / |d| \rfloor$, a $\lceil t_0 \rceil$ je za jedan veći ako dijeljenje ima ostatak.</p>

<h3>4. Unutar odsječka: maksimum pravaca</h3>
<p>Neka je za odsječak $[L, R]$ redoslijed $p_1, \dots, p_n$. Prema točki 1, potreban HP dana $x$ je</p>
$$s_x = \max_{1 \le i \le n}\Bigl(\sum_{j=1}^{i} A_{p_j}(x) - \sum_{j=1}^{i-1} B_{p_j}(x)\Bigr).$$
<p>Svaki izraz u zagradi je zbroj linearnih funkcija od $x$, dakle <em>pravac</em> $y = k_i x + c_i$ s</p>
$$k_i = \sum_{j \le i} \Delta a_{p_j} - \sum_{j \lt i} \Delta b_{p_j},\qquad c_i = \sum_{j \le i} a_{p_j} - \sum_{j \lt i} b_{p_j}.$$
<p>Dodamo i pravac $y = 0$ (kao u službenom rješenju; ne šteti). Sve koeficijente dobijemo jednim prolaskom kroz redoslijed. Treba izračunati $\sum_{x=L}^{R} \max_i (k_i x + c_i)$, a $R - L$ može biti i $10^{18}$.</p>
<p>Maksimum konačno mnogo pravaca je konveksna, po dijelovima linearna funkcija – <em>gornja ovojnica</em>. Idući slijeva nadesno, na ovojnici se pravci izmjenjuju po rastućem nagibu, i svaki je pravac najveći na jednom (možda praznom) intervalu. Ovojnicu gradimo standardno (ista tehnika kao „convex hull trick”):</p>
<ol>
<li>pravce sortiramo po nagibu; od pravaca istog nagiba ostavimo onaj s najvećim $c$;</li>
<li>dodajemo ih redom na stog. Neka su $f_1, f_2$ zadnja dva pravca na stogu i $f$ novi. Pravac $f_2$ je najveći samo između sjecišta $x_{12}$ (s $f_1$) i sjecišta $x_{2f}$ (s $f$); ako je $x_{12} \ge x_{2f}$, taj je interval prazan i $f_2$ izbacujemo. Kako je $x_{12} = \frac{c_1 - c_2}{k_2 - k_1}$ i $x_{2f} = \frac{c_2 - c_f}{k_f - k_2}$, a nazivnici su pozitivni, uvjet glasi
$$(c_1 - c_2)(k_f - k_2) \ \ge\ (c_2 - c_f)(k_2 - k_1)$$
i provjerava se bez dijeljenja.</li>
</ol>
<p>Na stogu ostaju pravci $h_1, \dots, h_t$ ovojnice s rastućim sjecištima susjeda. Pravac $h_i$ je barem jednak pravcu $h_{i+1}$ točno za $x \le \frac{c_i - c_{i+1}}{k_{i+1} - k_i}$, tj. za cijele $x$ do $e_i = \bigl\lfloor \frac{c_i - c_{i+1}}{k_{i+1} - k_i} \bigr\rfloor$ (za zadnji pravac $e_t = R$). Šećemo po ovojnici s pokazivačem $\textit{cur}$ (prvi još nezbrojeni dan, na početku $L$): ako je $e_i \ge \textit{cur}$, pravac $h_i$ je maksimum na danima $[\textit{cur}, \min(e_i, R)]$, pribrojimo njegov zbroj na tom intervalu i postavimo $\textit{cur} = \min(e_i, R) + 1$; inače pravac preskačemo. Stajemo kad dođemo do $R$.</p>
<p>Zbroj pravca po cijelim točkama $[l, r]$ je aritmetički niz:</p>
$$\sum_{x=l}^{r} (kx + c) = k \cdot \frac{(l + r)(r - l + 1)}{2} + c\,(r - l + 1).$$

<h3>5. Veliki brojevi i modulo $2^{64}$</h3>
<p>Ovdje se lako pogriješi, pa redom:</p>
<ul>
<li>$A_i(k)$ i $B_i(k)$ dosežu $10^{15} + 10^{15} \cdot 10^{18} \approx 10^{33}$. Usporedbe za sortiranje moraju biti točne, pa te vrijednosti računamo u <code>__int128</code> (raspon oko $1{,}7 \cdot 10^{38}$).</li>
<li>Koeficijenti pravaca su zbrojevi najviše $100$ brojeva do $10^{15}$, dakle po apsolutnoj vrijednosti najviše $10^{17}$ – stanu u <code>long long</code>. Umnošci razlika u uvjetu za ovojnicu su do $4 \cdot 10^{34}$, pa i njih množimo u <code>__int128</code>.</li>
<li>Po modulu $2^{64}$ smijemo samo <em>zbrajati i množiti</em>, nikad uspoređivati. Zato su sve usporedbe gore točne, a tek se zbroj pravca računa u <code>unsigned long long</code>, gdje se prelijevanje ponaša upravo kao računanje modulo $2^{64}$ (negativni $k$ i $c$ pretvaraju se u svoje ostatke).</li>
<li>Dijeljenje s $2$ u zbroju aritmetičkog niza ne smije se raditi po modulu (broj $2$ nema inverz modulo $2^{64}$). Zato $(l+r)(r-l+1)/2$ izračunamo točno u <code>unsigned __int128</code> (najviše $2 \cdot 10^{18} \cdot 10^{18}$, stane) i tek onda svedemo na $64$ bita.</li>
<li>Kod računanja $e_i$ brojnik može biti negativan, a C++ dijeljenje zaokružuje prema nuli; treba pravo zaokruživanje nadolje.</li>
</ul>

<h3>6. Rubni slučajevi</h3>
<ul>
<li>$m = 0$: postoji samo dan $0$, jedan odsječak.</li>
<li>Nultočka u $t_0 = 0$ ($c = 0$, $d \ne 0$): dan $0$ postaje vlastiti odsječak, novi počinje u danu $1$.</li>
<li>Dva čudovišta s istim $a$ i $\Delta a$ (ili $a_i = b_i$ i $\Delta a_i = \Delta b_i$): razlika je stalno nula, poredak među njima je svejedno kakav (točka 2).</li>
<li>Nultočke veće od $m$ ne stvaraju nove odsječke; kako je $t_0 \lt 10^{15}$, pri računanju nema prelijevanja.</li>
</ul>

<h3>7. Primjer</h3>
<p>Dan $0$: čudovišta su $(3,5)$, $(4,1)$, $(1,100)$. Dobitna po rastućem $a$: $(1,100)$, $(3,5)$; zatim gubitno $(4,1)$. Uvjeti: $s \ge 1$, $s \ge 1 - 100 + 3$, $s \ge 1 + 3 - 100 - 5 + 4$, pa je $s_0 = 1$. Dan $1$: $(4,7)$, $(6,4)$, $(10,101)$; redoslijed $(4,7)$, $(10,101)$, $(6,4)$ daje $s_1 = \max(4,\ 4 - 7 + 10) = 7$. Dan $2$: $(5,9)$, $(8,7)$, $(19,102)$; redoslijed $(5,9)$, $(19,102)$, $(8,7)$ daje $s_2 = \max(5,\ 5 - 9 + 19,\ 5 + 19 - 9 - 102 + 8) = 15$. Od dana $3$ sva su tri čudovišta dobitna i redoslijed je $1, 2, 3$: $s_3 = 23$, $s_4 = 30$, $s_5 = 37$ (npr. dana $3$: $(6,11)$, $(10,10)$, $(28,103)$ i $6 + 10 - 11 - 10 + 28 = 23$). Zbroj je $1 + 7 + 15 + 23 + 30 + 37 = 113$.</p>

<h3>8. Složenost</h3>
<p>Odsječaka je $O(n^2)$ (najviše oko $2 \cdot 10^4$). Za svaki sortiramo čudovišta i pravce te gradimo ovojnicu u $O(n \log n)$, a šetnja po ovojnici je $O(n)$. Ukupno $O(n^3 \log n)$, što je za $n = 100$ nekoliko desetaka milijuna jednostavnih operacija; memorija je $O(n^2)$ za popis početaka odsječaka. U kodu se čudovišta sortiraju umetanjem počevši od redoslijeda prethodnog odsječka – on se od novog razlikuje u malo mjesta, pa je to u praksi još brže, a asimptotski ništa ne kvari bitno jer i dalje dominira sortiranje pravaca.</p>
''',
    'verified': r'''uzorak 1/1; 300 slučajnih malih testova ($n \le 6$, $m \le 40$, uključujući brojeve do $10^{15}$ i mnogo izjednačenja) protiv brute forcea koji za svaki dan isproba sve poretke; dodatno 400 testova ($n \le 40$, $m \le 3000$) protiv pohlepnog algoritma pokrenutog za svaki dan posebno; 12 velikih testova ($n = 100$, $m$ do $10^{18}$, do $10^4$ odsječaka): najviše $0{,}04$ s uz ograničenje $1$ s.''',
}
