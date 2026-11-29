# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 3: Binjiang – H: Hurricane."""

PROBLEM = {
    'letter': 'H', 'title': 'Hurricane', 'title_hr': 'Uragan', 'slug': 'H_hurricane',
    'tl': '2 s', 'ml': '512 MiB',
    'statement': r'''
<p>Byteland ima $n$ gradova označenih brojevima od $1$ do $n$ i $\frac{n(n-1)}{2}$ dvosmjernih cesta koje izravno povezuju svaki par gradova. Međutim, zbog nedavnog snažnog uragana $m$ cesta postalo je neprohodno.</p>
<p>Kako bi se procijenila šteta, za svaki $k = 1, 2, \ldots, n-1$ treba izračunati broj parova gradova za koje je najmanji broj cesta na putu između ta dva grada, koji se sastoji samo od prohodnih cesta, jednak točno $k$. Parove gradova koji nisu povezani prohodnim cestama ne treba brojiti.</p>
<h3>Ulaz</h3>
<p>Prvi redak sadrži dva cijela broja $n$ i $m$ – broj gradova i broj neprohodnih cesta u Bytelandu, pri čemu je $2 \le n \le 100\,000$ i</p>
$$0 \le m \le \min\left(\frac{n(n-1)}{2},\ 200\,000\right).$$
<p>Svaki od sljedećih $m$ redaka sadrži dva cijela broja $u$ i $v$ ($1 \le u \lt v \le n$), što znači da je cesta koja povezuje gradove $u$ i $v$ postala neprohodna. Zajamčeno je da se svaka cesta pojavljuje najviše jednom.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s $n-1$ cijelih brojeva, od kojih $k$-ti označava broj parova gradova za koje je najmanji broj cesta na putu između ta dva grada jednak točno $k$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>4 2
1 2
3 4</pre>
<p>Izlaz 1:</p>
<pre>4 2 0</pre>
<p>Ulaz 2:</p>
<pre>4 6
1 2
1 3
1 4
2 3
2 4
3 4</pre>
<p>Izlaz 2:</p>
<pre>0 0 0</pre>
''',
    'hints': [
        r'''
<p>Pretraga u širinu (BFS) iz svakog grada po prohodnim cestama stajala bi $O(n(n+m))$, što je previše. No uništenih cesta je malo u odnosu na sve ceste. Ako je cesta između $u$ i $v$ uništena, što bi bilo dovoljno da udaljenost ipak bude samo $2$? Koliko „trećih” gradova mogu pokvariti uništene ceste iz $u$ i iz $v$?</p>
''',
        r'''
<p>Neka je $\deg_u$ broj uništenih cesta iz grada $u$. Ako je $\deg_u + \deg_v \lt n$, postoji grad koji je prohodnom cestom spojen i s $u$ i s $v$, pa je udaljenost najviše $2$. Koji su onda gradovi „problematični” i koliko ih najviše može biti ako je ukupno uništeno samo $m$ cesta?</p>
''',
        r'''
<p>Problematični su samo gradovi s $2\deg_u \ge n$, a njih je najviše $\frac{4m}{n}$. Iz svakog takvog pusti BFS po prohodnim cestama. Kako to napraviti u $O(n+m)$, a ne u $O(n^2)$, kad prohodnih cesta može biti jako puno? (Održavaj popis još neposjećenih gradova.)</p>
''',
    ],
    'tips': [
        r'''Podjela vrhova na „teške” (velikog stupnja) i „lake” po pragu: zbroj stupnjeva je $2m$, pa vrhova stupnja barem $T$ ima najviše $2m/T$. Skupu obradu radi samo za teške, a za lake nađi strukturnu tvrdnju koja daje odgovor izravno.''',
        r'''U komplementu rijetkog grafa udaljenosti su gotovo uvijek $1$ ili $2$: dva vrha kojima je zbroj stupnjeva manji od $n$ imaju zajedničkog susjeda u komplementu (Dirichletovo načelo).''',
        r'''BFS po komplementu grafa radi u $O(n+m)$ ako održavaš popis neposjećenih vrhova: pri obradi vrha $u$ svaki pregledani neposjećeni vrh ili se izbaci s popisa ili je susjed od $u$ u zadanom grafu.''',
        r'''Kad se parovi broje iz više izvora, unaprijed odluči tko „plaća” koji par (npr. teški vrh plaća parove s lakima i s teškima većeg indeksa) da se ništa ne broji dvaput.''',
    ],
    'solution': r'''
<p>Prema službenom rješenju autora (CCPC 2023 mrežno kolo). Pokrenemo li iz svakog vrha zasebno traženje najkraćih putova po komplementu zadanog grafa, složenost je $O(n(n+m))$, što je neprihvatljivo.</p>
<p>Neka je $\deg_u$ broj uništenih cesta iz vrha $u$. Uočimo: ako za vrhove $u$ i $v$ vrijedi $\deg_u + \deg_v \lt n$, onda je sigurno $\mathrm{dis}(u, v) \le 2$, jer postoji barem jedan vrh koji je prohodnom cestom povezan i s $u$ i s $v$. Zato traženje najkraćih putova po komplementu pokrećemo samo iz vrhova $u$ za koje je $2\deg_u \ge n$; takvih je samo $O\left(\frac{m}{n}\right) \le O(\sqrt m)$. Za sve ostale parove vrhova udaljenost nije veća od $2$, i jednaka je $2$ ako i samo ako je cesta između ta dva vrha uništena.</p>
<p>Vremenska složenost:</p>
$$O\left(\frac{m}{n}(n+m)\right) = O\big((n+m)\sqrt m\big).$$
''',
    'detailed': r'''
<h3>1. Preformulacija</h3>
<p>Gradovi su vrhovi, a uništene ceste bridovi grafa $H$ s $n$ vrhova i $m$ bridova – to je graf koji dobivamo na ulazu. Prohodne ceste čine njegov <strong>komplement</strong> $G$: graf na istim vrhovima u kojem su dva vrha spojena točno onda kad u $H$ <em>nisu</em> spojena. Neka je $\mathrm{dis}(u,v)$ udaljenost u $G$ (najmanji broj bridova na putu od $u$ do $v$, ili $\infty$ ako put ne postoji). Za svaki $k$ tražimo broj neuređenih parova $\{u,v\}$ s $\mathrm{dis}(u,v) = k$.</p>
<p>S $\deg_u$ označavamo stupanj vrha $u$ u $H$, tj. broj uništenih cesta iz grada $u$. Vrijedi $\sum_u \deg_u = 2m$ jer svaki brid pridonosi stupnju obaju svojih krajeva.</p>
<p><strong>Zašto ne izravno?</strong> Graf $G$ može imati oko $\frac{n^2}{2} \approx 5\cdot 10^9$ bridova, pa ga ne možemo ni izgraditi. Čak i uz pametan BFS po komplementu (odjeljak 4), koji radi u $O(n+m)$ po izvoru, $n$ pokretanja stoji $O(n(n+m)) \approx 3\cdot 10^{10}$ operacija. Treba smanjiti broj izvora.</p>
<h3>2. Ključna tvrdnja: zajednički susjed</h3>
<p><strong>Tvrdnja 1.</strong> Ako su $u \ne v$ vrhovi s $\deg_u + \deg_v \lt n$, onda je $\mathrm{dis}(u,v) \le 2$. Preciznije: $\mathrm{dis}(u,v) = 1$ ako cesta $u$–$v$ nije uništena, a $\mathrm{dis}(u,v) = 2$ ako jest.</p>
<p><em>Dokaz.</em> Ako cesta $u$–$v$ nije uništena, ona je brid u $G$ i udaljenost je $1$. Neka je cesta $u$–$v$ uništena; tada udaljenost nije $1$, pa je dovoljno naći vrh $w$ koji je u $G$ spojen i s $u$ i s $v$ (put $u \to w \to v$ ima duljinu $2$). Kandidata za $w$ ima $n-2$ (svi osim $u$ i $v$). Kandidat je „loš” ako je cesta $u$–$w$ ili cesta $v$–$w$ uništena. Među $\deg_u$ uništenih cesta iz $u$ jedna vodi u $v$, pa $u$ kvari najviše $\deg_u - 1$ kandidata; jednako tako $v$ kvari najviše $\deg_v - 1$. Loših je dakle najviše</p>
$$\deg_u + \deg_v - 2 \le (n-1) - 2 = n-3 \lt n-2,$$
<p>pa barem jedan kandidat nije loš (Dirichletovo načelo). $\blacksquare$</p>
<p>Uvjet $\deg_u + \deg_v \lt n$ ne može se oslabiti: u drugom primjeru ($n = 4$, sve ceste uništene) svaki par ima zbroj stupnjeva $6$ i nijedan nije povezan.</p>
<h3>3. Teški i laki vrhovi</h3>
<p>Vrh $u$ nazovimo <strong>teškim</strong> ako je $2\deg_u \ge n$, a inače <strong>lakim</strong>.</p>
<p><strong>Tvrdnja 2.</strong> Za dva laka vrha $u, v$ vrijedi $\deg_u + \deg_v \lt n$.</p>
<p><em>Dokaz.</em> Iz $2\deg_u \lt n$ i $2\deg_v \lt n$ zbrajanjem slijedi $2(\deg_u + \deg_v) \lt 2n$. $\blacksquare$</p>
<p>Po tvrdnjama 1 i 2 svaki par lakih vrhova ima udaljenost $1$ ili $2$, i to bez ikakve pretrage: ako je $L$ broj lakih vrhova, a $B$ broj uništenih cesta kojima su oba kraja laka, onda parovi lakih vrhova pridonose</p>
$$\frac{L(L-1)}{2} - B \ \text{ parova s udaljenošću } 1, \qquad B \ \text{ parova s udaljenošću } 2.$$
<p>Posebno, svi takvi parovi su povezani. $B$ dobijemo jednim prolazom po popisu bridova.</p>
<p><strong>Tvrdnja 3.</strong> Teških vrhova ima najviše $\min\left(n, \frac{4m}{n}\right) \le 2\sqrt m$.</p>
<p><em>Dokaz.</em> Neka ih je $h$. Svaki ima stupanj barem $\frac n2$, pa je $h \cdot \frac n2 \le \sum_u \deg_u = 2m$, tj. $h \le \frac{4m}{n}$. Naravno i $h \le n$. Umnožak tih dviju gornjih ograda je $4m$, pa manja od njih nije veća od $\sqrt{4m} = 2\sqrt m$. $\blacksquare$</p>
<p>Preostaju parovi u kojima je barem jedan vrh težak. Za njih nemamo nikakvu tvrdnju (udaljenost može biti velika ili beskonačna), pa iz svakog teškog vrha $s$ pustimo BFS po $G$ i dobijemo $\mathrm{dis}(s, v)$ za sve $v$.</p>
<h3>4. BFS po komplementu u $O(n+m)$</h3>
<p>Običan BFS iz vrha $u$ prolazi po svim njegovim susjedima u $G$, a njih može biti gotovo $n$ – ukupno $O(n^2)$. Umjesto toga održavamo popis $U$ još <strong>neposjećenih</strong> vrhova. Kad iz reda izvadimo vrh $u$:</p>
<ol>
<li>označimo sve susjede vrha $u$ u $H$ (vrhove do kojih je cesta iz $u$ uništena);</li>
<li>prođemo cijelim popisom $U$: neoznačeni vrh $w$ je susjed od $u$ u $G$ i još nije posjećen, pa mu postavimo $\mathrm{dis}(s,w) = \mathrm{dis}(s,u) + 1$, stavimo ga u red i izbacimo iz $U$; označeni vrh ostaje u $U$;</li>
<li>obrišemo oznake.</li>
</ol>
<p>Točnost je ista kao kod običnog BFS-a: pri obradi vrha $u$ posjećujemo točno njegove još neposjećene susjede u $G$.</p>
<p><strong>Složenost jednog BFS-a.</strong> Koraci 1 i 3 stoje $O(\deg_u)$. U koraku 2 svaki pregledani vrh ili se izbaci iz $U$ (to se svakom vrhu dogodi najviše jednom u cijelom BFS-u, ukupno $\le n-1$ puta) ili ostane, a ostaju samo označeni vrhovi, kojih je najviše $\deg_u$. Kako se svaki vrh obrađuje najviše jednom, ukupan trošak je</p>
$$O\Big(n + \sum_u \deg_u\Big) = O(n+m).$$
<p>Ako $U$ postane prazan, BFS se može odmah prekinuti.</p>
<h3>5. Brojenje bez dvostrukog brojenja</h3>
<p>Svaki neuređeni par treba pribrojiti točno jednom:</p>
<ul>
<li><strong>lak–lak</strong>: formula iz odjeljka 3;</li>
<li><strong>težak–lak</strong>: par $\{s, v\}$ brojimo u BFS-u iz teškog vrha $s$ (lak vrh nije izvor, pa se par pojavljuje jednom);</li>
<li><strong>težak–težak</strong>: par bi se pojavio u oba BFS-a, pa ga brojimo samo u BFS-u iz vrha s manjim indeksom.</li>
</ul>
<p>Dakle nakon BFS-a iz $s$ za svaki dostižan $v \ne s$ povećamo $\mathrm{ans}[\mathrm{dis}(s,v)]$ ako je $v$ lak ili ako je $v$ težak i $v \gt s$. Nedostižne vrhove preskačemo, kako traži zadatak.</p>
<h3>6. Provjera na primjerima</h3>
<p><em>Primjer 1</em>: $n = 4$, uništene ceste $1$–$2$ i $3$–$4$. Svi stupnjevi su $1$, $2 \cdot 1 \lt 4$, pa su svi vrhovi laki: $L = 4$, $B = 2$. Parova s udaljenošću $1$ ima $6 - 2 = 4$, s udaljenošću $2$ ima $2$ (npr. $1 \to 3 \to 2$), s udaljenošću $3$ nijedan: <code>4 2 0</code>.</p>
<p><em>Primjer 2</em>: sve ceste uništene, svi stupnjevi $3$, $2\cdot 3 \ge 4$, svi vrhovi teški. Svaki BFS odmah stane jer iz izvora nema prohodne ceste: <code>0 0 0</code>.</p>
<h3>7. Rubni slučajevi</h3>
<ul>
<li>$m = 0$: svi vrhovi laki, odgovor je $\frac{n(n-1)}{2}$ pa same nule.</li>
<li>$n = 2$, $m = 1$: oba vrha su teška ($2 \cdot 1 \ge 2$), BFS ne nalazi ništa, ispis je <code>0</code>. Ispisuje se samo $n-1 = 1$ broj.</li>
<li>Prag mora biti upravo $2\deg_u \ge n$ (računato u cijelim brojevima, bez dijeljenja): s blažim pragom (npr. $2\deg_u \gt n$) tvrdnja 2 više ne vrijedi: za paran $n$ dva vrha stupnja $\frac n2$ imala bi zbroj stupnjeva $n$.</li>
<li>Broj parova doseže $\frac{n(n-1)}{2} \approx 5 \cdot 10^9$, pa su potrebni 64-bitni brojači.</li>
<li>Udaljenost može biti i do $n-1$ (npr. kad prohodne ceste čine put), ali samo za mali $n$, jer tada gotovo sve ceste moraju biti uništene.</li>
</ul>
<h3>8. Složenost</h3>
<p>Učitavanje, stupnjevi i parovi lakih vrhova stoje $O(n+m)$. Teških vrhova je $h \le \min\left(n, \frac{4m}{n}\right)$, a svaki BFS stoji $O(n+m)$ (uključujući inicijalizaciju udaljenosti i popisa $U$):</p>
$$h\,(n+m) \le \frac{4m}{n}\cdot n + 2\sqrt m \cdot m = O\big(m\sqrt m\big),$$
<p>što se uklapa u službenu ogradu $O((n+m)\sqrt m)$. Za $m = 2\cdot 10^5$ to je najviše oko $2\cdot 10^8$ vrlo jednostavnih operacija, a najgori slučaj nastaje za $n \approx 630$–$1300$, kad su gotovo svi vrhovi teški. Memorija je $O(n+m)$.</p>
<h3>9. Implementacija</h3>
<p>Graf $H$ spremamo u jedno polje susjedstva (zapis CSR: susjedi vrha $v$ nalaze se na pozicijama od $\mathrm{start}[v]$ do $\mathrm{start}[v+1]-1$). Popis $U$ je običan vektor: pri obradi vrha vrhove koji ostaju prepisujemo u pomoćni vektor i zatim zamijenimo vektore. Oznake su polje bajtova koje se nakon svake obrade vrha briše prolaskom po istim susjedima, pa brisanje ne stoji $O(n)$. Sve je iterativno, bez rekurzije.</p>
''',
    'verified': r'''Lokalno: oba službena primjera, 300 slučajnih malih testova ($n \le 12$; proizvoljna gustoća, rijetki komplementi oblika puta/stabla/šume s velikim udaljenostima i nepovezanim parovima, nekoliko teških vrhova) protiv brute forcea (BFS iz svakog vrha po matrici susjedstva) te 6 velikih testova s $m$ do $2\cdot 10^5$ ($n = 10^5$ slučajno i s teškim vrhovima; $n \approx 630$–$1264$ sa svim ili oko $\frac{4m}{n}$ teških vrhova) – najviše $0.25$ s uz ograničenje $2$ s.''',
}
