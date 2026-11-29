# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 4: Taipei – zadatak C: Computer Network."""

PROBLEM = {
    'letter': 'C',
    'title': 'Computer Network',
    'title_hr': 'Računalna mreža',
    'slug': 'C_computer_network',
    'tl': '1 s',
    'ml': '256 MiB',
    'statement': r'''
<p>Algoritam aditivnog povećanja i multiplikativnog smanjenja (engl. <em>additive-increase/multiplicative-decrease</em>, AIMD) upravljački je algoritam s povratnom vezom, najpoznatiji po primjeni u upravljanju zagušenjem u protokolu TCP. AIMD kombinira linearan rast prozora zagušenja dok zagušenja nema s eksponencijalnim smanjenjem kada se zagušenje otkrije. Više tokova koji koriste AIMD upravljanje zagušenjem s vremenom će konvergirati prema jednakom korištenju dijeljene veze. (iz Wikipedije)</p>
<p>Zadana su dva niza od $n$ cijelih brojeva: $a$ i $b$. Nad nizom $a$ možeš izvoditi operacije. U jednoj operaciji možeš ili postaviti $a_i$ na $a_i + 1$ za sve $1 \le i \le n$, ili postaviti $a_i$ na $\left\lfloor \frac{a_i}{2} \right\rfloor$ za sve $1 \le i \le n$.</p>
<p>Odredi najmanji broj operacija koje je potrebno izvesti da se $a$ pretvori u $b$, ili utvrdi da je to nemoguće.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se cijeli broj $n$ ($1 \le n \le 10^6$).</p>
<p>U drugom retku nalazi se niz cijelih brojeva $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 10^9$).</p>
<p>U trećem retku nalazi se niz cijelih brojeva $b_1, b_2, \ldots, b_n$ ($0 \le b_i \le 10^9$).</p>
<h3>Izlaz</h3>
<p>Ispiši najmanji potreban broj operacija, ili $-1$ ako je $a$ nemoguće pretvoriti u $b$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>5
1 2 3 4 5
6 6 6 6 7</pre>
<p>Izlaz 1:</p>
<pre>9</pre>
<p>Ulaz 2:</p>
<pre>3
2 3 4
1 2 3</pre>
<p>Izlaz 2:</p>
<pre>-1</pre>
<p>Ulaz 3:</p>
<pre>2
65536 65537
1 2</pre>
<p>Izlaz 3:</p>
<pre>32</pre>
''',
    'hints': [
        r'''
<p>Usporedi nizove operacija „$+1, +1$, pa $/2$” i „$/2$, pa $+1$”. Daju li isti rezultat za svaki broj? Što to govori o tome koliko se uzastopnih operacija $+1$ isplati napraviti prije nekog dijeljenja?</p>
''',
        r'''
<p>Dijeljenja ima najviše tridesetak, pa se njihov broj $k$ može nabrojati. Za fiksni $k$ pokušaj cijeli niz operacija zapisati jednom formulom: sva zbrajanja prije zadnjeg dijeljenja „skupi” u jedan broj $X$ koji se pribraja prije dijeljenja s $2^k$. Kako cijena ovisi o binarnom zapisu broja $X$?</p>
''',
        r'''
<p>Za fiksni $k$ rezultat je $\left\lfloor \frac{a_i + X}{2^k} \right\rfloor + T$ uz $0 \le X \lt 2^k$. Dodavanje $X$ mijenja $\left\lfloor \frac{a_i}{2^k} \right\rfloor$ za najviše $1$ (prijenos), i to točno kad je $X \ge 2^k - (a_i \bmod 2^k)$. Svaki par $(a_i, b_i)$ zato daje jednu nejednakost na $X$; presjek je interval, a u njemu tražiš broj s najmanje jedinica u binarnom zapisu.</p>
''',
    ],
    'tips': [
        r'''Kad operacije „skoro komutiraju” (ovdje: dva $+1$ prije $/2$ isto je što i jedan $+1$ poslije $/2$), zamjenom susjednih operacija dovedi niz u <em>normalni oblik</em>. Nakon toga se umjesto nizova operacija nabraja samo nekoliko parametara.''',
        r'''Ugniježđeni podovi se stapaju: $\left\lfloor \frac{\lfloor x / m \rfloor + y}{n} \right\rfloor = \left\lfloor \frac{x + my}{mn} \right\rfloor$. Niz „dodaj pa podijeli” zato je uvijek jedno zbrajanje i jedno dijeljenje.''',
        r'''Dodavanje broja $X \lt 2^k$ mijenja $\lfloor a / 2^k \rfloor$ za $0$ ili $1$, ovisno samo o tome je li $X \ge 2^k - (a \bmod 2^k)$. Uvjeti na „prijenos” su pragovi, pa se mnogo takvih uvjeta svodi na jedan interval.''',
        r'''Najmanji broj jedinica u binarnom zapisu među brojevima iz $[L, R]$: kandidati su samo $L$ i brojevi koji nastaju tako da se neka nula u $L$ pretvori u jedinicu, a svi niži bitovi ugase – $O(\log R)$ kandidata.''',
    ],
    'solution': r'''
<p>Prema službenom rješenju (Petrozavodsk Summer 2023, Contest 6).</p>
<ul>
<li>Ako se prije nekog dijeljenja nalaze dva uzastopna $+1$, treba ih premjestiti iza dijeljenja (kao jedan $+1$): rezultat je isti, a operacija je manje.</li>
<li>Nabrojimo broj $k$ korištenih dijeljenja ($0 \le k \le 30$).</li>
<li>Kad se za fiksni $k$ sve raspiše, niz operacija daje $a_i \mapsto \left\lfloor \frac{a_i + X}{2^k} \right\rfloor + T$ uz $0 \le X \lt 2^k$, $T \ge 0$ i cijenu $k + \operatorname{popcount}(X) + T$. Svaki par $(a_i, b_i)$ odgovara nejednakostima: uz $q_i = \lfloor a_i / 2^k \rfloor$, $r_i = a_i \bmod 2^k$ mora vrijediti $b_i - q_i \in \{T, T+1\}$, i to $X \lt 2^k - r_i$ u prvom, a $X \ge 2^k - r_i$ u drugom slučaju.</li>
<li>Provjerimo imaju li nejednakosti zajedničko rješenje; tada je lako naći i potreban broj operacija $+1$: to je $T$ plus najmanji broj jedinica u binarnom zapisu nekog $X$ iz dobivenog intervala.</li>
</ul>
<p>Odgovor je minimum po svim $k$, odnosno $-1$ ako nijedan $k$ nema rješenje. Složenost je $O(n \log A)$, gdje je $A = \max a_i$.</p>
''',
    'detailed': r'''
<h3>1. Što radi niz operacija s fiksnim brojem dijeljenja</h3>
<p>Obje operacije djeluju na sve elemente odjednom, pa je niz operacija jedna riječ nad abecedom $\{+, /\}$ koja se primjenjuje na svaki $a_i$ posebno. Neka riječ sadrži točno $k$ dijeljenja. Ona je tada oblika</p>
$$\underbrace{+\cdots+}_{x_0}\;/\;\underbrace{+\cdots+}_{x_1}\;/\;\cdots\;/\;\underbrace{+\cdots+}_{x_k},$$
<p>gdje je $x_j \ge 0$ broj operacija $+1$ nakon $j$-tog dijeljenja (a $x_0$ prije prvog). Ukupan broj operacija je $k + x_0 + x_1 + \cdots + x_k$.</p>
<p><strong>Lema 1 (stapanje podova).</strong> Za cijele brojeve $u$, $y$ i prirodne $m$, $n$ vrijedi</p>
$$\left\lfloor \frac{\lfloor u/m \rfloor + y}{n} \right\rfloor = \left\lfloor \frac{u + my}{mn} \right\rfloor.$$
<p><em>Dokaz.</em> Zapišimo $u = m \cdot \lfloor u/m \rfloor + s$ uz $0 \le s \lt m$ te $\lfloor u/m \rfloor + y = n \cdot c + t$ uz $0 \le t \lt n$. Tada je $u + my = mn \cdot c + (mt + s)$, a vrijedi</p>
$$0 \le mt + s \le m(n-1) + (m-1) \lt mn.$$
<p>Dakle je i desna strana jednaka $c$. $\square$</p>
<p>Primijenimo lemu $k - 1$ puta (indukcijom po broju dijeljenja). Vrijednost elementa $a$ neposredno nakon $k$-tog dijeljenja iznosi</p>
$$\left\lfloor \frac{a + x_0 + 2x_1 + 4x_2 + \cdots + 2^{k-1}x_{k-1}}{2^k} \right\rfloor.$$
<p>Označimo $X = \sum_{j=0}^{k-1} 2^j x_j$ i $T = x_k$. Konačna vrijednost je</p>
$$f(a) = \left\lfloor \frac{a + X}{2^k} \right\rfloor + T.$$
<p>Intuitivno: jedan $+1$ napravljen nakon $j$ dijeljenja „vrijedi” $2^j$ jedinica izvornog mjerila, jer će se prije zadnjeg dijeljenja podijeliti još $k - j$ puta.</p>
<h3>2. Normalni oblik: $X \lt 2^k$ i cijena $\operatorname{popcount}(X)$</h3>
<p>Rezultat ovisi samo o trojci $(k, X, T)$, pa za zadani rezultat želimo najjeftiniji način da se on postigne. S $\operatorname{popcount}(X)$ označavamo broj jedinica u binarnom zapisu broja $X$.</p>
<p><strong>Lema 2.</strong> Za svaki niz operacija s $k$ dijeljenja postoji niz s $k$ dijeljenja koji svaki broj preslikava jednako, nije skuplji, i ima $x_j \in \{0, 1\}$ za sve $j \lt k$. Za takav je niz $0 \le X \lt 2^k$, a cijena mu je $k + \operatorname{popcount}(X) + T$.</p>
<p><em>Dokaz.</em> Dok postoji $j \lt k$ s $x_j \ge 2$, napravimo zamjenu: $x_j$ smanjimo za $2$, a $x_{j+1}$ povećamo za $1$. To je upravo opažanje iz službenog rješenja: dva uzastopna $+1$ prije dijeljenja premjestimo iza njega kao jedan $+1$.</p>
<ul>
<li>Ako je $j \lt k - 1$, zbroj $X$ se ne mijenja jer je $2 \cdot 2^j = 2^{j+1}$, pa je preslikavanje isto.</li>
<li>Ako je $j = k - 1$, $X$ se smanji za $2^k$, a $T$ poveća za $1$. Budući da je $\left\lfloor \frac{a + X - 2^k}{2^k} \right\rfloor + 1 = \left\lfloor \frac{a + X}{2^k} \right\rfloor$, preslikavanje je opet isto.</li>
</ul>
<p>Svaka zamjena smanjuje broj operacija za $1$, pa postupak staje. Na kraju su svi $x_j$ ($j \lt k$) jednaki $0$ ili $1$; to su upravo binarne znamenke broja $X$, pa je $X \lt 2^k$ i $x_0 + \cdots + x_{k-1} = \operatorname{popcount}(X)$. $\square$</p>
<p>Vrijedi i obrat: za svaki $k \ge 0$, svaki $X$ s $0 \le X \lt 2^k$ i svaki $T \ge 0$ postoji niz operacija s tim parametrima (za $x_j$ uzmemo $j$-ti bit broja $X$). Time je zadatak postao čisto računski:</p>
$$\text{odgovor} = \min_{k,\,X,\,T} \bigl(k + \operatorname{popcount}(X) + T\bigr),$$
<p>pri čemu minimum ide po svim $k \ge 0$, $0 \le X \lt 2^k$, $T \ge 0$ za koje je $\left\lfloor \frac{a_i + X}{2^k} \right\rfloor + T = b_i$ za svaki $i$. Za $k = 0$ jedina je mogućnost $X = 0$ (samo zbrajanja).</p>
<h3>3. Nejednakosti za fiksni $k$</h3>
<p>Fiksirajmo $k$ i za svaki $i$ zapišimo $a_i = q_i \cdot 2^k + r_i$, gdje je $q_i = \lfloor a_i / 2^k \rfloor$ i $0 \le r_i \lt 2^k$. Kako je $0 \le r_i + X \lt 2 \cdot 2^k$, vrijedi</p>
$$\left\lfloor \frac{a_i + X}{2^k} \right\rfloor = q_i + c_i, \qquad c_i = \begin{cases} 1, & X \ge 2^k - r_i,\\ 0, & X \lt 2^k - r_i. \end{cases}$$
<p>Broj $c_i$ je <em>prijenos</em>: govori je li zbrajanje ostatka $r_i$ i broja $X$ „prelilo” u više bitove. Uvjet $f(a_i) = b_i$ postaje $d_i = T + c_i$, gdje je $d_i = b_i - q_i$ poznat broj. Dakle:</p>
<ul>
<li>svi $d_i$ moraju biti u skupu $\{T, T+1\}$ – posebno, razlika najvećeg i najmanjeg $d_i$ je najviše $1$;</li>
<li>ako je $d_i = T$, prijenosa ne smije biti: $X \lt 2^k - r_i$, tj. $X \le 2^k - r_i - 1$;</li>
<li>ako je $d_i = T + 1$, prijenos mora postojati: $X \ge 2^k - r_i$.</li>
</ul>
<p>Neka su $d_{\min}$ i $d_{\max}$ najmanji i najveći $d_i$. Ako je $d_{\max} - d_{\min} \ge 2$, ovaj $k$ nema rješenje. Inače razlikujemo dva slučaja.</p>
<p><strong>Slučaj A: $d_{\min} \lt d_{\max}$.</strong> Tada je nužno $T = d_{\min}$ (jer se oba broja $T$ i $T+1$ moraju pojaviti), pa mora biti $d_{\min} \ge 0$. Uvjeti na $X$ su</p>
$$L \le X \le R, \quad L = \max_{d_i = d_{\max}} (2^k - r_i), \quad R = \min_{d_i = d_{\min}} (2^k - r_i - 1).$$
<p>Uočimo da je $L \ge 1$ i $R \le 2^k - 1$, pa su uvjeti $0 \le X \lt 2^k$ automatski zadovoljeni. Ako je $L \gt R$, rješenja nema; inače je najbolja cijena za ovaj $k$ jednaka</p>
$$k + d_{\min} + \min_{L \le X \le R} \operatorname{popcount}(X).$$
<p><strong>Slučaj B: $d_{\min} = d_{\max} = d$.</strong> Moguće je $T = d$ (nitko nema prijenos) ili $T = d - 1$ (svi imaju prijenos). U prvoj mogućnosti treba $d \ge 0$ i $X \lt 2^k - r_i$ za sve $i$; $X = 0$ to uvijek zadovoljava i očito je najjeftiniji, pa je cijena $k + d$. U drugoj mogućnosti mora biti $X \ge 2^k - r_i \ge 1$, dakle $\operatorname{popcount}(X) \ge 1$, pa je cijena barem $k + 1 + (d - 1) = k + d$ – nikad bolja od prve (a prva je izvediva kad god je druga, jer druga traži $d \ge 1$). Zato je u slučaju B cijena $k + d$ ako je $d \ge 0$, a inače rješenja nema.</p>
<h3>4. Najmanji popcount u intervalu</h3>
<p><strong>Lema 3.</strong> Neka je $1 \le L \le R$. Najmanji $\operatorname{popcount}(X)$ za $L \le X \le R$ postiže se za $X = L$ ili za neki broj oblika $X_j$: uzmemo bit $j$ na kojem $L$ ima nulu, postavimo ga na $1$, bitove iznad $j$ prepišemo iz $L$, a sve bitove ispod $j$ postavimo na $0$.</p>
<p><em>Dokaz.</em> Neka je $X$ bilo koji broj s $L \lt X \le R$ i neka je $j$ najviši bit u kojem se $X$ i $L$ razlikuju. Budući da je $X \gt L$, na tom bitu $X$ ima $1$, a $L$ ima $0$. Broj $X_j$ podudara se s $X$ na bitovima $\ge j$, a ispod toga ima same nule. Zato je $L \lt X_j \le X \le R$ i $\operatorname{popcount}(X_j) \le \operatorname{popcount}(X)$. $\square$</p>
<p>Kandidata je $O(\log R)$, a svaki se provjeri u $O(1)$: $X_j = \bigl((L \gg j) \mathbin{|} 1\bigr) \ll j$, uzimamo ga ako je $X_j \le R$.</p>
<h3>5. Koliko dijeljenja treba isprobati</h3>
<p>Zbog $a_i \le 10^9 \lt 2^{30}$ dovoljno je $k \le 30$. Pokažimo da se rješenje s $k \ge 31$ može zamijeniti jeftinijim rješenjem s $k - 1$ dijeljenja. Za takav $k$ je $q_i = 0$ i $r_i = a_i \lt 2^{k-1}$ za sve $i$.</p>
<ul>
<li>Ako nitko nema prijenos (slučaj B, cijena $k + d$), tada je $b_i = d$ za sve $i$, a isto vrijedi i za $k - 1$ dijeljenja uz $X = 0$ (jer je $\lfloor a_i / 2^{k-1} \rfloor = 0$) – cijena $k - 1 + d$.</li>
<li>Ako netko ima prijenos, onda je $X \ge 2^k - r_i \gt 2^{k-1}$, pa $X$ ima uključen bit $k - 1$. Stavimo $X' = X - 2^{k-1} \lt 2^{k-1}$. Uvjet $X \ge 2^k - a_i$ ekvivalentan je uvjetu $X' \ge 2^{k-1} - a_i$, dakle s $k - 1$ dijeljenja i brojem $X'$ svaki element ima isti prijenos kao prije, a cijena je manja za $2$ (jedno dijeljenje i jedna jedinica manje).</li>
</ul>
<p>U kodu petlja ide do $k = 31$, što je bezopasno jer se sve računa u 64-bitnim brojevima.</p>
<h3>6. Algoritam</h3>
<ol>
<li>Za svaki $k = 0, 1, \ldots, 31$: jednim prolazom izračunaj $d_{\min}$ i $d_{\max}$, gdje je $d_i = b_i - (a_i \gg k)$.</li>
<li>Ako je $d_{\min} \lt 0$ ili $d_{\max} - d_{\min} \ge 2$, preskoči $k$.</li>
<li>Ako je $d_{\min} = d_{\max}$, kandidat za odgovor je $k + d_{\min}$.</li>
<li>Inače drugim prolazom izračunaj $L$ i $R$ iz odjeljka 3. Ako je $L \le R$, kandidat je $k + d_{\min} + \min \operatorname{popcount}$ na $[L, R]$ (lema 3).</li>
<li>Ispiši najmanjeg kandidata, ili $-1$ ako ga nema.</li>
</ol>
<p>Složenost je $O(n \log A + \log^2 A)$ vremena i $O(n)$ memorije, gdje je $A = \max a_i$: najviše $2 \cdot 32 \cdot 10^6$ jednostavnih koraka.</p>
<h3>7. Primjeri</h3>
<p><strong>Primjer 1.</strong> $a = (1,2,3,4,5)$, $b = (6,6,6,6,7)$. Za $k = 0$ je $d = (5,4,3,2,2)$ – raspon je prevelik. Za $k = 1$: $q = (0,1,1,2,2)$, $d = (6,5,5,4,5)$ – raspon $2$, ne može. Za $k = 2$: $q = (0,0,0,1,1)$, $r = (1,2,3,0,1)$, $d = (6,6,6,5,6)$. Dakle $T = 5$; prva tri i peti element trebaju prijenos: $X \ge \max(3, 2, 1, 3) = 3$; četvrti ga ne smije imati: $X \le 4 - 0 - 1 = 3$. Jedini izbor je $X = 3 = 11_2$, cijena $2 + 2 + 5 = 9$. Odgovarajući niz: $+\,/\,+\,/\,+++++$. Veći $k$ ne daju manje, pa je odgovor $9$.</p>
<p><strong>Primjer 2.</strong> $a = (2,3,4)$, $b = (1,2,3)$. Za $k = 0$ je $d_{\min} = -1 \lt 0$. Za $k = 1$: $q = (1,1,2)$, $d = (0,1,1)$, $r = (0,1,0)$; drugi i treći trebaju prijenos, $X \ge \max(1, 2) = 2$, ali $X \le 1$. Za $k = 2$: $q = (0,0,1)$, $d = (1,2,2)$, $r = (2,3,0)$: $X \ge \max(1, 4) = 4$, a $X \le 1$. Za $k \ge 3$ je $q = (0,0,0)$, pa je $d = (1,2,3)$ s rasponom $2$. Odgovor je $-1$.</p>
<p><strong>Primjer 3.</strong> $a = (65536, 65537)$, $b = (1, 2)$. Za $k = 16$: $q = (1,1)$, $r = (0,1)$, $d = (0,1)$, $T = 0$; drugi element treba prijenos, $X \ge 2^{16} - 1$, a prvi ga ne smije imati, $X \le 2^{16} - 1$. Dakle $X = 2^{16} - 1$ sa $16$ jedinica i cijena je $16 + 16 + 0 = 32$: šesnaest puta „$+$ pa $/$”.</p>
<h3>8. Zamke</h3>
<ul>
<li>$T$ ne smije biti negativan: uvjet $d_{\min} \ge 0$ lako se zaboravi. Npr. za $a = (5)$, $b = (3)$ i $k = 0$ je $d = -2$, pa taj $k$ otpada; rješenje daje $k = 1$: $\lfloor 5/2 \rfloor + 1 = 3$, cijena $2$.</li>
<li>Kad su svi $d_i$ jednaki, ne treba posebno razmatrati varijantu „svi imaju prijenos” – nikad nije bolja (odjeljak 3, slučaj B).</li>
<li>Pohlepno „uzmi $X = L$” nije dovoljno: za $[L, R] = [7, 8]$ bolji je $X = 8$ s jednom jedinicom.</li>
<li>Ulaz ima do $2 \cdot 10^6$ brojeva uz ograničenje od $1$ s – potrebno je brzo čitanje.</li>
<li>Odgovor može biti reda veličine $10^9$ (npr. $a = (0)$, $b = (10^9)$), a međurezultati poput $2^{31}$ ne stanu u 32-bitni tip s predznakom; koristi 64-bitne brojeve.</li>
</ul>
''',
    'verified': r'''uzorci 3/3; 300 slučajnih malih testova ($n \le 4$, vrijednosti do $40$; većinom rješivi – $b$ nastaje iz $a$ slučajnim nizom operacija, ponekad s pokvarenim jednim elementom) protiv brute forcea koji BFS-om po cijelim nizovima traži najkraći niz operacija; 3 velika testa ($n = 10^6$, vrijednosti do $10^9$: rješiv slučajan, gotovo jednaki elementi, potpuno slučajan) – najviše oko $0.1$ s uz ograničenje od $1$ s.''',
}
