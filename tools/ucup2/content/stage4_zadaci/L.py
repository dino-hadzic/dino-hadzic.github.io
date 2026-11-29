# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 4: Taipei – zadatak L (Lines)."""

PROBLEM = {
    'letter': 'L',
    'title': 'Lines',
    'title_hr': 'Pravci',
    'slug': 'L_lines',
    'tl': '1 s',
    'ml': '256 MiB',
    'statement': r'''
<p>Zadana su tri niza od po $n + 1$ cijelih brojeva: $a$, $b$ i $c$.</p>
<p>Definiramo $3n + 1$ funkcija $F_0, F_1, \ldots, F_{3n}$ na sljedeći način:</p>
$$F_i(t) = i \cdot t + \max_{\substack{0 \le x, y, z \le n \\ x + y + z = i}} (a_x + b_y + c_z).$$
<p>Za funkciju $F_i$ kažemo da je <code>NeVeR_LosEs</code> ako i samo ako <strong>ne postoji</strong> realan broj $t$ takav da je $F_i(t) &gt; F_j(t)$ za sve $j \ne i$.</p>
<p>Tvoj je zadatak odrediti koje se funkcije mogu nazvati <code>NeVeR_LosEs</code>.</p>
<h3>Ulaz</h3>
<p>U prvom je retku cijeli broj $n$ ($1 \le n \le 3 \cdot 10^5$).</p>
<p>U drugom je retku niz $a_0, a_1, \ldots, a_n$ ($0 \le a_i \le 10^9$).</p>
<p>U trećem je retku niz $b_0, b_1, \ldots, b_n$ ($0 \le b_i \le 10^9$).</p>
<p>U četvrtom je retku niz $c_0, c_1, \ldots, c_n$ ($0 \le c_i \le 10^9$).</p>
<h3>Izlaz</h3>
<p>U prvi redak ispiši cijeli broj $m$, broj funkcija koje se mogu nazvati <code>NeVeR_LosEs</code>.</p>
<p>U drugi redak ispiši $m$ cijelih brojeva $0 \le i_1 \le \ldots \le i_m \le 3n$, indekse tih funkcija u rastućem poretku.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>3
3 1 8 7
9 1 3 1
5 1 1 6</pre>
<p>Izlaz 1:</p>
<pre>5
1 3 4 7 8</pre>
<p>Ulaz 2:</p>
<pre>1
1 2
1 2
1 2</pre>
<p>Izlaz 2:</p>
<pre>2
1 2</pre>
''',
    'hints': [
        r'''
<p>Slobodne članove $g_i = \max_{x+y+z=i}(a_x+b_y+c_z)$ ne treba (i ne može se dovoljno brzo) računati. Umjesto pojedine funkcije promatraj njihov zajednički maksimum $M(t) = \max_i F_i(t)$: raspiši ga tako da se uvjet $x+y+z=i$ izgubi.</p>
''',
        r'''
<p>Vrijedi</p>
$$\begin{aligned}M(t) &= \max_x (a_x + tx) + \max_y (b_y + ty) \\ &\quad + \max_z (c_z + tz)\end{aligned}$$
<p>– tri potpuno nezavisna maksimuma. Za koje se $x$ postiže $\max_x (a_x + tx)$ kad $t$ raste od $-\infty$ do $+\infty$? Nacrtaj točke $(x, a_x)$ i sjeti se gornje konveksne ljuske.</p>
''',
        r'''
<p>$F_i$ je za neki $t$ strogo veća od svih ostalih točno onda kad za taj $t$ svaki od triju maksimuma ima <em>jedinstven</em> maksimizator $x$, $y$, $z$ i pritom je $x+y+z=i$. Maksimizatori se mijenjaju samo u „prijelomnim” vrijednostima $t$ (nagibima bridova triju ljuski): sortiraj sve bridove triju ljuski po nagibu i prati zbroj $x+y+z$ između uzastopnih prijeloma.</p>
''',
    ],
    'tips': [
        r'''<strong>Maksimum po zbroju indeksa rastavi na zbroj maksimuma.</strong> Kad se u izrazu pojavi $\max_{x+y+z=i}$ pa još i $\max_i$, uvjet $x+y+z=i$ nestaje i ostaje maksimum po nezavisnim varijablama. Ako je i ciljna funkcija zbroj članova koji ovise svaki o svojoj varijabli, maksimum se raspada na zbroj maksimuma.''',
        r'''<strong>Pravci $\leftrightarrow$ točke.</strong> Pravac $y = i\,t + g_i$ je za neki $t$ strogo iznad svih ostalih točno onda kad je točka $(i, g_i)$ vrh gornje konveksne ljuske. Pitanja o gornjoj ovojnici pravaca zato se mogu rješavati kao pitanja o ljusci točaka i obratno.''',
        r'''<strong>$(\max,+)$ konvolucija i zbroj Minkowskog.</strong> Konvoluciju $g_i = \max_{x+y=i}(a_x+b_y)$ općenito ne znamo računati brzo, ali njezina je gornja konveksna ljuska zbroj Minkowskog ljuski nizova $a$ i $b$, a on se dobiva u linearnom vremenu spajanjem bridova po nagibu. Ako su nizovi konkavni, time je izračunata i cijela konvolucija.''',
        r'''Nagibe uspoređuj unakrsnim množenjem ($dy_1 \cdot dx_2$ prema $dy_2 \cdot dx_1$) u 64-bitnim cijelim brojevima, a ne dijeljenjem u pomičnom zarezu – ovdje je točna jednakost nagiba presudna za odgovor.''',
    ],
    'solution': r'''
<p>Označimo $g_i = \max_{x+y+z=i}(a_x+b_y+c_z)$, pa je $F_i(t) = i\,t + g_i$. Tada je</p>
$$\begin{aligned}\max_{i} F_i(t) &= \max_{i}\ \max_{x+y+z=i} (a_x + b_y + c_z \\ &\qquad\qquad + tx + ty + tz)\\ &= \max_{x,y,z} (a_x + b_y + c_z \\ &\qquad\qquad + tx + ty + tz)\\ &= \max_{x}(a_x + tx) + \max_{y}(b_y + ty) \\ &\qquad + \max_{z}(c_z + tz),\end{aligned}$$
<p>gdje je uvijek $0 \le i \le 3n$ i $0 \le x, y, z \le n$.</p>
<p>Dakle, graf funkcije $\max_i F_i(t)$ mijenja nagib točno ondje gdje nagib mijenja neka od konveksnih ljuski nizova $a$, $b$ i $c$. Odgovor se zato lako konstruira ako graf promatramo kao zbroj tih konveksnih ljuski: izgradimo gornje konveksne ljuske točaka $(x, a_x)$, $(y, b_y)$ i $(z, c_z)$, njihove bridove spojimo u jedan niz po padajućem nagibu (zbroj Minkowskog) i krenemo iz indeksa $0$ zbrajajući duljine bridova po osi $x$. Indeksi u kojima se nagib strogo promijeni (te $0$ i $3n$) jedini su za koje je $F_i$ negdje strogo najveća; svi ostali indeksi su <code>NeVeR_LosEs</code>. Složenost je $O(n)$.</p>
''',
    'detailed': r'''
<h3>1. Što se zapravo pita</h3>
<p>Označimo slobodni član $i$-te funkcije s</p>
$$g_i = \max_{\substack{0 \le x,y,z \le n \\ x+y+z=i}} (a_x + b_y + c_z),$$
<p>tako da je $F_i(t) = i\,t + g_i$ pravac nagiba $i$. Reći ćemo da $F_i$ <em>pobjeđuje u $t$</em> ako je $F_i(t) &gt; F_j(t)$ za sve $j \ne i$, tj. ako je u točki $t$ strogo iznad svih ostalih pravaca. Funkcija je <code>NeVeR_LosEs</code> ako ne pobjeđuje ni u jednom $t$ (naziv je pomalo varljiv). Trebamo, dakle, naći sve indekse koji negdje pobjeđuju i ispisati <strong>sve ostale</strong>.</p>
<p>Izravan pristup bio bi izračunati sve $g_i$ i zatim odrediti gornju ovojnicu pravaca. No $g$ je tzv. $(\max,+)$ konvolucija triju nizova, a za proizvoljne nizove ne znamo je izračunati bitno brže od $O(n^2)$, što je za $n = 3 \cdot 10^5$ previše. Pokazat ćemo da nam same vrijednosti $g_i$ uopće ne trebaju.</p>

<h3>2. Maksimum svih pravaca rastavlja se na tri dijela</h3>
<p>Neka je $M(t) = \max_{0 \le i \le 3n} F_i(t)$. Za fiksni $t$ uvedimo pokrate</p>
$$\begin{gathered}\hat a_x = a_x + tx,\quad \hat b_y = b_y + ty,\\ \hat c_z = c_z + tz.\end{gathered}$$
<p>Uvrstimo definiciju $F_i$ i uvučemo $i\,t = (x+y+z)\,t$ pod unutarnji maksimum:</p>
$$M(t) = \max_{i}\ \max_{x+y+z=i} (\hat a_x + \hat b_y + \hat c_z).$$
<p>Svaka trojka $(x,y,z)$ s $0 \le x,y,z \le n$ ima zbroj $x+y+z$ između $0$ i $3n$, pa se pojavljuje za točno jedan $i$. Vanjski i unutarnji maksimum zajedno zato prolaze po svim trojkama, bez ikakvog uvjeta:</p>
$$M(t) = \max_{0 \le x,y,z \le n} (\hat a_x + \hat b_y + \hat c_z).$$
<p>Izraz je zbroj triju članova od kojih svaki ovisi samo o jednoj varijabli, a varijable biramo nezavisno, pa je maksimum zbroja jednak zbroju maksimuma:</p>
$$M(t) = A(t) + B(t) + C(t),$$
$$\begin{gathered}A(t) = \max_x \hat a_x,\quad B(t) = \max_y \hat b_y,\\ C(t) = \max_z \hat c_z.\end{gathered}$$

<h3>3. Tko postiže maksimum</h3>
<p>Za fiksni $t$ označimo s $X(t)$ skup svih $x$ za koje je $\hat a_x = A(t)$ (skup <em>maksimizatora</em>), analogno $Y(t)$ i $Z(t)$, te s $I(t)$ skup svih $i$ za koje je $F_i(t) = M(t)$.</p>
<p><strong>Tvrdnja 1.</strong> $I(t)$ je skup svih zbrojeva $x + y + z$ u kojima je $x \in X(t)$, $y \in Y(t)$ i $z \in Z(t)$.</p>
<p><em>Dokaz.</em> ($\supseteq$) Neka su $x \in X(t)$, $y \in Y(t)$, $z \in Z(t)$ i $i = x+y+z$. Trojka $(x,y,z)$ jedna je od onih po kojima se računa $g_i$, pa je $g_i \ge a_x+b_y+c_z$ i</p>
$$\begin{aligned}F_i(t) &\ge \hat a_x + \hat b_y + \hat c_z \\ &= A(t)+B(t)+C(t) = M(t).\end{aligned}$$
<p>Kako je uvijek $F_i(t) \le M(t)$, vrijedi jednakost, tj. $i \in I(t)$.</p>
<p>($\subseteq$) Neka je $F_i(t) = M(t)$ i neka je $(x,y,z)$ trojka na kojoj se postiže $g_i$. Tada je $\hat a_x + \hat b_y + \hat c_z = A(t)+B(t)+C(t)$. Svaki je pribrojnik slijeva najviše jednak odgovarajućem pribrojniku zdesna, pa zbrojevi mogu biti jednaki samo ako su jednaki svi parovi: $x \in X(t)$, $y \in Y(t)$, $z \in Z(t)$. $\blacksquare$</p>
<p><strong>Posljedica.</strong> $F_i$ pobjeđuje u $t$ ako i samo ako je $I(t) = \{i\}$. Skup zbrojeva iz Tvrdnje 1 ima barem onoliko elemenata koliko i najveći od skupova $X(t)$, $Y(t)$, $Z(t)$ (fiksiramo li po jedan element iz druga dva skupa, različiti elementi trećega daju različite zbrojeve). Zato:</p>
<p style="margin-left:1em">$F_i$ pobjeđuje u $t$ $\iff$ $X(t) = \{x\}$, $Y(t) = \{y\}$, $Z(t) = \{z\}$ su jednočlani i $x+y+z = i$.</p>
<p>Preostaje razumjeti kako se skup $X(t)$ mijenja s $t$.</p>

<h3>4. Jedan niz: gornja konveksna ljuska</h3>
<p>Nacrtajmo točke $P_x = (x, a_x)$ za $x = 0, \ldots, n$. <em>Gornja konveksna ljuska</em> je najniža konkavna izlomljena crta $h$ nad segmentom $[0, n]$ koja prolazi iznad ili kroz sve točke (zamislimo konac napet odozgo preko čavlića). Njezini su <em>vrhovi</em> točke u kojima se crta lomi, zajedno s krajnjima: $v_0 = 0 &lt; v_1 &lt; \ldots &lt; v_k = n$. Brid $j$ spaja vrhove $v_{j-1}$ i $v_j$ i ima nagib</p>
$$\begin{gathered}s_j = \frac{a_{v_j} - a_{v_{j-1}}}{v_j - v_{j-1}},\\ s_1 &gt; s_2 &gt; \ldots &gt; s_k.\end{gathered}$$
<p>Nagibi strogo padaju jer je crta konkavna, a točke koje leže na bridu, ali nisu mjesto loma, ne brojimo kao vrhove. Vrijedi $a_x \le h(x)$ za sve $x$, s jednakošću u vrhovima.</p>
<p><strong>Tvrdnja 2.</strong> Dogovorno neka je $s_0 = +\infty$ i $s_{k+1} = -\infty$.</p>
<ul>
<li>Ako je $-s_j &lt; t &lt; -s_{j+1}$ za neki $0 \le j \le k$, onda je $X(t) = \{v_j\}$.</li>
<li>Ako je $t = -s_j$ za neki $1 \le j \le k$, onda $X(t)$ sadrži i $v_{j-1}$ i $v_j$ (ima barem dva elementa).</li>
</ul>
<p><em>Dokaz.</em> Promotrimo funkciju $h(u) + tu$ na $[0, n]$. Ona je po dijelovima linearna, a na bridu $j$ ima nagib $s_j + t$. U prvom slučaju je $s_1 + t, \ldots, s_j + t &gt; 0$ i $s_{j+1} + t, \ldots, s_k + t &lt; 0$: funkcija strogo raste do $v_j$ i nakon toga strogo pada, pa se njezin maksimum postiže jedino u $u = v_j$. Za svaki cijeli $x \ne v_j$ zato vrijedi</p>
$$\begin{aligned}a_x + tx &\le h(x) + tx \\ &&lt; h(v_j) + t v_j = a_{v_j} + t v_j,\end{aligned}$$
<p>pa je $v_j$ jedini maksimizator. U drugom slučaju funkcija raste do $v_{j-1}$, konstantna je na bridu $j$ (nagib $s_j + t = 0$) i zatim pada; maksimum se postiže na cijelom bridu, a u njegovim krajevima je $a = h$, pa su i $v_{j-1}$ i $v_j$ maksimizatori. $\blacksquare$</p>
<p>Riječima: dok $t$ raste od $-\infty$ do $+\infty$, jedinstveni maksimizator „skače” po vrhovima ljuske slijeva nadesno, $v_0 \to v_1 \to \ldots \to v_k$. Skok s $v_{j-1}$ na $v_j$ događa se u <em>prijelomnoj vrijednosti</em> $t = -s_j$, i samo u tim vrijednostima maksimizator nije jedinstven. Točke koje nisu vrhovi ljuske nikad nisu jedini maksimizator.</p>

<h3>5. Tri niza zajedno</h3>
<p>Izgradimo gornje ljuske za sva tri niza i skupimo sve njihove prijelomne vrijednosti (negativne nagibe bridova) u jedan sortirani popis <em>različitih</em> brojeva $\tau_1 &lt; \tau_2 &lt; \ldots &lt; \tau_r$. Oni dijele pravac realnih brojeva na $r + 1$ otvorenih intervala $(-\infty, \tau_1), (\tau_1, \tau_2), \ldots, (\tau_r, +\infty)$.</p>
<ul>
<li>Ako je $t = \tau_q$, barem jedan od skupova $X(t), Y(t), Z(t)$ ima dva ili više elemenata (Tvrdnja 2), pa po posljedici Tvrdnje 1 u tom $t$ nitko ne pobjeđuje.</li>
<li>Unutar jednog otvorenog intervala nema prijelomnih vrijednosti nijedne ljuske, pa su sva tri maksimizatora jedinstvena i ne mijenjaju se. U cijelom intervalu pobjeđuje isti indeks $i = x + y + z$.</li>
</ul>
<p>Pobjednika je, dakle, točno $r + 1$, po jedan za svaki interval. Odredimo ih redom. Za $t &lt; \tau_1$ sva su tri maksimizatora u početnom vrhu $0$, pa pobjeđuje $i = 0$. Kad $t$ prijeđe preko $\tau_q$, u svakoj ljusci koja ima brid nagiba $-\tau_q$ maksimizator skoči s lijevog na desni kraj tog brida, tj. poveća se za duljinu brida po osi $x$ (označimo je $dx$); u ljuskama koje takav brid nemaju ne mijenja se ništa. Indeks pobjednika zato poraste za <strong>zbroj duljina $dx$ svih bridova nagiba $-\tau_q$</strong> (može ih biti jedan, dva ili tri – najviše jedan po ljusci). Nakon $\tau_r$ sva su tri maksimizatora u $n$ i pobjeđuje $i = 3n$.</p>
<p>Iz toga slijedi algoritam:</p>
<ol>
<li>Za svaki od triju nizova izgradi gornju konveksnu ljusku i zapiši njezine bridove kao vektore $(dx, dy)$.</li>
<li>Sve bridove poredaj po padajućem nagibu $dy/dx$ (to je rastući $t = -dy/dx$).</li>
<li>Kreni od $i = 0$ i označi ga kao pobjednika. Prolazi bridove redom i svaki put dodaj $dx$ na $i$; kad završi skupina bridova jednakog nagiba, označi trenutačni $i$ kao pobjednika.</li>
<li>Ispiši sve indekse iz $[0, 3n]$ koji nisu označeni.</li>
</ol>
<p><strong>Geometrijsko tumačenje.</strong> Postupak iz koraka 2 i 3 upravo je gradnja <em>zbroja Minkowskog</em> triju konkavnih izlomljenih crta: bridovi se nižu po padajućem nagibu, a bridovi jednakog nagiba stapaju se u jedan dulji brid. Dobivena crta je gornja konveksna ljuska točaka $(i, g_i)$, a pobjednici su njezini vrhovi. To je ono što službeno rješenje naziva „graf kao zbroj konveksnih ljuski”: $M(t)$ mijenja nagib točno u prijelomnim vrijednostima triju ljuski. Uočimo da pritom nismo izračunali nijedan $g_i$ izvan vrhova.</p>

<h3>6. Primjer</h3>
<p>U prvom primjeru je $a = (3,1,8,7)$, $b = (9,1,3,1)$, $c = (5,1,1,6)$.</p>
<ul>
<li>Ljuska niza $a$: vrhovi $0, 2, 3$; bridovi $(dx,dy) = (2, 5)$ nagiba $\tfrac52$ i $(1, -1)$ nagiba $-1$.</li>
<li>Ljuska niza $b$: vrhovi $0, 3$ (točka $(2,3)$ leži ispod dužine od $(0,9)$ do $(3,1)$); brid $(3,-8)$ nagiba $-\tfrac83$.</li>
<li>Ljuska niza $c$: vrhovi $0, 3$; brid $(3, 1)$ nagiba $\tfrac13$.</li>
</ul>
<p>Po padajućem nagibu: $\tfrac52\ (dx=2)$, $\tfrac13\ (dx=3)$, $-1\ (dx=1)$, $-\tfrac83\ (dx=3)$. Svi su nagibi različiti, pa su pobjednici $0,\ 2,\ 5,\ 6,\ 9$, a odgovor su preostali indeksi $1, 3, 4, 7, 8$.</p>
<p>U drugom primjeru svaka ljuska ima jedan brid $(1,1)$ nagiba $1$. Sva tri brida imaju isti nagib i stapaju se u jedan brid od $0$ do $3$: pobjednici su samo $0$ i $3$, a odgovor je $1, 2$. Doista, $F_i(t) = i\,t + 3 + i$; za $t &lt; -1$ pobjeđuje $F_0$, za $t &gt; -1$ pobjeđuje $F_3$, a u $t = -1$ sve su četiri funkcije jednake.</p>

<h3>7. Implementacija</h3>
<p><strong>Gradnja ljuske.</strong> Točke su već sortirane po $x$, pa koristimo stog (kao u algoritmu „monotonog lanca”). Točke dodajemo slijeva nadesno; prije dodavanja točke $R$ gledamo zadnje dvije točke $P$, $Q$ na stogu i izbacujemo $Q$ dok god $Q$ nije strogo iznad dužine $PR$. To provjeravamo predznakom vektorskog produkta</p>
$$\begin{aligned}(Q - P) \times (R - P) = {} & (q - p)(a_r - a_p) \\ & - (a_q - a_p)(r - p):\end{aligned}$$
<p>ako je $\ge 0$, skretanje $P \to Q \to R$ je ulijevo ili su točke kolinearne, pa $Q$ nije mjesto loma i izbacujemo ga. Svaka točka jednom uđe na stog i najviše jednom izađe, pa je gradnja linearna.</p>
<p>(Kad bismo kolinearne točke ostavili na ljusci, odgovor bi ostao isti: susjedni bridovi jednakog nagiba ionako završe u istoj skupini u koraku 3.)</p>
<p><strong>Usporedba nagiba.</strong> Nagibi su razlomci, pa ih uspoređujemo unakrsnim množenjem: budući da su $dx_1, dx_2 &gt; 0$, vrijedi</p>
$$\frac{dy_1}{dx_1} &gt; \frac{dy_2}{dx_2} \iff dy_1 \cdot dx_2 &gt; dy_2 \cdot dx_1.$$
<p>Kako je $|dy| \le 10^9$ i $dx \le 3 \cdot 10^5$, umnošci su po apsolutnoj vrijednosti najviše $3 \cdot 10^{14}$ i stanu u 64-bitni cijeli broj (isto vrijedi i za vektorski produkt pri gradnji ljuske). Pomični zarez ne smijemo koristiti: o tome jesu li dva nagiba <em>točno</em> jednaka ovisi je li neki indeks pobjednik.</p>
<p><strong>Spajanje.</strong> Bridovi svake ljuske već su poredani po padajućem nagibu, pa tri popisa spajamo kao u sortiranju spajanjem (<code>std::merge</code>) u linearnom vremenu; sortiranje svih bridova u $O(n \log n)$ jednako je dobro.</p>

<h3>8. Rubni slučajevi</h3>
<ul>
<li><strong>Nema nijedne <code>NeVeR_LosEs</code> funkcije.</strong> Ako su svi nizovi strogo konkavni i svih $3n$ nagiba je različito (npr. $n = 1$, $a = (0,1)$, $b = (0,2)$, $c = (0,3)$), svi indeksi pobjeđuju. Tada ispisujemo $0$ i prazan drugi redak.</li>
<li><strong>Jednaki nagibi u različitim ljuskama</strong> – najčešći izvor pogreške: mjesto između dvaju bridova jednakog nagiba nije vrh. U tom se $t$ dva maksimizatora mijenjaju istodobno, pa „međuzbroj” nikad nije jedini maksimizator.</li>
<li><strong>Konstantni ili aritmetički nizovi</strong>: ljuska ima samo jedan brid $(n, a_n - a_0)$.</li>
<li>Indeksi $0$ i $3n$ uvijek pobjeđuju (za dovoljno mali, odnosno dovoljno velik $t$), pa nikad nisu u odgovoru.</li>
</ul>

<h3>9. Složenost</h3>
<p>Gradnja triju ljuski je $O(n)$, spajanje bridova $O(n)$ (ukupno ih je najviše $3n$), šetnja i ispis $O(n)$. Ukupno $O(n)$ vremena i memorije.</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($n \le 8$; slučajni, konkavni, aritmetički i konstantni nizovi, male vrijednosti radi jednakih nagiba) protiv brute forcea koji $g_i$ računa po definiciji u $O(n^3)$ i za svaki $i$ egzaktnim razlomcima provjerava postoji li $t$ u kojem je $F_i$ strogo najveća; 3 velika testa s $n = 3 \cdot 10^5$ (konkavni nizovi s mnogo jednakih nagiba, slučajni nizovi, mješavina) – najviše 0,21 s uz ograničenje od 1 s.''',
}
