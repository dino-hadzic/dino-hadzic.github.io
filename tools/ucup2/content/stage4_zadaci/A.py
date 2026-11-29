# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 4: Taipei, zadatak A (Abstract)."""

PROBLEM = {
    'letter': 'A',
    'title': 'Abstract',
    'title_hr': 'Apstraktno',
    'slug': 'A_abstract',
    'tl': '2 s',
    'ml': '256 MiB',
    'statement': r'''
<p>Zadan je DAG (usmjereni aciklički graf) s $n$ čvorova i $m$ bridova. Graf ima točno jedan čvor $x$ iz kojeg ne izlazi nijedan brid. U $i$-tom čvoru zapisana je cjelobrojna vrijednost $a_i$.</p>
<p>Svake sekunde događa se sljedeće:</p>
<ul>
<li>Za svaki čvor $i$ postavi se $b_i = a_i$.</li>
<li>Za svaki čvor $i$ postavi se $a_i = 0$.</li>
<li>Za svaki čvor $i$ i svaki čvor $j$ takav da postoji brid od $i$ do $j$, vrijednost $b_i$ pribroji se vrijednosti $a_j$.</li>
<li>Vrijednost $\left\lfloor \frac{b_x}{2} \right\rfloor$ pribroji se vrijednosti $a_x$.</li>
</ul>
<p>Odredi prvi trenutak u kojem su sve vrijednosti $a_i$ jednake $0$. Budući da odgovor može biti vrlo velik, ispiši ga modulo $998\,244\,353$.</p>
<h3>Ulaz</h3>
<p>U prvom su retku dva cijela broja $n$ i $m$ ($1 \le n \le 10^4$; $1 \le m \le 10^5$): broj čvorova i broj bridova grafa.</p>
<p>U drugom je retku $n$ cijelih brojeva $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 10^9$): vrijednosti u čvorovima.</p>
<p>U svakom od sljedećih $m$ redaka nalaze se dva cijela broja $u$ i $v$ ($1 \le u, v \le n$) koji označavaju usmjereni brid od $u$ do $v$.</p>
<p>Zajamčeno je da je graf DAG bez višestrukih bridova te da postoji točno jedan čvor iz kojeg ne izlazi nijedan brid.</p>
<h3>Izlaz</h3>
<p>Ispiši jedan redak s jednim cijelim brojem: prvi trenutak u kojem su sve vrijednosti $a_i$ jednake $0$, modulo $998\,244\,353$.</p>
<h3>Primjeri</h3>
<p>Ulaz 1:</p>
<pre>3 2
1 1 1
1 2
2 3</pre>
<p>Izlaz 1:</p>
<pre>3</pre>
<p>Ulaz 2:</p>
<pre>6 8
1 1 4 5 1 4
1 4
1 5
2 3
2 5
3 4
4 5
4 6
5 6</pre>
<p>Izlaz 2:</p>
<pre>8</pre>
<p>Ulaz 3:</p>
<pre>5 6
7 2 3 6 6
1 2
1 4
2 3
3 4
3 5
4 5</pre>
<p>Izlaz 3:</p>
<pre>9</pre>
<h3>Napomena</h3>
<p>Bok, meni ovo izgleda kao notorna slučajnost. (Codeforces 1704E)</p>
''',
    'hints': [
        r'''
<p>Simulirati proces sekundu po sekundu je preskupo, a stanje (svih $n$ vrijednosti) previše je složeno da bi se pratilo izravno. Možeš li cijelo stanje sažeti u <em>jedan</em> broj $S$ koji se svake sekunde mijenja po jednostavnom pravilu i koji je $0$ točno onda kad su sve vrijednosti $0$?</p>
''',
        r'''
<p>Pokušaj s težinskim zbrojem $S = \sum a_i c_i$. Krenimo od ponora: ondje se vrijednost svake sekunde prepolovi, pa neka je $c_x = 1$. Kakav mora biti $c_i$ čvora koji svoju vrijednost u jednoj sekundi kopira u sve izlazne susjede, ako želimo da se i njegov doprinos zbroju točno prepolovi?</p>
''',
        r'''
<p>Uz $c_i = 2\sum_{(i,j)\in E} c_j$ svaki je $c_i$ osim $c_x$ paran, pa nakon jedne sekunde vrijedi točno $S' = \lfloor S/2 \rfloor$. Koliko puta treba prepoloviti (s odbacivanjem ostatka) broj $S$ da postane $0$? Koliko su veliki brojevi $c_i$ i $S$?</p>
''',
    ],
    'tips': [
        r'''<strong>Potencijal umjesto simulacije.</strong> Kad je proces linearan („vrijednost se kopira duž bridova”) i pita se <em>kada</em> završava, traži težine $c_i$ takve da se $S=\sum a_i c_i$ mijenja po pravilu koje ovisi samo o $S$. Težine se dobiju tako da napišeš što se u jednom koraku događa s doprinosom jednog čvora i zahtijevaš željeno pravilo – to daje rekurziju po grafu.''',
        r'''<strong>Zaokruživanje i parnost.</strong> Ako se $\lfloor\cdot/2\rfloor$ pojavljuje samo na jednom mjestu, potrudi se da svi ostali pribrojnici budu parni: tada vrijedi $\lfloor (2A + b)/2 \rfloor = A + \lfloor b/2 \rfloor$ i „lokalno” zaokruživanje postaje „globalno”.''',
        r'''<strong>„Ispiši modulo” ne znači da smiješ računati modulo.</strong> Ovdje nam treba <em>veličina</em> (broj bitova) broja $S$, a ona se iz ostatka modulo prosti broj ne može pročitati. Procijeni koliko bitova broj stvarno ima ($O(n)$) i koristi velike brojeve; polje od $64$-bitnih riječi sa zbrajanjem i pomakom dovoljno je i vrlo brzo.''',
        r'''U DAG-u se veličine tipa „zbroj po svim putovima do ponora” računaju dinamikom u obrnutom topološkom poretku; poredak nađi Kahnovim algoritmom (redom čvorova ulaznog stupnja $0$) umjesto rekurzivnim DFS-om, da dubina rekurzije ne ovisi o $n$.''',
    ],
    'solution': r'''
<p>Neka je $c_i = \sum_{(i,j)\in E} 2c_j$ ako čvor $i$ ima barem jedan izlazni brid, a inače (za ponor $x$) $c_i = 1$.</p>
<p>Neka je $S = \sum a_i c_i$.</p>
<p>Opažamo da nakon svake sekunde $S$ postaje $\left\lfloor \frac{S}{2} \right\rfloor$, a proces staje kad je $S = 0$.</p>
<p>Zato je odgovor $1 + \lfloor \log_2 S \rfloor$ (odnosno $0$ ako je već na početku $S = 0$).</p>
<p>Broj $S$ može imati $O(n)$ bitova, pa je potrebno implementirati velike cijele brojeve.</p>
<p>Ukupna složenost je $O\!\left(\frac{nm + n^2}{k}\right)$, gdje $k$ ovisi o implementaciji velikih brojeva (npr. $k = 64$ ako se broj čuva u $64$-bitnim riječima).</p>
''',
    'detailed': r'''
<h3>1. Što se u procesu zapravo događa</h3>
<p>Graf je <em>DAG</em> – usmjereni graf bez ciklusa. Čvor iz kojeg ne izlazi nijedan brid zovemo <em>ponor</em>; ovdje je on jedinstven i označen s $x$. U jednoj sekundi svaki čvor $i \ne x$ svoju vrijednost „pošalje” u <strong>svaki</strong> izlazni susjed (vrijednost se ne dijeli nego kopira, pa se ukupna količina može i povećati), a sam ostane prazan dok mu nešto ne stigne od prethodnika. Ponor nema kamo slati: on zadrži polovicu svoje vrijednosti zaokruženu nadolje i pribroji ono što mu je stiglo.</p>
<p>Ako s $a$ označimo stanje prije, a s $a'$ stanje poslije jedne sekunde, vrijedi</p>
$$a'_j = \sum_{(i,j)\in E} a_i \quad (j \ne x),$$
$$a'_x = \left\lfloor \frac{a_x}{2} \right\rfloor + \sum_{(i,x)\in E} a_i.$$
<p>Tražimo najmanji $t \ge 0$ takav da su nakon $t$ sekundi sve vrijednosti $0$ (ako su sve $a_i = 0$ već na početku, odgovor je $0$).</p>
<p><strong>Zašto ne simulacija?</strong> Vrijednosti se umnažaju duž putova: u grafu u kojem svaki čvor ima bridove prema nekoliko sljedećih, do ponora stižu brojevi s tisućama bitova, a broj sekundi je reda veličine $n$. Simulacija bi stoga radila $O(n)$ koraka, svaki s $m$ zbrajanja brojeva od $O(n)$ bitova – previše. Treba nam nešto što se izračuna jednim prolazom kroz graf.</p>
<h3>2. Ideja: jedan broj koji opisuje cijelo stanje</h3>
<p>Tražimo <em>potencijal</em>: funkciju stanja $S = \sum_{i} a_i c_i$ s fiksnim težinama $c_i$, takvu da se $S$ svake sekunde mijenja po pravilu koje ovisi samo o $S$. Težine pogađamo tako da pratimo sudbinu jedne jedinice vrijednosti.</p>
<ul>
<li>U ponoru se vrijednost svake sekunde (otprilike) prepolovi. Stavimo $c_x = 1$; doprinos ponora je tada $a_x$ i on se prepolovi.</li>
<li>Jedinica u čvoru $i \ne x$ sada doprinosi $c_i$. Nakon jedne sekunde ona se nalazi u svakom izlaznom susjedu $j$, pa doprinosi $\sum_{(i,j)\in E} c_j$. Želimo da se i taj doprinos prepolovio, tj. $\sum_{(i,j)\in E} c_j = c_i/2$.</li>
</ul>
<p>Odatle definicija:</p>
$$c_x = 1, \qquad c_i = 2\sum_{(i,j)\in E} c_j \quad (i \ne x).$$
<p>Definicija je dobra jer je graf acikličan: $c_i$ ovisi samo o čvorovima do kojih se iz $i$ može doći, pa vrijednosti računamo od ponora unatrag. Ekvivalentno, $c_i$ je zbroj brojeva $2^{\text{duljina}}$ po svim putovima od $i$ do $x$.</p>
<p><strong>Dva svojstva težina.</strong></p>
<ul>
<li><em>Sve su težine pozitivne.</em> Iz svakog čvora $i \ne x$ izlazi barem jedan brid (jer je $x$ jedini ponor). Hodamo li iz $i$ po izlaznim bridovima, ne možemo se vrtjeti u krug (nema ciklusa), pa nakon najviše $n-1$ koraka stanemo u čvoru bez izlaznih bridova, a to je $x$. Dakle od svakog čvora postoji put do $x$, pa je $c_i \ge 2^{\text{duljina puta}} \ge 1$.</li>
<li><em>Za $i \ne x$ težina $c_i$ je paran broj</em> (dvostruki zbroj cijelih brojeva), dok je $c_x = 1$ neparan.</li>
</ul>
<h3>3. Ključna tvrdnja: $S' = \lfloor S/2 \rfloor$</h3>
<p>Neka je $S = \sum_i a_i c_i$ potencijal prije, a $S' = \sum_j a'_j c_j$ poslije jedne sekunde. Uvrstimo formule za $a'$ i zamijenimo poredak zbrajanja (svaki brid $(i,j)$ doprinosi $a_i c_j$):</p>
$$S' = \sum_{(i,j)\in E} a_i c_j + \left\lfloor \frac{a_x}{2} \right\rfloor c_x.$$
<p>Grupirajmo bridove po početnom čvoru $i$ (ponor nema izlaznih bridova pa se ne pojavljuje):</p>
$$\sum_{(i,j)\in E} a_i c_j = \sum_{i \ne x} a_i \sum_{(i,j)\in E} c_j = \sum_{i\ne x} a_i \cdot \frac{c_i}{2}.$$
<p>Označimo $A = \sum_{i \ne x} a_i \cdot \frac{c_i}{2}$. To je <strong>cijeli</strong> broj jer je svaki $c_i$ ($i \ne x$) paran. Tada je</p>
$$S = 2A + a_x, \qquad S' = A + \left\lfloor \frac{a_x}{2} \right\rfloor.$$
<p>Za cijele brojeve $A$ i $a_x$ vrijedi $\left\lfloor \frac{2A + a_x}{2} \right\rfloor = A + \left\lfloor \frac{a_x}{2} \right\rfloor$ (cijeli broj $A$ smije se izvući iz zaokruživanja nadolje). Prema tome</p>
$$S' = \left\lfloor \frac{S}{2} \right\rfloor.$$
<p>Upravo je zato važna parnost težina: zaokruživanje se u procesu događa samo u ponoru, a zahvaljujući parnosti ostalih pribrojnika ono je isto što i zaokruživanje cijelog zbroja.</p>
<h3>4. Od potencijala do odgovora</h3>
<p><strong>$S = 0$ ako i samo ako su sve vrijednosti $0$.</strong> Vrijednosti $a_i$ su uvijek nenegativne (početne jesu, a proces samo zbraja i polovi), a težine $c_i$ su pozitivne. Zbroj nenegativnih pribrojnika $a_i c_i$ je $0$ točno kad je svaki pribrojnik $0$, tj. kad je svaki $a_i = 0$.</p>
<p>Dakle tražimo prvi trenutak $t$ u kojem je potencijal $0$. Ako je $S_0$ početni potencijal, nakon $t$ sekundi on iznosi</p>
$$S_t = \left\lfloor \frac{S_0}{2^t} \right\rfloor,$$
<p>jer je uzastopno dijeljenje s $2$ uz odbacivanje ostatka isto što i brisanje zadnjih $t$ binarnih znamenaka. $S_t = 0$ vrijedi točno kad je $2^t \gt S_0$. Ako $S_0 \gt 0$ ima $L$ binarnih znamenaka, tj. $2^{L-1} \le S_0 \lt 2^L$, najmanji takav $t$ je $L = 1 + \lfloor \log_2 S_0 \rfloor$. Ako je $S_0 = 0$, odgovor je $0$.</p>
<p><em>Provjera na prvom primjeru:</em> lanac $1 \to 2 \to 3$, sve vrijednosti $1$. Težine su $c_3 = 1$, $c_2 = 2$, $c_1 = 4$, pa je $S = 7 = 111_2$ i odgovor je $3$. Zaista: $(1,1,1) \to (0,1,1) \to (0,0,1) \to (0,0,0)$.</p>
<h3>5. Koliko su brojevi veliki</h3>
<p>Poredajmo čvorove <em>topološki</em> (tako da svaki brid ide od ranijeg prema kasnijem čvoru); ponor je zadnji. Neka je $p(i)$ udaljenost čvora od kraja tog poretka ($p(x) = 0$). Tvrdimo $c_i \le 3^{p(i)}$. Za ponor vrijedi. Inače svi izlazni susjedi imaju manji $p$ i međusobno su različiti (nema višestrukih bridova), pa je</p>
$$c_i \le 2\sum_{q=0}^{p(i)-1} 3^q = 3^{p(i)} - 1.$$
<p>Dakle $c_i \le 3^{n-1}$ i</p>
$$S \le 10^9 \sum_{q=0}^{n-1} 3^q \lt 10^9 \cdot 3^n \lt 2^{1{,}585\,n + 30}.$$
<p>Granica se gotovo dostiže na potpunom DAG-u (bridovi između svih parova), pa $S$ doista može imati oko $16\,000$ bitova – ne stane ni u jedan ugrađeni tip. S druge strane, odgovor je broj bitova od $S$, dakle najviše oko $1{,}6\cdot 10^4 + 30$, što je daleko manje od $998\,244\,353$: „modulo” iz teksta zadatka nikad ne promijeni odgovor. Važno je uočiti da se $S$ <strong>ne smije</strong> računati modulo prosti broj – iz ostatka se ne može pročitati broj bitova.</p>
<h3>6. Implementacija</h3>
<ol>
<li><strong>Topološki poredak</strong> nalazimo Kahnovim algoritmom: u red stavimo sve čvorove ulaznog stupnja $0$; kad čvor izvadimo, „obrišemo” njegove izlazne bridove i u red dodamo susjede čiji je ulazni stupanj pao na $0$. Nema rekurzije, složenost $O(n + m)$.</li>
<li><strong>Veliki brojevi.</strong> Svaki $c_i$ čuvamo kao niz od $W = \lfloor (2n + 64)/64 \rfloor + 1$ riječi tipa <code>unsigned long long</code> (najmanje značajna riječ prva); $2n + 64$ bita je prema točki 5 sigurno dovoljno. Trebaju nam samo tri operacije:
<ul>
<li>zbrajanje $c_i \mathrel{+}= c_j$ riječ po riječ uz prijenos;</li>
<li>množenje s $2$ kao pomak ulijevo za jedan bit;</li>
<li>$S \mathrel{+}= a_i \cdot c_i$, gdje je $a_i \lt 2^{30}$ mali broj: svaku riječ pomnožimo u <code>unsigned __int128</code>, pribrojimo riječ od $S$ i prijenos; donjih $64$ bita ostaje, gornjih $64$ je novi prijenos.</li>
</ul></li>
<li>Čvorove obrađujemo <strong>obrnutim topološkim poretkom</strong>, tako da su pri računanju $c_i$ svi $c_j$ izlaznih susjeda već poznati. Za ponor $c_x = 1$, inače zbrojimo $c_j$ po izlaznim bridovima i rezultat udvostručimo.</li>
<li>Na kraju nađemo najznačajniju riječ od $S$ različitu od nule, na indeksu $w$; odgovor je $64w$ plus broj bitova te riječi ($64$ minus broj vodećih nula). Ako su sve riječi $0$, odgovor je $0$.</li>
</ol>
<h3>7. Rubni slučajevi</h3>
<ul>
<li>Sve $a_i = 0$: $S = 0$, odgovor $0$ (formula $1 + \lfloor\log_2 S\rfloor$ ovdje nije definirana, pa se slučaj obrađuje posebno).</li>
<li>Vrijednost samo u ponoru, npr. $a_x = 1$: $S = 1$, odgovor $1$ (jedna sekunda da $\lfloor 1/2 \rfloor$ postane $0$).</li>
<li>Čvorovi s $a_i = 0$ i dalje trebaju svoj $c_i$, jer ga koriste njihovi prethodnici.</li>
<li>Budući da je $m \ge 1$, graf ima barem dva čvora; ponor je čvor s praznom listom izlaznih bridova i ne treba ga posebno tražiti.</li>
</ul>
<h3>8. Složenost</h3>
<p>Svaki brid uzrokuje jedno zbrajanje brojeva od $W = O(n/64)$ riječi, a svaki čvor jedan pomak i jedno množenje malim brojem. Ukupno</p>
$$O\!\left(\frac{(n + m)\,n}{64}\right)$$
<p>operacija nad riječima, što je za $n = 10^4$, $m = 10^5$ oko $3{,}5 \cdot 10^7$ – nekoliko stotinki sekunde. Memorija je $n \cdot W$ riječi, oko $25$ MiB.</p>
''',
    'verified': r'''uzorci 3/3; 300 slučajnih malih testova ($n \le 9$, slučajni DAG s jednim ponorom, $a_i$ od $0$ do $10^9$, uključujući sve nule) protiv brute forcea koji doslovno simulira proces; 3 velika testa ($n = 10^4$, $m = 10^5$: lanac s bridovima prema $10$ sljedećih čvorova, potpuni DAG na $440$ čvorova s lancem, slučajni lokalni bridovi; odgovori do $15\,878$) – najviše $0{,}06$ s uz ograničenje $2$ s, a rezultati se podudaraju s neovisnim računom u Pythonu.''',
}
