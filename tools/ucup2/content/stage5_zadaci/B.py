# -*- coding: utf-8 -*-
"""2nd Universal Cup, Stage 5: Northern – zadatak B (Banshee)."""

PROBLEM = {
    'letter': 'B',
    'title': 'Banshee',
    'title_hr': 'Banshee',
    'slug': 'B_banshee',
    'tl': '1 s',
    'ml': '1024 MiB',
    'statement': r'''
<p>Igraš dvoboj Terran protiv Protossa u igri StarCraft II i partija je došla do eliminacije, koju možemo pojednostavniti na jednodimenzionalni slučaj.</p>
<p>Tvoju vojsku čini $m$ bansheeja s nadograđenim hiperletnim rotorima, koje se nalaze u točki $0$ koordinatnog pravca. Protivnik ima $n$ zgrada smještenih na pozitivnoj polovici pravca. Svaku zgradu promatramo kao segment.</p>
<p>Pravila kretanja bansheeja:</p>
<ul>
<li>Banshee s nadograđenim hiperletnim rotorima ima brzinu $5.25$ jedinica u sekundi. Ubrzanje je trenutačno.</li>
<li>Leteće jedinice se u StarCraftu ne sudaraju, pa se u istoj točki može nalaziti proizvoljno mnogo bansheeja.</li>
</ul>
<p>Pravila napada:</p>
<ul>
<li>Banshee može napasti metu unutar dometa od $6$ jedinica. Zgrada se može napasti ako je bilo koja njezina točka unutar dometa.</li>
<li>Radi jednostavnosti, napad se odvija ovako. Najprije banshee mora čekati bez pomicanja cijelo vrijeme punjenja od $0.89$ sekundi. Nakon toga ispaljuje projektile koji metu oštećuju trenutačno. To je najbliža analogija punjenju oružja prije hica. Uoči da se to razlikuje od stvarne mehanike StarCrafta.</li>
<li>U svakom napadu banshee napada jednu metu i ispaljuje dva projektila odjednom. Svaki projektil nanosi $12$ štete.</li>
</ul>
<p>Na kraju, pravila obrane:</p>
<ul>
<li>Na početku svaka zgrada ima pune životne bodove i pune štitove. Zgrada je uništena kad joj životni bodovi padnu na nulu ili ispod nule.</li>
<li>Ako je zgrada oštećena, ali nije uništena, i prođe $10$ sekundi u kojima ne primi štetu, njezini se štitovi počinju obnavljati. Takva zgrada obnavlja $2$ štita u sekundi sve dok joj štitovi ne budu puni ili dok ponovno ne bude napadnuta. Obnova je neprekidna: primjerice, u $0.1$ sekunde obnovi se $0.2$ štita.</li>
<li>Pretpostavimo da zgrada ima $h$ životnih bodova i $s$ štitova te primi štetu $d$. Najprije štitovi upiju svu štetu koju mogu: smanje se za $d' = \min(s, d)$. Zatim se životni bodovi smanje za preostalu štetu, $d - d'$.</li>
</ul>
<p>Zadan je početni položaj u toj igri. Koje je najmanje vrijeme potrebno da se unište sve protosske zgrade?</p>
<h3>Ulaz</h3>
<p>U ovom zadatku zadano je više testnih primjera.</p>
<p>U prvom retku nalazi se cijeli broj $t$, broj testnih primjera. Slijedi $t$ testnih primjera u dolje opisanom formatu.</p>
<p>U prvom retku svakog testnog primjera nalaze se dva cijela broja $n$ i $m$ ($1 \le n \le 2 \cdot 10^5$, $1 \le m \le 10^9$): broj preostalih protosskih zgrada i broj tvojih bansheeja. Sve tvoje banshee na početku se nalaze u točki $0$ pravca.</p>
<p>U svakom od sljedećih $n$ redaka nalaze se četiri cijela broja $\ell$, $r$, $h$, $s$ ($0 \le \ell \lt r \le 10^{12}$, $0 \lt h \le 10^6$, $0 \le s \le 10^6$): lijevi i desni kraj zgrade, njezini životni bodovi i njezini štitovi. Smiješ pretpostaviti da se zgrade ne preklapaju i da su zadane redom po rastućoj koordinati $\ell$.</p>
<p>Zbroj vrijednosti $n$ po svim testnim primjerima nije veći od $2 \cdot 10^5$.</p>
<h3>Izlaz</h3>
<p>Za svaki testni primjer ispiši u zasebnom retku jedan broj: najmanje vrijeme potrebno da se unište sve protosske zgrade. Odgovor se smatra točnim ako se od odgovora žirija razlikuje po apsolutnoj vrijednosti najviše za $10^{-4}$.</p>
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>2
2 1
1 2 1 100
100 500 736 0
3 2
0 1 12 0
1 2 6 6
2 3 3 10</pre>
<p>Izlaz:</p>
<pre>49.94476
1.78000</pre>
''',
    'hints': [
        r'''
<p>Zaboravi na trenutak obnavljanje štitova. Koliko je tada hitaca potrebno za zgradu s $h$ životnih bodova i $s$ štitova? Ako banshee smije potrošiti ukupno $T$ sekundi i najdalja zgrada koju gađa je $i$-ta, koliko hitaca stigne ispaliti i na koje ih sve zgrade smije rasporediti? Ovisi li to o redoslijedu kojim gađa?</p>
''',
        r'''
<p>Što je $T$ veći, to svaka banshee ima više hitaca, pa se po $T$ može binarno pretraživati; ostaje pitanje „koliko najmanje bansheeja treba da se u vremenu $T$ unište sve zgrade?”. Banshee čija je najdalja meta zgrada $i$ „kupuje” određen broj hitaca koji se smiju potrošiti na bilo koje zgrade $1, \dots, i$. Kreni od najdalje zgrade prema bližima: kada si prisiljen kupiti novu banshee i dokle je najbolje poslati?</p>
''',
        r'''
<p>A štitovi? Obnavljanje nikad ne pomaže, pa je pitanje samo može li se raspored hitaca koji je pohlepni algoritam našao izvesti tako da nijedna zgrada ne ostane $10$ sekundi bez pogotka. Pokušaj svakoj banshee dodijeliti „termine” $1, 2, \dots$ (svaki traje $0.89$ s) i hitac u $q$-tom terminu na zgradu $i$ ispaliti točno u trenutku (vrijeme leta do zgrade $i$) $+\,0.89 q$. Možeš li hice rasporediti tako da termini u kojima se gađa ista zgrada čine neprekinut niz?</p>
''',
    ],
    'tips': [
        r'''<strong>Prvo riješi zadatak bez „neugodnog” pravila, pa dokaži da ono ne mijenja odgovor.</strong> Pravilo koje samo odmaže (ovdje obnova štitova) daje besplatnu donju granicu; preostaje konstruirati jedno optimalno rješenje u kojem se pravilo nikad ne aktivira.''',
        r'''<strong>„Najmanje vrijeme” $\to$ binarno pretraživanje, a provjera postaje „najmanji broj resursa”.</strong> Kad jedinica koja ide dalje dobiva manje „hitaca”, ali ih smije potrošiti na cijeli prefiks, obrađuj mete od najdalje prema najbližoj i novu jedinicu kupuj tek kad zaliha ponestane, i to točno za trenutnu metu.''',
        r'''<strong>Izbjegni pomični zarez kad god su sve konstante racionalne.</strong> Ovdje su $1/5.25 = 4/21$ i $0.89 = 89/100$, pa je u jedinici $1/2100$ s svako relevantno vrijeme cijeli broj. Binarno pretraživanje po cijelim brojevima je egzaktno, dok bi <code>double</code> pri odgovorima reda $10^{11}$ imao korak od oko $3 \cdot 10^{-5}$, opasno blizu tražene točnosti $10^{-4}$.''',
        r'''<strong>Raspored u tablicu „jedinica $\times$ termin”.</strong> Kad treba dokazati da se neki događaji mogu izvesti bez duge stanke, često pomaže kanonski raspored: poravnaj sve jedinice po rednom broju akcije i tablicu puni razinu po razinu – tada svaka meta zauzima neprekinut niz termina.''',
    ],
    'solution': r'''
<p>Zaboravimo najprije štitove (odnosno njihovo obnavljanje). Može se pretpostaviti da svaka banshee bira mete redom po rastućoj koordinati. Binarno pretražujemo odgovor $T$ i rješavamo zadatak: koliko je najmanje bansheeja potrebno da se u vremenu $T$ unište sve zgrade?</p>
<p>To rješavamo pohlepno. Uz zadanu vremensku granicu, jedinica koja leti do zgrade $i$ „kupuje” određen broj hitaca koje smijemo rasporediti po prefiksu zgrada $1, \dots, i$. Zato zgrade obrađujemo zdesna nalijevo i svaki put dodamo najmanji broj jedinica (kojima je trenutna zgrada najdalja meta) potreban da neraspoređenih hitaca bude dovoljno za uništenje trenutne zgrade. Tako je zadatak bez štitova riješen u $O(n \log \varepsilon^{-1})$, gdje je u ovom zadatku $\varepsilon \approx 10^{-15}$.</p>
<p>Što sa štitovima? Ništa! Može se dokazati da postoji optimalno rješenje (u gornjem smislu) u kojem se štitovi nikad ne obnavljaju, pa zgrada s $h$ životnih bodova i $s$ štitova jednostavno treba $\lceil (h+s)/24 \rceil$ hitaca. Skica dokaza: među optimalnim rješenjima promatramo ona u kojima je najdalja zgrada kojoj se štitovi obnavljaju što bliže, a među njima ono s najmanje različitih jedinica koje tu zgradu gađaju pa lete dalje. Pogledajmo banshee koja zgradu uništava. Ako joj je ta zgrada prva meta ili ju je gađala samo ona, štitovi se ne obnavljaju. Inače njezine hice na prethodne zgrade možemo zamijeniti s hicima neke druge banshee koja leti dalje, što je u suprotnosti s minimalnošću.</p>
''',
    'detailed': r'''
<h3>1. Oznake i što jedna banshee može</h3>
<p>Zgrade su numerirane $1, \dots, n$ slijeva nadesno. Neka je $v = 5.25$ brzina, $c = 0.89$ trajanje jednog hica (punjenje) i $$p_i = \max(0,\ \ell_i - 6).$$ Banshee u točki $x$ smije gađati zgradu $[\ell_i, r_i]$ ako je neka točka zgrade udaljena najviše $6$, što za $x \le \ell_i$ znači $x \ge \ell_i - 6$. Dakle $p_i$ je <em>najbliža točka s koje se zgrada $i$ može gađati</em> (za $\ell_i \le 6$ to je sama početna točka $0$). Kako $\ell_i$ rastu, vrijedi $p_1 \le p_2 \le \dots \le p_n$.</p>
<p>Jedan hitac su dva projektila po $12$ štete na istu metu. Svaki projektil najprije troši štitove pa životne bodove, pa hitac ukupno skida $24$ boda iz zajedničke „zalihe” $h + s$ (dok se štitovi ne obnavljaju).</p>
<h3>2. Donja granica: obnavljanje štitova može samo odmoći</h3>
<p>Zgrada je uništena tek kad životni bodovi padnu na $0$, a šteta dolazi do životnih bodova tek kad su štitovi prazni. Zato zgrada $i$ mora ukupno primiti barem $h_i + s_i$ štete, a ako se štitovi u međuvremenu obnove, i više. U <strong>svakom</strong> rješenju zgrada $i$ stoga primi barem $$a_i = \left\lceil \frac{h_i + s_i}{24} \right\rceil$$ hitaca. Obrnuto, ako između dva uzastopna pogotka u istu zgradu nikad ne prođe $10$ sekundi, obnove nema i točno $a_i$ hitaca je dovoljno.</p>
<h3>3. Koliko hitaca ima jedna banshee</h3>
<p>Neka banshee smije potrošiti vrijeme $T$ i neka je $f$ najdalja (najvećeg indeksa) zgrada koju gađa. Da bi je gađala, mora u nekom trenutku biti u točki $\ge p_f$, za što joj treba barem $p_f / v$ sekundi leta, bez obzira na to kojim redom obilazi mete. Za svaki hitac mora dodatno stajati $c$ sekundi. Zato ispali najviše $$k_f(T) = \max\left(0,\ \left\lfloor \frac{T - p_f / v}{c} \right\rfloor\right)$$ hitaca, i to samo na zgrade $1, \dots, f$. Bitna su dva svojstva: $k_f(T)$ ne pada kad $T$ raste, i $k_1(T) \ge k_2(T) \ge \dots \ge k_n(T)$ – tko leti dalje, ima manje hitaca, ali ih smije potrošiti na dulji prefiks zgrada.</p>
<p>Iz toga slijedi <strong>nužan uvjet</strong>. Ako se u vremenu $T$ sve može uništiti i banshee $j$ ima najdalju metu $f_j$, onda zgrade $i, i+1, \dots, n$ mogu gađati samo banshee s $f_j \ge i$, pa za svaki $i$ mora vrijediti $$\sum_{g \ge i} a_g \ \le \sum_{j:\ f_j \ge i} k_{f_j}(T). \qquad (\ast)$$</p>
<h3>4. Uvjet $(\ast)$ je i dovoljan – raspored bez obnavljanja štitova</h3>
<p>Ovo je srž zadatka: službeno rješenje tvrdnju samo skicira (zamjenom hitaca između dviju bansheeja), a mi ćemo je dokazati konstrukcijom rasporeda. Neka su zadani brojevi $f_j$ za koje vrijedi $(\ast)$ i označimo $k_j = k_{f_j}(T)$.</p>
<p><strong>Termini.</strong> Banshee $j$ dobiva termine $1, 2, \dots, k_j$. Dogovor: ako u terminu $q$ gađa zgradu $i$, hitac ispali točno u trenutku $$t(i, q) = \frac{p_i}{v} + c \cdot q,$$ stojeći u točki $p_i$. Tvrdimo da je to izvedivo čim banshee koristi termine rastućim redom, a indeksi meta pritom ne padaju:</p>
<ul>
<li>Prvi hitac, u terminu $q \ge 1$ na zgradu $i$: do trenutka $p_i/v + c(q-1)$ stigne doletjeti u $p_i$ (čekajući po potrebi), a zatim stoji $c$ sekundi i puca.</li>
<li>Nakon hica $(i, q)$ slijedi hitac $(i', q')$ s $i' \ge i$ i $q' \ge q + 1$. Razlika trenutaka je $(p_{i'} - p_i)/v + c(q' - q)$, što je dovoljno za let od $p_i$ do $p_{i'}$ i još barem $c$ sekundi stajanja.</li>
<li>Zadnji hitac je najkasnije u terminu $k_j$ na zgradu $i \le f_j$, dakle u trenutku $\le p_{f_j}/v + c \cdot k_j \le T$ po definiciji $k_j$.</li>
</ul>
<p>Uoči da trenutak $t(i,q)$ ne ovisi o banshee: dvije banshee koje istu zgradu gađaju u istom terminu pucaju istodobno, a u susjednim terminima u razmaku od točno $c = 0.89$ s.</p>
<p><strong>Tablica.</strong> Zamislimo tablicu u kojoj je redak $j$ niz od $k_j$ praznih polja (termini banshee $j$), poravnat ulijevo. Zgrade obrađujemo od $n$ prema $1$. Za zgradu $i$ treba upisati broj $i$ u $a_i$ polja, i to samo u retke s $f_j \ge i$. Pravilo: <em>uvijek uzmi krajnje desno prazno polje onog dopuštenog retka koji trenutno ima najviše praznih polja</em> (prazna polja svakog retka uvijek čine njegov početak).</p>
<ul>
<li><em>Polja ima dovoljno.</em> Prije obrade zgrade $i$ popunjeno je $\sum_{g \gt i} a_g$ polja, sva u recima s $f_j \ge i + 1$, dakle u dopuštenim recima. U dopuštenim recima je ukupno $\sum_{f_j \ge i} k_j$ polja, pa po $(\ast)$ ostaje barem $a_i$ praznih.</li>
<li><em>Svaki redak je neopadajući slijeva nadesno</em>, jer ga punimo zdesna nalijevo sve manjim indeksima. To je upravo uvjet iz prethodnog odlomka, pa svaka banshee svoj redak može izvesti.</li>
<li><em>Termini u kojima se gađa zgrada $i$ čine neprekinut niz.</em> Neka je $U$ najveći broj praznih polja u nekom dopuštenom retku. Prvo polje koje uzmemo je u stupcu $U$. Dok postoji dopušteni redak s $U$ praznih polja, uzimamo polja u stupcu $U$; kad ih ponestane, svi ti reci imaju $U - 1$ praznih polja, pa je sljedeće polje u stupcu $U - 1$, i tako dalje. Stupci koje zgrada $i$ zauzme su dakle $U, U-1, \dots, U'$ bez rupa.</li>
</ul>
<p><strong>Zaključak.</strong> Zgrada $i$ prima pogotke u trenucima $p_i/v + c \cdot q$ za sve $q$ iz neprekinutog niza $U', \dots, U$. Između uzastopnih pogodaka prođe $0.89$ s, što je manje od $10$ s, pa se štitovi nikad ne počnu obnavljati; zgrada primi $a_i$ hitaca, tj. barem $h_i + s_i$ štete, i uništena je najkasnije u trenutku $T$. (Ako se u zadnjem terminu ispali više hitaca nego što je potrebno, višak jednostavno ne treba ispaliti.)</p>
<p>Zajedno s 2. i 3. odjeljkom dobivamo: <strong>u vremenu $T$ se sve zgrade mogu uništiti ako i samo ako se bansheejama mogu dodijeliti najdalje mete $f_j$ tako da vrijedi $(\ast)$.</strong> Štitovi su nestali iz zadatka – ostao je samo broj $a_i$.</p>
<h3>5. Binarno pretraživanje i pohlepna provjera</h3>
<p>Kako $k_f(T)$ raste s $T$, uvjet koji vrijedi za $T$ vrijedi i za svaki veći $T$, pa odgovor tražimo binarnim pretraživanjem. Za zadani $T$ računamo najmanji broj bansheeja za koji se $(\ast)$ može ispuniti i uspoređujemo ga s $m$.</p>
<p><strong>Pohlepni algoritam.</strong> Idemo od zgrade $n$ prema zgradi $1$ i pamtimo <em>zalihu</em> – broj još neraspoređenih hitaca već kupljenih bansheeja. Kod zgrade $i$: ako je zaliha barem $a_i$, samo je umanjimo. Inače kupimo najmanji broj $y$ novih bansheeja s najdaljom metom $i$ (svaka donosi $k_i(T)$ hitaca) tako da zaliha postane dovoljna, tj. $y = \lceil (a_i - \text{zaliha}) / k_i(T) \rceil$; ako je $k_i(T) = 0$, vrijeme $T$ nije dovoljno. Ako ukupan broj kupljenih prijeđe $m$, odgovor je „ne”.</p>
<p>Očito je da pohlepni izbor ispunjava $(\ast)$. Zašto je najmanji? Intuitivno: novu banshee nema smisla slati dalje nego što je nužno (imala bi manje hitaca) niti je kupiti prije nego što zaliha ponestane. Formalno, neka je $S_i = \sum_{g \ge i} a_g$, neka pohlepni algoritam nakon obrade zgrade $i$ ima $G_i$ bansheeja ukupnog kapaciteta $P_i$, a neko drugo rješenje koje ispunjava $(\ast)$ neka ima $c_i$ bansheeja s najdaljom metom $\ge i$ ukupnog kapaciteta $C_i$. Indukcijom od $i = n$ prema $1$ dokazujemo $$c_i \ge G_i \quad\text{i}\quad C_i \le P_i + (c_i - G_i)\,k_i(T).$$ Neka drugo rješenje ima $x$ bansheeja s najdaljom metom točno $i$, a pohlepni ih kod $i$ kupi $y$. Po pretpostavci indukcije i zbog $k_{i+1}(T) \le k_i(T)$ vrijedi $$C_i = C_{i+1} + x\,k_i(T) \le P_{i+1} + (c_i - G_{i+1})\,k_i(T).$$ Kad bi bilo $c_i \lt G_i = G_{i+1} + y$, onda je $y \ge 1$ i $C_i \le P_{i+1} + (y-1)\,k_i(T) \lt S_i$, jer pohlepni kupuje najmanji $y$ za koji kapacitet dosegne $S_i$ – a to je u suprotnosti s $(\ast)$. Dakle $c_i \ge G_i$, a gornja nejednakost uz $P_i = P_{i+1} + y\,k_i(T)$ daje i drugi dio tvrdnje. Za $i = 1$ dobivamo da svako rješenje koristi barem $G_1$ bansheeja.</p>
<h3>6. Egzaktno računanje</h3>
<p>Službeno rješenje binarno pretražuje realan $T$ uz $\varepsilon \approx 10^{-15}$ (relativno). Odgovor može biti reda $2 \cdot 10^{11}$ sekundi, gdje susjedni <code>double</code> brojevi imaju razmak oko $3 \cdot 10^{-5}$, pa je sigurnije sve računati u cijelim brojevima. Vrijedi $1/5.25 = 4/21 = 400/2100$ i $0.89 = 1869/2100$, pa u jedinici $1/2100$ sekunde let duljine $1$ traje $400$, a hitac $1869$ jedinica. Tada je $$k_i(T) = \left\lfloor \frac{T - 400\,p_i}{1869} \right\rfloor \quad (\text{za } T \ge 400\,p_i).$$ Funkcije $k_i$ mijenjaju se samo u cjelobrojnim $T$, pa je i najmanji dobar $T$ cijeli broj i nalazimo ga binarnim pretraživanjem po cijelim brojevima. Gornja granica: jedna banshee sama ispali sve hice i doleti do zadnje zgrade, $T \le 400\,p_n + 1869 \sum a_i \lt 5 \cdot 10^{14}$ – oko $49$ koraka. Svi međurezultati stanu u 64-bitni cijeli broj (broj kupljenih bansheeja prekidamo čim prijeđe $m$). Na kraju ispisujemo $T / 2100$.</p>
<h3>7. Primjeri i rubni slučajevi</h3>
<p><em>Prvi primjer.</em> $a_1 = \lceil 101/24 \rceil = 5$, $a_2 = \lceil 736/24 \rceil = 31$, $p_1 = 0$, $p_2 = 94$. Jedina banshee mora ispaliti svih $36$ hitaca i doletjeti do $p_2$: $94/5.25 + 36 \cdot 0.89 \approx 49.94476$.</p>
<p><em>Drugi primjer.</em> Sve tri zgrade su u dometu iz točke $0$ i svaka treba jedan hitac ($12$, $12$ i $13$ bodova). Dvije banshee: jedna ispali dva hica, druga jedan, pa je odgovor $2 \cdot 0.89 = 1.78$.</p>
<ul>
<li>Zgrade s $\ell_i \le 6$ gađaju se bez leta ($p_i = 0$).</li>
<li>$m$ može biti $10^9$: nikad ne simuliramo pojedine banshee, samo ih brojimo.</li>
<li>Ako je $k_i(T) = 0$, a zaliha ne pokriva zgradu $i$, provjera odmah vraća „ne” (ne smijemo dijeliti s nulom).</li>
<li>Zgrada bez štitova ($s = 0$) i zgrada s puno štitova tretiraju se jednako: važan je samo zbroj $h + s$.</li>
</ul>
<h3>8. Složenost</h3>
<p>Jedna provjera je $O(n)$, a binarno pretraživanje ima oko $49$ koraka, ukupno $O(n \log(\text{raspon odgovora}))$ vremena, tj. oko $10^7$ jednostavnih operacija za $\sum n = 2 \cdot 10^5$, i $O(n)$ memorije.</p>
''',
    'verified': r'''uzorak 1/1; 300 slučajnih malih testova ($n \le 5$, $m \le 4$) protiv brute forcea koji iscrpno isprobava sve izbore najdaljih meta i sva kandidatska vremena te nađeni raspored simulira po punim pravilima zadatka (projektili, štitovi, obnova nakon $10$ s) u egzaktnoj aritmetici; 3 velika testa ($n = 2 \cdot 10^5$, koordinate do $10^{12}$, odnosno $100$ testova po $2000$ zgrada): najviše $0.04$ s uz ograničenje $1$ s. Odgovori se uspoređuju checkerom s tolerancijom $10^{-4}$.''',
}
