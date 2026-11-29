# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 2: SPb – zadatak I (Password)."""

PROBLEM = {
    'letter': 'I',
    'title': 'Password',
    'title_hr': 'Lozinka',
    'slug': 'I_password',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Nakon još jednog curenja osobnih podataka administrator servisa Pochta.com odlučio je postrožiti pravila za lozinke zaposlenika. Od sada se lozinka svakog zaposlenika mora sastojati od točno $n$ znakova, a među svaka tri uzastopna znaka mora se nalaziti znak koji nije slovo. Dodatno ograničenje je da znak koji nije slovo mora biti u sredini lozinke: jedan središnji znak ako je $n$ neparan, odnosno oba znaka najbliža sredini ako je $n$ paran.</p>
<p>Na primjer, za $n = 9$ ispravne su lozinke „<code>p4ss#or0s</code>” i „<code>1a2b34CD5</code>”. Lozinka „<code>1234a56bc</code>” nije ispravna jer peti znak ne smije biti slovo. Lozinka „<code>9ASE#orkd</code>” nije ispravna jer sadrži tri slova zaredom.</p>
<p>Za $n = 6$ ispravne su lozinke „<code>ab23bc</code>” i „<code>5a428E</code>”. Lozinke „<code>111e11</code>” i „<code>4sy1um</code>” nisu ispravne.</p>
<p>Zaposlenici se sada pitaju: koliko se najmanje, a koliko najviše znakova koji nisu slova može pojaviti u lozinci zadane duljine? Pomozi im da to otkriju.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se cijeli broj $n$: duljina lozinke ($1 \le n \le 1\,000\,000$).</p>
<h3>Izlaz</h3>
<p>Ispiši dva cijela broja odvojena razmakom: najmanji i najveći broj znakova koji nisu slova u lozinci.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>1</pre>
<p>Izlaz 1:</p>
<pre>1 1</pre>
<p>Ulaz 2:</p>
<pre>2</pre>
<p>Izlaz 2:</p>
<pre>2 2</pre>
<p>Ulaz 3:</p>
<pre>3</pre>
<p>Izlaz 3:</p>
<pre>1 3</pre>
''',
    'hints': [
        r'''
<p>Najveći broj je lagan: smeta li ijednom pravilu lozinka u kojoj uopće nema slova? Za najmanji broj prvo zaboravi pravilo o sredini: koliko najmanje znakova koji nisu slova treba niz duljine $m$ u kojem svaka tri uzastopna znaka sadrže barem jedan takav?</p>
''',
        r'''
<p>Podijeli niz duljine $m$ na $\lfloor m/3 \rfloor$ disjunktnih trojki uzastopnih znakova. Što to govori o donjoj granici i može li se ona dostići uzorkom „slovo, slovo, ne-slovo”?</p>
''',
        r'''
<p>Sredina je ionako zadana, pa je popuni znakovima koji nisu slova. Što ostaje lijevo i desno od nje? Utječu li ta dva dijela jedan na drugi i treba li ijedan od njih brinuti o trojkama koje prelaze preko sredine?</p>
''',
    ],
    'tips': [
        r'''<strong>Donja granica iz disjunktnih „prozora”.</strong> Kad uvjet kaže „svakih $k$ uzastopnih elemenata sadrži barem jedan označeni”, podijeli niz na $\lfloor m/k \rfloor$ disjunktnih blokova duljine $k$: svaki treba vlastiti označeni element, a periodični uzorak s označenim svakim $k$-tim elementom tu granicu dostiže.''',
        r'''<strong>Obvezni elementi kao pregrade.</strong> Element koji je unaprijed zadan i sam zadovoljava uvjet za sve što ga sadrži razdvaja zadatak na nezavisne dijelove; riješi svaki dio zasebno i zbroji.''',
        r'''Ne vjeruj formuli „odoka” (ovdje $\lfloor n/3 \rfloor$ ili $\lceil n/3 \rceil$): odgovor ne mora biti ni monoton po $n$. Brute force po svim $2^n$ rasporeda za $n \le 20$ piše se za dvije minute i odmah otkrije krivu formulu.''',
    ],
    'solution': r'''
<p>Ovo je najlakši zadatak natjecanja; riješile su ga gotovo sve ekipe.</p>
<p>Lozinku smijemo sastaviti isključivo od znakova koji nisu slova. Zato je najveći broj takvih znakova jednak $n$, duljini lozinke.</p>
<p>Zanemarimo li uvjet o sredini, treba nam barem $\lfloor n/3 \rfloor$ znakova koji nisu slova. Uvjet o sredini rješavamo tako da sredinu popunimo znakovima koji nisu slova; ostatak niza raspada se na dva dijela jednake duljine. Svaki je dio sam za sebe ekvivalentan slučaju bez uvjeta o sredini.</p>
<p>Ako je $c$ broj središnjih znakova ($c = 1$ za neparan, $c = 2$ za paran $n$) i $m = (n - c)/2$ duljina svakog dijela, odgovor je $$c + 2\left\lfloor \frac{m}{3} \right\rfloor \quad\text{i}\quad n.$$</p>
''',
    'detailed': r'''
<h3>1. Preformulacija</h3>
<p>Nije važno koji se točno znakovi koriste, nego samo je li pojedini znak slovo ili nije. Znak koji nije slovo (znamenku, <code>#</code> i slično) zvat ćemo kratko <em>ne-slovo</em> i označavati s <code>N</code>, a slovo s <code>S</code>. Lozinka je tada niz od $n$ oznaka <code>S</code>/<code>N</code> s dva pravila:</p>
<ul>
<li><strong>pravilo trojki:</strong> među svaka tri uzastopna znaka je barem jedan <code>N</code> – drugim riječima, nigdje ne stoje tri slova zaredom, tj. svaki neprekinuti niz slova ima duljinu najviše $2$;</li>
<li><strong>pravilo sredine:</strong> za neparan $n$ znak na poziciji $\frac{n+1}{2}$ je <code>N</code>, a za paran $n$ znakovi na pozicijama $\frac{n}{2}$ i $\frac{n}{2}+1$ su <code>N</code> (pozicije brojimo od $1$).</li>
</ul>
<p>Za $n \lt 3$ ne postoji nijedna trojka uzastopnih znakova, pa pravilo trojki tada ništa ne zahtijeva; ostaje samo pravilo sredine. Tražimo najmanji i najveći mogući broj oznaka <code>N</code>.</p>

<h3>2. Najveći broj</h3>
<p>Oba pravila samo <em>traže</em> ne-slova na nekim mjestima; nijedno pravilo ne traži slovo. Zato je niz od $n$ ne-slova (npr. lozinka od samih znamenki) uvijek ispravan: svaka trojka sadrži <code>N</code> i sredina je <code>N</code>. Više od $n$ ne-slova u nizu duljine $n$ ne može biti, pa je najveći broj točno $n$.</p>

<h3>3. Pomoćni zadatak: niz bez pravila sredine</h3>
<p>Neka je $f(m)$ najmanji broj ne-slova u nizu duljine $m$ koji zadovoljava samo pravilo trojki. Tvrdimo: $$f(m) = \left\lfloor \frac{m}{3} \right\rfloor.$$</p>
<p><strong>Donja granica.</strong> Neka je $q = \lfloor m/3 \rfloor$. Promotrimo trojke pozicija $(1,2,3)$, $(4,5,6)$, …, $(3q-2,\,3q-1,\,3q)$. Svaka od njih je trojka uzastopnih znakova, pa po pravilu trojki sadrži barem jedan <code>N</code>. Te su trojke međusobno <em>disjunktne</em> (nemaju zajedničku poziciju), pa isti <code>N</code> ne može „pokriti” dvije od njih. Dakle, ne-slova je barem $q$.</p>
<p><strong>Konstrukcija.</strong> Stavimo <code>N</code> točno na pozicije $3, 6, 9, \dots, 3q$, a sve ostalo neka budu slova: $$\texttt{SSN}\ \texttt{SSN}\ \dots\ \texttt{SSN}\ \underbrace{\texttt{S}\dots}_{m \bmod 3}$$ Prije prvog <code>N</code> stoje dva slova, između susjednih <code>N</code> po dva slova, a iza posljednjeg <code>N</code> ostaje $m \bmod 3 \le 2$ slova. Svaki niz slova ima duljinu najviše $2$, pa je pravilo trojki zadovoljeno, a upotrijebili smo točno $q$ ne-slova. Time je $f(m) = \lfloor m/3 \rfloor$. (Za $m \le 2$ dobivamo $f(m) = 0$: niz od najviše dva slova nema nijednu trojku.)</p>

<h3>4. Sredina dijeli lozinku na dva nezavisna dijela</h3>
<p>Neka je $c$ broj središnjih znakova: $c = 1$ za neparan $n$, $c = 2$ za paran $n$. Oni <em>moraju</em> biti ne-slova u svakoj ispravnoj lozinci, pa tu nemamo izbora. Lijevo od sredine ostaje $m = \frac{n-c}{2}$ znakova, i jednako toliko desno (u oba slučaja $n - c$ je paran broj, pa je $m$ cijeli broj). Lozinka dakle izgleda ovako: $$\underbrace{\;\cdots\;}_{m}\ \underbrace{\texttt{N}\ \text{ili}\ \texttt{NN}}_{c}\ \underbrace{\;\cdots\;}_{m}$$</p>
<p><strong>Donja granica.</strong> Uzmimo bilo koju ispravnu lozinku. Svaka trojka uzastopnih znakova koja cijela leži u lijevom dijelu ujedno je trojka uzastopnih znakova cijele lozinke, pa sadrži <code>N</code>. Lijevi dio, promatran kao samostalan niz duljine $m$, zato zadovoljava pravilo trojki i po odjeljku 3 sadrži barem $\lfloor m/3 \rfloor$ ne-slova. Isto vrijedi za desni dio. Lijevi dio, sredina i desni dio nemaju zajedničkih pozicija, pa se ti brojevi zbrajaju: svaka ispravna lozinka ima barem $$c + 2\left\lfloor \frac{m}{3} \right\rfloor$$ ne-slova.</p>
<p><strong>Konstrukcija.</strong> Treba pokazati da se ta granica dostiže, a jedina opasnost su trojke koje <em>nisu</em> cijele u jednom dijelu. No svaka takva trojka sadrži barem jedan središnji znak: trojka uzastopnih pozicija koja sadrži i znak lijevog i znak desnog dijela mora sadržavati sve između njih, dakle sredinu; a trojka koja viri iz jednog dijela, a ne ulazi u drugi, sadrži središnji znak po definiciji. Središnji znak je <code>N</code>, pa su sve takve trojke automatski u redu. To znači da dijelove smijemo popuniti <em>potpuno nezavisno</em>, svaki optimalno kao u odjeljku 3:</p>
<ul>
<li>lijevi dio: <code>SSN SSN … SSN</code> pa $m \bmod 3$ slova (ne-slova na pozicijama $3, 6, \dots$ lijevog dijela),</li>
<li>sredina: $c$ ne-slova,</li>
<li>desni dio: bilo koje optimalno popunjavanje, npr. zrcalna slika lijevog.</li>
</ul>
<p>Sve trojke unutar dijelova su ispravne zbog odjeljka 3, sve ostale zbog sredine, a ne-slova ima točno $c + 2\lfloor m/3 \rfloor$. Donja granica i konstrukcija se poklapaju, pa je to najmanji broj.</p>
<p>Primjer za $n = 9$: $c = 1$, $m = 4$, najmanje je $1 + 2\cdot 1 = 3$, a konstrukcija daje <code>SSNS N SNSS</code>. Lozinka „<code>p4ss#or0s</code>” iz teksta zadatka ima upravo $3$ ne-slova. Za $n = 6$: $c = 2$, $m = 2$, najmanje je $2 + 0 = 2$, npr. „<code>ab23bc</code>”.</p>

<h3>5. Zašto ne jednostavno $\lfloor n/3 \rfloor$?</h3>
<p>Uvjet o sredini stvarno poskupljuje lozinku i zbog njega odgovor nije ni monoton po $n$. Nekoliko prvih vrijednosti najmanjeg broja:</p>
<div style="overflow-x:auto"><table style="overflow-wrap:normal">
<tr><th>$n$</th><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td><td>11</td><td>12</td></tr>
<tr><th>najmanje</th><td>1</td><td>2</td><td>1</td><td>2</td><td>1</td><td>2</td><td>3</td><td>4</td><td>3</td><td>4</td><td>3</td><td>4</td></tr>
</table></div>
<p>Na primjer, za $n = 7$ vrijedi $\lfloor 7/3 \rfloor = 2$, ali odgovor je $3$: sredina je pozicija $4$, a lijevi dio (pozicije $1$–$3$) i desni dio (pozicije $5$–$7$) su svaki po jedna cijela trojka i svaki treba vlastiti <code>N</code>. Parni $n$ uvijek plaća dva središnja znaka, pa je za paran $n$ odgovor za jedan veći nego za $n - 1$.</p>

<h3>6. Rubni slučajevi</h3>
<ul>
<li>$n = 1$: jedini znak je sredina, odgovor <code>1 1</code>.</li>
<li>$n = 2$: oba znaka su sredina, odgovor <code>2 2</code>.</li>
<li>$n = 3$ i $n = 4$: $m = 1$, dijelovi su prekratki da bi sadržavali trojku, pa je najmanji broj jednak $c$ (odgovori <code>1 3</code> i <code>2 4</code>).</li>
</ul>
<p>Formula sve to pokriva bez posebnih grananja jer je $\lfloor m/3 \rfloor = 0$ za $m \le 2$.</p>

<h3>7. Implementacija i složenost</h3>
<p>Učitamo $n$, postavimo $c = 1$ ako je $n$ neparan, inače $c = 2$, izračunamo $m = (n - c)/2$ i ispišemo $c + 2\lfloor m/3 \rfloor$ i $n$. Cjelobrojno dijeljenje u C++-u za nenegativne brojeve upravo je $\lfloor\cdot\rfloor$. Vrijeme i memorija su $O(1)$; ograničenje $n \le 10^6$ nema nikakvu ulogu (svi brojevi stanu u <code>int</code>).</p>
''',
    'verified': r'''uzorci 3/3; 300 slučajnih malih testova ($n \le 22$, uključujući sve $n$ od $1$ do $22$) protiv brute forcea koji isproba svih $2^n$ rasporeda slovo/ne-slovo i izravno provjerava oba pravila; 3 velika testa ($n \approx 10^6$, $0.00$ s uz ograničenje $2$ s).''',
}
