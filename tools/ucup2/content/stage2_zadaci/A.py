# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 2: SPb – A. Mixed Messages"""

PROBLEM = {
    'letter': 'A',
    'title': 'Mixed Messages',
    'title_hr': 'Pomiješane poruke',
    'slug': 'A_mixed_messages',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Nikita je danas primio nekoliko poruka. Jedna od poruka bila je kodna riječ „<code>spbsu</code>”. Prije i poslije kodne riječi moglo je biti proizvoljno mnogo drugih poruka. Ostale poruke su proizvoljni nizovi malih slova engleske abecede.</p>
<p>Sve su poruke poslane tajnim kanalom, jedna za drugom. Niz znakova u kanalu je dakle na početku bio konkatenacija (nadovezivanje) svih poruka.</p>
<p>Međutim, budući da je tajan, kanal može unijeti šum: različite poruke mogu se međusobno ispreplesti. Formalno, šum se javlja u obliku zamjena. U svakoj zamjeni kanal odabere i međusobno zamijeni dva susjedna slova niza koja su na početku <strong>pripadala različitim porukama</strong>. Za slova bilo koje pojedine poruke međusobni poredak ostaje sačuvan.</p>
<p>Nakon svih zamjena Nikita prima dobiveni niz. Za zadani dobiveni niz odredi najmanji mogući broj zamjena koje je kanal napravio.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se jedan cijeli broj $n$: broj primljenih znakova ($5 \le n \le 10^5$).</p>
<p>U sljedećem retku nalazi se niz $s$ koji se sastoji od $n$ malih slova engleske abecede: dobiveni niz koji je primio Nikita. Zajamčeno je da je taj niz rezultat gore opisanog postupka.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan cijeli broj: odgovor na zadatak.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>6
spbssu</pre>
<p>Izlaz 1:</p>
<pre>1</pre>
<p>Ulaz 2:</p>
<pre>15
spongebaseurban</pre>
<p>Izlaz 2:</p>
<pre>11</pre>
''',
    'hints': [
        r'''
<p>Okreni postupak: umjesto da kanal kvari početni niz, kreni od primljenog niza i zamjenama susjednih slova pokušaj <em>sastaviti</em> kodnu riječ. Kojih pet slova niza $s$ uopće može biti kodna riječ i što mora vrijediti za njih na kraju?</p>
''',
        r'''
<p>Pretpostavi da si već odabrao pet položaja (podniz „<code>spbsu</code>”). Pogledaj jedno neodabrano slovo koje se nalazi između dvaju odabranih. Ono mora izaći ili lijevo ili desno iz kodne riječi. Koliko ga to najmanje košta, ovisno o tome u kojem se od četiri razmaka nalazi? Smetaju li ostala neodabrana slova jedno drugome?</p>
''',
        r'''
<p>Cijena slova po razmacima je $1, 2, 2, 1$, a slova izvan kodne riječi su besplatna. Sada treba samo odabrati najjeftiniji podniz: dinamika „koliko sam slova niza pregledao i koliko slova kodne riječi već odabrao” ili pohlepno oko srednjeg slova <code>b</code>.</p>
''',
    ],
    'tips': [
        r'''<strong>Zamjene susjednih elemenata broji inverzijama.</strong> Jedna zamjena susjeda mijenja međusobni poredak točno jednog para, pa je broj parova koji moraju promijeniti poredak donja granica, a „bubble sort” pokazuje da je ta granica i dostižna.''',
        r'''<strong>Okreni postupak.</strong> Kad zadatak opisuje kako je nešto pokvareno i pita za najmanji broj koraka, često je lakše razmišljati unatrag: od pokvarenog stanja prema ispravnom. Zamjene su same sebi inverz, pa je broj koraka isti.''',
        r'''Kad se ukupna cijena raspada na <strong>neovisne doprinose</strong> pojedinih elemenata (ovdje svako neodabrano slovo plaća samo ovisno o razmaku u kojem se nalazi), odabir podniza postaje standardna dinamika $dp[\text{prefiks}][\text{broj odabranih}]$ s konstantnim brojem stanja po položaju.''',
        r'''Slobodu iz teksta („ostale poruke su proizvoljne”) iskoristi do kraja: najpovoljnije je proglasiti svako preostalo slovo zasebnom porukom, jer tada nijedna zamjena nije zabranjena osim onih unutar kodne riječi.''',
    ],
    'solution': r'''
<p>Zadan je niz. Cilj je naći najmanji broj zamjena susjednih slova potreban da se dobije podriječ (uzastopni komad) „<code>spbsu</code>”, a da se pritom ne promijeni međusobni poredak slova te riječi.</p>
<p>Ključno opažanje: cijena svakog neodabranog slova ovisi o njegovu položaju unutar odabranog podniza. Slova blizu bilo kojeg kraja riječi koštaju jednu zamjenu, a slova blizu sredine dvije. Točnije, ako su odabrani položaji $p_1 \lt p_2 \lt p_3 \lt p_4 \lt p_5$, cijena je</p>
$$(p_2-p_1-1) + 2(p_3-p_2-1) + 2(p_4-p_3-1) + (p_5-p_4-1).$$
<p>Sada postoje dva moguća pristupa.</p>
<ol>
<li>Dinamičko programiranje $dp[i][k]$: najmanji broj zamjena ako smo razmotrili prvih $i$ znakova ulaznog niza i $k$ od njih upisali u riječ „<code>spbsu</code>”.</li>
<li>Pohlepni algoritam koji isproba sve mogućnosti za srednje slovo „<code>b</code>”, a zatim ostala slova riječi „<code>spbsu</code>” bira tako da budu što bliže odabranom slovu.</li>
</ol>
<p>Oba pristupa rade u $O(n)$. Priloženi kod koristi dinamiku.</p>
''',
    'detailed': r'''
<h3>1. Što se zapravo pita</h3>
<p>Na početku je u kanalu niz oblika $X\,\texttt{spbsu}\,Y$, gdje su $X$ i $Y$ konkatenacije nekih drugih poruka. Kanal zatim radi zamjene susjednih slova koja pripadaju različitim porukama. Mi vidimo samo završni niz $s$ i tražimo najmanji broj zamjena koji je do njega mogao dovesti – po svim mogućim početnim nizovima i svim mogućim podjelama na poruke.</p>
<p>Dvije stvari odmah pojednostavnjuju zadatak.</p>
<ul>
<li><strong>Slova kodne riječi čine podniz.</strong> Slova iste poruke nikad se međusobno ne zamjenjuju, pa pet slova kodne riječi u nizu $s$ stoje na nekim položajima $p_1 \lt p_2 \lt p_3 \lt p_4 \lt p_5$ i redom su <code>s</code>, <code>p</code>, <code>b</code>, <code>s</code>, <code>u</code>. (<em>Podniz</em> znači da slova ne moraju biti uzastopna, samo u pravom poretku.) Koji je to podniz ne znamo – isprobat ćemo sve i uzeti najjeftiniji.</li>
<li><strong>Postupak možemo okrenuti.</strong> Zamjena dvaju susjednih slova poništava se istom takvom zamjenom. Zato je „najmanji broj zamjena od početnog niza do $s$” isto što i „najmanji broj zamjena od $s$ do nekog niza u kojem je odabranih pet slova uzastopno”.</li>
</ul>
<p>Još treba odlučiti kako podijeliti preostalih $n-5$ slova na poruke. Tekst dopušta bilo kakve poruke, pa smijemo svako preostalo slovo proglasiti <em>zasebnom porukom duljine $1$</em>. To je najslobodniji izbor: tada je zabranjena samo zamjena dvaju slova kodne riječi, a svaka druga podjela dopušta podskup tih zamjena. Dakle, bez gubitka općenitosti, sva ostala slova su samostalne poruke.</p>
<h3>2. Cijena za fiksni odabir pet položaja</h3>
<p>Neka je odabran podniz na položajima $p_1 \lt \dots \lt p_5$. Odabrana slova dijele niz na šest dijelova: dio prije $p_1$, četiri <em>razmaka</em> (razmak $j$ je između $p_j$ i $p_{j+1}$, za $j=1,2,3,4$) i dio poslije $p_5$. Tvrdimo da je najmanji broj zamjena jednak</p>
$$C = g_1 + 2g_2 + 2g_3 + g_4,$$
<p>gdje je $g_j = p_{j+1}-p_j-1$ broj neodabranih slova u razmaku $j$.</p>
<p><strong>Donja granica.</strong> Promotri neodabrano slovo $x$ u razmaku $j$. Lijevo od njega nalazi se $j$ slova kodne riječi, a desno $5-j$. Na kraju kodna riječ mora biti uzastopna, pa je $x$ ili lijevo od svih pet njezinih slova ili desno od svih pet. U prvom slučaju $x$ je promijenio međusobni poredak sa svih $j$ slova koja su mu bila slijeva, u drugom sa svih $5-j$ slova zdesna. Jedna zamjena susjednih slova mijenja međusobni poredak <em>točno jednog para</em> slova (upravo onog koji se zamjenjuje). Zato samo za slovo $x$ treba barem $\min(j,\,5-j)$ zamjena u kojima sudjeluje $x$ i neko slovo kodne riječi. Zamjene koje pripadaju različitim neodabranim slovima su različite (svaka uključuje točno jedno neodabrano slovo, jer se dva slova kodne riječi ne smiju zamijeniti, a zamjenu dvaju neodabranih slova ovdje ne brojimo), pa se donje granice zbrajaju:</p>
$$\text{broj zamjena} \ge \sum_{j=1}^{4} g_j\cdot\min(j,\,5-j) = g_1+2g_2+2g_3+g_4.$$
<p><strong>Dostižnost.</strong> Slova iz razmaka $1$ i $2$ pošaljimo ulijevo, a ona iz razmaka $3$ i $4$ udesno. Ciljni niz je: sva slova koja su lijevo od kodne riječi (u nepromijenjenom međusobnom poretku), zatim <code>spbsu</code>, zatim sva slova zdesna (opet u nepromijenjenom poretku). Par slova koji u $s$ i u ciljnom nizu ima različit međusobni poredak zovemo <em>inverzija</em>. Inverzije su ovdje točno parovi (neodabrano slovo, slovo kodne riječi koje ono mora preskočiti) – parovi dvaju neodabranih slova i parovi dvaju slova kodne riječi zadržavaju poredak. Ukupno ih je baš $C$.</p>
<p>Poznata činjenica (ista kao kod sortiranja zamjenama susjeda, „bubble sort”): dok niz nije jednak ciljnom, postoje dva <em>susjedna</em> slova koja čine inverziju; njihovom zamjenom broj inverzija padne točno za $1$. (Kad nijedan susjedni par ne bi bio inverzija, svi susjedi bi bili u ciljnom poretku, pa bi i cijeli niz bio u ciljnom poretku.) Nakon točno $C$ takvih zamjena stižemo do cilja. Svaka od tih zamjena mijenja inverzni par, dakle par (neodabrano slovo, slovo kodne riječi) – to su slova različitih poruka, pa je zamjena dopuštena. Time je $C$ i dostižan.</p>
<p>Uoči da slova ispred $p_1$ i iza $p_5$ ne koštaju ništa, a da „skuplji smjer” (npr. slovo iz razmaka $1$ poslati udesno preko četiri slova) nikad nije potreban.</p>
<p><strong>Primjeri.</strong> U nizu <code>spbssu</code> uzmemo <code>s</code>, <code>p</code>, <code>b</code>, prvi od dva susjedna <code>s</code> i <code>u</code>: jedino neodabrano slovo je drugi <code>s</code> u razmaku $4$, cijena $1$. (Da smo uzeli drugi <code>s</code>, prvi bi bio u razmaku $3$ i koštao $2$.) U nizu <code>spongebaseurban</code> podniz je jedinstven: <code>s</code>, <code>p</code> na položajima $1, 2$, <code>b</code> na $7$, <code>s</code> na $9$, <code>u</code> na $11$. Razmaci imaju $g = (0, 4, 1, 1)$ slova, pa je cijena $0 + 2\cdot 4 + 2\cdot 1 + 1 = 11$.</p>
<h3>3. Odabir najboljeg podniza: dinamika</h3>
<p>Podnizova može biti reda $n^5$, pa ih ne možemo sve isprobati. No cijena je zbroj doprinosa pojedinih slova, a doprinos slova ovisi samo o tome koliko je slova kodne riječi odabrano lijevo od njega. Označimo cijenu preskakanja slova kad je dosad odabrano $k$ slova:</p>
$$w_0 = 0,\; w_1 = 1,\; w_2 = 2,\; w_3 = 2,\; w_4 = 1,\; w_5 = 0.$$
<p>Neka je $dp[i][k]$ najmanja cijena ako smo pregledali prvih $i$ slova niza $s$ i među njima odabrali prvih $k$ slova riječi <code>spbsu</code> (označimo je $t_1t_2t_3t_4t_5$). Početno je $dp[0][0]=0$, a sve ostalo $+\infty$. Za slovo $s_{i+1}$ imamo dvije mogućnosti:</p>
<ul>
<li>ne odaberemo ga: $dp[i+1][k] \leftarrow dp[i][k] + w_k$;</li>
<li>odaberemo ga kao $(k+1)$-vo slovo riječi, što smijemo samo ako je $k \lt 5$ i $s_{i+1} = t_{k+1}$: $dp[i+1][k+1] \leftarrow dp[i][k]$.</li>
</ul>
<p>(Strelica znači „uzmi minimum postojeće vrijednosti i ove”.) Odgovor je $dp[n][5]$. Ispravnost slijedi izravno: svaki put kroz tablicu od $(0,0)$ do $(n,5)$ odgovara točno jednom odabiru podniza, a zbroj plaćenih $w_k$ upravo je $C$ tog odabira; dinamika uzima minimum po svim putovima.</p>
<p>Budući da redak $i+1$ ovisi samo o retku $i$, dovoljno je pamtiti šest brojeva. Zajamčeno je da je $s$ nastao opisanim postupkom, pa podniz <code>spbsu</code> sigurno postoji i $dp[n][5]$ je konačan.</p>
<h3>4. Drugi pristup iz službenog rješenja: pohlepno oko slova <code>b</code></h3>
<p>Raspišemo li $C$ preko položaja, dobijemo</p>
$$C = (p_5 + p_4 - 2p_3) + (2p_3 - p_2 - p_1) - 6.$$
<p>Za fiksni položaj $p_3$ slova <code>b</code> lijeva i desna strana su neovisne. Slijeva želimo što veći $p_2 + p_1$: uzmemo <code>p</code> najbliži slijeva slovu <code>b</code>, a zatim <code>s</code> najbliži slijeva tom <code>p</code>. To je optimalno jer je najbliži <code>p</code> ujedno najveći mogući $p_2$, a svaki <code>s</code> koji je lijevo od nekog drugog (lijevijeg) <code>p</code> također je lijevo i od najbližeg <code>p</code>, pa veći $p_2$ nikad ne smanjuje najbolji $p_1$. Zdesna je simetrično: najbliži <code>s</code> desno od <code>b</code>, pa najbliži <code>u</code> desno od njega. „Najbliže slovo slijeva/zdesna” za svaki položaj izračunamo jednim prolazom, pa je i ovaj pristup $O(n)$. Dinamika je kraća i teže ju je pogriješiti, zato je ona u kodu.</p>
<h3>5. Rubni slučajevi</h3>
<ul>
<li>Ako se <code>spbsu</code> već pojavljuje kao uzastopni komad, odgovor je $0$.</li>
<li>Slovo <code>s</code> pojavljuje se u riječi dvaput. Dinamika to rješava sama: isto slovo <code>s</code> u nizu može biti kandidat i za prvo i za četvrto slovo riječi, ali u različitim stanjima $k$.</li>
<li>Najveći odgovor je oko $2n$ (npr. <code>sp</code> na početku, <code>b</code> u sredini, <code>su</code> na kraju, cijena $2(n-5)$), dakle najviše oko $2\cdot 10^5$ – stane u 32-bitni tip, a u kodu radi jednostavnosti koristimo <code>long long</code>.</li>
<li>Slova izvan <code>s</code>, <code>p</code>, <code>b</code>, <code>u</code> nikad se ne odabiru i samo plaćaju cijenu razmaka u kojem su se našla.</li>
</ul>
<h3>6. Složenost</h3>
<p>Za svako od $n$ slova obradimo $6$ stanja: vrijeme $O(n)$, dodatna memorija $O(1)$ (uz sam niz).</p>
''',
    'verified': r'''uzorci 2/2; 300 slučajnih malih testova ($n \le 13$) protiv brute forcea koji za svaki podniz „<code>spbsu</code>” BFS-om po stvarnim zamjenama susjednih slova traži najmanji broj poteza (bez formule za cijenu); 3 velika testa s $n = 10^5$ (svaki ispod $0.01$ s uz ograničenje $2$ s).''',
}
