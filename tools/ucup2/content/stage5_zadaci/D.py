# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 5: Northern, zadatak D: Two Missing Numbers."""

PROBLEM = {
    'letter': 'D',
    'title': 'Two Missing Numbers',
    'title_hr': 'Dva broja koja nedostaju',
    'slug': 'D_two_missing_numbers',
    'tl': '1 s',
    'ml': '64 MiB',
    'statement': r'''
<p>Ovo je zadatak koji se <strong>pokreće dvaput</strong> (<em>run-twice</em>): tvoje će se rješenje na svakom testu izvesti dva puta. Pojedinosti su u nastavku teksta i u opisu ulaza.</p>
<p>Zadan je tok (<em>stream</em>) cijelih brojeva u kojem se svaki broj pojavljuje točno dvaput, osim točno dvaju brojeva od kojih se svaki pojavljuje točno jednom. Tvoj je zadatak osmisliti algoritam nad tokom (<em>streaming algorithm</em>) koji pronalazi ta dva broja.</p>
<h3>Ulaz</h3>
<p>Tvoje će rješenje na svakom testu biti pokrenuto dvaput.</p>
<p>Pri svakom pokretanju prvi redak sadrži dva cijela broja $q$ i $n$ ($q \in \{1, 2\}$, $0 \le n \le 10^6$): redni broj pokretanja i veličinu dijela toka. Pri drugom pokretanju prvi redak dodatno sadrži još dva cijela broja $x$ i $y$: ispis tvojeg programa nakon prvog pokretanja, točno istim redoslijedom.</p>
<p>Drugi redak sadrži $n$ 64-bitnih cijelih brojeva bez predznaka odvojenih razmakom: sam dio toka.</p>
<p>U prvom i drugom dijelu zajedno, od brojeva koji se uopće pojavljuju, svaki se pojavljuje točno dvaput, osim točno dvaju brojeva od kojih se svaki pojavljuje točno jednom.</p>
<h3>Izlaz</h3>
<p>Tvoj program mora ispisati dva 64-bitna cijela broja bez predznaka. Brojevi ispisani nakon prvog pokretanja bit će predani tvojem programu pri drugom pokretanju, točno istim redoslijedom. Brojevi ispisani nakon drugog pokretanja moraju biti odgovor (redoslijed nije bitan).</p>
<h3>Primjeri</h3>
<p>Ulaz 1 (prvo pokretanje):</p>
<pre>1 5
5 1 4 4 5</pre>
<p>Izlaz 1:</p>
<pre>1 736</pre>
<p>Ulaz 2 (drugo pokretanje):</p>
<pre>2 3 1 736
9 9 3</pre>
<p>Izlaz 2:</p>
<pre>1 3</pre>
''',
    'hints': [
        r'''
<p>Kad bi nedostajao samo jedan broj, dovoljan bi bio XOR svih brojeva: parovi jednakih brojeva se pokrate. S dva broja XOR daje samo $x \oplus y$, a smiješ zapamtiti još jedan 64-bitni broj. Koja bi još veličina imala svojstvo da se parovi jednakih brojeva u njoj pokrate, a da ti kaže nešto novo o $x$ i $y$?</p>
''',
        r'''
<p>XOR je zbrajanje u polju $\mathrm{GF}(2^{64})$, u kojem vrijedi $a + a = 0$. U tom polju postoji i množenje, pa se u zbroju $\sum f(z)$ parovi krate za <em>svaku</em> funkciju $f$. Zbroj kvadrata ne pomaže, jer je ondje $x^2 + y^2 = (x+y)^2$. Što je sa zbrojem kubova? Raspiši $(x+y)^3$.</p>
''',
        r'''
<p>Iz $s_1 = x + y$ i $s_3 = x^3 + y^3$ dobiva se $xy = (s_1^3 + s_3)/s_1$, pa su $x$ i $y$ korijeni polinoma $X^2 + s_1 X + xy$. Formula s diskriminantom u karakteristici $2$ ne radi (dijeli se s $2 = 0$). Umjesto nje pokušaj <em>razdvojiti</em> korijene: za slučajni $r$ izračunaj najveću zajedničku mjeru tog polinoma i polinoma $(X + r)^{(2^{64}-1)/3} - 1$, kojemu su korijeni točno trećina elemenata polja.</p>
''',
    ],
    'tips': [
        r'''Kad se u zadatku „parovi krate” XOR-om, sjeti se da je XOR zbrajanje u polju $\mathrm{GF}(2^k)$: u istom se polju može i množiti, pa se krate i zbrojevi $\sum f(z)$ za bilo koju funkciju $f$ (kubovi, inverzi, …). Tako se iz toka izvlači više neovisnih jednadžbi.''',
        r'''U karakteristici $2$ kvadriranje je linearno, $(a+b)^2 = a^2 + b^2$, pa zbroj kvadrata ne donosi ništa novo; prva korisna potencija je treća. Općenito: simetrične funkcije nepoznanica ($x + y$, $xy$) vode na polinom čiji su korijeni tražene vrijednosti (Vièteove formule).''',
        r'''Korijeni polinoma nad konačnim poljem traže se razdvajanjem: izračunaj $(X + r)^{e} \bmod p(X)$ brzim potenciranjem za slučajni $r$ i uzmi $\gcd$ s $p$. Za polinom stupnja $2$ sve se svodi na račun s parovima $(c_1, c_0)$, slično kompleksnim brojevima.''',
        r'''U zadacima s dva pokretanja ili s ograničenom memorijom prvo prebroji bitove: ovdje stanje ima $128$ bitova, upravo koliko i nepoznati par $(x, y)$, pa stanje mora „bez gubitaka” kodirati par – to upućuje na algebarske, a ne na kombinatorne ideje.''',
    ],
    'solution': r'''
<p>Prijevod službenog rješenja. (U sustavu za testiranje i na ljestvici zadatak se nenamjerno zvao „Two Missing Nimbers”, što je bio naputak.)</p>
<p>Brojeve s ulaza tumačimo kao elemente polja veličine $2^{64}$. To polje ima više zapisa; svi su izomorfni i imaju karakteristiku $2$ (za svaki $x$ vrijedi $x + x = 0$). Neka su traženi brojevi $x$ i $y$.</p>
<p>Zbroj svih brojeva s ulaza jednak je $x + y$ (svi se ostali pokrate). Možemo izračunati i zbroj kvadrata, ali on ne koristi: $(x+y)^2 = x^2 + 2xy + y^2 = x^2 + y^2$, jer je $2 = 0$. Zbroj kubova je bolji:</p>
$$(x+y)^3 - (x^3 + y^3) = 3(x^2y + xy^2) = xy(x+y),$$
<p>pa $xy$ dobivamo dijeljenjem. Stanje koje se prenosi između dvaju pokretanja su upravo ta dva zbroja.</p>
<p>Druge mogućnosti: računati $1/x + 1/y = (x+y)/(xy)$ (nule su malo vjerojatne) ili $x^2y + xy^2$ izravno, bez zbroja kubova: kad dosadašnjem zbroju $s$ dodamo $z$, ta se vrijednost poveća za $z^2 s + z s^2$ (opet koristimo $(x_1 + \dots + x_k)^2 = x_1^2 + \dots + x_k^2$).</p>
<p>Na kraju znamo $x + y$ i $xy$, pa treba riješiti kvadratnu jednadžbu. Postoji više metoda; ova radi: da riješimo $p(X) = 0$ za $p(X) = X^2 + aX + b$, izračunamo najveću zajedničku mjeru polinoma $(X + r)^{(2^{64}-1)/3} - 1$ i $p(X)$, gdje je $r$ slučajan. Prvi polinom „propušta” točno trećinu elemenata polja različitih od nule, pa uobičajena heuristika kaže da ćemo sve korijene dobiti u $O(1)$ pokušaja.</p>
''',
    'detailed': r'''
<h3>1. Što se smije zapamtiti</h3>
<p>Program se pokreće dvaput i između pokretanja prenosi samo dva 64-bitna broja, dakle $128$ bitova. Brojevi iz prvog dijela toka kojima par dolazi tek u drugom dijelu ne mogu se pamtiti pojedinačno (može ih biti $10^6$). Treba nam <em>sažetak</em> toka sa sljedećim svojstvima: (a) lako se osvježava kad stigne novi broj, (b) dva jednaka broja u njemu se pokrate, bez obzira na to gdje se u toku nalaze, (c) iz konačnog sažetka mogu se odrediti $x$ i $y$, dva broja koja se pojavljuju jednom.</p>
<p>Najpoznatiji takav sažetak je XOR svih brojeva: $z \oplus z = 0$, pa na kraju ostane $x \oplus y$. To je $64$ bita informacije o paru $(x, y)$ – premalo. Treba nam još jedna „jednadžba”. Prirodan pokušaj, obični zbroj kvadrata modulo $2^{64}$, ne zadovoljava (b): $z^2 + z^2 = 2z^2$ se ne krati. Rješenje je promijeniti aritmetiku tako da se krati <em>sve</em>.</p>
<h3>2. Polje $\mathrm{GF}(2^{64})$</h3>
<p><em>Polje</em> je skup u kojem se može zbrajati, oduzimati, množiti i dijeliti (osim nulom) uz uobičajena pravila računanja. Nama treba polje s točno $2^{64}$ elemenata, tako da svaki 64-bitni broj bude jedan element. Gradi se ovako:</p>
<ul>
<li>Broj s bitovima $b_{63} \dots b_1 b_0$ shvatimo kao polinom $b_{63} t^{63} + \dots + b_1 t + b_0$ s koeficijentima iz $\{0, 1\}$, koji se računaju modulo $2$.</li>
<li><strong>Zbrajanje</strong> je zbrajanje polinoma: koeficijenti se zbrajaju modulo $2$, što je upravo XOR brojeva. Posebno je $a + a = 0$ za svaki $a$ (kaže se da polje ima <em>karakteristiku</em> $2$), pa su zbrajanje i oduzimanje ista operacija.</li>
<li><strong>Množenje</strong> je množenje polinoma, nakon kojeg se uzme ostatak pri dijeljenju fiksnim polinomom stupnja $64$. Koristimo</li>
</ul>
$$f(t) = t^{64} + t^4 + t^3 + t + 1 .$$
<p>Polinom $f$ je <em>ireducibilan</em> (ne može se napisati kao umnožak dvaju polinoma manjeg stupnja; to smo provjerili računalom, Rabinovim testom). Ireducibilnost ovdje igra istu ulogu kao prostost modula $p$ kod računanja modulo $p$: zbog nje svaki element $a \ne 0$ ima inverz (jer je $\gcd(a, f) = 1$, pa prošireni Euklidov algoritam daje $u, v$ s $ua + vf = 1$, tj. $ua = 1$ po modulu $f$). Zato vrijedi i $ab = 0 \Rightarrow a = 0$ ili $b = 0$.</p>
<p>Koji se točno ireducibilni polinom odabere, nije bitno: sva su polja s $2^{64}$ elemenata „ista” (izomorfna), a nama treba samo da se računa po pravilima polja. I nimberi iz naslova u sustavu za testiranje jedan su takav zapis.</p>
<p>Koristit ćemo četiri činjenice koje vrijede u tom polju:</p>
<ol>
<li>$a + a = 0$, pa je i $2a = 0$, $3a = a$ (cijeli broj ispred elementa znači ponovljeno zbrajanje).</li>
<li>$(a + b)^2 = a^2 + b^2$, jer je srednji član $2ab = 0$.</li>
<li>Polinom stupnja $d$ s koeficijentima iz polja ima najviše $d$ korijena u polju (kao i nad realnim brojevima: svaki korijen $w$ daje faktor $X - w$).</li>
<li>Za svaki $a \ne 0$ vrijedi $a^{2^{64}-1} = 1$. Dokaz: množenje s $a$ je bijekcija na skupu $N$ svih $2^{64} - 1$ elemenata različitih od nule, pa je $\prod_{z \in N} z = \prod_{z \in N} (az)$, a desna je strana jednaka $a^{2^{64}-1} \prod_{z \in N} z$; umnožak nije nula i smije se skratiti. Posljedica: $a^{-1} = a^{2^{64}-2}$, pa se dijeli brzim potenciranjem.</li>
</ol>
<h3>3. Sažetak toka: zbroj i zbroj kubova</h3>
<p>Budući da je $a + a = 0$, za <em>bilo koju</em> funkciju $g$ u zbroju $\sum_z g(z)$ po svim brojevima toka parovi jednakih brojeva daju $g(z) + g(z) = 0$, pa ostane $g(x) + g(y)$. Redoslijed brojeva i granica između dvaju dijelova toka nisu bitni. Pitanje je samo koje dvije funkcije odabrati.</p>
<ul>
<li>$g(z) = z$ daje $s_1 = x + y$ (obični XOR).</li>
<li>$g(z) = z^2$ ne daje ništa novo: po činjenici 2 je $x^2 + y^2 = (x+y)^2 = s_1^2$.</li>
<li>$g(z) = z^3$ daje $s_3 = x^3 + y^3$, i to je korisno.</li>
</ul>
<p>Naime, po binomnoj formuli i činjenici 1 ($3a = a$) vrijedi</p>
$$\begin{aligned}&(x+y)^3\\ &\quad= x^3 + 3x^2y + 3xy^2 + y^3\\ &\quad= x^3 + x^2y + xy^2 + y^3,\end{aligned}$$
<p>pa je</p>
$$\begin{aligned}s_1^3 + s_3 &= x^2 y + x y^2\\ &= xy\,(x + y) = xy \cdot s_1 .\end{aligned}$$
<p>Brojevi $x$ i $y$ su različiti, pa je $s_1 = x + y \ne 0$ i smijemo dijeliti:</p>
$$xy = \frac{s_1^3 + s_3}{s_1} .$$
<p>Ovo vrijedi i kad je jedan od traženih brojeva jednak $0$ (tada je $s_3 = s_1^3$ i $xy = 0$); varijanta s $1/x + 1/y$ iz službenog rješenja taj bi slučaj morala posebno obraditi, pa koristimo kubove.</p>
<p><strong>Dva pokretanja.</strong> U prvom pokretanju krenemo od $s_1 = s_3 = 0$, za svaki broj $z$ napravimo $s_1 \mathrel{+}= z$, $s_3 \mathrel{+}= z^3$ i ispišemo $s_1$ i $s_3$. U drugom pokretanju ta dva broja pročitamo iz prvog retka i nastavimo isti postupak nad drugim dijelom toka. Na kraju imamo zbrojeve po cijelom toku, kao da je obrađen u jednom komadu. Bilo koji dio smije biti prazan ($n = 0$).</p>
<p>Na primjeru: prvi dio je $5, 1, 4, 4, 5$, pa se $5$ i $4$ pokrate i ostane $s_1 = 1$, $s_3 = 1^3 = 1$; naš program ispisuje <code>1 1</code>. (Službeni izlaz <code>1 736</code> ispis je rješenja žirija, koje stanje kodira drugačije – ispis prvog pokretanja nije jednoznačan.) Drugi dio je $9, 9, 3$: $s_1 = 1 \oplus 3 = 2$, tj. polinom $t$. Broj $3$ je $t + 1$ i $(t+1)^3 = t^3 + t^2 + t + 1$, tj. $15$, pa je $s_3 = 1 \oplus 15 = 14$. Dalje, $s_1^3 = t^3 = 8$, $s_1^3 + s_3 = 8 \oplus 14 = 6 = t^2 + t$ i $xy = (t^2 + t)/t = t + 1 = 3$. Zaista, $1 \cdot 3 = 3$.</p>
<h3>4. Kvadratna jednadžba</h3>
<p>Označimo $a = s_1 = x + y$ i $b = xy$. Tada je</p>
$$\begin{aligned}p(X) &= X^2 + aX + b\\ &= (X + x)(X + y),\end{aligned}$$
<p>pa su $x$ i $y$ točno korijeni polinoma $p$ (Vièteove formule; predznaci nisu bitni jer je $-1 = 1$). Dovoljno je naći jedan korijen $w$; drugi je $a + w$.</p>
<p>Uobičajena formula $\frac{-a \pm \sqrt{a^2 - 4b}}{2}$ ovdje je neupotrebljiva jer se dijeli s $2 = 0$. Službeno rješenje zato korijene <em>razdvaja</em> slučajnim polinomom.</p>
<h3>5. Skup $C$ koji sadrži trećinu elemenata</h3>
<p>Neka je $e = (2^{64} - 1)/3$. To je cijeli broj: $2^{64} - 1 = 4^{32} - 1$, a $4 \equiv 1 \pmod 3$. U binarnom zapisu je $e = 0101\ldots01_2$ (heksadekadski <code>0x5555555555555555</code>).</p>
<p>Neka je $C$ skup svih elemenata $z$ polja za koje je $z^e = 1$, tj. skup korijena polinoma $X^e - 1$.</p>
<p><strong>Tvrdnja.</strong> $|C| = e$, tj. $C$ sadrži točno trećinu elemenata različitih od nule.</p>
<p><em>Dokaz.</em> Po činjenici 3 je $|C| \le e$. S druge strane, $Y^3 - 1$ se rastavlja kao $(Y - 1)(Y^2 + Y + 1)$, pa uz $Y = X^e$ vrijedi</p>
$$\begin{aligned}&X^{2^{64}-1} - 1\\ &\quad= (X^e - 1)(X^{2e} + X^e + 1).\end{aligned}$$
<p>Lijeva strana ima (činjenica 4) svih $2^{64} - 1 = 3e$ elemenata različitih od nule za korijene. Svaki je od njih korijen barem jednog faktora na desnoj strani, a drugi faktor ima najviše $2e$ korijena. Zato prvi faktor ima barem $3e - 2e = e$ korijena. $\blacksquare$</p>
<h3>6. Razdvajanje korijena</h3>
<p>Odaberemo slučajan element $r$ i promatramo polinom $(X + r)^e - 1$. Njegovi su korijeni točno oni $w$ za koje je $w + r \in C$. Ako je točno jedan od korijena $x, y$ polinoma $p$ takav, onda je</p>
$$\begin{aligned}&\gcd\big((X + r)^e - 1,\ p(X)\big)\\ &\quad= X + w\end{aligned}$$
<p>za taj korijen $w$, i gotovi smo. Polinom $(X+r)^e$ ima golem stupanj, ali za najveću zajedničku mjeru s $p$ dovoljan je njegov <em>ostatak</em> pri dijeljenju s $p$ (prvi korak Euklidova algoritma), a on ima stupanj najviše $1$:</p>
$$(X + r)^e \equiv uX + v \pmod p.$$
<p><strong>Račun po modulu $p$.</strong> Ostatke pamtimo kao parove $(c_1, c_0)$ koji predstavljaju $c_1 X + c_0$. Umnožak dvaju takvih je</p>
$$\begin{aligned}&c_1 d_1 X^2 + (c_1 d_0 + c_0 d_1) X\\ &\quad+ c_0 d_0 ,\end{aligned}$$
<p>a $X^2$ zamijenimo s $aX + b$ (jer je $X^2 \equiv aX + b$ po modulu $p$; opet $-1 = 1$). Dobivamo par</p>
$$\begin{aligned}\big(&c_1 d_0 + c_0 d_1 + a\,c_1 d_1,\\ &c_0 d_0 + b\,c_1 d_1\big).\end{aligned}$$
<p>To je isti trik kao kod kompleksnih brojeva, gdje se $i^2$ zamjenjuje s $-1$. Potenciju $(X + r)^e$, tj. par $(1, r)$ na $e$-tu, računamo <em>brzim potenciranjem</em> (uzastopno kvadriranje baze i množenje rezultata za svaki postavljeni bit eksponenta): $64$ kvadriranja i $32$ množenja parova, svako od po nekoliko množenja u polju.</p>
<p><strong>Čitanje korijena.</strong> Kongruencija znači da se $(X+r)^e$ i $uX + v$ razlikuju za $p(X) \cdot k(X)$, za neki polinom $k$. Uvrstimo li korijen $w$ polinoma $p$, dobivamo $(w + r)^e = uw + v$. Dakle polinom $g(X) = uX + (v + 1)$ u korijenima od $p$ ima iste vrijednosti kao $(X+r)^e - 1$, pa:</p>
<ul>
<li>ako je točno jedan korijen, recimo $x$, takav da je $x + r \in C$, onda je $g(x) = 0$ i $g(y) \ne 0$. Tada je $u \ne 0$ (inače bi $g$ bio konstanta, pa bi iz $g(x) = 0$ slijedilo $g(y) = 0$), i $x = (v + 1)/u$;</li>
<li>ako su oba ili nijedan u $C$, onda je $g$ ili nulpolinom ili nema nijedan od korijena $x, y$ – pokušaj nije uspio i biramo novi $r$.</li>
</ul>
<p>U kodu zato: ako je $u = 0$, ponavljamo; inače izračunamo kandidata $w = (v+1)/u$ i provjerimo uvrštavanjem je li $w^2 + aw + b = 0$. Provjera je potrebna jer u slučaju „nijedan” može biti $u \ne 0$, a kandidat tada nije korijen. Kad provjera prođe, ispisujemo $w$ i $a + w$.</p>
<h3>7. Koliko pokušaja treba</h3>
<p>Pokušaj uspijeva kad je točno jedan od elemenata $x + r$, $y + r$ u skupu $C$. Kad je $r$ slučajan, $x + r$ je slučajan element polja, a $y + r$ se od njega razlikuje za fiksni $a \ne 0$. Skup $C$ sadrži (gotovo točno) trećinu polja i nema nikakve veze sa zbrajanjem, pa se događaji „$x + r \in C$” i „$y + r \in C$” ponašaju kao neovisni s vjerojatnošću $1/3$. Vjerojatnost uspjeha tada je</p>
$$2 \cdot \frac13 \cdot \frac23 = \frac49 ,$$
<p>pa u prosjeku treba $9/4$ pokušaja. To je „uobičajena heuristika” iz službenog rješenja. Može se i strogo opravdati: Weilova ocjena za zbrojeve multiplikativnih karaktera (duboki rezultat koji ovdje ne dokazujemo) daje da je broj dobrih $r$ jednak $\frac49 \cdot 2^{64}$ uz pogrešku reda veličine $2^{32}$, i to za svaki par $x \ne y$. Vjerojatnost da $k$ pokušaja zaredom ne uspije je oko $(5/9)^k$; kod stavlja gornju granicu od $1000$ pokušaja samo zato da program završi i na neispravnom ulazu.</p>
<h3>8. Implementacija i rubni slučajevi</h3>
<ul>
<li><strong>Množenje u polju.</strong> Bez posebnih procesorskih naredbi množimo „školski”: za svaki bit $i$ od $b$ koji je postavljen, rezultatu XOR-om dodamo $a \cdot t^i$. Vrijednost $a \cdot t^i$ održavamo množenjem s $t$ u svakom koraku: pomak ulijevo za jedan bit, a ako je ispao bit $t^{64}$, zamijenimo ga s $t^4 + t^3 + t + 1$, tj. XOR-amo s <code>0x1B</code> (jer je $t^{64} = t^4 + t^3 + t + 1$ po modulu $f$). To su $64$ koraka bez grananja po množenju.</li>
<li><strong>Vrijeme.</strong> Po broju toka trebaju dva množenja ($z^2$ pa $z^2 \cdot z$), dakle oko $2 \cdot 10^6 \cdot 64 \approx 1.3 \cdot 10^8$ jednostavnih koraka po pokretanju. Rješavanje jednadžbe je zanemarivo: nekoliko pokušaja po stotinjak množenja parova.</li>
<li><strong>Memorija.</strong> Tok se ne sprema; pamte se samo $s_1$ i $s_3$.</li>
<li><strong>Ulaz.</strong> Brojevi idu do $2^{64} - 1$, pa se čitaju u tip bez predznaka; ulaz ima do $2 \cdot 10^7$ znakova, pa se čita iz međuspremnika. Za $n = 0$ drugi je redak prazan.</li>
<li><strong>Broj $0$</strong> u toku ne smeta: $0^3 = 0$, a korijen $0$ polinoma $p$ nalazi se kao i svaki drugi.</li>
<li><strong>Ispis.</strong> Prvo pokretanje ispisuje $s_1$ pa $s_3$, drugo ih čita istim redoslijedom. Redoslijed konačnog odgovora nije bitan.</li>
</ul>
<h3>9. Složenost</h3>
<p>Uz $w = 64$ bita po broju: $O(n \cdot w)$ bitovnih operacija po pokretanju za sažetak toka i očekivano $O(w^2)$ za kvadratnu jednadžbu (stalan očekivani broj pokušaja, svaki $O(w)$ množenja od po $O(w)$ koraka). Memorija je $O(1)$.</p>
''',
    'verified': r'''Zadatak se pokreće dvaput, pa je uz <code>stress.py</code> napisan i lokalni pokretač <code>run_twice.py</code>: tok podijeli na dva dijela, pokrene rješenje na prvom, njegov ispis proslijedi u prvi redak drugog pokretanja i usporedi konačni odgovor s poznatim parom. Njime: službeni primjer kroz oba pokretanja (odgovor $\{1, 3\}$), $2000/2000$ slučajnih testova (mali i rubni brojevi uključujući $0$ i $2^{64}-1$, brojevi s malo bitova, slučajni 64-bitni; prazan prvi ili drugi dio) i $5$ velikih testova s $n = 10^6$ u oba pokretanja, najsporije pokretanje $0.18$ s (ograničenje $1$ s). <code>stress.py</code>: uzorci $2/2$ (provjerava se format, jer je stanje <code>1 736</code> iz primjera ispis rješenja žirija), $300$ slučajnih malih testova drugog pokretanja protiv brute forcea (generator sam izvede prvo pokretanje) i $3$ velika testa, najviše $0.18$ s.''',
}
