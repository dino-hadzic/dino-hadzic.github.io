# -*- coding: utf-8 -*-
"""2nd Universal Cup, Stage 2: SPb – F. Forward-Capturing Pawns"""

PROBLEM = {
    'letter': 'F',
    'title': 'Forward-Capturing Pawns',
    'title_hr': 'Pješaci koji tuku ravno naprijed',
    'slug': 'F_forward_capturing_pawns',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p><em>U mnogim kombinatornim igrama već i sitna promjena pravila može potpuno izmijeniti „krajolik” igre. Šah nije iznimka. Pješak je inače jedina šahovska figura koja ne tuče onako kako se kreće: pješaci se kreću ravno naprijed, a tuku dijagonalno. No što bi se dogodilo kad te razlike ne bi bilo?</em></p>
<p><em>Igra bi sigurno bila bitno drugačija od šaha koji poznajemo. Ne bi bilo zatvorenih pješačkih struktura jer se pješake uopće ne bi moglo blokirati. Štoviše, u našem „novom” šahu postoji samo jedan način da se zaustavi pješak koji napreduje: uzeti ga. Zato nema „zatvorenih” (u klasičnom smislu) pozicija. Isto tako, nikako se ne može stvoriti par udvojenih pješaka.</em></p>
<p><em>Jasno je da bi takva promjena potpuno izmijenila način na koji igramo šah u svakoj fazi partije: u otvaranju, središnjici i završnici. Tvoj je zadatak istražiti kako promjena utječe na najjednostavniji dio teorije završnica: završnice kralja i pješaka protiv kralja.</em></p>
<p>Sva ostala pravila ostaju ista. Trebaš razmatrati samo <em>razumne</em> pozicije. Pozicija je razumna ako i samo ako vrijede svi sljedeći uvjeti:</p>
<ol>
<li>Sve tri figure (bijeli kralj, bijeli pješak, crni kralj) nalaze se na međusobno različitim poljima.</li>
<li>Bijeli pješak nije ni u $1.$ ni u $8.$ redu.</li>
<li>Ako je na potezu bijeli, crni kralj nije u šahu. Ako je na potezu crni, bijeli kralj nije u šahu. Posebno, kraljevi ne mogu stajati na susjednim poljima (susjednima po stranici ili po vrhu).</li>
</ol>
<p>Ovdje treba uočiti dvije važne stvari. Prvo, <strong>ako je pješak u $2.$ redu, on kontrolira dva polja ispred sebe</strong>. Dakle, pješak tuče <em>točno</em> onako kako se kreće. Na primjer, pješak na <code>c2</code> kontrolira oba polja <code>c3</code> i <code>c4</code>. Promotri sljedeću poziciju (u svim dijagramima <code>K</code> je bijeli kralj, <code>P</code> bijeli pješak, a <code>k</code> crni kralj):</p>
<pre>8 . . . . . . . .&#10;7 . . . . . . . .&#10;6 K . . . . . . .&#10;5 . . . . . . . .&#10;4 k . . . . . . .&#10;3 . . . . . . . .&#10;2 P . . . . . . .&#10;1 . . . . . . . .&#10;  a b c d e f g h</pre>
<p style="text-align:center"><em>Razumna je samo ako je na potezu crni. Crni je u šahu.</em></p>
<p>Ako je na potezu bijeli, pozicija nije razumna jer je crni kralj u šahu. Ako je na potezu crni, pozicija je razumna i crni ima samo dva valjana poteza: <code>Kb3</code> i <code>Kb4</code>, jer polje <code>a3</code> kontrolira bijeli pješak, a polja <code>a5</code> i <code>b5</code> bijeli kralj.</p>
<p>Druga važna stvar: iako je gornja pozicija razumna (s crnim na potezu), ona nije <em>legalna</em> u uobičajenom smislu (dostižna iz početne pozicije legalnim nizom poteza). Ako malo razmisliš, postaje jasno da ne postoji prethodni potez koji je bijeli mogao odigrati. Sve su legalne pozicije razumne, ali nisu sve razumne pozicije legalne. Neformalno, razumne su pozicije one koje „na prvi pogled izgledaju legalno”. <strong>Izričito se traži da zadatak riješiš za razumne pozicije</strong>, pa neke pozicije u ulazu mogu biti nelegalne u uobičajenom smislu.</p>
<p>Kao što je već rečeno, sva uobičajena pravila igre ostaju ista. Ako je pješak u $2.$ redu, može se pomaknuti dva polja naprijed ako su oba ta polja prazna (ali, naravno, ne može preskočiti bijelog kralja). Kad pješak stigne u $8.$ red, može se promaknuti u damu, topa, lovca ili skakača. Pat i trostruko ponavljanje pozicije i dalje su remi. Smiješ pretpostaviti da pravilo $50$ poteza ne postoji (može se dokazati da dodavanje ili uklanjanje pravila $50$ poteza nikad ne mijenja ishod igre).</p>
<h3>Ulaz</h3>
<p>U prvom je retku cijeli broj $t$: broj pozicija koje treba razmotriti ($t \ge 1$). Sljedećih $t$ redaka opisuje pozicije.</p>
<p>Svaka je pozicija opisana ovako: polja na kojima su bijeli kralj, bijeli pješak i crni kralj (tim redom) te tko je na potezu („<code>w</code>” za bijelog ili „<code>b</code>” za crnog). Polja su opisana na uobičajeni način („<code>a</code>”–„<code>h</code>” za stupce i „<code>1</code>”–„<code>8</code>” za redove). Četiri riječi u retku odvojene su po jednim razmakom. Na kraju retka nema suvišnih razmaka. U slučaju nedoumice pogledaj primjer ulaza.</p>
<p>Sve su pozicije u ulazu razumne i međusobno različite. Pozicije koje se razlikuju samo po strani koja je na potezu smatraju se različitima.</p>
<h3>Izlaz</h3>
<p>Za svaku poziciju iz ulaza ispiši jedan redak: „<code>Win</code>” ako bijeli pobjeđuje, a „<code>Draw</code>” inače.</p>
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>6&#10;a2 d7 e7 w&#10;b6 d7 e7 b&#10;b6 d7 e7 w&#10;b5 a2 b2 w&#10;a6 a2 a4 b&#10;g6 g7 h8 b</pre>
<p>Izlaz:</p>
<pre>Draw&#10;Draw&#10;Win&#10;Win&#10;Draw&#10;Draw</pre>
<h3>Napomena</h3>
<p>Pozicije iz primjera, redom:</p>
<pre>8 . . . . . . . .&#10;7 . . . P k . . .&#10;6 . . . . . . . .&#10;5 . . . . . . . .&#10;4 . . . . . . . .&#10;3 . . . . . . . .&#10;2 K . . . . . . .&#10;1 . . . . . . . .&#10;  a b c d e f g h</pre>
<p>Bijeli na potezu, remi. Bijeli može promaknuti pješaka, ali će crni odmah uzeti nastalu figuru.</p>
<pre>8 . . . . . . . .&#10;7 . . . P k . . .&#10;6 . K . . . . . .&#10;5 . . . . . . . .&#10;4 . . . . . . . .&#10;3 . . . . . . . .&#10;2 . . . . . . . .&#10;1 . . . . . . . .&#10;  a b c d e f g h</pre>
<p>Crni na potezu, remi. Crni može odmah uzeti pješaka.</p>
<pre>8 . . . . . . . .&#10;7 . . . P k . . .&#10;6 . K . . . . . .&#10;5 . . . . . . . .&#10;4 . . . . . . . .&#10;3 . . . . . . . .&#10;2 . . . . . . . .&#10;1 . . . . . . . .&#10;  a b c d e f g h</pre>
<p>Bijeli na potezu, pobjeda. Bijeli igra <code>Kc7</code> i sigurno promiče pješaka. Uoči da je jedina razlika između ove i prethodne pozicije strana koja je na potezu.</p>
<pre>8 . . . . . . . .&#10;7 . . . . . . . .&#10;6 . . . . . . . .&#10;5 . K . . . . . .&#10;4 . . . . . . . .&#10;3 . . . . . . . .&#10;2 P k . . . . . .&#10;1 . . . . . . . .&#10;  a b c d e f g h</pre>
<p>Bijeli na potezu, pobjeda. Bijeli igra <code>a4</code>, koristeći pravo da pješaka iz $2.$ reda pomakne dva polja naprijed.</p>
<pre>8 . . . . . . . .&#10;7 . . . . . . . .&#10;6 K . . . . . . .&#10;5 . . . . . . . .&#10;4 k . . . . . . .&#10;3 . . . . . . . .&#10;2 P . . . . . . .&#10;1 . . . . . . . .&#10;  a b c d e f g h</pre>
<p>Crni na potezu, remi. Crni igra <code>Kb3</code> i u sljedećem potezu uzima pješaka.</p>
<pre>8 . . . . . . . k&#10;7 . . . . . . P .&#10;6 . . . . . . K .&#10;5 . . . . . . . .&#10;4 . . . . . . . .&#10;3 . . . . . . . .&#10;2 . . . . . . . .&#10;1 . . . . . . . .&#10;  a b c d e f g h</pre>
<p>Crni na potezu, remi. Crni nema legalnih poteza, ali njegov kralj nije u šahu. To je dakle pat i pozicija je po definiciji remi.</p>
''',
    'hints': [
        r'''
<p>Koliko uopće ima različitih pozicija? Tri figure na $64$ polja i dvije mogućnosti za stranu na potezu – to je premalo da bi se isplatilo tražiti pametna šahovska pravila. Što sve treba dodati u „poziciju” da bi opis igre bio potpun i nakon što pješak stigne u $8.$ red?</p>
''',
        r'''
<p>Igra može trajati beskonačno (kraljevi šeću naprijed-natrag), pa obična rekurzija s memoizacijom ne radi. Kreni od kraja: koje su pozicije <em>sigurno</em> dobivene za bijelog bez ikakvog računanja? Kako iz njih dobiti pozicije koje su dobivene u jednom potezu, u dva, …?</p>
''',
        r'''
<p>Retrogradna analiza: crni na potezu je izgubljen ako je matiran ili ako <em>svi</em> njegovi potezi vode u dobivene pozicije (brojač preostalih poteza); bijeli na potezu pobjeđuje ako <em>neki</em> njegov potez vodi u izgubljenu poziciju crnog. Sve što se tako ne označi je remi. Pazi na pat, na uzimanje nebranjene figure, na pješaka u $2.$ redu i na to da kralj ne može pobjeći „duž linije” topa ili dame.</p>
''',
    ],
    'tips': [
        r'''<strong>Igra s ciklusima → retrogradna analiza.</strong> Kad se pozicije mogu ponavljati, ishod se ne računa rekurzijom unaprijed, nego BFS-om unatrag od završnih pozicija: „postoji potez u izgubljeno” označava dobiveno, „svi potezi vode u dobiveno” (brojač izlaznog stupnja padne na $0$) označava izgubljeno, a sve neoznačeno je remi.''',
        r'''<strong>Proširi prostor stanja umjesto da dokazuješ teoriju.</strong> Umjesto oslanjanja na tvrdnje poput „kralj i dama uvijek dobivaju” jeftinije je i sigurnije promaknutu figuru jednostavno ubaciti u stanje i pustiti isti algoritam da sve izračuna.''',
        r'''<strong>Kod implementacije pravila igre napiši jednu funkciju „napada li figura polje”</strong> i iz nje izvedi sve ostalo (šah, legalnost poteza kralja, razumnost pozicije). Posebno pazi na „rendgenski” napad: kralj koji bježi duž linije topa/dame i dalje je napadnut jer njegovo staro polje više ne zaklanja liniju.''',
        r'''Kad je prostor stanja malen (ovdje oko $2{,}6$ milijuna), izračunaj odgovor za <em>sva</em> stanja jednom, a upite rješavaj čitanjem iz tablice. Druga implementacija istih pravila (drugačije napisana) usporedbom na svim stanjima otkriva gotovo svaku pogrešku u pravilima.''',
    ],
    'solution': r'''
<p>Ovo je klasičan zadatak iz teorije igara. Pravilo trostrukog ponavljanja ne mijenja ishod – ono samo čini sve partije konačnima – pa igru promatramo kao igru na grafu pozicija u kojoj je beskonačna partija remi.</p>
<p>Rješenje je <strong>retrogradna analiza</strong>. Treba imati na umu da je pat remi (a ne poraz) i vrlo pažljivo implementirati sva šahovska pravila, i stara i nova: pješak tuče ravno naprijed, iz $2.$ reda kontrolira dva polja, promiče se u bilo koju od četiri figure, crni kralj smije uzeti nebranjenu figuru itd.</p>
<p>Ako implementacija ne stane u vremensko ograničenje, pomažu sljedeće činjenice:</p>
<ul>
<li>pozicija se lako kodira jednim brojem;</li>
<li>zrcaljenje s obzirom na okomitu os ne mijenja ishod;</li>
<li>odgovori se mogu unaprijed izračunati.</li>
</ul>
<p>Može se pokušati i sastaviti potpun popis pravila koja određuju ishod, no to je vrlo teško. Na primjer, nije točno da bijeli pobjeđuje u svakoj poziciji u kojoj je pješak branjen i nema neposredne opasnosti od pata.</p>
''',
    'detailed': r'''
<h3>1. Igra kao graf pozicija</h3>
<p>Crni ima samo kralja, pa nikad ne može matirati: jedini mogući ishodi su pobjeda bijelog i remi. Bijeli pobjeđuje ako može <em>iznuditi mat</em>, tj. ako ima strategiju kojom, ma što crni igrao, nakon konačno mnogo poteza crni bude matiran. Sve ostalo je remi: pat, dva gola kralja (crni je uzeo bijelu figuru), kralj s lovcem ili skakačem protiv kralja, ili partija u kojoj se crni može braniti unedogled.</p>
<p><strong>Zašto trostruko ponavljanje ne treba posebno modelirati.</strong> Ako bijeli može iznuditi mat, može to učiniti i bez ponavljanja pozicija: uvijek igra potez koji vodi u poziciju s najmanjim „brojem poteza do mata”, taj se broj svakim njegovim potezom strogo smanjuje, pa se nijedna pozicija ne može ponoviti. Ako ne može iznuditi mat, partija ionako završava remijem (ponavljanjem ili trajanjem unedogled, što je za nas isto). Zato igru smijemo promatrati kao igru na usmjerenom grafu pozicija u kojoj beskonačna partija vrijedi kao remi. Isti argument pokazuje i da pravilo $50$ poteza nije bitno za algoritam.</p>
<h3>2. Stanja</h3>
<p>Pozicija s pješakom nije dovoljna za opis cijele igre, jer se pješak može promaknuti. Zato je stanje petorka</p>
$$(\text{vrsta figure},\ \text{polje bijelog kralja},\ \text{polje figure},\ \text{polje crnog kralja},\ \text{strana na potezu}),$$
<p>gdje je vrsta figure pješak, skakač, lovac, top ili dama. Stanja ima najviše $5 \cdot 64^3 \cdot 2 = 2\,621\,440$ i kodiramo ih jednim cijelim brojem (polje je broj $8 \cdot \text{red} + \text{stupac}$). Stanja u kojima je bijela figura uzeta ne trebamo pamtiti: ona su uvijek remi.</p>
<p>Moglo bi se pokušati izbjeći promaknute figure tvrdnjom „kralj i dama (ili top) protiv kralja uvijek pobjeđuju, osim ako crni odmah uzme figuru ili je pat”. Tvrdnja jest točna, ali ju je teže dokazati nego programirati: kad su promaknute figure dio stanja, isti algoritam sam izračuna sve, uključujući i to da su završnice s lovcem i skakačem uvijek remi. Promocija je tada običan potez iz stanja s pješakom u stanje s drugom vrstom figure.</p>
<h3>3. Pravila, precizno</h3>
<p>Sve se svodi na jednu funkciju: <em>napada li bijela figura na polju $x$ polje $t$</em>.</p>
<ul>
<li><strong>Pješak</strong> napada polje neposredno ispred sebe. Ako je u $2.$ redu, napada i polje dva reda ispred, ali samo ako na polju između ne stoji bijeli kralj (pješak tuče točno onako kako se kreće, a preko vlastitog kralja ne može).</li>
<li><strong>Skakač</strong> napada polja na „L” udaljenosti; nitko mu ne može smetati.</li>
<li><strong>Lovac, top, dama</strong> napadaju duž dijagonala, odnosno redova i stupaca, do prve zauzete figure. Jedina figura koja može zakloniti liniju je bijeli kralj.</li>
</ul>
<p>Zašto crnog kralja ne brojimo kao prepreku? Funkciju koristimo u dvije svrhe. Kad pitamo je li crni kralj u šahu, polje $t$ je njegovo polje, a ono je kraj linije, ne prepreka. Kad pitamo smije li crni kralj stati na $t$, kralj je već napustio staro polje, pa ono više ništa ne zaklanja. To je bitno: kralj koji od topa bježi duž istog reda i dalje je u šahu („rendgenski” napad). Da smo staro polje kralja ostavili kao prepreku, takav bi se bijeg pogrešno smatrao legalnim.</p>
<p><strong>Razumno stanje.</strong> Tri različita polja; kraljevi nisu susjedni; pješak je u redovima $2$–$7$; ako je na potezu bijeli, figura ne napada crnog kralja. Bijeli kralj ne može biti u šahu ni od čega osim od crnog kralja, pa za crnog na potezu nema dodatnog uvjeta. Isti uvjeti (bez uvjeta o redu) vrijede za promaknute figure.</p>
<p><strong>Potezi crnog.</strong> Crni kralj ide na susjedno polje $t$ ako $t$ nije polje bijelog kralja niti je s njim susjedno i ako vrijedi jedno od ovoga:</p>
<ul>
<li>$t$ je polje bijele figure – tada je uzima. Uvjet da $t$ nije susjedno bijelom kralju upravo znači da figura nije branjena (brani je jedino kralj). Nastaje remi.</li>
<li>$t$ je prazno i bijela figura ga ne napada.</li>
</ul>
<p>Ako crni nema nijedan legalan potez, a u šahu je – to je <strong>mat</strong> (pobjeda bijelog); ako nije u šahu – to je <strong>pat</strong> (remi).</p>
<p><strong>Potezi bijelog.</strong> Kralj ide na susjedno polje koje nije zauzeto vlastitom figurom i nije susjedno crnom kralju. Pješak ide jedno polje naprijed ako ono nije zauzeto; iz $2.$ reda može i dva polja ako su oba prazna; dolaskom u $8.$ red pretvara se u jednu od četiri figure po izboru. Ostale figure kreću se uobičajeno, do prve prepreke. Bijeli nikad ne može uzeti crnog kralja jer u razumnom stanju s bijelim na potezu crni nije u šahu. Ako bijeli nema legalnih poteza (npr. kralj u kutu iza vlastitog pješaka), to je također pat.</p>
<h3>4. Retrogradna analiza</h3>
<p>Budući da graf pozicija ima cikluse, vrijednosti ne možemo računati rekurzijom „unaprijed” – ona bi se vrtjela u krug. Umjesto toga krećemo od pozicija čiji je ishod očit i širimo se unatrag. Svako stanje je ili <em>označeno</em> (bijeli pobjeđuje) ili neoznačeno. Za svako stanje s crnim na potezu držimo brojač $c$ = broj legalnih poteza crnog za koje još <em>nije</em> poznato da vode u označeno stanje.</p>
<ol>
<li><strong>Početak.</strong> Za svako razumno stanje s crnim na potezu izbrojimo legalne poteze (uključujući uzimanje figure) i to upišemo u $c$. Ako je $c = 0$ i crni je u šahu, stanje je mat: označimo ga i stavimo u red.</li>
<li><strong>Vadimo stanje iz reda.</strong>
<ul>
<li>Ako je to stanje $T$ s crnim na potezu (crni je izgubljen): svako stanje $W$ s bijelim na potezu iz kojeg postoji bijeli potez u $T$ je dobiveno – bijeli jednostavno odigra taj potez. Ako $W$ još nije označeno, označimo ga i stavimo u red.</li>
<li>Ako je to stanje $W$ s bijelim na potezu (bijeli pobjeđuje): za svako stanje $T$ s crnim na potezu iz kojeg crni može doći u $W$ smanjimo $c(T)$ za jedan. Ako $c(T)$ padne na $0$, crni iz $T$ više nema nijedan potez kojim izbjegava dobivena stanja: označimo $T$ i stavimo ga u red.</li>
</ul></li>
<li>Kad se red isprazni, označena stanja su pobjede bijelog, a sva ostala remi.</li>
</ol>
<p>Uoči kako su pat i uzimanje figure riješeni bez posebnih slučajeva. Pat ima $c = 0$ od početka, ali nije u šahu, pa se u koraku 1 ne označi, a kasnije se ne može označiti jer mu se brojač nikad ne smanjuje. Potez kojim crni uzima figuru vodi u stanje koje nije u tablici i nikad se ne označi, pa brojač takvog stanja nikad ne padne na $0$ – crni ima siguran remi.</p>
<h3>5. Dokaz točnosti</h3>
<p><strong>Označeno $\Rightarrow$ bijeli pobjeđuje.</strong> Indukcijom po redoslijedu označavanja. Mat je pobjeda. Stanje bijelog označeno je jer postoji potez u ranije označeno stanje crnog, koje je po pretpostavci dobiveno. Stanje crnog označeno je kad su svi njegovi legalni potezi (ima ih barem jedan, inače bi se brojač morao smanjiti s nule) vodili u ranije označena stanja bijelog. Budući da se svako stanje oslanja samo na ranije označena, iznuđeni niz je konačan i završava matom.</p>
<p><strong>Neoznačeno $\Rightarrow$ remi.</strong> Promotrimo stanja nakon završetka algoritma. Iz neoznačenog stanja bijelog nijedan potez ne vodi u označeno stanje crnog (inače bi bijelo stanje bilo označeno kad je to crno stanje izvađeno iz reda). Iz neoznačenog stanja crnog koje nije ni mat ni pat postoji potez koji je ili uzimanje figure ili vodi u neoznačeno stanje bijelog (inače bi brojač pao na $0$). Crni dakle ima strategiju: uvijek igraj takav potez. Tada partija zauvijek ostaje u neoznačenim stanjima (ili završi remijem), a mat je označeno stanje, pa do mata nikad ne dolazi. $\square$</p>
<h3>6. Potezi unatrag</h3>
<p>Algoritam treba <em>prethodnike</em> stanja. Umjesto da pamtimo sve bridove grafa, generiramo „poteze unatrag”.</p>
<p><strong>Prethodnici stanja $W$ (bijeli na potezu).</strong> Crni je zadnji igrao kraljem, bez uzimanja (figura je još na ploči). Dakle, kandidati su stanja u kojima crni kralj stoji na nekom polju $p$ susjednom njegovu sadašnjem polju, a sve ostalo je isto. Tvrdimo: <em>svako takvo razumno stanje jest prethodnik</em>. Naime, potez $p \to$ sadašnje polje je legalan točno kad odredišno polje nije susjedno bijelom kralju, nije zauzeto i nije napadnuto – a to su upravo uvjeti razumnosti stanja $W$, koje već znamo da vrijede. Ovdje se ponovno koristi to da napadnutost polja ne ovisi o tome odakle je crni kralj došao (odjeljak 3). Obrnuto, svaki legalan potez crnog bez uzimanja daje razumno stanje. Zato se brojač $c(T)$ smanjuje točno jednom za svaki legalan potez bez uzimanja.</p>
<p><strong>Prethodnici stanja $T$ (crni na potezu).</strong> Bijeli je zadnji igrao:</p>
<ul>
<li>kraljem: kralj je stajao na polju susjednom sadašnjem;</li>
<li>pješakom: pješak je stajao jedno polje niže (ako time ne bi bio u $1.$ redu) ili, ako je sada u $4.$ redu, dva polja niže, uz uvjet da je polje između prazno;</li>
<li>promocijom: ako je figura (skakač, lovac, top, dama) u $8.$ redu, prethodnik je i stanje s <em>pješakom</em> na polju ispod nje;</li>
<li>figurom: skakač i klizeće figure kreću se simetrično, pa su polja s kojih je figura mogla doći upravo polja na koja sada može otići (do prve prepreke – bijelog ili crnog kralja).</li>
</ul>
<p>Svaki kandidat mora biti razumno stanje s bijelim na potezu (posebno, crni u njemu ne smije biti u šahu), a legalnost samog poteza slijedi iz razumnosti stanja $T$ na isti način kao gore. Važno je provjeravati razumnost <em>kandidata</em>, a ne samo odredišta: pomak bijelog kralja može otvoriti liniju vlastitoj figuri (otkriveni šah), što je dopušteno u $T$, ali crni ne smije biti u šahu prije poteza bijelog.</p>
<h3>7. Zašto ne popis „šahovskih pravila”</h3>
<p>Primamljivo je pokušati s nekoliko pravila poput „bijeli pobjeđuje ako kralj brani pješaka”. Evo pozicije koja to ruši: bijeli kralj <code>a6</code>, pješak <code>b6</code>, crni kralj <code>b8</code>, bijeli na potezu. Pješak je branjen i tri je reda od promocije, a pozicija je ipak remi. Primjerice, nakon <code>b7+</code> crni igra <code>Ka8</code>: promociju na <code>b8</code> crni kralj uzima (bijeli kralj s <code>a6</code> ne brani <code>b8</code>), <code>Kb6</code> je pat, polje <code>a7</code> bijelom kralju nije dostupno, a svaki drugi potez kraljem ostavlja pješaka nebranjenim. Program pokazuje da ni ostali prvi potezi bijelog ne pobjeđuju. Takvih iznimaka ima mnogo, osobito uz rub ploče, pa je iscrpna analiza jedini pouzdan put.</p>
<h3>8. Složenost i ubrzanja</h3>
<p>Svako stanje ulazi u red najviše jednom, a obrada stanja generira najviše nekoliko desetaka poteza unatrag (kralj $8$, dama najviše $27$), svaki uz provjeru razumnosti u $O(1)$ koraka (najviše $7$ polja duž linije). Ukupno je to nekoliko desetaka milijuna jednostavnih operacija – oko $0{,}15$ s – neovisno o $t$; svaki upit je zatim jedno čitanje iz tablice. Memorija: dva polja od po $2{,}6$ milijuna bajtova i red.</p>
<p>Službeno rješenje spominje i ubrzanja ako je implementacija sporija: zrcaljenje ploče oko okomite osi (stupac $a \leftrightarrow h$, $b \leftrightarrow g$, …) ne mijenja ishod, pa je dovoljno analizirati pozicije s pješakom u stupcima $a$–$d$; a budući da razumnih pozicija s pješakom ima samo $332\,912$, cijela se tablica odgovora može izračunati unaprijed i ugraditi u kod. Uz gornju implementaciju ništa od toga nije potrebno.</p>
<h3>9. Rubni slučajevi</h3>
<ul>
<li>Pješak u $2.$ redu daje šah i kralju dva polja ispred sebe; dvokorak nije moguć ako je bijeli kralj na bilo kojem od ta dva polja.</li>
<li>Promocija neposredno uz crnog kralja: figuru na nebranjenom polju crni odmah uzima (prvi primjer). Ponekad je bolje promaknuti u topa nego u damu da se izbjegne pat – algoritam isprobava sve četiri figure.</li>
<li>Pat crnog (šesti primjer) i pat bijelog su remi.</li>
<li>Ulaz može sadržavati pozicije koje nisu dostižne u pravoj partiji (crni u šahu od pješaka koji nije mogao doći na to polje); algoritam radi s razumnim, a ne s legalnim pozicijama, pa to nije problem.</li>
<li>Broj pozicija $t$ nije ograničen u tekstu, ali su pozicije različite, pa ih je najviše $332\,912$.</li>
</ul>
''',
    'verified': r'''uzorak 1/1; 300 slučajnih malih testova ($t \le 60$ razumnih pozicija, polovica s figurama blizu jedna drugoj) protiv brute forcea koji iste pozicije rješava neovisno napisanim pravilima i ponavljanjem prolaza unaprijed do fiksne točke; dodatno su odgovori uspoređeni na svih $332\,912$ razumnih pozicija ($250\,416$ pobjeda, $82\,496$ remija); 3 velika testa sa svim razumnim pozicijama u slučajnom poretku najviše $0{,}18$ s (ograničenje $2$ s).''',
}
