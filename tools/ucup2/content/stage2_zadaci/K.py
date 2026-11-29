# -*- coding: utf-8 -*-
PROBLEM = {
    'letter': 'K',
    'title': 'Poor Students',
    'title_hr': 'Jadni studenti',
    'slug': 'K_poor_students',
    'tl': '4 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Bliži se kraj semestra, a to je teško razdoblje za studente. Postoji $k$ kolegija i $n$ studenata, a svaki student mora odabrati točno jedan kolegij i položiti ispit iz njega.</p>
<p>Ako student $i$ odabere ispit $j$, njegova će frustracija biti $c_{i,j}$. Ukupna frustracija studenata je zbroj njihovih pojedinačnih frustracija.</p>
<p>Nastavnici inzistiraju da, za svaki ispit $j$, taj ispit smije odabrati najviše $a_j$ studenata. Kolika je najmanja moguća ukupna frustracija studenata?</p>
<h3>Ulaz</h3>
<p>Prvi redak sadrži dva cijela broja $n$ i $k$: broj studenata i broj ispita ($1 \le n \le 50\,000$, $1 \le k \le 10$).</p>
<p>Slijedi $n$ redaka. U $i$-tom od njih nalazi se $k$ cijelih brojeva $c_{i,1}, c_{i,2}, \ldots, c_{i,k}$: frustracija studenta $i$ ako odabere ispit $1, 2, \ldots, k$ ($1 \le c_{i,j} \le 10^9$).</p>
<p>Posljednji redak sadrži $k$ cijelih brojeva $a_1, a_2, \ldots, a_k$: najveći broj studenata koji smiju odabrati ispit $1, 2, \ldots, k$ ($0 \le a_j \le n$). Zajamčeno je da vrijedi $\sum a_j \ge n$.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan cijeli broj: najmanju moguću ukupnu frustraciju.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>6 2
1 2
1 3
1 4
1 5
1 6
1 7
3 4</pre>
<p>Izlaz 1:</p>
<pre>12</pre>
<p>Ulaz 2:</p>
<pre>3 3
1 2 3
2 4 6
6 5 4
1 1 1</pre>
<p>Izlaz 2:</p>
<pre>8</pre>
''',
    'hints': [
        r'''
<p>Zadatak je klasično pridruživanje s kapacitetima: mreža izvor → studenti → ispiti → ponor, tok najmanje cijene. Standardni algoritam $n$ puta traži najkraći put u rezidualnoj mreži, a ona ima $n k$ bridova – previše. Kako izgleda jedan takav najkraći put, izražen kao „tko se kamo seli”?</p>
''',
        r'''
<p>Put glasi: novi student dolazi na ispit $r_1$, zatim se netko tko je već na $r_1$ seli na $r_2$, netko s $r_2$ na $r_3$, … i na kraju se popuni jedno slobodno mjesto. Ako se s ispita $j$ na ispit $x$ netko mora preseliti, kojeg ćeš studenta odabrati? Ovisi li taj izbor o ostatku puta?</p>
''',
        r'''
<p>Za svaki uređeni par ispita $(j, x)$ dovoljno je znati studenta na $j$ s najmanjim $c_{i,x} - c_{i,j}$, a za svaki ispit najjeftinijeg još neraspoređenog studenta. Tada se najkraći put traži Bellman–Fordom u grafu na samo $k$ vrhova. Koje strukture održavaju te minimume kad se u jednom koraku preseli najviše $k$ studenata?</p>
''',
    ],
    'tips': [
        r'''Kad je jedna strana bipartitnog grafa sićušna ($k \le 10$), najkraći put u rezidualnoj mreži sažmi na graf te male strane: za svaki par malih vrhova pamti samo najbolji „prijelaz” preko velike strane.''',
        r'''Uzastopni najkraći putovi imaju jasno kombinatorno značenje – lanac preseljenja. Čim put prevedeš na jezik zadatka, vidi se koje su informacije o njemu stvarno potrebne.''',
        r'''Minimum po skupu koji se mijenja ne traži <code>set</code>: hrpa s lijenim brisanjem (zapis vrijedi dok je student još na tom ispitu) kraća je i brža, a zastarjeli zapisi skidaju se tek kad dođu na vrh.''',
        r'''Rezidualna mreža ima bridove negativne cijene, ali nema negativnih ciklusa; na grafu s $k$ vrhova Bellman–Ford u $O(k^3)$ je najjednostavniji ispravan izbor i ne trebaju potencijali.''',
    ],
    'solution': r'''
<p>Ovo je standardni problem toka najmanje cijene (min-cost max-flow), ali su ograničenja prevelika. Izgradimo mrežu s dva dijela: lijevo studenti, desno ispiti. Od $i$-tog studenta do $j$-tog ispita ide brid kapaciteta $1$ i cijene $c_{i,j}$, od izvora do svakog studenta brid kapaciteta $1$ i cijene $0$, a od $j$-tog ispita do ponora brid kapaciteta $a_j$ i cijene $0$.</p>
<p>Standardni algoritam uzastopno traži najkraći put u rezidualnoj mreži. Taj put izgleda ovako:</p>
$$s \to \ell_0 \to r_1 \to \ell_1 \to r_2 \to \dots \to \ell_{u-1} \to r_u \to t,$$
<p>gdje su $\ell_i$ studenti, a $r_i$ ispiti. Drugim riječima, uzmemo novog studenta $\ell_0$ i pošaljemo ga na ispit $r_1$; da to nadoknadimo, studenta $\ell_1$ koji je bio na $r_1$ preselimo na $r_2$, studenta $\ell_2$ s $r_2$ na $r_3$ itd.</p>
<p>Zato za svaki par ispita $j$ i $x$ trebamo znati samo najboljeg studenta kojeg možemo preseliti s $j$ na $x$. Kvaliteta studenta $i$ je $c_{i,x} - c_{i,j}$: što manje, to bolje. Umjesto najkraćeg puta u cijelom grafu, izgradimo mali graf na ispitima i tražimo najkraći put u njemu (početnog studenta $\ell_0$ uzimamo u obzir tako da za svaki ispit pamtimo najboljeg novog studenta).</p>
<p>Imamo $n$ iteracija, svaka traje $O(k^3)$ (Bellman–Ford u grafu ispita). Da bismo graf gradili brzo, održavamo $O(k^2)$ uređenih skupova: za svaki ispit potencijalne nove studente poredane po cijeni ($k$ skupova) i za svaki par ispita moguća preseljenja poredana po gornjoj cijeni ($k^2$ skupova). U svakoj iteraciji preseli se najviše $k$ studenata, dakle $O(k^2)$ promjena u skupovima, ukupno $O(n k^2 \log n)$. Ukupna složenost je $O(n k^3 + n k^2 \log n)$.</p>
''',
    'detailed': r'''
<h3>1. Model: tok najmanje cijene</h3>
<p><em>Mreža toka</em> je usmjereni graf u kojem svaki brid ima kapacitet (koliko jedinica toka smije proći) i cijenu po jedinici toka. Naša mreža ima izvor $s$, ponor $t$, po jedan vrh za svakog studenta i po jedan za svaki ispit:</p>
<ul>
<li>$s \to$ student $i$: kapacitet $1$, cijena $0$ (student bira točno jedan ispit);</li>
<li>student $i \to$ ispit $j$: kapacitet $1$, cijena $c_{i,j}$;</li>
<li>ispit $j \to t$: kapacitet $a_j$, cijena $0$ (najviše $a_j$ studenata).</li>
</ul>
<p>Cjelobrojni tok veličine $m$ je točno raspored nekih $m$ studenata po ispitima koji poštuje kapacitete, a cijena toka je njihova ukupna frustracija. Tražimo najjeftiniji tok veličine $n$. On postoji: zbog $\sum a_j \ge n$ studente možemo redom smještati na bilo koji ispit sa slobodnim mjestom.</p>
<p>Graf ima $n k = 5 \cdot 10^5$ bridova između studenata i ispita. Uobičajeni algoritam radi $n$ povećanja toka i u svakom traži najkraći put po cijelom grafu, što je reda $n \cdot nk = 2{,}5 \cdot 10^{10}$ operacija – previše. Ideja rješenja je zadržati isti algoritam, ali najkraći put tražiti u grafu sa samo $k$ vrhova.</p>

<h3>2. Uzastopni najkraći putovi i zašto su ispravni</h3>
<p><em>Rezidualna mreža</em> za trenutni tok opisuje što još smijemo promijeniti: brid koji nije pun ostaje s istom cijenom, a za svaki brid $u \to v$ kojim teče tok postoji obrnuti brid $v \to u$ cijene $-(\text{cijena } u \to v)$ – njime tok „vraćamo”. Algoritam <em>uzastopnih najkraćih putova</em> kreće od praznog toka i $n$ puta pronađe najjeftiniji put od $s$ do $t$ u rezidualnoj mreži te po njemu pošalje jednu jedinicu toka. Ispravnost slijedi iz dviju tvrdnji.</p>
<p><strong>Tvrdnja A.</strong> Ako rezidualna mreža toka $f$ nema ciklus negativne cijene, $f$ je najjeftiniji među tokovima iste veličine.</p>
<p><em>Dokaz.</em> Neka je $g$ bilo koji tok iste veličine. Razlika $g - f$ je „kruženje” u rezidualnoj mreži od $f$: u svaki vrh ulazi koliko i izlazi (i u $s$ i $t$, jer su veličine jednake). Svako se kruženje rastavlja na cikluse, a cijena od $g$ jednaka je cijeni od $f$ uvećanoj za zbroj cijena tih ciklusa. Svi su nenegativni, pa $g$ nije jeftiniji od $f$. $\square$</p>
<p><strong>Tvrdnja B.</strong> Ako rezidualna mreža nema negativan ciklus i tok povećamo po <em>najkraćem</em> putu od $s$ do $t$, ni nova rezidualna mreža nema negativan ciklus.</p>
<p><em>Dokaz.</em> Neka je $d(v)$ najkraća udaljenost od $s$ do $v$ u staroj rezidualnoj mreži (dobro je definirana jer nema negativnih ciklusa). Za svaki brid $u \to v$ cijene $w$ među dostižnim vrhovima vrijedi $d(v) \le d(u) + w$, tj. <em>reducirana cijena</em></p>
$$w'(u,v) = w + d(u) - d(v) \ge 0,$$
<p>a na bridovima najkraćeg puta vrijedi jednakost, $w' = 0$. Povećanjem toka u mreži se mogu pojaviti samo novi bridovi obrnuti bridovima puta; njihova je reducirana cijena $-0 = 0$. Dakle svi bridovi među dostižnim vrhovima i dalje imaju $w' \ge 0$. Po ciklusu se članovi $d(u) - d(v)$ pokrate, pa je cijena ciklusa jednaka zbroju reduciranih cijena, dakle $\ge 0$. (Ciklus koji sadrži dostižan vrh cijeli je među dostižnim vrhovima, a ciklusi među nedostižnima nisu se promijenili.) $\square$</p>
<p>Prazan tok nema negativnih ciklusa (sve su cijene pozitivne), pa indukcijom po A i B nakon $m$ koraka imamo najjeftiniji raspored nekih $m$ studenata, a nakon $n$ koraka odgovor.</p>

<h3>3. Kako izgleda najkraći put</h3>
<p>Neka je trenutno raspoređeno $m$ studenata. U rezidualnoj mreži postoje ovi bridovi:</p>
<ul>
<li>$s \to i$ za svakog <em>neraspoređenog</em> studenta $i$ (cijena $0$);</li>
<li>$i \to j$ cijene $c_{i,j}$ ako student $i$ <em>nije</em> na ispitu $j$;</li>
<li>$j \to i$ cijene $-c_{i,j}$ ako student $i$ <em>jest</em> na ispitu $j$ (obrnuti brid);</li>
<li>$j \to t$ (cijena $0$) ako na ispitu $j$ ima slobodnog mjesta;</li>
<li>obrnuti bridovi u $s$ i iz $t$, koji nas ne zanimaju: najkraći put možemo uzeti bez ponavljanja vrhova (nema negativnih ciklusa), pa se ne vraća u $s$ niti izlazi iz $t$.</li>
</ul>
<p>Put zato nužno izmjenjuje studente i ispite:</p>
$$s \to \ell_0 \to r_1 \to \ell_1 \to r_2 \to \dots \to r_u \to t.$$
<p>$\ell_0$ je neraspoređen student koji dolazi na ispit $r_1$ i plaća $c_{\ell_0, r_1}$. U studenta $\ell_p$ ($p \ge 1$) ulazimo obrnutim bridom iz $r_p$, dakle on je trenutno na ispitu $r_p$, a izlazimo bridom u $r_{p+1}$: student se <em>seli</em> s $r_p$ na $r_{p+1}$ i cijena se mijenja za $c_{\ell_p, r_{p+1}} - c_{\ell_p, r_p}$ (može biti negativno). Posljednji ispit $r_u$ ima slobodno mjesto. Na svim ispitima između broj studenata ostaje isti (jedan dođe, jedan ode), a na $r_u$ poraste za $1$.</p>

<h3>4. Sažimanje na graf ispita</h3>
<p>Ključno opažanje: kad put ide s ispita $j$ na ispit $x$, jedino što o „srednjem” studentu utječe na cijenu je broj $c_{i,x} - c_{i,j}$, i on ne ovisi o ostatku puta. Zato definiramo graf $G$ na $k$ vrhova (ispita):</p>
$$w(j, x) = \min_{i \text{ na ispitu } j} \bigl(c_{i,x} - c_{i,j}\bigr), \qquad \text{poc}(j) = \min_{i \text{ neraspoređen}} c_{i,j}.$$
<p>Brid $j \to x$ postoji samo ako je na ispitu $j$ barem jedan student. Duljina puta $r_1 \to \dots \to r_u$ u $G$ je $\text{poc}(r_1) + \sum_p w(r_p, r_{p+1})$.</p>
<p><strong>Tvrdnja C.</strong> Najkraća udaljenost od $s$ do ispita $x$ u rezidualnoj mreži jednaka je najkraćoj udaljenosti do $x$ u $G$ (uz početne vrijednosti $\text{poc}$), a najkraći put u $G$ bez ponavljanja ispita odgovara stvarnom putu u rezidualnoj mreži.</p>
<p><em>Dokaz.</em> ($\ge$) Svaki put u rezidualnoj mreži ima gornji oblik; zamijenimo li svakog studenta najboljim za taj par ispita, dobivamo put u $G$ koji nije dulji. ($\le$) Uzmimo najkraći put u $G$ bez ponavljanja ispita i za svaki brid $(j,x)$ studenta koji ostvaruje minimum. Ti su studenti međusobno različiti: svaki student sjedi na točno jednom ispitu, a iz svakog ispita put izlazi najviše jednom. Različiti su i od $\ell_0$, koji nije raspoređen. Dakle to je valjan put u rezidualnoj mreži iste cijene. $\square$</p>
<p>Isti argument pokazuje da $G$ nema negativnih ciklusa: jednostavan ciklus u $G$ koristi različite studente, pa bi bio negativan ciklus u rezidualnoj mreži, a njih po odjeljku 2 nema.</p>

<h3>5. Bellman–Ford na $k$ vrhova</h3>
<p>Bridovi u $G$ mogu biti negativni, pa Dijkstrin algoritam ne vrijedi izravno. <em>Bellman–Fordov algoritam</em> radi i s negativnim bridovima ako nema negativnih ciklusa: postavi $d(j) = \text{poc}(j)$, a zatim najviše $k-1$ puta prođi sve bridove $(j, x)$ i pokušaj popraviti</p>
$$d(x) \leftarrow \min\bigl(d(x),\ d(j) + w(j,x)\bigr).$$
<p>Najkraći put bez ponavljanja ima najviše $k-1$ bridova među ispitima, a nakon $r$ rundi točne su sve udaljenosti čiji najkraći put ima najviše $r$ bridova. Jedna runda gleda $k^2$ bridova, ukupno $O(k^3) \le 1000$ operacija po koraku.</p>
<p>Uz svako popravljanje pamtimo $\text{rod}(x) = j$ (prethodni ispit), a $\text{rod}(x) = -1$ znači „izravno iz izvora”. Budući da popravljamo samo uz strogo poboljšanje i nema negativnih ciklusa, pokazivači $\text{rod}$ ne tvore ciklus, pa praćenjem unatrag dobivamo put duljine $d(x)$.</p>
<p>Kraj puta je ispit $t^*$ s najmanjim $d$ među onima koji imaju slobodno mjesto. Takav ispit uvijek postoji i dostižan je: raspoređeno je manje od $n \le \sum a_j$ studenata, pa neki ispit nije pun, a svaki neraspoređeni student može izravno na njega ($\text{poc}$ je konačan za sve ispite). Odgovoru dodamo $d(t^*)$ i provedemo put: idući unatrag od $t^*$, za svaki brid $(u, v)$ puta student koji ostvaruje $w(u,v)$ seli se s $u$ na $v$, a na prvi ispit puta dolazi student koji ostvaruje $\text{poc}$.</p>

<h3>6. Održavanje minimuma</h3>
<p>Treba nam brzo doći do $\text{poc}(j)$ i $w(j,x)$ zajedno sa studentima koji ih ostvaruju. Službeno rješenje koristi uređene skupove; ovdje su to <em>hrpe s lijenim brisanjem</em> (prioritetni red iz kojeg ne brišemo odmah, nego zastarjele zapise preskačemo kad dođu na vrh), što daje istu složenost:</p>
<ul>
<li>$\text{novi}[j]$: zapisi $(c_{i,j}, i)$ za sve studente. Zapis vrijedi dok je student $i$ neraspoređen. Jednom raspoređen student više nikad ne postaje neraspoređen (put ne ulazi natrag u $s$), pa se nevažeći zapis smije trajno izbaciti.</li>
<li>$\text{prijelaz}[j][x]$: zapisi $(c_{i,x} - c_{i,j}, i)$ za studente koji su u nekom trenutku došli na ispit $j$. Zapis vrijedi točno kad je student $i$ <em>trenutno</em> na $j$. Kad student dođe na ispit $j$, ubacimo ga u $k-1$ hrpa $\text{prijelaz}[j][\cdot]$.</li>
</ul>
<p>Prije svakog koraka s vrha svake hrpe skidamo nevažeće zapise; vrh je tada traženi minimum. Je li ispravno trajno izbaciti zapis studenta koji je otišao s $j$? Jest: ako se kasnije vrati na $j$, tada se ponovno ubacuje. Vrijednost zapisa ovisi samo o $(i, j, x)$, pa eventualni stari zapis koji nije izbačen i dalje ima točnu vrijednost – duplikati ne smetaju.</p>
<p><strong>Broj operacija.</strong> Put prolazi kroz najviše $k$ ispita, pa se u jednom koraku preseli najviše $k-1$ studenata i jedan novi dođe: najviše $k$ studenata, svaki se ubaci u $k-1$ hrpa. Kroz cijeli algoritam to je najviše $n k (k-1) \le 4{,}5 \cdot 10^6$ ubacivanja, plus $nk$ početnih zapisa u hrpama $\text{novi}$. Svaki se zapis izbaci najviše jednom, pa je ukupan trošak hrpa $O(n k^2 \log n)$.</p>

<h3>7. Algoritam ukratko</h3>
<ol>
<li>Učitaj podatke; sve studente ubaci u hrpe $\text{novi}[j]$.</li>
<li>Ponovi $n$ puta: očisti vrhove hrpa i pročitaj $\text{poc}$ i $w$; Bellman–Ford na $k$ vrhova; odaberi najbliži ispit sa slobodnim mjestom; dodaj udaljenost odgovoru; provedi preseljenja po putu i nove zapise ubaci u hrpe.</li>
<li>Ispiši odgovor.</li>
</ol>

<h3>8. Drugi primjer korak po korak</h3>
<p>Studenti imaju cijene $(1,2,3)$, $(2,4,6)$, $(6,5,4)$, a svaki ispit prima jednog studenta.</p>
<ul>
<li><strong>Korak 1.</strong> $\text{poc} = (1, 2, 3)$, sve od studenta $1$; nitko nije raspoređen pa nema bridova. Najbliži slobodan ispit je $1$: student $1$ ide na ispit $1$, zbroj $1$.</li>
<li><strong>Korak 2.</strong> $\text{poc} = (2, 4, 4)$ (student $2$, student $2$, student $3$). S ispita $1$ student $1$ može na ispit $2$ uz $2 - 1 = 1$ ili na ispit $3$ uz $3 - 1 = 2$. Bellman–Ford: $d(2) = \min(4, 2 + 1) = 3$, $d(3) = \min(4, 2 + 2) = 4$. Ispit $1$ je pun, najbliži slobodan je ispit $2$ s $d = 3$: student $2$ dolazi na ispit $1$, a student $1$ seli se na ispit $2$. Zbroj $4$.</li>
<li><strong>Korak 3.</strong> Ostao je student $3$, $\text{poc} = (6, 5, 4)$; ispit $3$ je slobodan i preseljenja ga ne pojeftinjuju. Zbroj $4 + 4 = 8$.</li>
</ul>
<p>U koraku 2 vidi se bit zadatka: pohlepno smještanje (student $2$ na najjeftiniji slobodan ispit, cijena $4$) nije optimalno, a preseljenje ranije raspoređenog studenta jest.</p>

<h3>9. Rubni slučajevi i zamke</h3>
<ul>
<li>Odgovor može biti do $5 \cdot 10^4 \cdot 10^9 = 5 \cdot 10^{13}$ – treba 64-bitni tip. Cijene prijelaza su negativne do $-10^9$.</li>
<li>$a_j = 0$: ispit nikad nema slobodnog mjesta ni studenata, pa iz njega nema bridova; do njega se može „doći”, ali nikad nije kraj puta, pa ne smeta.</li>
<li>$k = 1$: nema prijelaza, svaki student ide na jedini ispit.</li>
<li>Nepostojeći brid ($w = \infty$) treba preskočiti u Bellman–Fordu da se izbjegne preljev.</li>
<li>Uvjet valjanosti zapisa u $\text{prijelaz}[j][x]$ je „student je sada na $j$”, a ne „student se nije micao”.</li>
<li>Memorija: u najgorem slučaju nekoliko milijuna zapisa od $16$ bajtova, daleko ispod $512$ MiB.</li>
</ul>

<h3>10. Složenost</h3>
<p>$n$ koraka, u svakom $O(k^2)$ čitanja vrhova hrpa i $O(k^3)$ za Bellman–Ford, te ukupno $O(n k^2)$ operacija nad hrpama po $O(\log n)$:</p>
$$O\bigl(n k^3 + n k^2 \log n\bigr),$$
<p>što je za $n = 5 \cdot 10^4$, $k = 10$ oko $5 \cdot 10^7$ jednostavnih operacija plus najviše nekoliko milijuna operacija nad hrpama.</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($n \le 9$, $k \le 4$; slučajne cijene, mali raspon s puno izjednačenja, svi studenti s istim poretkom ispita, kapaciteti sa zbrojem točno $n$ i s $a_j = 0$) protiv brute forcea (DP po broju studenata na svakom ispitu); 5 velikih testova ($n = 50\,000$, $k = 10$, uključujući slučaj u kojem svi žele iste ispite uz $a_j = n/k$), najviše $0{,}18$ s uz ograničenje $4$ s.''',
}
