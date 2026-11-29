# -*- coding: utf-8 -*-
PROBLEM = {
    'letter': 'G',
    'title': 'Game',
    'title_hr': 'Igra',
    'slug': 'G_game',
    'tl': '25 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Nova igra zvana Boundle igra se ovako. U svakom potezu igrač voditelju kaže niz znakova duljine $5$ sastavljen od velikih slova engleske abecede. Voditelj zatim odgovara nizom duljine $5$ sastavljenim od znakova <code>&lt;</code>, <code>=</code>, <code>&gt;</code>, koji za svaku poziciju govori kakav je abecedni poredak u odnosu na tajnu riječ koju je voditelj zamislio. Tajna riječ mora biti ista tijekom cijele igre i također se sastoji od velikih slova engleske abecede.</p>
<p>Dvije sestre, Yui i Ui, igrat će partiju Boundlea. Starija sestra Yui bit će voditeljica, a mlađa sestra Ui igračica. Ui ima skup od $n$ nizova koje će koristiti kao upite, a Yui je za svaki od tih $n$ nizova već unaprijed odredila fiksan odgovor. No evo obrata: budući da je Yui nepažljiva, zajamčeno je da zapravo ne postoji riječ koja se slaže sa svim njezinim unaprijed određenim odgovorima.</p>
<p>U svakom potezu Ui nasumično i jednoliko bira niz iz svojeg skupa koji još nije izabran i dobiva unaprijed određeni odgovor za taj niz. Za svaki $i$ od $1$ do $n$ izračunaj na koliko se načina igra može odigrati tako da Ui upravo nakon $i$-tog poteza shvati da odgovori njezine starije sestre Yui nisu konzistentni. Ui je dovoljno pametna: čim se odgovori prestanu slagati, ona odmah vidi da Yui zapravo nema nikakvu tajnu riječ na umu.</p>
<p>Primijeti da je zajamčeno sljedeće: ako Ui iskoristi sve nizove iz skupa, odgovori koje je dobila neće biti konzistentni.</p>
<p>Također, iz nekih tajanstvenih razloga, za razliku od izvorne igre, čak i ako su odgovori već suzili moguće tajne riječi na samo jednu mogućnost, igra se nastavlja sve dok se ne izaberu svi nizovi iz skupa ili dok odgovori ne postanu nekonzistentni.</p>
<h3>Ulaz</h3>
<p>U prvom je retku cijeli broj $n$ ($1 \le n \le 10^5$).</p>
<p>Slijedi $n$ redaka, a u svakom su dva niza znakova. Prvi niz pripada Uinom skupu nizova, a drugi je Yuin odgovor na njega.</p>
<p>Svi nizovi u Uinom skupu međusobno su različiti i sastoje se od pet velikih slova engleske abecede. Yuini odgovori su nizovi duljine $5$ koji sadrže samo znakove „<code>&lt;</code>”, „<code>=</code>” i „<code>&gt;</code>”.</p>
<p>Zajamčeno je da ne postoji riječ koja se slaže sa svim Yuinim odgovorima.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s $n$ cijelih brojeva, od kojih je $i$-ti broj načina na koje se igra može odigrati tako da Ui shvati da Yui laže upravo nakon $i$-tog poteza.</p>
<p>Sve brojeve ispiši modulo $998\,244\,353$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>2
FAKER &gt;&gt;&gt;&gt;&gt;
CHOVY =====</pre>
<p>Izlaz 1:</p>
<pre>0 2</pre>
<p>Ulaz 2:</p>
<pre>3
BVHUQ &gt;&lt;&gt;&gt;&lt;
YJCEQ &lt;&lt;&gt;&lt;&lt;
SXXWZ &gt;&gt;==&gt;</pre>
<p>Izlaz 2:</p>
<pre>1 4 0</pre>
<p>Ulaz 3:</p>
<pre>8
IFSXA &gt;&gt;&lt;&lt;=
ZAKDA &lt;&gt;=&gt;=
UZVAA &lt;&lt;&lt;&gt;=
MTACA &lt;&gt;&gt;&gt;=
RJKVA &lt;&gt;&lt;&lt;=
IOXOA &gt;=&lt;&lt;=
MRMHA &gt;&lt;&lt;&lt;=
BYFWA ==&lt;&gt;=</pre>
<p>Izlaz 3:</p>
<pre>0 16 108 396 816 720 0 0</pre>
<p>Ulaz 4:</p>
<pre>8
BRKPR &gt;&lt;=&lt;&gt;
VUCTO &lt;&lt;=&lt;=
PTCDB &lt;&lt;=&gt;&gt;
PHMGV &lt;&gt;&lt;&gt;&lt;
FGWHD &gt;&gt;&lt;&gt;&gt;
SUSFH &lt;&lt;&lt;&lt;&gt;
IOLDD &lt;&lt;&lt;&lt;&gt;
WJPXX &lt;&gt;&lt;&lt;&lt;</pre>
<p>Izlaz 4:</p>
<pre>0 14 120 444 744 360 0 0</pre>
''',
    'hints': [
        r'''
<p>Redoslijed poteza je manje važan nego što izgleda. Igra stane nakon $i$-tog poteza točno kad je <em>skup</em> prvih $i-1$ upita konzistentan, a skup prvih $i$ upita nije. Možeš li sve odgovore izraziti samo pomoću brojeva $f(k)$ = broj konzistentnih podskupova veličine $k$?</p>
''',
        r'''
<p>Svaki upit dopušta „kutiju” tajnih riječi: po svakoj poziciji interval slova. Podskup je konzistentan akko je presjek kutija neprazan – a presjek kutija je opet kutija. Kako bi svaku nepraznu kutiju prebrojio <em>točno jednom</em>, a da ne znaš koja je? Pomisli na jednu dimenziju: interval ima jednu točku više nego što ima parova susjednih točaka.</p>
''',
        r'''
<p>„Točke minus bridovi” u $5$ dimenzija daje $51^5 \approx 3.45\cdot 10^8$ ćelija s predznakom; ćelija koju pokriva $c$ upita doprinosi $\pm\binom{c}{k}$ broju $f(k)$. Broj pokrivanja svake ćelije daju višedimenzionalne prefiksne sume (sloj po sloj, da stane u memoriju), a zbroj $\sum_c h_c\binom{c}{k}$ za sve $k$ odjednom je jedna konvolucija.</p>
''',
    ],
    'tips': [
        r'''<strong>Od permutacija do podskupova.</strong> Kad se pita „u kojem se koraku slučajnog redoslijeda prvi put dogodi nešto monotono” (svojstvo koje se, jednom izgubljeno, ne vraća), dovoljno je prebrojiti podskupove svake veličine koji svojstvo još imaju; redoslijed se vraća množenjem faktorijelima.''',
        r'''<strong>Točke minus bridovi.</strong> Neprazan interval ima točno jednu točku više nego bridova, kutija u $d$ dimenzija ima naizmjeničnu sumu ćelija jednaku $1$, a stablo (šuma) ima vrhova minus bridova jednako broju komponenti. Tim se trikom „postoji li zajednička točka” pretvara u zbroj po ćelijama, koji se lako računa.''',
        r'''Zbroj oblika $f(k)=\sum_c h_c\binom{c}{k}$ za sve $k$ računa se jednom konvolucijom: raspiši $\binom{c}{k}=\frac{c!}{k!\,(c-k)!}$ i okreni jedno polje da razlika indeksa postane zbroj.''',
        r'''Ako višedimenzionalno polje ne stane u memoriju, obradi ga sloj po sloj po jednoj koordinati i u memoriji drži samo trenutni sloj; vremensko ograničenje od $25$ s uz malu abecedu je znak da se očekuje prolazak po svim $(2\cdot 26-1)^5$ ćelijama.''',
    ],
    'solution': r'''
<p><em>Napomena: u službenom tutorialu kampa za ovaj zadatak stoji samo „TODO”, pa objavljenog rješenja autora nema. Ovdje je rješenje koje smo sami izveli i lokalno provjerili; ograničenja ($25$ s, abeceda od $26$ slova, riječi duljine $5$) upućuju na to da je upravo ono i očekivano.</em></p>
<p>Znak <code>&lt;</code> na nekoj poziciji znači da je slovo tajne riječi manje od slova upita, <code>&gt;</code> da je veće, a <code>=</code> da je jednako. Svaki upit tako dopušta „kutiju” tajnih riječi (umnožak $5$ intervala slova), a skup upita je konzistentan akko je presjek njihovih kutija neprazan. Neka je $f(k)$ broj konzistentnih podskupova veličine $k$. Igra stane nakon $i$-tog poteza akko je skup prvih $i-1$ upita konzistentan, a prvih $i$ nije, pa je</p>
$$\begin{aligned}\text{odg}_i&=(i-1)!\cdot g(i),\\ g(i)&=(n-i+1)\,f(i-1)\\&\quad-i\,f(i).\end{aligned}$$
<p>Za $f$ koristimo „točke minus bridovi”: neprazan interval slova ima točno jednu točku više nego parova susjednih slova. Uvedemo udvostručene koordinate $0,\dots,50$ (parna = slovo, neparna = par susjednih slova); svaka neprazna kutija tada sadrži točno jednu ćeliju više s parnim nego s neparnim brojem neparnih koordinata. Ako ćeliju $z$ pokriva $c(z)$ upita, a $\varepsilon(z)=\pm 1$ joj je predznak, onda je</p>
$$f(k)=\sum_{z}\varepsilon(z)\binom{c(z)}{k}.$$
<p>Brojeve $c(z)$ za svih $51^5$ ćelija računamo prefiksnim sumama: idemo po slojevima prve koordinate i održavamo četverodimenzionalno polje razlika aktivnih kutija ($51^4$ brojeva), koje za svaki sloj prefiksno zbrojimo. Usput gradimo histogram $h_c=\sum_{z:\,c(z)=c}\varepsilon(z)$. Na kraju je $k!\,f(k)=\sum_c (h_c\,c!)\cdot\frac{1}{(c-k)!}$, što je jedna konvolucija (NTT). Složenost je $O(51^5+n\log n)$ vremena i $O(51^4+n)$ memorije.</p>
''',
    'detailed': r'''
<p><em>Napomena: službeni tutorial za ovaj zadatak sadrži samo riječ „TODO”. Rješenje u nastavku izveli smo sami; svaka tvrdnja je dokazana, a kod je provjeren na službenim primjerima i protiv brute forcea.</em></p>
<h3>1. Što točno znači odgovor</h3>
<p>Tekst zadatka ne kaže izričito uspoređuje li se upit s tajnom riječi ili obrnuto, ali primjeri to određuju: znak <code>&lt;</code> na poziciji $p$ znači da je $p$-to slovo <strong>tajne riječi manje</strong> od $p$-tog slova upita, <code>&gt;</code> da je veće, a <code>=</code> da su jednaka. (U drugom primjeru treći upit ima slovo <code>Z</code> uz znak <code>&gt;</code>; nijedno slovo nije veće od <code>Z</code>, pa je taj upit sam po sebi proturječan – zato je prvi broj izlaza $1$.)</p>
<p>Slova označimo brojevima $0,\dots,25$. Jedan upit s odgovorom za svaku poziciju $p$ dopušta <em>interval</em> slova tajne riječi: ako je slovo upita $c$, onda je to $[0,c-1]$ za <code>&lt;</code>, $[c,c]$ za <code>=</code> i $[c+1,25]$ za <code>&gt;</code>. Skup tajnih riječi koje se slažu s upitom je zato „kutija”: umnožak pet intervala u mreži $26^5$ riječi. Kutija može biti i prazna (slovo <code>A</code> uz <code>&lt;</code> ili <code>Z</code> uz <code>&gt;</code>).</p>
<p>Skup upita je <em>konzistentan</em> ako postoji tajna riječ koja se slaže sa svima, tj. ako je presjek njihovih kutija neprazan. Presjek kutija je opet kutija: po svakoj poziciji posebno presijecamo intervale, a presjek intervala je interval (možda prazan).</p>
<h3>2. Od redoslijeda poteza do podskupova</h3>
<p>„Način igranja” koji završi nakon $i$-tog poteza je niz od $i$ različitih upita $(q_1,\dots,q_i)$ takav da je skup $\{q_1,\dots,q_{i-1}\}$ konzistentan, a skup $\{q_1,\dots,q_i\}$ nije. Zaista: konzistentnost ovisi samo o skupu, a svaki podskup konzistentnog skupa je konzistentan (ista tajna riječ odgovara i njemu), pa su tada i svi kraći prefiksi konzistentni i igra nije stala ranije.</p>
<p>Neka je $f(k)$ broj konzistentnih podskupova veličine $k$ (prazan skup je konzistentan, $f(0)=1$). Prebrojimo parove $(S,x)$ gdje je $S$ konzistentan skup veličine $i-1$, $x\notin S$, a $S\cup\{x\}$ nije konzistentan:</p>
<ul>
<li>svih parova ($S$ konzistentan, $x\notin S$) ima $(n-i+1)\,f(i-1)$;</li>
<li>parova u kojima je i $S\cup\{x\}$ konzistentan ima $i\,f(i)$: svaki konzistentan skup $T$ veličine $i$ nastaje na točno $i$ načina (biramo koji je element $x$), a $T\setminus\{x\}$ je automatski konzistentan.</li>
</ul>
<p>Razlika ta dva broja je traženi broj parova; označimo je s $g(i)$. Svaki par $(S,x)$ odgovara $(i-1)!$ nizova (redoslijed elemenata skupa $S$ je proizvoljan, $x$ je zadnji). Dakle</p>
$$\begin{aligned}\text{odg}_i&=(i-1)!\cdot g(i),\\ g(i)&=(n-i+1)\,f(i-1)\\&\quad-i\,f(i).\end{aligned}$$
<p>Provjera na prvom primjeru: $f(0)=1$, $f(1)=2$, $f(2)=0$, pa je $\text{odg}_1=1\cdot(2\cdot1-1\cdot2)=0$ i $\text{odg}_2=1\cdot(1\cdot 2-2\cdot 0)=2$. Preostaje izračunati $f(k)$ za sve $k$.</p>
<h3>3. Točke minus bridovi</h3>
<p>Izravno ne možemo: podskupova je $2^n$. Treba nam način da „presjek je neprazan” zapišemo kao zbroj po nečemu malom. Pogledajmo jednu dimenziju. Interval slova $[l,r]$ sadrži $r-l+1$ <em>točaka</em> (slova) i $r-l$ <em>bridova</em>, gdje je brid par susjednih slova $\{x,x+1\}$ koji je cijeli u intervalu. Ako je $P$ broj točaka, a $B$ broj bridova intervala, onda je</p>
$$P-B=\begin{cases}1,&\text{ako je }l\le r\\0,&\text{ako je }l\gt r.\end{cases}$$
<p>Da to zapišemo jedinstveno, uvedimo <em>udvostručene koordinate</em> $0,1,\dots,50$: slovu $x$ pripada parna koordinata $2x$, a bridu $\{x,x+1\}$ neparna koordinata $2x+1$. Interval $[l,r]$ tada sadrži upravo koordinate $2l,2l+1,\dots,2r$ (brid $2x+1$ je unutra akko $l\le x$ i $x+1\le r$), pa gornja tvrdnja glasi: zbroj brojeva $(-1)^t$ po svim koordinatama $t\in[2l,2r]$ jednak je $1$, a za prazan interval $0$.</p>
<p>U pet dimenzija <em>ćelija</em> je petorka $z=(t_1,\dots,t_5)$ udvostručenih koordinata, s predznakom $\varepsilon(z)=(-1)^{t_1+\dots+t_5}$ (plus ako je broj neparnih koordinata paran). Ćelija je u kutiji ako je svaka koordinata u pripadnom intervalu. Budući da je kutija umnožak intervala, zbroj predznaka se faktorizira:</p>
$$\sum_{z\in K}\varepsilon(z)=\prod_{p=1}^{5}\ \sum_{t=2l_p}^{2r_p}(-1)^{t}.$$
<p>Svaki faktor je $1$ ako je pripadni interval neprazan, a $0$ ako je prazan. Zbroj predznaka je dakle $1$ za nepraznu kutiju $K$ i $0$ za praznu. To je diskretna inačica Eulerove karakteristike: svaka neprazna kutija „teži” točno $1$, bez obzira na veličinu.</p>
<h3>4. Formula za $f(k)$</h3>
<p>Neka je $T$ skup upita, a $K_T$ presjek njihovih kutija. Ćelija $z$ leži u $K_T$ akko leži u kutiji svakog upita iz $T$ (po svakoj koordinati: $t_p$ je u presjeku intervala akko je u svakom od njih). Zato</p>
$$[\,T\text{ konzistentan}\,]=\sum_{z\in K_T}\varepsilon(z),$$
<p>gdje zbrajamo po ćelijama $z$ koje leže u kutiji <em>svakog</em> upita iz $T$ (uglata zagrada vrijedi $1$ ako je tvrdnja istinita, inače $0$).</p>
<p>Zbrojimo po svim $T$ veličine $k$ i zamijenimo redoslijed zbrajanja. Ako je $c(z)$ broj upita čija kutija sadrži ćeliju $z$, onda skupova $T$ veličine $k$ čije sve kutije sadrže $z$ ima $\binom{c(z)}{k}$, pa je</p>
$$f(k)=\sum_{z}\varepsilon(z)\binom{c(z)}{k}.$$
<p>Ćelija je $51^5=345\,025\,251$, što je puno, ali uz ograničenje od $25$ s izvedivo ako po ćeliji radimo samo nekoliko jednostavnih operacija. Za $k=0$ formula daje $\sum_z\varepsilon(z)=(26-25)^5=1$, kao što i treba.</p>
<h3>5. Brojevi $c(z)$: prefiksne sume po slojevima</h3>
<p>Treba za svaku ćeliju znati koliko je kutija pokriva. Standardni alat je <em>polje razlika</em>: da bismo svim ćelijama kutije $[a_1,b_1]\times\dots\times[a_d,b_d]$ dodali $1$, u pomoćno polje upišemo $\pm1$ u $2^d$ „uglova” (za svaku dimenziju biramo $a_p$ ili $b_p+1$; predznak je minus za neparan broj izbora $b_p+1$), a zatim izračunamo prefiksne sume redom po svakoj dimenziji. U jednoj dimenziji to je poznato „$+1$ na $a$, $-1$ na $b+1$, pa prefiksni zbroj”; u više dimenzija isto vrijedi jer je kutija umnožak intervala.</p>
<p>Petodimenzionalno polje od $3.45\cdot10^8$ cijelih brojeva zauzelo bi oko $1.4$ GB, a imamo $512$ MiB. Zato prvu koordinatu obrađujemo <strong>sloj po sloj</strong>: za $t_1=0,1,\dots,50$ promatramo samo kutije čiji interval prve koordinate sadrži $t_1$ („aktivne” kutije) i za njih držimo četverodimenzionalno polje razlika po koordinatama $t_2,\dots,t_5$ ($51^4\approx6.8\cdot10^6$ brojeva). Pri prelasku na sljedeći sloj polje ne gradimo iznova: kutiju dodamo ($16$ uglova) kad sloj dosegne $2l_1$ i oduzmemo je (istih $16$ uglova sa suprotnim predznakom) kad sloj postane $2r_1+1$. Svaka kutija tako stoji ukupno $32$ upisa. Za svaki sloj polje razlika prepišemo u radno polje, na njemu izračunamo prefiksne sume po sve četiri dimenzije i dobijemo $c(z)$ za sve ćelije sloja.</p>
<p>Ugao s koordinatom $b_p+1=51$ pada izvan polja i jednostavno ga preskačemo (ništa iza kraja ne treba poništiti).</p>
<h3>6. Histogram i konvolucija</h3>
<p>Ne smijemo za svaku ćeliju računati $\binom{c(z)}{k}$ za sve $k$. Umjesto toga ćelije grupiramo po vrijednosti $c$: dok prolazimo slojevima gradimo</p>
$$h_c=\sum_{z:\ c(z)=c}\varepsilon(z)$$
<p>za $0\le c\le n$ (po ćeliji jedno zbrajanje; $|h_c|\le 51^5$ stane u $64$-bitni broj). Tada je $f(k)=\sum_{c\ge k}h_c\binom{c}{k}$. Izravno je to $O(n^2)$ operacija, previše za $n=10^5$. Raspišimo binomni koeficijent:</p>
$$k!\,f(k)=\sum_{c\ge k}\bigl(h_c\,c!\bigr)\cdot\frac{1}{(c-k)!}.$$
<p>Ovo je „konvolucija po razlici indeksa”. Pretvorimo je u običnu konvoluciju okretanjem prvog polja: neka je $A_j=h_{n-j}\,(n-j)!$ i $B_j=1/j!$ za $0\le j\le n$. Tada je</p>
$$\begin{aligned}(A*B)_{n-k}&=\sum_{j}A_{n-k-j}\,B_j\\&=\sum_{j}\frac{h_{k+j}\,(k+j)!}{j!}\\&=k!\,f(k),\end{aligned}$$
<p>uz $c=k+j$. Umnožak polinoma $A$ i $B$ modulo $998\,244\,353$ računamo NTT-om (brza Fourierova transformacija nad ostacima; moguća je jer je $998\,244\,353=119\cdot2^{23}+1$ prost broj s primitivnim korijenom $3$) u $O(n\log n)$; duljina transformacije je najmanja potencija broja $2$ veća od $2n$, najviše $2^{18}$. Faktorijele i njihove inverze modulo $p$ pripremimo unaprijed.</p>
<h3>7. Rubni slučajevi</h3>
<ul>
<li><strong>Upit proturječan sam sebi</strong> (prazna kutija) ne pokriva nijednu ćeliju, pa ga pri računanju $c(z)$ preskačemo; on se i dalje broji u $n$ i u faktoru $(n-i+1)$ – upravo takvi upiti daju $\text{odg}_1=n-f(1)$.</li>
<li>Zajamčeno je $f(n)=0$, pa je $\text{odg}_n=(n-1)!\,f(n-1)$; formula to daje sama.</li>
<li>Razlika $g(i)$ je kao cijeli broj nenegativna, ali modulo $p$ može ispasti negativna – treba je normalizirati. Isto vrijedi za $h_c$ prije množenja s $c!$.</li>
<li>Igra se nastavlja i kad je tajna riječ već jednoznačno određena; to ništa ne mijenja jer brojimo samo konzistentnost.</li>
</ul>
<h3>8. Složenost</h3>
<p>Po sloju radimo jedno kopiranje, četiri prolaza prefiksnih suma i jedan prolaz za histogram nad $51^4$ brojeva; ukupno oko $6\cdot51^5\approx2\cdot10^9$ vrlo jednostavnih operacija (slijedni prolazi po memoriji), što u praksi traje oko sekunde. Upisi uglova stoje $32n$, konvolucija $O(n\log n)$. Ukupno je to $O(51^5+n\log n)$ vremena i $O(51^4+n)$ memorije (dva polja od $51^4$ cijelih brojeva, oko $55$ MB).</p>
''',
    'verified': r'''uzorci 4/4; 300 slučajnih malih testova ($n\le 8$, abecede od $2$ do $26$ slova, istiniti i lažni odgovori, upiti proturječni sami sebi) protiv brute forcea koji isprobava sve redoslijede poteza; 3 velika testa s $n=10^5$ (najviše $0.94$ s uz ograničenje od $25$ s).''',
}
