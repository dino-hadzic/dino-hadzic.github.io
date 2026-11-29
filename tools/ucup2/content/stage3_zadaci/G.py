# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 3: Binjiang – G: GCD of Pattern Matching."""

PROBLEM = {
    'letter': 'G',
    'title': 'GCD of Pattern Matching',
    'title_hr': 'NZD brojeva koji odgovaraju uzorku',
    'slug': 'G_gcd_of_pattern_matching',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Za svaki pozitivan cijeli broj $x$, njegov <em>zapis u bazi $m$</em> je niz znamenaka $d_{n-1}d_{n-2}\cdots d_1d_0$ za koji vrijedi $x = \sum_{i=0}^{n-1} d_i m^i$, $0 \lt d_{n-1} \lt m$ i $0 \le d_i \lt m$ za sve $i = 0, 1, \ldots, n-2$.</p>
<p>Neka je $\Sigma$ skup svih mogućih znakova. Kažemo da niz znakova $S = s_1s_2\cdots s_n$ <em>odgovara uzorku</em> $P = p_1p_2\cdots p_n$ ako i samo ako postoji preslikavanje $f : \Sigma \to \Sigma$ takvo da je $f(s_i) = p_i$ za sve $i = 1, 2, \ldots, n$ i $f(a) \ne f(b)$ za sve $a, b \in \Sigma$, $a \ne b$.</p>
<p>Zadani su cijeli broj $m$ i uzorak $P$ koji se sastoji od malih slova engleske abecede. Pronađi sve pozitivne cijele brojeve čiji zapis u bazi $m$ odgovara uzorku i ispiši njihov najveći zajednički djelitelj (NZD) u zapisu u bazi $10$.</p>
<p>Za svaki testni primjer zajamčeno je da postoji barem jedan cijeli broj čiji zapis u bazi $m$ odgovara uzorku.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se cijeli broj $T$ ($1 \le T \le 500\,000$), broj testnih primjera.</p>
<p>Svaki od sljedećih $T$ redaka opisuje jedan testni primjer i sadrži cijeli broj $m$ i niz znakova $P$ ($2 \le m \le 16$, $1 \le |P| \le 16$), odvojene jednim razmakom.</p>
<h3>Izlaz</h3>
<p>Za svaki od $T$ testnih primjera ispiši jedan redak s jednim cijelim brojem: NZD svih pozitivnih cijelih brojeva koji odgovaraju uzorku (u zapisu u bazi $10$).</p>
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>5
10 ccpcccpc
10 cpcpcp
10 cpc
4 cpccpc
4 dhcp</pre>
<p>Izlaz:</p>
<pre>10001
10101
1
65
3</pre>
<h3>Napomena</h3>
<p>U posljednjem testnom primjeru uzorku <code>dhcp</code> odgovaraju svi brojevi koji u bazi $4$ imaju $4$ znamenke bez ponavljanja; zbroj njihovih znamenaka je stalan, $0 + 1 + 2 + 3 = 6$ (npr. $1023$, $1302$, $3210$). Kako je uz to $$\sum_{i=0}^{n-1} d_i 4^i \equiv \sum_{i=0}^{n-1} d_i \pmod 3$$ i $\gcd(1023, 3210) = 3$ (brojevi su ovdje napisani u bazi $4$), zaključujemo da je odgovor $3$.</p>
''',
    'hints': [
        r'''
<p>Što zapravo znači „odgovara uzorku”? Svakom slovu uzorka pridružuješ jednu znamenku, različitim slovima različite znamenke, a prvo slovo ne smije dobiti $0$. Ako slovo $c$ dobije znamenku $d_c$, napiši broj kao $\sum_c d_c \cdot f_c$. Što je $f_c$ i ovisi li o pridruživanju?</p>
''',
        r'''
<p>Uzmi jedno valjano pridruživanje i zamijeni znamenke dvaju slova $u$ i $v$. Za koliko se promijenio broj? Sjeti se da je $\gcd(a, b) = \gcd(a, b - a)$: umjesto NZD-a golemog skupa brojeva dovoljno je znati jedan broj i NZD svih mogućih <em>razlika</em>.</p>
''',
        r'''
<p>Svako pridruživanje dobiva se iz početnog nizom zamjena, a dovoljne su zamjene „susjednih” slova (njih $O(m)$). Zamjena $u \leftrightarrow v$ doprinosi odgovoru s $|f_u - f_v|$. Pazi na tri stvari: znamenku koju nijedno slovo ne koristi (ponaša se kao slovo s $f = 0$), slučaj $m = 2$ (postoji samo jedno pridruživanje) i veličinu brojeva ($16^{16} = 2^{64}$).</p>
''',
    ],
    'tips': [
        r'''<strong>NZD skupa = jedan element + NZD razlika.</strong> Zbog $\gcd(a, b) = \gcd(a, b - a)$ vrijedi $$\gcd(x_1, \ldots, x_r) = \gcd(x_1,\, x_2 - x_1,\, \ldots,\, x_r - x_1).$$ Kad je skup golem, ali su razlike njegovih elemenata pravilne (višekratnici malog broja „osnovnih” razlika), NZD se računa bez nabrajanja skupa.''',
        r'''<strong>Linearnost po slovima.</strong> U zadacima s „kriptaritmima” (slova $\to$ znamenke) vrijednost broja je $\sum_c d_c f_c$, gdje $f_c$ ovisi samo o položajima slova. Time se zadatak o nizovima znakova pretvara u zadatak o nekoliko brojeva $f_c$.''',
        r'''<strong>Generatori permutacija.</strong> Sve permutacije dobivaju se zamjenama dvaju elemenata, pa je svojstvo koje se „čuva pri svakoj zamjeni” dovoljno provjeriti na zamjenama; razlike $f_u - f_v$ za sve parove su pak cjelobrojne kombinacije $k - 1$ susjednih razlika (teleskopski zbroj).''',
        r'''Rubne slučajeve u kojima opći dokaz ne prolazi (ovdje $m = 2$, gdje nema dovoljno znamenaka za „manevriranje” oko zabrane vodeće nule) najlakše je otkriti malim brute forceom po svim pridruživanjima. Pri granicama poput $16^{16} = 2^{64}$ unaprijed odluči o tipu (<code>unsigned long long</code> ili <code>__int128</code>).''',
    ],
    'solution': r'''
<p>Neka je $k$ broj različitih znakova u ulaznom nizu. Budući da je zajamčeno da rješenje postoji, vrijedi $k \le m$.</p>
<p>Ako je $m = 2$, jedino moguće pridruživanje je ono koje znak $P_1$ preslikava u $1$, a preostali znak (ako postoji) u $0$. Inače se $P_1$ sigurno može preslikati u $1$ ili u $2$, pa u nastavku možemo ekvivalentno smatrati da se smije preslikati i u $0$. Odsad promatramo samo $m \gt 2$.</p>
<p>Ako smo našli jedno pridruživanje, sva ostala dobivamo uzastopnim zamjenama znamenaka pridruženih dvama znakovima. Štoviše, sva ostala dobivamo i uzastopnim zamjenama znamenaka dvaju po abecedi susjednih znakova, što je ukupno $O(m)$ različitih osnovnih zamjena.</p>
<p>Konstruiramo jedno valjano pridruživanje i odgovor $ans$ postavimo na broj koji mu odgovara. Za svaki znak $c$ zapamtimo $f_c$: broj koji se dobije ako se $c$ preslika u $1$, a svi ostali znakovi u $0$. Zbog $\gcd(a, b) = \gcd(a, b - a)$, pri zamjeni znamenaka znakova $u$ i $v$ najveći zajednički djelitelj promjena broja jednak je $|f_u - f_v|$, pa je doprinos odgovoru $$ans = \gcd(ans, |f_u - f_v|).$$</p>
<p>Rubni slučajevi:</p>
<ul>
<li>$k \lt m$: tada treba uvesti novi znak čija je vrijednost $f$ jednaka $0$; on predstavlja znamenke koje se ne pojavljuju.</li>
<li>Vodeća znamenka broja koji odgovara početnom pridruživanju treba biti što manja, kako bi sve vrijednosti u računu stale u <code>long long</code>.</li>
</ul>
<p>Vremenska složenost je $O(m + |P| + k \log A)$ po testnom primjeru.</p>
''',
    'detailed': r'''
<h3>1. Što znači „odgovara uzorku”</h3>
<p>Zapis broja u bazi $m$ shvaćamo kao niz znakova $S$ (znamenke su znakovi). Uvjet traži preslikavanje $f$ sa $f(s_i) = p_i$ koje je <em>injektivno</em> (različiti znakovi idu u različite znakove). Iz toga slijedi:</p>
<ul>
<li>ako je $s_i = s_j$, onda je $p_i = f(s_i) = f(s_j) = p_j$ (jer je $f$ funkcija);</li>
<li>ako je $s_i \ne s_j$, onda je $p_i \ne p_j$ (jer je $f$ injektivna).</li>
</ul>
<p>Dakle na dva mjesta stoji ista znamenka ako i samo ako na njima u uzorku stoji isto slovo. Obratno, ako to vrijedi, $f$ na znamenkama koje se pojavljuju definiramo s $f(s_i) = p_i$ i proširimo do injekcije. Drugim riječima: <strong>svakom slovu uzorka pridružujemo jednu znamenku iz $\{0, \ldots, m-1\}$, različitim slovima različite znamenke</strong>, a jedini dodatni uvjet je da prvo slovo $P_1$ ne dobije $0$ (broj nema vodeću nulu). Takvo pridruživanje zovemo <em>valjanim</em>. Neka je $k$ broj različitih slova; pridruživanje postoji samo ako je $k \le m$, a to je zajamčeno.</p>

<h3>2. Broj je linearna kombinacija težina slova</h3>
<p>Neka je $n = |P|$. Mjesto $i$ (brojeći slijeva od $1$) ima težinu $m^{\,n-i}$. Za slovo $c$ definiramo $$f_c = \sum_{i\,:\,p_i = c} m^{\,n-i},$$ tj. broj koji bismo dobili kad bi $c$ bila znamenka $1$, a sva ostala slova $0$. Ako slovo $c$ dobije znamenku $d_c$, broj je $$x = \sum_{c} d_c \cdot f_c .$$ Vrijednosti $f_c$ ovise samo o uzorku, ne o pridruživanju. Primjer: za $m = 4$ i <code>dhcp</code> je $f_d = 64$, $f_h = 16$, $f_c = 4$, $f_p = 1$.</p>
<p>Zgodno je uvesti i <strong>prividna slova</strong>: ako je $k \lt m$, dodamo $m - k$ slova koja se u uzorku ne pojavljuju, s težinom $f = 0$. Ona „drže” znamenke koje nijedno pravo slovo ne koristi. Sada je svako pridruživanje <em>permutacija</em> znamenaka $0, \ldots, m-1$ po $m$ slova, a formula $x = \sum_c d_c f_c$ i dalje vrijedi (prividna slova ne doprinose ništa).</p>

<h3>3. Slučaj $m = 2$</h3>
<p>Jedine znamenke su $0$ i $1$, a prvo slovo ne smije biti $0$. Zato $P_1$ dobiva $1$, a drugo slovo (ako postoji) $0$. Postoji točno jedan broj, $x = f_{P_1}$, i on je odgovor. Ovaj slučaj moramo izdvojiti jer u njemu opći argument ne vrijedi: za $m = 2$ i uzorak <code>ab</code> jedini broj je $10_2 = 2$, dok bi opća formula iz odjeljka 5 dala $\gcd(2, |2 - 1|) = 1$.</p>

<h3>4. Što se dogodi pri zamjeni dviju znamenaka</h3>
<p>Neka slova $u$ i $v$ (prava ili prividna) imaju znamenke $a$ i $b$. Ako im znamenke zamijenimo, a ostalo ne diramo, broj se promijeni za $$(b f_u + a f_v) - (a f_u + b f_v) = (b - a)(f_u - f_v).$$ Posebno, ako su $a$ i $b$ <em>susjedne</em> znamenke ($|a - b| = 1$), promjena je točno $\pm(f_u - f_v)$.</p>
<p>Neka je $G$ traženi NZD svih valjanih brojeva. Ako su dva broja valjana, $G$ dijeli oba, pa dijeli i njihovu razliku. To je osnovna ideja: $\gcd(a, b) = \gcd(a, b - a)$, pa NZD skupa možemo izraziti preko jednog njegovog elementa i razlika.</p>

<h3>5. Glavna tvrdnja za $m \ge 3$</h3>
<p>Neka je $D$ najveći zajednički djelitelj svih razlika $f_u - f_v$ po svim parovima slova (uključujući prividna), a $x_0$ bilo koji valjani broj. Tvrdimo: $$G = \gcd(x_0, D).$$</p>
<p><strong>(a) $G$ dijeli $\gcd(x_0, D)$.</strong> Očito $G \mid x_0$. Treba pokazati $G \mid f_u - f_v$ za svaki par slova $u \ne v$. Dovoljno je naći dva valjana pridruživanja koja se razlikuju samo zamjenom susjednih znamenaka slova $u$ i $v$; tada je njihova razlika $\pm(f_u - f_v)$ i $G$ je dijeli.</p>
<ul>
<li>Ako nijedno od $u, v$ nije $P_1$: slovu $P_1$ damo znamenku $2$, slovu $u$ znamenku $0$, slovu $v$ znamenku $1$, a ostalim slovima preostale znamenke po volji. Pridruživanje je valjano, a valjano je i ono u kojem $u$ i $v$ zamijene znamenke, jer $P_1$ i dalje ima $2 \ne 0$.</li>
<li>Ako je $u = P_1$: slovu $P_1$ damo $1$, slovu $v$ damo $2$, ostalima preostale znamenke. Nakon zamjene $P_1$ ima $2$, a $v$ ima $1$ – oba pridruživanja su valjana.</li>
</ul>
<p>Ovdje smo koristili da postoje znamenke $0, 1, 2$, tj. $m \ge 3$. To je smisao rečenice iz službenog rješenja da se „$P_1$ može preslikati u $1$ ili $2$, pa se ekvivalentno može smatrati da smije i u $0$”: zabrana vodeće nule ne smanjuje skup razlika koje $G$ mora dijeliti. Ako je $v$ prividno slovo, „zamjena” znači da $u$ prijeđe na susjednu neiskorištenu znamenku, a razlika je $\pm f_u$.</p>
<p><strong>(b) $\gcd(x_0, D)$ dijeli svaki valjani broj.</strong> Neka je $x = \sum_c d_c f_c$ bilo koji valjani broj, a $x_0 = \sum_c d^0_c f_c$. Oba pridruživanja su permutacije znamenaka $0, \ldots, m-1$ po $m$ slova, pa je $\sum_c d_c = \sum_c d^0_c$, odnosno uz $e_c = d_c - d^0_c$ vrijedi $\sum_c e_c = 0$. Odaberimo bilo koje slovo $w$. Tada $$x - x_0 = \sum_c e_c f_c = \sum_c e_c f_c - f_w \sum_c e_c = \sum_c e_c\,(f_c - f_w),$$ a svaki pribrojnik je djeljiv s $D$. Dakle $x \equiv x_0 \pmod D$, pa $\gcd(x_0, D)$ dijeli $x$. Kako to vrijedi za svaki valjani $x$, $\gcd(x_0, D)$ dijeli i njihov NZD $G$.</p>
<p>Iz (a) i (b) slijedi $G = \gcd(x_0, D)$. Napomena: korak (b) je algebarski oblik tvrdnje „svako pridruživanje dobivamo iz početnog nizom zamjena” – ne moramo ni paziti prolaze li međukoraci kroz valjana pridruživanja.</p>

<h3>6. Dovoljne su susjedne razlike</h3>
<p>Parova slova ima $O(m^2)$, ali nam ne trebaju svi. Poredajmo slova u bilo koji niz $c_1, c_2, \ldots, c_r$ (npr. po abecedi ili po prvom pojavljivanju). Za $i \lt j$ je $$f_{c_i} - f_{c_j} = \sum_{t=i}^{j-1} \left(f_{c_t} - f_{c_{t+1}}\right)$$ (teleskopski zbroj), pa je $D$ jednak NZD-u samo $r - 1$ susjednih razlika $|f_{c_t} - f_{c_{t+1}}|$. To su „osnovne zamjene” iz službenog rješenja.</p>

<h3>7. Dva podslučaja</h3>
<p><strong>$k \lt m$ (postoji neiskorištena znamenka).</strong> Među slovima je barem jedno prividno s $f = 0$, pa $D$ dijeli $f_c - 0 = f_c$ za svako pravo slovo $c$; obratno, NZD svih $f_c$ dijeli svaku razliku. Dakle $D = \gcd$ svih $f_c$. Uz to je $x_0 = \sum d_c f_c$ višekratnik tog broja, pa je jednostavno $$G = \gcd_{c} f_c .$$ Provjera na primjerima: za $m = 10$, <code>cpc</code> je $f_c = 101$, $f_p = 10$, $G = 1$; za <code>ccpcccpc</code> je $f_c = 11011101 = 10001 \cdot 1101$, $f_p = 100010 = 10001 \cdot 10$, $G = 10001$; za $m = 4$, <code>cpccpc</code> je $f_c = 1105$, $f_p = 260$, $G = 65$.</p>
<p><strong>$k = m$ (sve znamenke su iskorištene).</strong> Nema prividnih slova. Uzmemo bilo koje valjano pridruživanje (u kodu: prvo slovo dobije $1$, drugo $0$, ostala redom $2, 3, \ldots$), izračunamo $x_0$ i $$G = \gcd\bigl(x_0,\ |f_{c_1} - f_{c_2}|,\ \ldots,\ |f_{c_{k-1}} - f_{c_k}|\bigr).$$ Primjer <code>dhcp</code>, $m = 4$: razlike su $48, 12, 3$, pa je $D = 3$; $x_0 = 1 \cdot 64 + 0 \cdot 16 + 2 \cdot 4 + 3 \cdot 1 = 75$ i $G = \gcd(75, 3) = 3$. To se slaže s napomenom iz zadatka: $D$ ovdje dijeli $m - 1$, a zbroj znamenaka je stalan.</p>
<p>Ako je $k = 1$ (jedno slovo), uz $m \ge 3$ vrijedi $k \lt m$, pa je odgovor $f_{P_1}$ – npr. za <code>aaa</code> su brojevi $d \cdot f_a$, $d = 1, \ldots, m-1$, i NZD im je $f_a$.</p>

<h3>8. Veličina brojeva</h3>
<p>Svi brojevi u računu su manji od $m^{n} \le 16^{16} = 2^{64}$: svaki $f_c$ i $x_0$ su brojevi s najviše $n$ znamenaka u bazi $m$. To ne stane u predznačni <code>long long</code> (do $2^{63} - 1$), ali stane u <code>unsigned long long</code>, koji koristimo u kodu; razlike zato računamo kao „veći minus manji”. Službeno rješenje savjetuje da se za $x_0$ odabere što manja vodeća znamenka: uz vodeću znamenku $1$ je $x_0 \lt 2 \cdot 16^{15} = 2^{61}$. Potenciju $m^{\,n-i}$ množimo samo dok nam treba (najveća je $m^{n-1} \lt 2^{64}$), da ne dođe do prelijevanja.</p>

<h3>9. Algoritam i složenost</h3>
<ol>
<li>Jednim prolazom zdesna nalijevo izračunaj $f_c$ za sva slova i zapamti redoslijed prvog pojavljivanja slova.</li>
<li>Ako je $m = 2$: ispiši $f_{P_1}$.</li>
<li>Inače, ako je $k \lt m$: ispiši NZD svih $f_c$.</li>
<li>Inače ($k = m$): izračunaj $x_0$ i ispiši NZD od $x_0$ i $k - 1$ susjednih razlika.</li>
</ol>
<p>Jedan testni primjer traži $O(|P|)$ operacija i $O(k)$ poziva Euklidova algoritma s brojevima do $A \lt 2^{64}$, ukupno $O(m + |P| + k \log A)$. Za $T = 5 \cdot 10^5$ to je nekoliko stotina milijuna jednostavnih operacija u najgorem slučaju, a u praksi oko $0.15$ s; zbog velikog $T$ treba brz ulaz i izlaz (<code>scanf</code>/<code>printf</code>). Memorija je $O(1)$.</p>
''',
    'verified': r'''uzorak 1/1; 300 slučajnih malih testova ($m \le 7$, $|P| \le 9$, uključujući slučajeve $k = m$ i $m = 2$) protiv brute forcea koji isproba sva pridruživanja slova znamenkama; dodatno je na $3000$ velikih slučajeva ($m \le 16$, $|P| \le 16$) odgovor uspoređen s NZD-om $400$ slučajno odabranih valjanih brojeva; 3 velika testa s $T = 5 \cdot 10^5$, $m = 16$, $|P| = 16$ (najviše $0.14$ s uz ograničenje $2$ s).''',
}
