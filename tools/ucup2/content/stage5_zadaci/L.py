# -*- coding: utf-8 -*-
"""2nd Universal Cup, Stage 5: Northern – zadatak L "LCSLCSLCS"."""

PROBLEM = {
    'letter': 'L',
    'title': 'LCSLCSLCS',
    'title_hr': 'LCSLCSLCS',
    'slug': 'L_lcslcslcs',
    'tl': '10 s',
    'ml': '1024 MiB',
    'statement': r'''
<p>Zadane su dvije neprazne riječi $A$ i $B$ ($|A|, |B| \le 500$) sastavljene od velikih slova engleske abecede te dva cijela broja $n$ i $m$ takva da je $1 \le n, m \le 10^{15}$.</p>
<p>Neka je riječ $A^n$ nastala nadovezivanjem $n$ primjeraka riječi $A$, a riječ $B^m$ nadovezivanjem $m$ primjeraka riječi $B$. Tvoj je zadatak pronaći najdulji zajednički podniz (LCS, <em>longest common subsequence</em>) riječi $A^n$ i $B^m$.</p>
<h3>Ulaz</h3>
<p>U prvom su retku dva cijela broja $n$ i $m$ ($1 \le n, m \le 10^{15}$).</p>
<p>U drugom je retku neprazna riječ $A$ duljine najviše $500$.</p>
<p>U trećem je retku neprazna riječ $B$ duljine najviše $500$.</p>
<p>Obje se riječi sastoje od velikih slova engleske abecede.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan cijeli broj: duljinu najduljeg zajedničkog podniza riječi $A^n$ i $B^m$.</p>
<h3>Primjeri</h3>
<p>Ulaz:</p>
<pre>10 10
AB
BA</pre>
<p>Izlaz:</p>
<pre>19</pre>
<p>Ulaz:</p>
<pre>100000000 100000000
A
AB</pre>
<p>Izlaz:</p>
<pre>100000000</pre>
''',
    'hints': [
        r'''
<p>Zaboravi nakratko na $n$ i $m$. Kad bi znao $\mathrm{LCS}(A, w)$ za <em>svaki</em> komad $w$ beskonačne periodične riječi $B^\infty = BBB\ldots$, i isto to za neku drugu riječ $A'$, bi li mogao dobiti iste podatke za $AA'$? Kako izgleda sažet zapis svih tih vrijednosti odjednom? (Potraži „sticky braids” / „seaweed”: jedna permutacija stupaca pamti LCS riječi $A$ sa svim podriječima od $B$.)</p>
''',
        r'''
<p>Pletenica riječi $A$ prema $B^\infty$ je periodična permutacija cijelih brojeva, $\pi(j + |B|) = \pi(j) + |B|$, i može se izračunati u $O(|A||B|)$: svaki redak počni u ćeliji u kojoj se slova podudaraju. Pletenica riječi $AA'$ je „ljepljivi umnožak” pletenica od $A$ i $A'$, pa se pletenica riječi $A^n$ dobiva binarnim potenciranjem. Preostaje pitanje: kako pomnožiti dvije <em>beskonačne</em> pletenice?</p>
''',
        r'''
<p>Uzmi niti koje granicu između gornje i donje pletenice prelaze u tri uzastopna perioda ($3|B|$ niti), pomnoži ih kao obične konačne pletenice (min-plus umnožak dviju jediničnih Mongeovih matrica, u $O(N^2)$ zbog monotonosti položaja minimuma, ili algoritmom Steady Ant) i zadrži samo niti srednjeg perioda – one su točne. Na kraju je $\mathrm{LCS}(A^n, B^m) = m|B| - {}$(broj niti koje i počinju i završavaju unutar prvih $m|B|$ stupaca).</p>
''',
    ],
    'tips': [
        r'''<strong>LCS s puno upita nad podriječima ili s ponavljanjem</strong> gotovo uvijek znači ljepljive pletenice (seaweed): jedna permutacija veličine $|A| + |B|$ pamti $\mathrm{LCS}(A, B[l, r))$ za sve $l, r$, a nadovezivanju riječi odgovara asocijativan „ljepljivi” umnožak permutacija – dakle rade i binarno potenciranje i segmentno stablo.''',
        r'''<strong>Dokaz preko razlika susjednih DP vrijednosti.</strong> Kad su razlike susjednih polja DP tablice samo $0$ ili $1$ i monotone po nekom parametru (ovdje po početku podriječi), dovoljno je pamtiti prag na kojem se razlika mijenja. Pravilo prijelaza za pragove ($\min$/$\max$) često je mnogo jednostavnije od same tablice.''',
        r'''<strong>Beskonačan periodičan objekt svedi na konačan prozor</strong> od nekoliko perioda i <em>dokaži</em> da je sredina prozora točna. Ovdje je ključ bila „konveksnost u koracima duljine perioda”: funkcija $c(j + q) - c(j)$ je monotona, pa se optimum ne može sakriti daleko.''',
        r'''Kod min-plus umnoška matrica s Mongeovim svojstvom položaj minimuma je monoton po oba indeksa; obilaskom po dijagonalama granice se teleskopiraju i kubni algoritam postaje kvadratni (isti trik kao Knuthova optimizacija). Pripazi i na veličinu međurezultata: ovdje pomaci niti dosežu $n|A||B| \approx 2{,}5 \cdot 10^{20}$, što ne stane u 64 bita.''',
    ],
    'solution': r'''
<p>Treba izračunati LCS dviju dugih riječi s kratkim periodima. Zadatak je rješiv u vremenu $O(k \log k \log N + k^2)$, gdje je $k$ duljina riječi, a $N$ broj ponavljanja. Potreban je pojam <em>ljepljivih pletenica</em> (sticky braids), koje se još zovu i <em>seaweed</em> (vidi članke korisnika ko_osaga na Codeforcesu). Postoji i rješenje dinamičkim programiranjem bez pletenica u vremenu $O(k^3 \log N)$.</p>
<p><strong>Jedna riječ prema beskonačnoj.</strong> Najprije rješavamo jednostavniji zadatak: LCS riječi $A$ i $B^\infty$ pomoću ljepljivih pletenica. Rezultat je periodična pletenica (s periodom $B$) iz koje se kasnije odgovor za $A$ i $B^t$ za bilo koji $t$ dobiva u vremenu linearnom u $|B|$. Da bismo je izračunali, iz obje riječi izbacimo slova koja se pojavljuju samo u jednoj od njih, a zatim svaki novi redak počinjemo računati od ćelije sa „zidom” (ćelije u kojoj se slova podudaraju). Složenost ovog dijela je $O(|A||B|)$.</p>
<p><strong>Nadovezivanje.</strong> Sada treba naučiti nadovezivati takve periodične pletenice; ako to znamo dovoljno brzo, zadatak se rješava običnim binarnim potenciranjem. Glavna je prepreka to što su pletenice beskonačne. Međutim, ako uzmemo tri uzastopna perioda i spojimo ih kao obične pletenice, srednji period je ispravan period rezultata. Ideja dokaza: kad bi rezultat bio neispravan (neke se dvije niti sijeku dvaput), to bi se moralo dogoditi nitima iz dvaju susjednih perioda. Time je zadatak sveden na poznati problem množenja ljepljivih pletenica (ljepljivo množenje).</p>
<p><strong>Ljepljivo množenje</strong> je tropsko ($\min,+$) množenje dviju jediničnih Mongeovih matrica: naivno u kubnom vremenu ili u kvadratnom uz Knuthovu optimizaciju. Ukupne složenosti su tada $O(k^3 \log N)$ odnosno $O(k^2 \log N)$; u praksi je prva inačica oko pet puta brža od DP rješenja, a prema drugoj je određeno vremensko ograničenje. Postoji i algoritam <em>Steady Ant</em> koji ljepljivo množi u $O(k \log k)$, što daje ukupno $O(k \log k \log N + k^2)$.</p>
<p>Autori zahvaljuju Alexanderu Tiskinu na pomoći oko teorijske strane zadatka. Priloženi kôd koristi kvadratno množenje (inačicu prema kojoj je određeno ograničenje).</p>
''',
    'detailed': r'''
<h3>1. Priprema i oznake</h3>
<p>Slovo koje se ne pojavljuje u obje riječi ne može biti dio zajedničkog podniza, pa ga izbacimo (iz $A$ sva slova kojih nema u $B$ i obrnuto). Ako nakon toga ne ostane ništa, odgovor je $0$. Inače neka je $a$ pročišćena riječ $A$ duljine $p$, a $b$ pročišćena riječ $B$ duljine $q$; odgovor je $\mathrm{LCS}(a^n, b^m)$. Sada se <em>svako</em> slovo riječi $a$ pojavljuje u $b$ – to će nam trebati.</p>
<p>Riječ $b$ produljimo periodično na sve cijele indekse: $b_j = b_{j \bmod q}$. Za $l \le r$ neka je $b[l, r)$ komad $b_l b_{l+1} \ldots b_{r-1}$. Tražimo $\mathrm{LCS}(a^n, b[0, mq))$. Izravni DP ima $np \cdot mq$ polja, do $10^{35}$, pa trebamo sažet zapis koji se može „potencirati”.</p>

<h3>2. Niti: sažet zapis LCS-a sa svim komadima od $b$</h3>
<p>Zamislimo tablicu s $p$ redaka (slova riječi $a$) i beskonačno mnogo stupaca (indeksi $j \in \mathbb{Z}$, slova $b_j$). Kroz tablicu puštamo <em>niti</em>. U svaki stupac $c$ odozgo ulazi jedna nit; zovemo je nit $c$ (to joj je <em>polazište</em>). U svaku ćeliju ulaze dvije niti, jedna slijeva (vodoravna, polazište $V$) i jedna odozgo (okomita, polazište $H$), a izlaze jedna desno i jedna dolje, po pravilu:</p>
<ul>
<li>ako se slova retka i stupca <strong>podudaraju</strong>, niti <em>skreću</em>: ona odozgo izlazi desno, ona slijeva izlazi dolje;</li>
<li>ako se ne podudaraju i $V \lt H$, niti se <em>križaju</em>: vodoravna nastavlja desno, okomita dolje;</li>
<li>ako se ne podudaraju i $V \gt H$ (te su se dvije niti već jednom križale), opet <em>skreću</em>.</li>
</ul>
<p>Drugim riječima, pri nepodudaranju desno izlazi nit s manjim, a dolje nit s većim polazištem; dvije se niti zato križaju najviše jednom – odatle naziv „ljepljiva” pletenica. Niti se kreću samo desno i dolje. Neka je $\pi(s)$ stupac u kojem nit $s$ izlazi na dnu tablice; vrijedi $\pi(s) \ge s$. Zbog periodičnosti slova je $\pi(s + q) = \pi(s) + q$, pa je dovoljno pamtiti $\pi(0), \ldots, \pi(q-1)$. Preslikavanje $\pi$ je bijekcija na $\mathbb{Z}$ i zovemo ga <em>pletenicom</em> riječi $a$ (prema $b^\infty$).</p>
<p><strong>Kako izračunati jedan redak kad nema lijevog ruba?</strong> U retku sa slovom $x$ nađemo stupac $j_0$ s $b_{j_0} = x$ (postoji jer smo izbacili suvišna slova). U toj ćeliji nit odozgo sigurno izlazi desno, bez obzira na to što dolazi slijeva – to je „zid”. Zato krenemo od ćelije $j_0 + 1$ s poznatom vodoravnom niti i obradimo ćelije $j_0 + 1, \ldots, j_0 + q$. Posljednja je opet zid (periodična kopija ćelije $j_0$), pa znamo i što je iz nje izašlo dolje. Jedan redak stoji $O(q)$, cijela pletenica $O(pq)$.</p>
<p><strong>Teorem (niti računaju LCS).</strong> Za sve $l \le r$ vrijedi $$\mathrm{LCS}(a, b[l, r)) = (r - l) - D_\pi(l, r), \qquad D_\pi(l, r) = \#\{s \ge l : \pi(s) \lt r\}.$$ Riječima: od $r - l$ niti koje kreću iz stupaca $l, \ldots, r-1$ oduzmemo one koje na dnu izađu lijevo od $r$.</p>
<p><em>Dokaz.</em> Neka je $h_l(i, c) = \mathrm{LCS}(a[0, i), b[l, c))$ za $l \le c$. Poznato je da se LCS produljenjem jedne riječi za jedno slovo poveća za $0$ ili $1$, pa su razlike $$\Delta^{\to}_l(i, c) = h_l(i, c+1) - h_l(i, c), \qquad \Delta^{\downarrow}_l(i, c) = h_l(i+1, c) - h_l(i, c)$$ iz $\{0, 1\}$. Prvu pridružimo gornjem bridu ćelije $(i, c)$ (koliko vrijedi stupac $c$ uz prvih $i$ redaka), drugu njezinu lijevom bridu (koliko vrijedi redak $i$ uz stupce lijevo od $c$). Dokazujemo indukcijom po ćelijama:</p>
<p style="margin-left:1em">(★) ako gornji brid ćelije $(i, c)$ prelazi nit s polazištem $H$, a lijevi nit s polazištem $V$, onda za sve $l \le c$ vrijedi $\Delta^{\to}_l(i, c) = [\,l \gt H\,]$ i $\Delta^{\downarrow}_l(i, c) = [\,l \le V\,]$.</p>
<p>Baza (gornji rub, $i = 0$): $h_l(0, \cdot) = 0$, pa je $\Delta^{\to} = 0$, a kako je tu $H = c \ge l$, i $[l \gt H] = 0$. Korak: neka (★) vrijedi za ulazne bridove ćelije $(i, c)$ i neka je $u = h_l(i, c)$. Tada je $h_l(i, c+1) = u + \Delta^{\to}$, $h_l(i+1, c) = u + \Delta^{\downarrow}$, a po običnoj LCS rekurziji $h_l(i+1, c+1)$ je $u + 1$ ako se slova podudaraju, inače $u + \max(\Delta^{\to}, \Delta^{\downarrow})$. Razlike na izlaznim bridovima (donji brid je gornji brid ćelije ispod, desni je lijevi brid ćelije desno) su:</p>
<ul>
<li><em>podudaranje:</em> dolje $1 - \Delta^{\downarrow} = [l \gt V]$, desno $1 - \Delta^{\to} = [l \le H]$. Dolje je dakle izašla nit $V$, desno nit $H$ – niti su skrenule.</li>
<li><em>nepodudaranje:</em> dolje $\max(\Delta^{\to}, \Delta^{\downarrow}) - \Delta^{\downarrow}$, što je $1$ točno kad je $\Delta^{\to} = 1$ i $\Delta^{\downarrow} = 0$, tj. $l \gt \max(H, V)$; desno $\max(\Delta^{\to}, \Delta^{\downarrow}) - \Delta^{\to}$, što je $1$ točno kad je $l \le \min(H, V)$. Dolje izlazi nit s većim, desno nit s manjim polazištem – upravo pravilo križanja.</li>
</ul>
<p>Za desni brid tvrdnja treba vrijediti i za $l = c + 1$: tada je razlika $0$ (riječ $b[l, c+1)$ je prazna), a i polazište niti je najviše $c \lt l$. Indukcija unutar retka kreće od zida: ako je $(i, j_0)$ podudaranje, onda je $h_l(i+1, j_0+1) = h_l(i, j_0) + 1$, pa je razlika na desnom bridu $1 - \Delta^{\to}_l(i, j_0) = [l \le H]$ bez ikakve pretpostavke o lijevom bridu. Time je (★) dokazano za sve bridove.</p>
<p>Na dnu tablice ($i = p$) neka je $o(c)$ polazište niti koja izlazi u stupcu $c$. Zbrajanjem razlika $$\mathrm{LCS}(a, b[l, r)) = \sum_{c=l}^{r-1} [\,l \gt o(c)\,] = (r - l) - \#\{c \in [l, r) : o(c) \ge l\}.$$ Nit s polazištem $\ge l$ ionako izlazi u stupcu $\ge l$, pa je zadnji broj upravo $\#\{s \ge l : \pi(s) \lt r\}$. $\blacksquare$</p>
<p>Obrnuto, brojevi $D_\pi$ određuju $\pi$: $D_\pi(s, r) - D_\pi(s+1, r) = [\pi(s) \lt r]$.</p>

<h3>3. Nadovezivanje riječi = ljepljivi umnožak</h3>
<p>Neka su $u$ i $v$ dvije riječi (redci) s pletenicama $x$ i $y$. Zajednički podniz riječi $uv$ i komada $b[l, r)$ dijeli taj komad na dio sparen s $u$ i dio sparen s $v$, pa je $$\mathrm{LCS}(uv, b[l, r)) = \max_{l \le j \le r} \big(\mathrm{LCS}(u, b[l, j)) + \mathrm{LCS}(v, b[j, r))\big).$$ Uvrstimo teorem; duljine se zbroje u $r - l$, pa za pletenicu $z$ riječi $uv$ vrijedi $$D_z(l, r) = \min_{j} \big(D_x(l, j) + D_y(j, r)\big). \tag{1}$$ Minimum smijemo uzeti po svim cijelim $j$: za $j \lt l$ prvi je pribrojnik $0$ (jer $x(s) \ge s$), a drugi ne raste s $j$, pa $j = l$ nije lošiji; simetrično za $j \gt r$. Pletenica $z$ dakle ovisi samo o $x$ i $y$; pišemo $z = x \boxdot y$ i zovemo to <em>ljepljivim umnoškom</em>. Slikovito: nit najprije prođe gornju pletenicu $x$, zatim donju $y$, a par niti koji bi se križao drugi put to ne učini. Formula (1) je tropski ($\min, +$) umnožak matrica $D_x$ i $D_y$.</p>
<p>Pletenica riječi $a^n$ je zato $n$-ta ljepljiva potencija pletenice $\pi$ riječi $a$. Računamo je binarnim potenciranjem: pletenica od $a^{2e}$ je $\pi_e \boxdot \pi_e$, a rezultat množimo s onim potencijama koje odgovaraju bitovima broja $n$ – ukupno najviše oko $2\log_2 n \le 100$ umnožaka. (Koristimo samo to da je pletenica riječi $uv$ umnožak pletenica od $u$ i $v$.)</p>

<h3>4. Umnožak beskonačnih pletenica: tri perioda su dovoljna</h3>
<p>Problem je što su niti u $a^n$ jako „razvučene”: pomak $\pi(s) - s$ može biti reda $n \cdot p \cdot q$, pa prozor stupaca koji bi obuhvatio sve bitno ne postoji. Spas je u tome da niti ne gledamo po stupcima na vrhu, nego po stupcu u kojem prelaze <em>sredinu</em> (granicu između gornje pletenice $x$ i donje $y$).</p>
<p>Za nit koja sredinu prelazi u stupcu $\mu$ neka je $\mathrm{vrh}(\mu) = x^{-1}(\mu)$ njezino polazište, a $\mathrm{dno}(\mu) = y(\mu)$ stupac u koji bi stigla kroz $y$. Vrijedi $\mathrm{vrh}(\mu + q) = \mathrm{vrh}(\mu) + q$ i $\mathrm{dno}(\mu + q) = \mathrm{dno}(\mu) + q$. Formula (1) u tim oznakama glasi $D_z(i, k) = \min_j c_{i,k}(j)$, gdje je $$c_{i,k}(j) = \#\{\mu \lt j : \mathrm{vrh}(\mu) \ge i\} + \#\{\mu \ge j : \mathrm{dno}(\mu) \lt k\}.$$</p>
<p><strong>Postupak.</strong> Uzmemo $N = 3q$ niti sa sredinom $\mu \in [0, 3q)$. Njihova polazišta zamijenimo rangovima $0..N-1$ (po veličini), a isto učinimo s vrijednostima $\mathrm{dno}$. Dobijemo dvije obične permutacije: $P$ (rang vrha $\to \mu$) i $Q$ ($\mu \to$ rang dna). Izračunamo konačan min-plus umnožak $$C(i, k) = \min_{0 \le j \le N} \big(D_P(i, j) + D_Q(j, k)\big),$$ i za svaku nit sa sredinom u <em>srednjem</em> periodu, $\mu \in [q, 2q)$, s rangom vrha $i$, odredimo $\rho = \#\{k \in [1, N] : C(i, k) = C(i+1, k)\}$. Tvrdimo: ta nit u umnošku $z$ završava u stupcu koji je $\rho$-ti po veličini (brojeći od $0$) među $3q$ vrijednosti $\mathrm{dno}$. Tih $q$ niti ima polazišta u svih $q$ ostataka modulo $q$, pa periodičnošću dobivamo cijeli $z$.</p>
<p><strong>Dokaz.</strong> Neka je $t$ polazište niti sa sredinom $\mu_t \in [q, 2q)$ i neka je $k$ bilo koji cijeli broj. Želimo odlučiti vrijedi li $z(t) \lt k$, tj. je li $D_z(t, k) - D_z(t+1, k) = 1$. Funkcije $c_{t,k}$ i $c_{t+1,k}$ razlikuju se samo za nit $t$: $c_{t,k}(j) = c(j) + [\mu_t \lt j]$, gdje je $c = c_{t+1,k}$. Označimo $$L = \min_{j \le \mu_t} c(j), \qquad R = \min_{j \gt \mu_t} c(j).$$ Tada je $D_z(t, k) = \min(L, R + 1)$ i $D_z(t+1, k) = \min(L, R)$, pa je $$z(t) \lt k \iff R \lt L. \tag{2}$$ U konačnom prozoru računamo isto, ali samo s nitima $\mu \in [0, 3q)$ i rezovima $j \in [0, 3q]$. Za takve $j$ je konačna cijena jednaka $c(j)$ umanjenom za konstantu (broj niti s $\mu \lt 0$ i $\mathrm{vrh} \ge t+1$ te niti s $\mu \ge 3q$ i $\mathrm{dno} \lt k$), koja ne ovisi o $j$. Zato prozor zapravo uspoređuje $L_w = \min_{0 \le j \le \mu_t} c(j)$ i $R_w = \min_{\mu_t \lt j \le 3q} c(j)$. Treba dokazati: $R \lt L \iff R_w \lt L_w$.</p>
<p><em>Ključno svojstvo.</em> Promotrimo $g(j) = c(j + q) - c(j)$. Pomicanjem reza s $j$ na $j + q$ niti $\mu \in [j, j+q)$ prelaze s desne na lijevu stranu, pa je $$g(j) = \#\{\mu \in [j, j+q) : \mathrm{vrh}(\mu) \ge t+1\} - \#\{\mu \in [j, j+q) : \mathrm{dno}(\mu) \lt k\}.$$ Kad $j$ poraste za $1$, iz intervala ispada $\mu = j$, a ulazi $j + q$, čiji su vrh i dno za $q$ veći. Prvi broj zato ne pada, drugi ne raste: <strong>$g$ je neopadajuća</strong>. Za jako male $j$ je $g(j) = -q$, za jako velike $+q$. Neka je $e$ najveći $j$ s $g(j) \lt 0$. Tada: (i) za $j \le e$ je $c(j + q) \lt c(j)$ – pomak udesno za $q$ strogo popravlja; (ii) za $j \gt e$ je $c(j + q) \ge c(j)$ – pomak ulijevo za $q$ u točku desno od $e$ ne kvari.</p>
<p><em>Tri slučaja</em> (sjetimo se da je $q \le \mu_t \le 2q - 1$):</p>
<ul>
<li>$e \ge \mu_t$. Svaki $j \le \mu_t$ pomičemo udesno za $q$ dok ne prijeđe $\mu_t$; po (i) cijena strogo pada, a završimo u $(\mu_t, \mu_t + q] \subseteq (\mu_t, 3q]$. Dakle svaki lijevi rez strogo gubi od nekog desnog unutar prozora: $R \lt L$ i $R_w \lt L_w$.</li>
<li>$e \le \mu_t - q$. Svaki $j \gt \mu_t$ pomičemo ulijevo za $q$ dok je veći od $\mu_t$; svaka točka u koju stanemo veća je od $\mu_t - q \ge e$, pa po (ii) cijena ne raste, a završimo u $(\mu_t - q, \mu_t] \subseteq [0, \mu_t]$. Dakle $L \le R$ i $L_w \le R_w$.</li>
<li>$\mu_t - q \lt e \lt \mu_t$. Intervali $I_1 = (e, \mu_t]$ i $I_2 = (\mu_t, e + q]$ su neprazni i leže u prozoru; neka su $M_1$, $M_2$ minimumi od $c$ na njima. Svaki rez se pomacima za $q$ može dovesti u $I_1 \cup I_2$: slijeva uz strogi pad cijene (i), zdesna bez rasta (ii). Ako je $M_1 \le M_2$, svaki desni rez stoji barem $M_1$, pa je $L \le L_w \le M_1 \le R \le R_w$. Ako je $M_1 \gt M_2$, svaki lijevi rez stoji strogo više od $M_2$ (rezovi u $I_1$ barem $M_1$, oni lijevo od $e$ strogo više od svoje slike u $I_1 \cup I_2$), pa je $R \le R_w \le M_2 \lt L \le L_w$.</li>
</ul>
<p>U svim je slučajevima odluka prozora jednaka pravoj. Još treba pročitati odgovor. Konačna cijena ovisi o $k$ samo kroz broj $\kappa$ prozorskih vrijednosti $\mathrm{dno}$ manjih od $k$, i jednaka je $C(i, \kappa)$ odnosno $C(i+1, \kappa)$. Prava funkcija $[z(t) \lt k]$ skače s $0$ na $1$ točno između $k = z(t)$ i $k = z(t) + 1$, a prozorska joj je jednaka za svaki $k$; zato se $\kappa$ na tom mjestu mora promijeniti, tj. $z(t)$ je jedna od prozorskih vrijednosti $\mathrm{dno}$, i to ona s rangom $\rho = \#\{\kappa \ge 1 : C(i, \kappa) = C(i+1, \kappa)\}$. $\blacksquare$</p>
<p>(Službeno rješenje ovu tvrdnju samo skicira: „uzmi tri uzastopna perioda, srednji je ispravan”. Jedan period nije dovoljan – to pokazuje i stress test.)</p>

<h3>5. Konačan min-plus umnožak u $O(N^2)$</h3>
<p>Matrice $D_P(i, j) = \#\{s \ge i : P(s) \lt j\}$ i $D_Q$ dimenzija $(N+1) \times (N+1)$ punimo izravno: $D_P(i, j) = D_P(i+1, j) + [P(i) \lt j]$. Naivni umnožak je $O(N^3)$, previše za $N = 1500$ i stotinjak množenja. Neka je $\mathrm{opt}(i, k)$ <em>najmanji</em> $j$ u kojem se postiže $C(i, k)$.</p>
<p><strong>Lema.</strong> $\mathrm{opt}(i, k) \le \mathrm{opt}(i+1, k)$ i $\mathrm{opt}(i, k) \le \mathrm{opt}(i, k+1)$.</p>
<p><em>Dokaz.</em> Neka je $f_{i,k}(j) = D_P(i, j) + D_Q(j, k)$ i $j_0 = \mathrm{opt}(i, k)$, dakle $f_{i,k}(j) \gt f_{i,k}(j_0)$ za sve $j \lt j_0$. Vrijedi $f_{i,k}(j) = f_{i+1,k}(j) + [P(i) \lt j]$, a $[P(i) \lt j]$ ne pada s $j$, pa je za $j \lt j_0$ $$f_{i+1,k}(j) - f_{i+1,k}(j_0) \ge f_{i,k}(j) - f_{i,k}(j_0) \gt 0,$$ tj. nijedan $j \lt j_0$ nije optimalan ni za $(i+1, k)$. Slično je $f_{i,k+1}(j) = f_{i,k}(j) + [Q^{-1}(k) \ge j]$, a taj dodatak ne raste s $j$, pa $j \lt j_0$ ostaje strogo lošiji od $j_0$ i za $(i, k+1)$. $\blacksquare$ (To je posljedica Mongeova svojstva matrica; kako su im „gustoće” permutacijske matrice, zovu se <em>jedinične Mongeove</em>.)</p>
<p>Iz leme: $\mathrm{opt}(i-1, k) \le \mathrm{opt}(i, k) \le \mathrm{opt}(i, k+1)$. Polja obilazimo po dijagonalama $d = i - k$ rastućim redom; obje granice leže na dijagonali $d - 1$ pa su već poznate, i $j$ tražimo samo između njih. Na jednoj dijagonali gornja granica polja $(i, k)$ je donja granica sljedećeg polja $(i+1, k+1)$, pa se duljine pretraženih intervala teleskopiraju u $O(N)$ po dijagonali, ukupno $O(N^2)$. (Isti argument kao kod Knuthove optimizacije. Algoritam Steady Ant radi isto u $O(N \log N)$ metodom podijeli pa vladaj, ali ovdje nije potreban.) Matricu $D_Q$ držimo transponiranu, pa unutarnja petlja čita dva uzastopna niza.</p>

<h3>6. Odgovor</h3>
<p>Neka je $\pi_n$ pletenica riječi $a^n$. Po teoremu je $$\mathrm{LCS}(a^n, b^m) = mq - \#\{s \in [0, mq) : \pi_n(s) \lt mq\}.$$ Za ostatak $r \in [0, q)$ niti $r + tq$ ($0 \le t \lt m$) završavaju u $\pi_n(r) + tq$, pa brojimo $t$ s $\pi_n(r) + tq \lt mq$: njih je $\left\lfloor \frac{mq - \pi_n(r) - 1}{q} \right\rfloor + 1$, ograničeno na $[0, m]$. To je $O(q)$.</p>

<h3>7. Rubni slučajevi i detalji</h3>
<ul>
<li>Riječi bez zajedničkog slova: odgovor $0$ (inače zid ne bi postojao).</li>
<li>Veliki brojevi: u jednom retku nit se pomakne najviše $q$ udesno, pa je pomak u $a^n$ najviše $npq \le 2{,}5 \cdot 10^{20}$ – više od $2^{63}$. Položaje zato držimo u <code>__int128</code>; odgovor je najviše $5 \cdot 10^{17}$.</li>
<li>Polazišta niti u prozoru mogu biti negativna, pa dijeljenje s $q$ mora zaokruživati prema dolje.</li>
<li>Vrijednosti u matricama su najviše $N \le 1500$ i stanu u 16 bita (četiri matrice po oko $4{,}5$ MB).</li>
<li>Nema rekurzije.</li>
</ul>

<h3>8. Složenost</h3>
<p>Pletenica riječi $a$: $O(|A||B|)$. Svaki od $O(\log n)$ ljepljivih umnožaka: sortiranje $3q$ niti i $O((3q)^2)$ za matrice. Ukupno $O(|A||B| + |B|^2 \log n)$ vremena i $O(|B|^2)$ memorije – inačica $O(k^2 \log N)$ iz službenog rješenja.</p>
''',
    'verified': r'''uzorci 2/2; 3000 slučajnih malih testova (riječi duljine do $8$ nad abecedama od $1$ do $7$ slova, $n, m \le 300$) protiv brute forcea koji ispiše $A^n$ i $B^m$ i računa obični LCS DP; 3 velika testa s $|A| = |B| = 500$ i $n, m \approx 10^{15}$ (uključujući $n = 2^{49} - 1$, kad je množenja najviše): najsporiji oko $4$ s uz ograničenje $10$ s.''',
}
