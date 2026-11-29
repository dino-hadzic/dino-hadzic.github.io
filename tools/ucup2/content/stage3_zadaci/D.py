# -*- coding: utf-8 -*-
PROBLEM = {
    'letter': 'D',
    'title': 'Discrete Fourier Transform',
    'title_hr': 'Diskretna Fourierova transformacija',
    'slug': 'D_discrete_fourier_transform',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Zadan je niz cijelih brojeva $f_0, f_1, \dots, f_{n-1}$. Diskretna Fourierova transformacija daje niz kompleksnih brojeva $F_0, F_1, \dots, F_{n-1}$ takav da je</p>
$$F_t = \sum_{s=0}^{n-1} f_s \, e^{-2\pi i s t / n}$$
<p>za svaki $t = 0, 1, \dots, n-1$, gdje je $e^{i\theta} = \cos\theta + i \sin\theta$, a $i$ je imaginarna jedinica, $i^2 = -1$.</p>
<p>Smiješ vrijednost $f_k$ postaviti na bilo koji cijeli broj tako da najveća među vrijednostima $|F_0|, |F_1|, \dots, |F_{n-1}|$ bude što manja. Ovdje je $|z| = |p + qi| = \sqrt{p^2 + q^2}$ ($p, q \in \mathbb{R}$) modul kompleksnog broja $z$.</p>
<h3>Ulaz</h3>
<p>U prvom su retku dva cijela broja $n$ ($1 \le n \le 2\,000$) i $k$ ($0 \le k \lt n$).</p>
<p>U drugom je retku $n$ cijelih brojeva $f_0, f_1, \dots, f_{n-1}$ ($-2\,000 \le f_i \le 2\,000$).</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s jednim realnim brojem: najmanju moguću vrijednost najvećeg među brojevima $|F_0|, |F_1|, \dots, |F_{n-1}|$ nakon što $f_k$ postaviš na neki cijeli broj.</p>
<p>Odgovor se prihvaća ako mu apsolutna ili relativna pogreška nije veća od $10^{-9}$. Formalno, ako je tvoj ispis $a$, a odgovor žirija $b$, ispis se prihvaća ako i samo ako je</p>
$$\frac{|a-b|}{\max\{1, |b|\}} \le 10^{-9}.$$
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>3 2
1 1 0</pre>
<p>Izlaz:</p>
<pre>2.0</pre>
''',
    'hints': [
        r'''
<p>Zaboravi na trenutak cijeli niz i pitaj se samo: ako $f_k$ povećaš za $d$, kako se promijeni jedan jedini $F_t$? Transformacija je zbroj, a $f_k$ se pojavljuje u točno jednom pribrojniku. Nacrtaj $F_t$ kao točku u kompleksnoj ravnini – po kakvoj se krivulji ona giba dok $d$ raste?</p>
''',
        r'''
<p>Točka $F_t$ giba se po pravcu: $F_t + d \cdot e^{-2\pi i k t/n}$. Kako izgleda graf udaljenosti od ishodišta do točke koja jednoliko putuje po pravcu, kao funkcija od $d$? Što se s takvim oblikom grafa dogodi kad uzmeš maksimum po svim $t$?</p>
''',
        r'''
<p>Svaka je udaljenost konveksna funkcija od $d$, a maksimum konveksnih funkcija opet je konveksan. Konveksnu funkciju jedne (cjelobrojne) varijable minimiziramo ternarnim pretraživanjem; jedno izračunavanje funkcije košta $O(n)$ ako su svi $F_t$ unaprijed izračunati izravno po definiciji u $O(n^2)$. Još samo treba odrediti u kojem rasponu tražiti $d$.</p>
''',
    ],
    'tips': [
        r'''<strong>„Promijeni jedan parametar” + linearna transformacija = gibanje po pravcu.</strong> Kad je izlaz linearan u ulazu (DFT, zbrojevi, skalarni produkti), promjena jedne ulazne vrijednosti pomiče svaki izlaz afino. Norma afine funkcije je konveksna, pa se takvi zadaci često svode na minimizaciju konveksne funkcije jedne varijable.''',
        r'''<strong>Minimaks konveksnih funkcija je konveksan.</strong> Maksimum bilo koje familije konveksnih funkcija je konveksan (minimum nije!). Čim prepoznaš „minimiziraj najveće od …”, a svaki je član konveksan po parametru, smiješ koristiti ternarno pretraživanje.''',
        r'''<strong>Ternarno pretraživanje po cijelim brojevima</strong> radi za svaku konveksnu funkciju, i s platoom u minimumu: ako je $h(m_1) \lt h(m_2)$, neki minimum je lijevo od $m_2$, inače je neki desno od $m_1$ ili u $m_1$. Kad traženi argument mora biti cijeli broj, pretražuj odmah po cijelim brojevima umjesto da tražiš realni minimum pa zaokružuješ.''',
        r'''<strong>Uspoređuj kvadrate, korijen vadi jednom.</strong> $|z|^2$ ima isti poredak kao $|z|$, a izbjegava $n$ korijena po izračunu. Indekse korijena iz jedinice računaj cjelobrojno ($st \bmod n$) i čitaj iz tablice – brže je i točnije od pozivanja <code>cos</code>/<code>sin</code> s velikim kutovima.''',
    ],
    'solution': r'''
<p>Najprije po definiciji iz teksta zadatka izračunamo $F_0, F_1, \dots, F_{n-1}$ prije promjene. Svaki $F_i$ odgovara jednoj točki kompleksne ravnine, a modul $|F_i|$ je udaljenost te točke od ishodišta. Kad mijenjamo $f_k$, svaka se točka giba po nekom svom pravcu, pa je udaljenost svake točke od ishodišta konveksna funkcija od $f_k$. Maksimum tih konveksnih funkcija opet je konveksna funkcija, pa vrijednost $f_k$ možemo izravno tražiti ternarnim pretraživanjem.</p>
<p>Vremenska složenost je $O(n^2 + n \log A)$, gdje je $A$ veličina raspona u kojem tražimo $f_k$.</p>
''',
    'detailed': r'''
<h3>1. Što radi promjena jednog člana</h3>
<p>Označimo $\omega = e^{2\pi i/n}$. To je <em>$n$-ti korijen iz jedinice</em>: kompleksan broj modula $1$ za koji je $\omega^n = 1$; množenje s $\omega^j$ geometrijski znači rotaciju oko ishodišta za kut $2\pi j/n$. Definicija iz zadatka tada glasi</p>
$$F_t = \sum_{s=0}^{n-1} f_s\, \omega^{-st}.$$
<p>Neka je $d$ cijeli broj za koji promijenimo $f_k$, tj. nova vrijednost je $f_k + d$. Kako novu vrijednost smijemo birati bilo kako, i $d$ je bilo koji cijeli broj. U zbroju se mijenja samo pribrojnik sa $s = k$, pa je novi koeficijent</p>
$$F_t(d) = F_t + d\,\omega^{-kt}.$$
<p>Dakle, kad $d$ raste, točka $F_t(d)$ kreće iz $F_t$ i giba se <strong>po pravcu</strong> u smjeru jediničnog vektora $\omega^{-kt}$, jediničnom brzinom. Svaki $t$ ima svoj pravac (smjerovi se razlikuju), ali sve točke pokreće isti parametar $d$.</p>
<h3>2. Svi pravci postaju vodoravni</h3>
<p>Račun se pojednostavi ako svaku točku zarotiramo tako da joj smjer gibanja postane realna os. Rotacija ne mijenja udaljenost od ishodišta: $|z \cdot \omega^{j}| = |z| \cdot |\omega^j| = |z|$. Pomnožimo zato $F_t(d)$ s $\omega^{kt}$:</p>
$$|F_t(d)| = \left|F_t\,\omega^{kt} + d\right| = |G_t + d|,$$
<p>gdje je $G_t = F_t\,\omega^{kt} = a_t + i\,b_t$ ($a_t, b_t$ realni). Slijedi</p>
$$|F_t(d)| = \sqrt{(a_t + d)^2 + b_t^2}.$$
<p>Brojeve $G_t$ možemo izračunati i izravno, bez posebnog množenja:</p>
$$G_t = \sum_{s=0}^{n-1} f_s\,\omega^{(k-s)t}.$$
<p>Tražimo cijeli $d$ koji minimizira</p>
$$g(d) = \max_{0 \le t \lt n} \sqrt{(a_t+d)^2 + b_t^2}.$$
<h3>3. Zašto je $g$ konveksna</h3>
<p>Funkcija $\varphi$ realne varijable je <em>konveksna</em> ako za sve $x, y$ i svaki $\lambda \in [0,1]$ vrijedi $$\varphi(\lambda x + (1-\lambda) y) \le \lambda \varphi(x) + (1-\lambda)\varphi(y)$$ – graf je „zdjela”: tetiva između dviju točaka grafa nikad nije ispod grafa.</p>
<p><strong>Tvrdnja 1.</strong> $\varphi_t(d) = |G_t + d|$ je konveksna. <em>Dokaz.</em> Za $x, y$ i $\lambda \in [0,1]$ je $$G_t + \lambda x + (1-\lambda) y = \lambda (G_t + x) + (1-\lambda)(G_t + y),$$ pa po nejednakosti trokuta $|u + v| \le |u| + |v|$ dobivamo</p>
$$\varphi_t(\lambda x + (1-\lambda)y) \le \lambda\,|G_t + x| + (1-\lambda)\,|G_t + y|,$$
<p>što je upravo $\lambda\varphi_t(x) + (1-\lambda)\varphi_t(y)$. $\blacksquare$</p>
<p>Geometrijski: udaljenost od ishodišta do točke koja putuje pravcem najprije pada do nožišta okomice, a zatim raste; graf je grana hiperbole (ili „V” oblika $|a_t + d|$ ako pravac prolazi kroz ishodište, tj. $b_t = 0$).</p>
<p><strong>Tvrdnja 2.</strong> Maksimum konveksnih funkcija je konveksan. <em>Dokaz.</em> Neka je $g = \max_t \varphi_t$ i neka se u točki $z = \lambda x + (1-\lambda) y$ maksimum postiže za indeks $t^*$. Tada je</p>
$$g(z) = \varphi_{t^*}(z) \le \lambda \varphi_{t^*}(x) + (1-\lambda)\varphi_{t^*}(y) \le \lambda g(x) + (1-\lambda) g(y). \;\blacksquare$$
<p>Dakle $g$ je konveksna funkcija realnog $d$, pa je konveksna i kad je promatramo samo u cjelobrojnim točkama (nejednakost vrijedi za sve $x, y$, posebno za cijele). Isto vrijedi i za $$h(d) = g(d)^2 = \max_t \left((a_t+d)^2 + b_t^2\right),$$ jer je svaki član parabola u $d$ (konveksna), a maksimum čuva konveksnost. Kako je $g \ge 0$, funkcije $g$ i $h$ imaju minimum u istom $d$, pa u kodu uspoređujemo $h$ i korijen vadimo samo jednom, na kraju.</p>
<h3>4. Ternarno pretraživanje po cijelim brojevima</h3>
<p><em>Ternarno pretraživanje</em> traži minimum funkcije na intervalu $[lo, hi]$ tako da izračuna funkciju u dvije unutarnje točke $m_1 \lt m_2$ (na trećinama intervala) i odbaci onu trećinu u kojoj minimuma sigurno nema. Za konveksnu funkciju to je opravdano sljedećom tvrdnjom.</p>
<p><strong>Tvrdnja 3.</strong> Neka je $h$ konveksna, $m_1 \lt m_2$ i neka $h$ na $[lo, hi]$ postiže minimum. (a) Ako je $h(m_1) \lt h(m_2)$, tada nijedna točka minimuma nije desno od $m_2$ niti u $m_2$. (b) Ako je $h(m_1) \ge h(m_2)$, tada postoji točka minimuma koja je $\ge m_1$.</p>
<p><em>Dokaz.</em> (a) Pretpostavimo da je $x \ge m_2$ točka minimuma. Ako je $x = m_2$, onda $h(m_2) \le h(m_1)$, kontradikcija. Inače je $m_2$ između $m_1$ i $x$, tj. $m_2 = \lambda m_1 + (1-\lambda) x$ za neki $\lambda \in (0, 1)$, pa je $$h(m_2) \le \lambda h(m_1) + (1-\lambda) h(x) \le h(m_1)$$ jer je $h(x) \le h(m_1)$ – opet kontradikcija. (b) Pretpostavimo da su sve točke minimuma lijevo od $m_1$ i neka je $x \lt m_1$ jedna od njih; tada je $h(x) \lt h(m_2)$. Točka $m_1$ je između $x$ i $m_2$, pa je $$h(m_1) \le \lambda h(x) + (1-\lambda) h(m_2) \lt h(m_2)$$ za neki $\lambda \in (0,1)$, što proturječi pretpostavci $h(m_1) \ge h(m_2)$. $\blacksquare$</p>
<p>Dokaz koristi samo točke $x, m_1, m_2$, pa vrijedi i kad se ograničimo na cijele brojeve. Zato u slučaju (a) postavljamo $hi = m_2$, a u slučaju (b) $lo = m_1$; interval se svaki put smanji na oko $2/3$. Kad ostanu najviše tri cijela broja, sve ih isprobamo.</p>
<p><strong>Zašto ne tražiti realni minimum?</strong> $f_k$ mora biti cijeli broj, a optimum po realnim brojevima može biti bitno manji. U primjeru iz zadatka ($n = 3$, $k = 2$, $f = (1, 1, 0)$) dobivamo $G_0 = 2$, $G_1 = G_2 = -1$, dakle</p>
$$g(d) = \max\left(|d + 2|,\; |d - 1|\right).$$
<p>Realni minimum je $1.5$ za $d = -0.5$, ali za cijele $d$ najbolje je $g(0) = g(-1) = 2$, što je i službeni odgovor. Realni optimum bi se dao popraviti provjerom susjednih cijelih brojeva (zbog konveksnosti je cjelobrojni minimum u $\lfloor d^* \rfloor$ ili $\lceil d^* \rceil$), no jednostavnije je i sigurnije odmah pretraživati po cijelim brojevima.</p>
<h3>5. Raspon pretraživanja</h3>
<p>Treba nam konačan interval koji sigurno sadrži optimalni $d$. Neka je $M = 2000 \cdot n$. Za $d = 0$ svaki je modul $|F_t| \le \sum_s |f_s| \le M$, pa je $g(0) \le M$ i optimum nije veći od $M$. S druge strane, $G_0 = F_0 = \sum_s f_s$ je realan broj s $|G_0| \le M$, pa za $|d| \gt 2M$ vrijedi</p>
$$g(d) \ge |G_0 + d| \ge |d| - |G_0| \gt M \ge g(0).$$
<p>Takav $d$ nikad nije optimalan, pa je dovoljno pretražiti $d \in [-2M, 2M]$, tj. $|d| \le 8 \cdot 10^6$. Ternarnom pretraživanju za to treba oko $\log_{1.5}(1.6 \cdot 10^7) \approx 41$ koraka, svaki s dva izračuna funkcije $h$ u $O(n)$.</p>
<h3>6. Računanje transformacije i preciznost</h3>
<p>Kako je $n \le 2000$, brza Fourierova transformacija nije potrebna: $G_t$ računamo izravno po formuli iz 2. odjeljka u $O(n^2) = 4 \cdot 10^6$ operacija. Unaprijed izračunamo tablicu $\cos(2\pi j/n)$ i $\sin(2\pi j/n)$ za $j = 0, \dots, n-1$. Budući da je $\omega^n = 1$, vrijedi $\omega^{(k-s)t} = \omega^{((k-s)t) \bmod n}$; indeks održavamo cjelobrojno (za fiksni $t$ on se pri prijelazu sa $s$ na $s+1$ smanji za $t$ modulo $n$), pa se trigonometrijske funkcije nikad ne pozivaju s velikim kutom.</p>
<p>Tražena relativna točnost je $10^{-9}$, a vrijednosti su do $M = 4 \cdot 10^6$ (kvadrati do oko $10^{14}$ u rubnim točkama pretraživanja). Kod koristi <code>long double</code> (oko $19$ značajnih znamenaka), što ostavlja veliku rezervu. Pogreške zaokruživanja mogu utjecati na usporedbu $h(m_1) \lt h(m_2)$ samo kad su te dvije vrijednosti gotovo jednake, a tada je svejedno koju stranu odbacimo: vrijednost koju na kraju ispišemo razlikuje se od optimuma za zanemarivo malo.</p>
<h3>7. Rubni slučajevi</h3>
<ul>
<li>$n = 1$: jedini koeficijent je $F_0 = f_0$; postavimo $f_0 = 0$ i odgovor je $0$. Opći postupak to daje sam ($G_0 = f_0$, optimalni $d = -f_0$).</li>
<li>$k = 0$: svi se $F_t$ gibaju u istom smjeru (realna os), $G_t = F_t$; ništa posebno.</li>
<li>Optimalni $d$ može biti $0$ (kao u primjeru) – promjena nije obvezna, a i „postaviti na istu vrijednost” je dopušteno.</li>
<li>Odgovor može biti velik (npr. svi $f_i = 2000$, $n = 2000$: najbolje je $f_k = -1998000$ i odgovor $2 \cdot 10^6$), pa ga ispisujemo s fiksnim brojem decimala, ne u zadanom formatu ispisa koji bi odrezao znamenke.</li>
</ul>
<h3>8. Složenost</h3>
<p>Izravna transformacija $O(n^2)$, ternarno pretraživanje $O(n \log A)$ uz $A = 4M = 1.6 \cdot 10^7$; ukupno $O(n^2 + n \log A)$ vremena i $O(n)$ memorije.</p>
''',
    'verified': r'''uzorak 1/1; 300 slučajnih malih testova ($n \le 7$, $|f_i| \le 12$) protiv brute forcea koji isproba sve cjelobrojne vrijednosti $f_k$ i računa DFT po definiciji (checker s tolerancijom $10^{-9}$); 3 velika testa s $n = 2000$ (najviše $0.01$ s uz ograničenje $2$ s); dodatno je 6 velikih testova uspoređeno s neovisnim izračunom u numpyju (razlika $\lt 10^{-13}$).''',
}
