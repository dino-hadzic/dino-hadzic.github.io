# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 5: Northern – zadatak I (Endless Road)."""

PROBLEM = {
    'letter': 'I', 'title': 'Endless Road', 'title_hr': 'Beskrajna cesta', 'slug': 'I_endless_road',
    'tl': '10 s', 'ml': '1024 MiB',
    'statement': r'''
<p>Na beskonačnom pravcu nalaze se tri žetona u cjelobrojnim točkama (moguće je da su dva ili više žetona u istoj točki). Svake sekunde jedan žeton, izabran jednako vjerojatno među sva tri, pomakne se u sljedeću cjelobrojnu točku (ako je bio u točki $x$, prelazi u točku $x + 1$).</p>
<p>Za svaku vrijednost $t$ od $1$ do $n$ tvoj je zadatak odrediti očekivanu vrijednost najveće koordinate žetona nakon $t$ sekundi.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalaze se tri cijela broja $a$, $b$, $c$ ($0 \le a \le b \le c \le 10^6$): početne koordinate žetona.</p>
<p>U drugom retku nalazi se jedan cijeli broj $n$ ($1 \le n \le 2 \cdot 10^6$): najveće vrijeme koje nas zanima.</p>
<h3>Izlaz</h3>
<p>Za svaki $t$ od $1$ do $n$ ispiši jedan redak s jednim brojem: očekivanu vrijednost najveće koordinate žetona nakon $t$ sekundi, izraženu kao cijeli broj modulo prostog broja $998\,244\,353$. Formalno, može se pokazati da je očekivanje racionalan broj $\frac{p}{q}$, gdje je $q$ relativno prost s $998\,244\,353$. Treba ispisati broj $p q^{-1}$ modulo $998\,244\,353$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>0 0 0
5</pre>
<p>Izlaz 1:</p>
<pre>1
332748119
554580198
813384290
110916042</pre>
<p>Ulaz 2:</p>
<pre>111 222 456
10</pre>
<p>Izlaz 2:</p>
<pre>332748574
665496692
457
332748575
665496693
458
332748576
665496694
459
332748577</pre>
''',
    'hints': [
        r'''
<p>Ne pokušavaj izračunati očekivanje za svaki $t$ ispočetka – to je dvostruka suma s $O(t^2)$ članova. Pitaj se radije: kako se očekivani maksimum promijeni u <em>jednoj</em> sekundi? Kada se maksimum uopće poveća i koja ti je vjerojatnost za to potrebna?</p>
''',
        r'''
<p>Maksimum poraste za $1$ točno kad je izabran žeton koji je trenutačno na maksimumu. Zato je prirast očekivanja jednak $\frac13$ očekivanog broja žetona na maksimumu, a za to treba znati samo vjerojatnosti „rubnih” događaja: dva žetona su izjednačena na vrhu (treći nije ispred njih), odnosno sva su tri u istoj točki. Drugi događaj je jedan jedini član multinomne razdiobe; prvi je jednostruka suma članova oblika $\frac{1}{x!\,(x+d)!\,z!}$.</p>
''',
        r'''
<p>Na jednostruku sumu primijeni isti trik još jednom. Nađi polinom u $x$ i $z$ koji ovisi samo o $m = 2x + d + z$ i koji se može napisati pomoću $z$, $z(z-1)$ i $x(x+d)$ – ti faktori „pojedu” po jedan faktorijel i pretvaraju član u član sume za $m - 1$ ili $m - 2$. Zbrajanjem po cijelom području dobivaš rekurziju $G(m)$ preko $G(m-1)$ i $G(m-2)$ uz $O(1)$ popravnih članova na rubu područja.</p>
''',
    ],
    'tips': [
        r'''Očekivanje maksimuma (ili bilo koje veličine koja se u koraku mijenja za $0$ ili $1$) često je lakše pratiti preko <em>prirasta</em>: $E[M_{t+1}] - E[M_t]$ je vjerojatnost da se veličina promijenila, a ta vjerojatnost ovisi samo o „rubu” (ovdje: tko je sve na maksimumu).''',
        r'''Sume članova s faktorijelima u nazivniku (hipergeometrijski članovi) zadovoljavaju kratke linearne rekurzije: množenje s $x$ pretvara $\frac{1}{x!}$ u $\frac{1}{(x-1)!}$. Potraži kombinaciju takvih faktora koja ovisi samo o indeksu sume; nakon zbrajanja po području ostaju samo popravci na rubu, a rub ima dimenziju manju za jedan.''',
        r'''Broj elemenata na maksimumu lako se izrazi uključivanjem–isključivanjem: $1$ plus broj parova izjednačenih na vrhu minus $1$ ako su sva tri izjednačena. Provjeri formulu na svim slučajevima (jedan, dva, tri na vrhu) prije nego što kreneš računati.''',
        r'''Kad rekurzija dijeli s izrazom poput $m^2 - d^2$, posebno obradi indekse u kojima je on nula (ovdje $m = d$, gdje suma ima jedan član), a inverze brojeva do $N$ dobij iz faktorijela: $\frac1i = \frac{(i-1)!}{i!}$.''',
    ],
    'solution': r'''
<p>Prema službenom rješenju (SPb SU LOUD Enough Contest 2). Imamo tri žetona; svake sekunde slučajno izabrani žeton napravi korak u pozitivnom smjeru. Tražimo očekivanje najveće koordinate. Ako žetoni naprave redom $x$, $y$, $z$ koraka, to je</p>
$$\begin{aligned}&F(n) = \sum_{x+y+z=n} \frac{n!}{3^n\, x!\, y!\, z!}\,\cdot\\ &\qquad\cdot\max(x+a,\, y+b,\, z+c).\end{aligned}$$
<p>Promotrimo jednostavniju sumu (za polaznu je logika ista):</p>
$$S(n) = \sum_{\substack{x+y+z=n\\ x+a \ge y+b\\ x+a \ge z+c}} \frac{1}{x!\,y!\,z!}.$$
<p>Pokušajmo izračunati $S(n)$ iz $S(n-1)$. Označimo $A(x,y,z) = \frac{1}{x!\,y!\,z!}$. Vrijedi</p>
$$\begin{aligned}n\,A(x,y,z) ={}& A(x-1,y,z)\\ &+ A(x,y-1,z)\\ &+ A(x,y,z-1),\end{aligned}$$
<p>pa ako tu jednakost zbrojimo po cijelom području, na desnoj strani dobijemo gotovo $3S(n-1)$. Problemi nastaju samo na rubovima: $S(n)$ treba umanjiti ili uvećati za sume u kojima je $x + a$ gotovo jednak $y + b$ ili $z + c$. To su sume oblika $\sum_{x+a \ge y+b} B(x,y)$, gdje je $B(x,y) = \frac{1}{x!\,(x+t)!\,y!}$.</p>
<p>Kako njih izračunati? Gotovo jednako: $B(x,y)$ izrazimo kao linearnu kombinaciju od $B(x-1,y)$, $B(x,y-1)$ i $B(x,y-2)$ i ponovno prijeđemo na rubove. Sada su rubovi mjesta gdje su sve tri vrijednosti $x+a$, $y+b$, $z+c$ gotovo jednake, a to su pojedinačni (multinomni) koeficijenti.</p>
<p>Složenost je $O(n)$ s velikom konstantom. Ideja radi za bilo koji broj točaka.</p>
<p><em>Napomena uz kod.</em> Prvi korak provodimo u vjerojatnosnom obliku: ako je $K_t$ broj žetona na maksimumu nakon $t$ sekundi, onda je $F(t+1) - F(t) = \frac13 E[K_t]$, što je upravo „$3S(n-1)$ plus rubovi”. Rubne sume računamo rekurzijom</p>
$$\begin{aligned}&(m^2 - d^2)\,B(x,y) =\\ &\quad 4B(x-1,y)\\ &\quad + (2m-1)\,B(x,y-1)\\ &\quad - B(x,y-2)\end{aligned}$$
<p>zbrojenom po području, gdje je $m = 2x + d + y$ ukupan broj koraka.</p>
''',
    'detailed': r'''
<h3>1. Model i zašto izravna formula nije dovoljna</h3>
<p>Neka su nakon $t$ sekundi žetoni napravili redom $x$, $y$, $z$ koraka, $x + y + z = t$. Svaki od $3^t$ nizova izbora jednako je vjerojatan, a nizova u kojima prvi žeton ima $x$, drugi $y$ i treći $z$ koraka ima $\frac{t!}{x!\,y!\,z!}$ (multinomni koeficijent: broj načina da $t$ sekundi podijelimo među žetone). Zato je</p>
$$P(x,y,z) = \frac{t!}{3^t\,x!\,y!\,z!},$$
<p>a traženo očekivanje</p>
$$\begin{aligned}&F(t) = \sum_{x+y+z=t} P(x,y,z)\,\cdot\\ &\qquad\cdot\max(a+x,\, b+y,\, c+z).\end{aligned}$$
<p>Suma ima oko $t^2/2$ članova, a treba nam za svaki $t \le 2\cdot 10^6$ – izravno računanje je beznadno. Službeno rješenje zato gradi $F(t)$ iz $F(t-1)$ tako da se sve „unutarnje” stvari pokrate i ostanu samo popravci na rubu, a zatim isti trik primijeni na te popravke. Mi ćemo oba koraka izvesti do kraja.</p>

<h3>2. Prvi korak: prirast očekivanja ovisi samo o tome tko je na vrhu</h3>
<p>Neka je $M_t$ najveća koordinata nakon $t$ sekundi, a $K_t$ broj žetona koji se u tom trenutku nalaze u točki $M_t$ (dakle $K_t \in \{1,2,3\}$).</p>
<p><strong>Tvrdnja 1.</strong> $E[M_{t+1}] = E[M_t] + \frac13 E[K_t]$, uz $E[M_0] = c$.</p>
<p><em>Dokaz.</em> Fiksirajmo stanje nakon $t$ sekundi. Ako je u sekundi $t+1$ izabran žeton koji je u točki $M_t$, on prelazi u $M_t + 1$ i maksimum poraste točno za $1$. Ako je izabran žeton koji je ispod maksimuma, njegova nova koordinata je najviše $M_t$, pa se maksimum ne mijenja. Žeton se bira jednoliko, neovisno o prošlosti, pa je uvjetna vjerojatnost porasta $K_t/3$. Uzimanjem očekivanja po svim stanjima dobivamo $E[M_{t+1} - M_t] = E[K_t]/3$. $\square$</p>
<p>To je vjerojatnosni zapis prvog koraka službenog rješenja. Ondje se jednakost koja izražava $n\,A(x,y,z)$ preko $A(x-1,y,z)$, $A(x,y-1,z)$ i $A(x,y,z-1)$ (ona samo kaže „zadnji je korak napravio prvi, drugi ili treći žeton”) zbraja po području u kojem je određeni žeton vodeći; unutrašnjost područja prelazi u isto područje za $n-1$ („$3S(n-1)$”), a razlika nastaje samo za stanja u kojima su žetoni izjednačeni na vrhu – upravo ona koja broji $K_t$.</p>

<h3>3. Broj žetona na vrhu pomoću uključivanja–isključivanja</h3>
<p>Za par žetona $\{i,j\}$ neka je $V_{ij}$ događaj „$i$ i $j$ su u istoj točki, a treći žeton nije ispred njih” (smije biti u istoj točki). Neka je $V_{123}$ događaj „sva tri žetona su u istoj točki”.</p>
<p><strong>Tvrdnja 2.</strong> Vrijedi</p>
$$\begin{aligned}K_t = 1 &+ [V_{12}] + [V_{13}]\\ &+ [V_{23}] - [V_{123}],\end{aligned}$$
<p>gdje je $[\cdot]$ jednako $1$ ako se događaj dogodio, inače $0$.</p>
<p><em>Dokaz.</em> Tri slučaja. Ako je na vrhu jedan žeton, nijedan događaj se nije dogodio: $1$. Ako su na vrhu točno dva, dogodio se točno jedan $V_{ij}$ (za taj par): $1 + 1 = 2$. Ako su na vrhu sva tri, dogodila su se sva tri $V_{ij}$ i $V_{123}$: $1 + 3 - 1 = 3$. $\square$</p>
<p>Dakle</p>
$$\begin{aligned}E[K_t] = 1 &+ P(V_{12}) + P(V_{13})\\ &+ P(V_{23}) - P(V_{123}),\end{aligned}$$
<p>i preostaje za svaki $t$ izračunati te četiri vjerojatnosti u $O(1)$.</p>

<h3>4. Sva tri žetona u istoj točki</h3>
<p>Ako su svi u točki $L$, onda je $x = L-a$, $y = L-b$, $z = L-c$ i $x+y+z = t$, tj. $3L = t + a + b + c$. Takav $L$ postoji samo ako je $t + a + b + c$ djeljivo s $3$ i $L \ge c$ (tada su svi brojevi koraka nenegativni jer je $c$ najveća početna koordinata). U tom slučaju</p>
$$P(V_{123}) = \frac{t!}{3^t}\cdot U,$$
$$U = \frac{1}{(L-a)!\,(L-b)!\,(L-c)!},$$
<p>inače je $0$. To je jedan član – „rub ruba” iz službenog rješenja.</p>

<h3>5. Rubna suma za jedan par</h3>
<p>Uzmimo par $\{i,j\}$ s početnim koordinatama $p_i \le p_j$ i treći žeton $k$ s koordinatom $p_k$. Neka žeton $j$ napravi $x$ koraka. Da bi se $i$ izjednačio s njim, mora napraviti $x + d$ koraka, gdje je $d = p_j - p_i \ge 0$. Treći žeton napravi $z$ koraka i ne smije biti ispred: $p_k + z \le p_j + x$, tj. $z \le x + e$ uz $e = p_j - p_k$ (može biti i negativan). Ukupan broj koraka je $m = 2x + d + z$. Označimo</p>
$$w(x,z) = \frac{1}{x!\,(x+d)!\,z!},$$
$$G(m) = \sum_{\substack{x,z \ge 0\\ 2x+d+z=m\\ z \le x+e}} w(x,z).$$
<p>Tada je $P(V_{ij}) = \frac{m!}{3^m}\,G(m)$. To je suma oblika $\sum B(x,y)$, $B(x,y) = \frac{1}{x!(x+t)!y!}$ iz službenog rješenja (naš $d$ je njihov $t$, naš $z$ njihov $y$). Za sortirane koordinate $a \le b \le c$ tri para daju:</p>
<ul>
<li>par $(a,b)$, treći $c$: $d = b-a$, $e = b-c \le 0$;</li>
<li>par $(a,c)$, treći $b$: $d = c-a$, $e = c-b$;</li>
<li>par $(b,c)$, treći $a$: $d = c-b$, $e = c-a$.</li>
</ul>
<p>Suma $G(m)$ je jednostruka (za zadani $m$ izbor $x$ određuje $z$), ali i dalje ima do $m/2$ članova, pa je ne smijemo računati izravno za svaki $m$. Trebamo rekurziju po $m$.</p>

<h3>6. Drugi korak: rekurzija za član $w$</h3>
<p>Dogovor: $w(x,z) = 0$ ako je $x \lt 0$ ili $z \lt 0$. Množenje faktorom koji „pojede” faktorijel daje tri osnovne jednakosti:</p>
$$z\,w(x,z) = w(x,z-1),$$
$$z(z-1)\,w(x,z) = w(x,z-2),$$
$$x(x+d)\,w(x,z) = w(x-1,z).$$
<p>Vrijede i na rubu: za $z = 0$ (odnosno $z \le 1$, odnosno $x = 0$) lijeva je strana $0$, a desna je $0$ po dogovoru. Prva jednakost smanjuje $m$ za $1$, druge dvije za $2$.</p>
<p>Želimo kombinaciju faktora $z$, $z(z-1)$ i $x(x+d)$ koja ovisi samo o $m$, jer se tada može izlučiti iz sume $G(m)$. Iz $2x + d = m - z$ slijedi</p>
$$\begin{aligned}4x(x+d) &= (2x+d)^2 - d^2\\ &= (m-z)^2 - d^2\\ &= m^2 - d^2 - 2mz + z^2,\end{aligned}$$
<p>a kako je $z^2 = z(z-1) + z$, dobivamo</p>
$$\begin{aligned}m^2 - d^2 ={}& 4x(x+d) + (2m-1)\,z\\ &- z(z-1).\end{aligned}$$
<p>Pomnožimo s $w(x,z)$ i primijenimo osnovne jednakosti:</p>
<p><strong>Tvrdnja 3.</strong> Za sve $x, z \ge 0$ i $m = 2x + d + z$ vrijedi</p>
$$\begin{aligned}&(m^2-d^2)\,w(x,z) =\\ &\quad 4\,w(x-1,z)\\ &\quad + (2m-1)\,w(x,z-1)\\ &\quad - w(x,z-2).\end{aligned}$$
<p>To je upravo „linearna kombinacija od $B(x-1,y)$, $B(x,y-1)$, $B(x,y-2)$” iz službenog rješenja, s eksplicitnim koeficijentima.</p>

<h3>7. Zbrajanje po području i rubni članovi</h3>
<p>Zbrojimo Tvrdnju 3 po području $R_m$ iz definicije sume $G(m)$, tj. po svim $x, z \ge 0$ za koje je $2x+d+z = m$ i $z \le x + e$. Lijevo je $(m^2-d^2)\,G(m)$. Desno svaku sumu prepišemo zamjenom varijable i usporedimo njezino područje s $R_{m-1}$, odnosno $R_{m-2}$. Područja se razlikuju samo po uvjetu $z \le x + e$, i to za najviše dvije dijagonale. Za zadani $m$ i cijeli $k$ neka je $T(m,k)$ vrijednost $w(x,z)$ u točki za koju vrijedi $z = x+e+k$ i $2x+d+z = m$. Takva je točka najviše jedna: uvrštavanjem dobivamo $3x = m - d - e - k$. Ako to nije nenegativan višekratnik broja $3$ ili je $z = x + e + k \lt 0$, stavljamo $T(m,k) = 0$.</p>
<ul>
<li><strong>$\sum_{R_m} w(x-1,z)$.</strong> Uz $x' = x-1 \ge 0$ uvjeti postaju $2x'+d+z = m-2$ i $z \le x' + e + 1$. To je $R_{m-2}$ proširen dijagonalom $z = x'+e+1$: suma je $G(m-2) + T(m-2,1)$.</li>
<li><strong>$\sum_{R_m} w(x,z-1)$.</strong> Uz $z' = z-1 \ge 0$: $2x+d+z' = m-1$ i $z' \le x+e-1$. To je $R_{m-1}$ bez dijagonale $z' = x+e$: suma je $G(m-1) - T(m-1,0)$.</li>
<li><strong>$\sum_{R_m} w(x,z-2)$.</strong> Uz $z' = z-2 \ge 0$: $2x+d+z' = m-2$ i $z' \le x+e-2$. To je $R_{m-2}$ bez dijagonala $z' = x+e$ i $z' = x+e-1$: suma je $G(m-2)$ $- T(m-2,0)$ $- T(m-2,-1)$.</li>
</ul>
<p>Članovi s $x' \lt 0$ ili $z' \lt 0$ jednaki su nuli pa ih smijemo izostaviti. Ukupno (uz $G(m-2)$ stoji koeficijent $4 - 1 = 3$):</p>
<p><strong>Tvrdnja 4.</strong></p>
$$\begin{aligned}&(m^2-d^2)\,G(m) =\\ &\quad 3\,G(m-2)\\ &\quad + (2m-1)\,G(m-1)\\ &\quad - (2m-1)\,T(m-1,0)\\ &\quad + 4\,T(m-2,1) + T(m-2,0)\\ &\quad + T(m-2,-1).\end{aligned}$$
<p>Svaki $T$ je umnožak triju inverznih faktorijela, pa se $G(m)$ dobiva iz $G(m-1)$ i $G(m-2)$ u $O(1)$.</p>

<h3>8. Početni uvjeti i dijeljenje</h3>
<ul>
<li>Za $m \lt d$ područje je prazno (žeton $i$ sam treba $d$ koraka): $G(m) = 0$.</li>
<li>Za $m = d$ koeficijent $m^2 - d^2$ je nula i rekurzija ne određuje $G(d)$. Tada je jedina točka $x = z = 0$, koja je u području točno kad je $0 \le e$: $G(d) = \frac{1}{d!}$ ako je $e \ge 0$, inače $0$.</li>
<li>Za $m \gt d$ je $m^2 - d^2 = (m-d)(m+d)$ s $1 \le m - d$ i $m + d \le 3\cdot 10^6 \lt p$, pa su oba faktora invertibilna modulo $p$. Inverz broja $i$ dobivamo iz faktorijela, $\frac{1}{i} = \frac{(i-1)!}{i!}$, pa faktorijele i inverzne faktorijele računamo do $n + (c-a) + 1$.</li>
</ul>
<p>U rekurziji se za $m = d+1$ javlja $G(d-1) = 0$, a svi $T(\cdot,\cdot)$ s premalim prvim argumentom sami ispadnu $0$ (uvjet $3x \ge 0$, $z \ge 0$).</p>

<h3>9. Algoritam</h3>
<ol>
<li>Izračunaj $k!$ i $\frac{1}{k!}$ modulo $p$ za $k \le n + (c-a) + 2$.</li>
<li>Postavi $E = c$ (to je $E[M_0]$) i težinu $W = \frac{m!}{3^m}$, na početku $W = 1$.</li>
<li>Za $m = 0, 1, \dots, n-1$: ažuriraj $W$; za svaki od tri para izračunaj $G(m)$ (Tvrdnja 4 ili početni uvjet); izračunaj član „sva tri” iz točke 4, $U$ ako $L$ postoji, inače $U = 0$; neka je $\Sigma$ zbroj triju vrijednosti $G(m)$; tada je $E[K_m] = 1 + W\cdot(\Sigma - U)$, pa $E \leftarrow E + \frac13 E[K_m]$ i ispiši $E$ – to je odgovor za $t = m+1$.</li>
</ol>

<h3>10. Provjera na prvom primjeru</h3>
<p>$a = b = c = 0$: za svaki par $d = e = 0$.</p>
<ul>
<li>$m = 0$: $G(0) = \frac{1}{0!} = 1$ za sva tri para, član „sva tri” je $1$ ($L = 0$). $E[K_0] = 1 + 3 - 1 = 3$, pa je $F(1) = 0 + \frac13\cdot 3 = 1$.</li>
<li>$m = 1$: u rekurziji su $m^2 - d^2 = 1$, $2m - 1 = 1$, $G(-1) = 0$ i $T(0,0) = 1$, pa je $G(1) = G(0) - T(0,0) = 0$ (doista, nakon jednog koraka nitko nije izjednačen na vrhu). $E[K_1] = 1$, $F(2) = 1 + \frac13 = \frac43$, što je $332748119$ modulo $p$.</li>
<li>$m = 2$: na desnoj strani su $3G(0) = 3$, $3\,(G(1) - T(1,0)) = 0$, $4T(0,1) = 0$, $T(0,0) = 1$ i $T(0,-1) = 0$, pa je $4G(2) = 4$, dakle $G(2) = 1$ (jedina točka je $x = 1$, $z = 0$). $P(V_{ij}) = \frac{2!}{9}\cdot 1 = \frac29$, $E[K_2] = 1 + 3\cdot\frac29 = \frac53$, $F(3) = \frac43 + \frac59 = \frac{17}{9}$, što je $554580198$ modulo $p$.</li>
</ul>

<h3>11. Složenost i zamke</h3>
<ul>
<li>Vrijeme $O(n + c - a)$: konstantan broj množenja po koraku za svaki od tri para; memorija su dva polja od najviše $3\cdot 10^6$ brojeva. Lokalno oko $0.3$ s uz ograničenje od $10$ s.</li>
<li>Par $(a,b)$ ima $e \le 0$: područje počinje tek kad par sustigne žeton $c$. Opća definicija $T(m,k)$ (provjera $x \ge 0$ i $z \ge 0$) to pokriva bez posebnih slučajeva.</li>
<li>Kad su neke početne koordinate jednake, ništa se ne mijenja: parovi se i dalje razlikuju po tome <em>koji</em> su žetoni izjednačeni, a Tvrdnja 2 vrijedi za žetone, ne za koordinate.</li>
<li>Ne zaboravi poseban slučaj $m = d$ (dijeljenje nulom) i to da za odgovor u trenutku $t$ trebaš $E[K]$ u trenutku $t - 1$.</li>
<li>Ispisuje se do $2\cdot 10^6$ redaka – koristi međuspremnik i jedan <code>fwrite</code>.</li>
<li>Isti postupak radi za više žetona: svaka razina rekurzije spušta dimenziju ruba za jedan, dok ne ostanu pojedinačni multinomni koeficijenti.</li>
</ul>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($n \le 45$; koordinate male, srednje i blizu $10^6$ s malim razmacima) protiv brute forcea koji DP-om po svim stanjima $(x, y)$ računa razdiobu u $O(n^3)$; 6 velikih testova s $n = 2\cdot 10^6$ (sve koordinate $0$, sve $10^6$, $(0, 10^6, 10^6)$, $(0, 0, 10^6)$, slučajne, slučajne s razmakom $\le 5$): najviše $0.33$ s uz ograničenje $10$ s.''',
}
