# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 4: Taipei, zadatak B "Bocchi the Rock"."""

PROBLEM = {
    'letter': 'B',
    'title': 'Bocchi the Rock',
    'title_hr': 'Bocchi the Rock',
    'slug': 'B_bocchi_the_rock',
    'tl': '10 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Zadana je kružnica koju $n$ različitih točaka na njoj dijeli na $n$ lukova. Tvoj je zadatak odrediti broj valjanih bojenja koja zadovoljavaju određene uvjete. Svaka točka na kružnici može biti obojena crveno ili plavo, a svaki luk žuto ili ružičasto. Između točaka iste boje mogu se dodavati tetive, uz ograničenje da tetiva ne smije spajati crvenu i plavu točku. Nikoje se dvije tetive ne smiju sjeći. Uz to, svaka točka smije biti spojena s najviše jednom tetivom. Nakon što se dodaju sve tetive, krug je tim tetivama podijeljen na više područja.</p>
<p>Bojenje je <em>dobro</em> ako je tetive moguće dodati tako da svako područje dobivene podjele bude jednobojno. Područje je jednobojno ako ne sadrži lukove obiju boja.</p>
<p>Cilj je izračunati broj takvih dobrih bojenja, uzimajući u obzir unaprijed zadane boje nekih točaka i lukova.</p>
<p>Izračunaj broj valjanih bojenja modulo $998\,244\,353$ ako su zadane početne boje nekih točaka i lukova.</p>
<h3>Ulaz</h3>
<p>U prvom je retku cijeli broj $n$ ($2 \le n \le 5 \cdot 10^4$). U drugom je retku niz znakova $s = s_1 s_2 \ldots s_{2n}$ koji opisuje boje lukova i točaka.</p>
<p>Za svaki neparni $i$ znak $s_i$ može biti samo „<code>Y</code>”, „<code>P</code>” ili „<code>?</code>”, što redom znači da je $\frac{i+1}{2}$-ti luk žut (<em>yellow</em>), ružičast (<em>pink</em>) ili da može biti bilo koje od tih dviju boja.</p>
<p>Za svaki parni $i$ znak $s_i$ može biti samo „<code>R</code>”, „<code>B</code>” ili „<code>?</code>”, što redom znači da je $\frac{i}{2}$-ta točka crvena (<em>red</em>), plava (<em>blue</em>) ili da može biti bilo koje od tih dviju boja.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s jednim cijelim brojem: brojem valjanih bojenja modulo $998\,244\,353$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>2
????</pre>
<p>Izlaz 1:</p>
<pre>12</pre>
<p>Ulaz 2:</p>
<pre>3
??YR?B</pre>
<p>Izlaz 2:</p>
<pre>4</pre>
<p>Ulaz 3:</p>
<pre>5
YBYRPBYRYB</pre>
<p>Izlaz 3:</p>
<pre>0</pre>
<h3>Napomena</h3>
<p>U prvom primjeru $12$ valjanih bojenja su: <code>YBYB</code>, <code>YBYR</code>, <code>YRYB</code>, <code>YRYR</code>, <code>PBPB</code>, <code>PBPR</code>, <code>PRPB</code>, <code>PRPR</code>, <code>YBPB</code>, <code>YRPR</code>, <code>PBYB</code>, <code>PRYR</code>.</p>
<p>Za drugi primjer sljedeće slike pomažu u razumijevanju.</p>
<div style="overflow-x:auto">
<svg viewBox="0 0 330 118" width="330" height="118" xmlns="http://www.w3.org/2000/svg" style="max-width:100%;height:auto;font-family:monospace;font-size:11px">
<g fill="none" stroke-width="3">
<path d="M19.6 77 A42 42 0 0 1 56 14" stroke="#aaaaaa"/>
<path d="M56 14 A42 42 0 0 1 92.4 77" stroke="#e0b030"/>
<path d="M92.4 77 A42 42 0 0 1 19.6 77" stroke="#aaaaaa"/>
<path d="M128.6 77 A42 42 0 0 1 165 14" stroke="#e060d0"/>
<path d="M165 14 A42 42 0 0 1 201.4 77" stroke="#e0b030"/>
<path d="M201.4 77 A42 42 0 0 1 128.6 77" stroke="#e0b030"/>
<path d="M237.6 77 A42 42 0 0 1 274 14" stroke="#e060d0"/>
<path d="M274 14 A42 42 0 0 1 310.4 77" stroke="#e0b030"/>
<path d="M310.4 77 A42 42 0 0 1 237.6 77" stroke="#e060d0"/>
</g>
<line x1="165" y1="14" x2="128.6" y2="77" stroke="#333333" stroke-width="1.5" stroke-dasharray="4 3"/>
<circle cx="56" cy="14" r="5.5" fill="#ffffff" stroke="#666666" stroke-width="1.5"/>
<circle cx="92.4" cy="77" r="5.5" fill="#c00000"/>
<circle cx="19.6" cy="77" r="5.5" fill="#4472c4"/>
<circle cx="165" cy="14" r="5.5" fill="#4472c4"/>
<circle cx="201.4" cy="77" r="5.5" fill="#c00000"/>
<circle cx="128.6" cy="77" r="5.5" fill="#4472c4"/>
<circle cx="274" cy="14" r="5.5" fill="#4472c4"/>
<circle cx="310.4" cy="77" r="5.5" fill="#c00000"/>
<circle cx="237.6" cy="77" r="5.5" fill="#4472c4"/>
<g fill="#222222" style="text-anchor:middle">
<text x="56" y="30">?</text><text x="80" y="76">R</text><text x="32" y="76">B</text><text x="80" y="44">Y</text><text x="32" y="44">?</text><text x="56" y="98">?</text>
<text x="171" y="31">B</text><text x="189" y="76">R</text><text x="141" y="82">B</text><text x="189" y="44">Y</text><text x="138" y="40">P</text><text x="165" y="98">Y</text>
<text x="274" y="30">B</text><text x="298" y="76">R</text><text x="250" y="76">B</text><text x="298" y="44">Y</text><text x="250" y="44">P</text><text x="274" y="98">P</text>
</g>
</svg>
</div>
<p>Lijeva slika prikazuje kružnicu prije bojenja; srednja slika prikazuje valjano bojenje <code>PBYRYB</code>, u kojem dvije točke obojene s <code>B</code> možemo spojiti tetivom i time dokazati da je bojenje <em>dobro</em>; desna slika prikazuje bojenje <code>PBYRPB</code> koje nije valjano.</p>
''',
    'hints': [
        r'''
<p>Zaboravi na trenutak brojenje i gledaj jedno potpuno obojeno kolo. Koje točke uopće <em>moraju</em> dobiti tetivu? Pogledaj točku kojoj su dva susjedna luka različitih boja i točku kojoj su susjedni lukovi iste boje. Što se može reći o dvama krajevima iste tetive: koja dva luka završe u istom području s jedne, a koja s druge strane tetive?</p>
''',
        r'''
<p>Važne su samo točke u kojima se boja luka mijenja („prijelazi”). Njih treba <em>sve</em> spariti tetivama koje se ne sijeku, i to samo točke iste boje. Prijelazi naizmjence idu žuto→ružičasto pa ružičasto→žuto. Kad niz slova <code>R</code>/<code>B</code> na kružnici ima takvo sparivanje bez križanja? Pokušaj svakom drugom slovu zamijeniti boju i sjeti se pravilno ugniježđenih zagrada.</p>
''',
        r'''
<p>Uvjet se svodi na jedan zbroj: prijelazu žuto→ružičasto daj težinu $+1$ ako je točka crvena i $-1$ ako je plava, prijelazu ružičasto→žuto obrnuto, a ostalim točkama $0$. Bojenje je dobro točno kad je zbroj svih težina $0$. Težina točke ovisi samo o njoj i o dvama susjednim lukovima – kako prebrojati kružne nizove s lokalnim težinama i zadanim zbrojem? (Matrice $2 \times 2$ čiji su elementi polinomi, umnožak metodom „podijeli pa vladaj” i brzo množenje polinoma.)</p>
''',
    ],
    'tips': [
        r'''<strong>Najprije karakterizacija, pa brojenje.</strong> Kad se broje objekti za koje „postoji” neka konstrukcija (ovdje skup tetiva), prvi je korak uvjet postojanja zamijeniti uvjetom koji se čita izravno iz objekta – po mogućnosti jednim brojem koji je zbroj lokalnih doprinosa.''',
        r'''<strong>Sparivanje bez križanja jednakih slova.</strong> Niz nad dvoslovnom abecedom može se bez križanja potpuno spariti u parove jednakih slova točno onda kad je broj slova <code>R</code> na neparnim mjestima jednak broju slova <code>R</code> na parnim mjestima. Trik: zamijeni slova na parnim mjestima, pa „jednaki susjedi” postaju „različiti susjedi”, a to je obično poništavanje $+1$ i $-1$.''',
        r'''<strong>Lokalne težine + zadani zbroj = umnožak matrica polinoma.</strong> Ako je stanje malo (ovdje boja luka, $2$ stanja), a traži se broj nizova po vrijednosti zbroja, svaki korak je mala matrica polinoma; umnožak $n$ takvih matrica računa se metodom „podijeli pa vladaj” uz NTT u $O(n \log^2 n)$. Kružni niz zatvara se tragom matrice.''',
        r'''Negativne eksponente (Laurentove polinome) najlakše je izbjeći tako da se svaki faktor pomnoži s $x$; na kraju se umjesto koeficijenta uz $x^0$ čita koeficijent uz $x^n$.''',
    ],
    'solution': r'''
<p><strong>Napomena.</strong> Službeni slajdovi s rješenjima za ovaj zadatak sadrže samo oznaku „TODO”, tj. autori rješenje nisu objavili. Rješenje u nastavku je vlastito: sve tvrdnje su dokazane u detaljnom rješenju, a kod je provjeren protiv brute forcea koji radi izravno po definiciji.</p>
<p>Točka $i$ leži između luka $i$ i luka $i+1$ (ciklički). Točku zovemo <em>prijelazom</em> ako su joj susjedni lukovi različitih boja. Za tetivu $u$–$v$ područje s jedne njezine strane sadrži lukove $u+1$ i $v$, a s druge lukove $u$ i $v+1$. Odatle slijedi: svaki prijelaz mora biti kraj tetive, drugi kraj te tetive također je prijelaz, a tetive između točaka koje nisu prijelazi mogu se izbaciti. Bojenje je dakle dobro ako i samo ako se prijelazi mogu potpuno spariti tetivama bez križanja tako da su u svakom paru točke iste boje; tada je automatski svako područje jednobojno.</p>
<p>Neka su boje prijelaza redom po kružnici $c_1, \ldots, c_{2k}$. Takvo sparivanje postoji ako i samo ako je broj crvenih na neparnim mjestima jednak broju crvenih na parnim mjestima (sparene točke uvijek su na mjestima različite parnosti; obratno, ako je uvjet ispunjen, postoje dva susjedna prijelaza iste boje, sparimo ih i nastavimo indukcijom). Vrste prijelaza (žuto→ružičasto, ružičasto→žuto) izmjenjuju se, pa parnost mjesta možemo zamijeniti vrstom prijelaza. Definiramo težinu točke: $0$ ako nije prijelaz; za prijelaz žuto→ružičasto $+1$ ako je crvena i $-1$ ako je plava; za prijelaz ružičasto→žuto obrnuto. <strong>Bojenje je dobro ako i samo ako je zbroj težina jednak $0$.</strong></p>
<p>Brojenje: točki $i$ pridružimo matricu $M_i$ dimenzija $2 \times 2$ (redak = boja luka $i$, stupac = boja luka $i+1$) čiji su elementi polinomi u $x$: za svaku dopuštenu boju točke pribrojimo $x^{1 + \text{težina}}$, a element je $0$ ako luk $i+1$ ne smije imati boju stupca. Odgovor je koeficijent uz $x^n$ u tragu umnoška $M_1 M_2 \cdots M_n$. Umnožak računamo metodom „podijeli pa vladaj” uz NTT u $O(n \log^2 n)$.</p>
''',
    'detailed': r'''
<p><strong>Napomena.</strong> U službenim slajdovima uz ovaj zadatak piše samo „TODO”, pa je cijela analiza u nastavku vlastita (ista kao u sažetom rješenju), sa svim dokazima.</p>
<h3>1. Oznake</h3>
<p>Ulaz redom navodi: luk $1$, točka $1$, luk $2$, točka $2$, …, luk $n$, točka $n$, i onda se krug zatvara. Dakle <strong>točka $i$ leži između luka $i$ i luka $i+1$</strong>, pri čemu je luk $n+1$ zapravo luk $1$. Boju luka $i$ označimo s $a_i \in \{\text{Y}, \text{P}\}$, a boju točke $i$ s $b_i \in \{\text{R}, \text{B}\}$.</p>
<p>Točku $i$ zovemo <em>prijelazom</em> ako je $a_i \ne a_{i+1}$. Prijelaz je vrste Y→P ako je $a_i = \text{Y}$, $a_{i+1} = \text{P}$, a inače vrste P→Y. Kad obilazimo kružnicu, boja luka se na svakom prijelazu promijeni, pa se vrste prijelaza <em>izmjenjuju</em> (nakon Y→P sljedeći je nužno P→Y), a kako se nakon punog kruga vraćamo na početnu boju, prijelaza ima paran broj, $2k$.</p>
<h3>2. Što točno radi jedna tetiva</h3>
<p><strong>Lema 1.</strong> Neka je $u$–$v$ tetiva u nekom skupu tetiva koje se ne sijeku i od kojih iz svake točke izlazi najviše jedna. Tada područje uz tetivu s jedne strane sadrži lukove $u+1$ i $v$, a područje uz tetivu s druge strane lukove $u$ i $v+1$.</p>
<p><em>Dokaz.</em> Tetiva dijeli krug na dva dijela: u jednom su lukovi $u+1, u+2, \ldots, v$, u drugom svi ostali. Pogledajmo prvi dio i sasvim malu okolinu točke $u$ u njemu: ona je omeđena tetivom i početkom luka $u+1$. Iz točke $u$ ne izlazi nijedna druga tetiva, pa tu okolinu ništa ne siječe – tetiva i luk $u+1$ rub su istog područja. Kako se nijedna tetiva ne siječe s $u$–$v$, cijela tetiva s te strane graniči s jednim jedinim područjem. Isti argument u točki $v$ pokazuje da to područje sadrži i luk $v$. Druga strana je simetrična: tamo uz $u$ leži luk $u$, a uz $v$ luk $v+1$. $\blacksquare$</p>
<p>Iz leme čitamo sve što nam treba o dobrom bojenju i skupu tetiva koji ga potvrđuje:</p>
<ul>
<li><strong>(A) Svaki prijelaz mora biti kraj neke tetive.</strong> Ako iz točke $i$ ne izlazi tetiva, mala okolina točke $i$ nije ničim presječena, pa su lukovi $i$ i $i+1$ u istom području. Za prijelaz su ti lukovi različitih boja – područje ne bi bilo jednobojno.</li>
<li><strong>(B) Tetiva iz prijelaza završava u prijelazu suprotne vrste.</strong> Po lemi 1 za tetivu $u$–$v$ mora vrijediti $a_{u+1} = a_v$ i $a_u = a_{v+1}$. Ako je $u$ prijelaz, tj. $a_u \ne a_{u+1}$, onda je $a_{v+1} = a_u \ne a_{u+1} = a_v$, pa je i $v$ prijelaz. Ako je $u$ vrste Y→P ($a_u = \text{Y}$, $a_{u+1} = \text{P}$), onda je $a_v = \text{P}$, $a_{v+1} = \text{Y}$, tj. $v$ je vrste P→Y.</li>
<li><strong>(C) Tetive između dviju točaka koje nisu prijelazi su suvišne.</strong> Za takvu tetivu vrijedi $a_u = a_{u+1}$, pa područja s obje njezine strane sadrže luk iste boje. Oba su jednobojna, dakle iste boje; ako tetivu izbrišemo, ta se dva područja spoje u jedno koje je i dalje jednobojno, a ostala se područja ne mijenjaju.</li>
</ul>
<p>Zaključak: ako je bojenje dobro, postoji skup tetiva u kojem su krajevi tetiva <em>točno svi prijelazi</em>. To je <em>potpuno sparivanje</em> prijelaza (svaki je prijelaz u točno jednom paru) bez križanja u kojem su sparene točke iste boje (jer tetiva smije spajati samo točke iste boje).</p>
<h3>3. Obrat: takvo sparivanje je i dovoljno</h3>
<p>Pretpostavimo da su prijelazi potpuno spareni tetivama koje se ne sijeku i spajaju točke iste boje. Tvrdimo da je svako područje jednobojno.</p>
<p>Prvo, svaka tetiva $u$–$v$ spaja prijelaze suprotnih vrsta: prijelazi koji leže s jedne strane tetive spareni su međusobno (inače bi se neka tetiva sjekla s $u$–$v$), pa ih je paran broj; vrste se po kružnici izmjenjuju, pa su $u$ i $v$, između kojih je paran broj prijelaza, suprotnih vrsta. Tada je $a_{u+1} = a_v$ i $a_u = a_{v+1}$ (npr. za $u$ vrste Y→P: $a_{u+1} = \text{P} = a_v$ i $a_u = \text{Y} = a_{v+1}$).</p>
<p>Drugo, obiđimo rub bilo kojeg područja. Rub se sastoji od lukova i tetiva. S luka na sljedeći dio ruba prelazimo u nekoj točki: ako iz nje ne izlazi tetiva, ona nije prijelaz i sljedeći je luk iste boje; ako iz nje izlazi tetiva, rub nastavlja po tetivi do njezina drugog kraja i tamo se vraća na luk koji je, prema upravo pokazanom (to su baš parovi lukova iz leme 1), iste boje kao luk s kojeg smo sišli. Boja se dakle duž ruba nikad ne mijenja, pa je područje jednobojno. $\blacksquare$</p>
<p>Dobili smo: <strong>bojenje je dobro ako i samo ako se prijelazi mogu potpuno spariti bez križanja u parove točaka iste boje.</strong> Posebno, ako prijelaza nema (svi lukovi iste boje), bojenje je dobro bez ijedne tetive.</p>
<h3>4. Kada takvo sparivanje postoji</h3>
<p>Neka su prijelazi redom po kružnici $t_1, t_2, \ldots, t_{2k}$ s bojama $c_1, \ldots, c_{2k}$. Definirajmo predznak
$$e_j = (-1)^j \cdot \begin{cases} +1, & c_j = \text{R} \\ -1, & c_j = \text{B} \end{cases}$$</p>
<p><strong>Lema 2.</strong> Potpuno sparivanje bez križanja u parove iste boje postoji ako i samo ako je $e_1 + e_2 + \cdots + e_{2k} = 0$.</p>
<p><em>Dokaz.</em> ($\Rightarrow$) Ako su $t_i$ i $t_j$ ($i \lt j$) spareni, prijelazi $t_{i+1}, \ldots, t_{j-1}$ spareni su međusobno, pa ih je paran broj i $j - i$ je neparan. Faktori $(-1)^i$ i $(-1)^j$ su suprotni, a boje jednake, pa je $e_i + e_j = 0$. Zbroj po svim parovima je $0$.</p>
<p>($\Leftarrow$) Indukcija po $k$. Za $k = 0$ nema se što sparivati. Neka je $k \ge 1$ i zbroj jednak $0$. Tada među brojevima $e_j$ ima i $+1$ i $-1$, pa negdje na kružnici postoje dva <em>susjedna</em> prijelaza s različitim predznacima: $e_j \ne e_{j+1}$ za neki $j \lt 2k$, ili $e_{2k} \ne e_1$. U oba su slučaja faktori $(-1)^{\ldots}$ ta dva susjeda suprotni (i $2k$ i $1$ su različite parnosti), pa različiti predznaci znače <em>jednake boje</em>. Ta dva susjedna prijelaza spojimo tetivom; između njih nema drugih prijelaza, pa ta tetiva ne smeta nijednoj tetivi među preostalima. Izbacimo ih. Preostalih $2k-2$ prijelaza prenumeriramo redom: svima se indeks promijeni za isti broj ($0$, $1$ ili $2$), pa se svi predznaci ili ne mijenjaju ili svi promijene; zbroj je i dalje $0$ (izbacili smo $+1$ i $-1$). Po pretpostavci indukcije ostatak se može spariti. $\blacksquare$</p>
<p>Tko poznaje zagrade prepoznat će ideju: ako slovima na parnim mjestima zamijenimo boju, „spari dva jednaka susjeda” postaje „poništi susjedne <code>R</code> i <code>B</code>”, a niz se tako može potpuno poništiti točno kad ima jednako slova <code>R</code> i <code>B</code>.</p>
<h3>5. Uvjet kao zbroj lokalnih težina</h3>
<p>Faktor $(-1)^j$ ovisi o rednom broju prijelaza, što je nezgodno za brojenje. No vrste prijelaza se izmjenjuju, pa svi prijelazi na neparnim mjestima imaju jednu vrstu, a svi na parnim drugu. Zato $(-1)^j$ smijemo zamijeniti s „$+1$ za vrstu Y→P, $-1$ za vrstu P→Y” – time se u najgorem slučaju svi predznaci istodobno promijene, što ne utječe na uvjet „zbroj je $0$”. Definiramo <em>težinu</em> $w_i$ točke $i$:</p>
<ul>
<li>$w_i = 0$ ako točka nije prijelaz ($a_i = a_{i+1}$);</li>
<li>za prijelaz Y→P: $w_i = +1$ ako je točka crvena, $w_i = -1$ ako je plava;</li>
<li>za prijelaz P→Y: $w_i = -1$ ako je točka crvena, $w_i = +1$ ako je plava.</li>
</ul>
<p><strong>Bojenje je dobro ako i samo ako je $w_1 + w_2 + \cdots + w_n = 0$.</strong> (Slučaj bez prijelaza je uključen: tada su sve težine $0$.) Bitno je da $w_i$ ovisi samo o $a_i$, $a_{i+1}$ i $b_i$.</p>
<p>Provjera na primjerima. U trećem primjeru lukovi su Y, Y, P, Y, Y, a točke B, R, B, R, B. Prijelazi su točka $2$ (Y→P, crvena, $+1$) i točka $3$ (P→Y, plava, $+1$); zbroj je $2 \ne 0$, pa je odgovor $0$ – doista, jedina dva prijelaza različitih su boja i ne mogu se spojiti. U prvom primjeru: ako su lukovi iste boje, svako od $4$ bojenja točaka je dobro ($2 \cdot 4 = 8$); ako su različiti, obje su točke prijelazi suprotnih vrsta i zbroj je $0$ točno kad su iste boje ($2 \cdot 2 = 4$); ukupno $12$.</p>
<h3>6. Brojenje: matrice polinoma</h3>
<p>Trebamo broj načina da izaberemo dopuštene boje $a_1, \ldots, a_n$ i $b_1, \ldots, b_n$ tako da je zbroj težina $0$. Zamislimo da kružnicu obilazimo redom i pamtimo samo boju trenutnog luka (dva stanja) te dosadašnji zbroj težina. Zbroj pamtimo kao eksponent formalne varijable $x$: bojenju sa zbrojem $m$ pridružimo $x^m$, pa se pri nadovezivanju eksponenti zbrajaju, tj. polinomi se množe.</p>
<p>Da izbjegnemo negativne eksponente, svaku težinu povećamo za $1$: točka doprinosi $x^{w_i + 1} \in \{x^0, x^1, x^2\}$, a tražimo ukupni eksponent $n$ umjesto $0$.</p>
<p>Točki $i$ pridružimo matricu $M_i$ dimenzija $2 \times 2$ čiji je element $M_i[c][d]$ polinom: zbroj $x^{w_i+1}$ po svim dopuštenim bojama točke $i$, uz pretpostavku da luk $i$ ima boju $c$, a luk $i+1$ boju $d$. Ako luk $i+1$ ne smije imati boju $d$, element je $0$. Neka su $r, p \in \{0, 1\}$ oznake smije li točka $i$ biti crvena odnosno plava. Tada je (ako je boja $d$ dopuštena)
$$M_i[\text{Y}][\text{Y}] = M_i[\text{P}][\text{P}] = (r + p)\,x,$$
$$M_i[\text{Y}][\text{P}] = r\,x^2 + p,$$
$$M_i[\text{P}][\text{Y}] = r + p\,x^2.$$</p>
<p>Po definiciji množenja matrica, koeficijent uz $x^m$ u elementu $[c][d]$ umnoška $M_1 M_2 \cdots M_n$ broji načine da se oboje točke $1, \ldots, n$ i lukovi $2, \ldots, n+1$ tako da luk $1$ ima boju $c$, luk $n+1$ boju $d$, a zbroj pomaknutih težina je $m$. Luk $n+1$ je luk $1$, pa mora biti $c = d$: zbrajamo dijagonalne elemente (<em>trag</em> matrice). Ograničenje na boju luka $1$ provjereno je u matrici $M_n$ (njezin stupac je boja luka $n+1 = 1$), pa se nedopuštena boja luka $1$ ne može pojaviti na dijagonali. Dakle
$$\text{odgovor} = [x^n]\ \operatorname{tr}\left(M_1 M_2 \cdots M_n\right),$$
naravno modulo $998\,244\,353$.</p>
<h3>7. Brzo računanje umnoška</h3>
<p>Množimo li matrice redom slijeva nadesno, $i$-ti korak množi polinome stupnja do $2i$ s polinomima stupnja $2$, što je ukupno $O(n^2)$ operacija s velikom konstantom – za $n = 5 \cdot 10^4$ to je reda $10^{10}$, previše rizično. Umjesto toga koristimo <em>podijeli pa vladaj</em>: umnožak matrica na intervalu $[l, r)$ dobijemo tako da rekurzivno izračunamo umnožak lijeve i desne polovice i ta dva rezultata pomnožimo. Elementi umnoška na intervalu duljine $L$ su polinomi stupnja najviše $2L$.</p>
<p>Dva polinoma stupnja $\approx 2L$ množimo pomoću NTT-a (<em>number theoretic transform</em>, inačica brze Fourierove transformacije koja računa egzaktno modulo prostog broja $998\,244\,353 = 119 \cdot 2^{23} + 1$, s primitivnim korijenom $3$): polinome izvrijednimo u $N$ točaka ($N$ je potencija broja $2$ veća od stupnja umnoška), vrijednosti pomnožimo točku po točku i inverznom transformacijom vratimo koeficijente, sve u $O(N \log N)$. Za umnožak dviju matrica $2 \times 2$ transformiramo svih $8$ ulaznih polinoma, u svakoj točki pomnožimo dvije brojčane matrice $2 \times 2$ i napravimo samo $4$ inverzne transformacije. Za male stupnjeve (ispod $32$) brže je obično školsko množenje.</p>
<p>Složenost: $T(n) = 2\,T(n/2) + O(n \log n)$, dakle $O(n \log^2 n)$ vremena i $O(n)$ memorije po razini. Najveća transformacija ima duljinu $2^{17}$ (stupanj umnoška je $2n \le 10^5$). Dubina rekurzije je samo $\log_2 n \approx 16$, pa nema opasnosti od prelijevanja stoga.</p>
<h3>8. Rubni slučajevi i detalji</h3>
<ul>
<li>Svi lukovi iste boje: nema prijelaza, sva bojenja točaka su dobra – formula to pokriva jer su tada svi faktori oblika $(r+p)\,x$.</li>
<li>$n = 2$: lukovi $1$ i $2$ susjedni su u objema točkama; matrice to obrađuju bez posebnog slučaja jer točka $2$ ima stupac „luk $1$”.</li>
<li>Tetiva između susjednih točaka je dopuštena i ponekad nužna (odsijeca jedan jedini luk); u dokazu leme 2 upravo takve „susjedne” parove prijelaza spajamo prve.</li>
<li>Polinomi u svim elementima matrice imaju isti formalni stupanj ($2L$ za interval duljine $L$; vodeći koeficijenti smiju biti $0$), što pojednostavljuje kod.</li>
<li>Pri školskom množenju i u NTT domeni zbroj dvaju umnožaka brojeva manjih od $2^{30}$ stane u 64-bitni tip bez predznaka, pa se ostatak uzima tek nakon zbrajanja.</li>
</ul>
''',
    'verified': r'''uzorci 3/3; 300 slučajnih malih testova ($2 \le n \le 7$, različit udio upitnika) protiv brute forcea koji za svako bojenje isproba sve skupove tetiva izravno po definiciji; 3 velika testa s $n = 5 \cdot 10^4$ (najviše 0.43 s uz ograničenje od 10 s).''',
}
