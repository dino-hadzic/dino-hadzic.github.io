# -*- coding: utf-8 -*-
"""2nd Universal Cup, Stage 2: SPb – zadatak E."""

PROBLEM = {
    'letter': 'E',
    'title': "Fischer's Chess Guessing Game",
    'title_hr': 'Pogađanje položaja u Fischerovu šahu',
    'slug': 'E_fischers_chess_guessing_game',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p><em>Ovo je interaktivni zadatak.</em></p>
<p>Fischerov šah je igra u kojoj se početni položaj nasumično bira među $960$ položaja. Početni položaj zadovoljava sljedeće uvjete:</p>
<ul>
<li>Bijele figure su izmiješane (kralj, dama, dva topa, dva lovca i dva skakača postavljeni su na prvi red).</li>
<li>Crne figure postavljene su na osmi red istim redoslijedom kao bijele.</li>
<li>Kralj se nalazi između dvaju topova (između kralja i topova smiju biti druge figure). To je potrebno zbog pravila rokade.</li>
<li>Bijeli lovci nalaze se na poljima različitih boja. Drugim riječima, jedan je lovac na polju parnog stupca, a drugi na polju neparnog stupca.</li>
</ul>
<p>Jill je odabrala jedan od početnih položaja. Jackov je zadatak pogoditi ga. Jack na šahovsku ploču postavi bilo koji dopušteni početni položaj, a Jill mu kaže koliko je bijelih figura postavio ispravno. Tvoj je zadatak pomoći Jacku da pogodi položaj tako da postavi najviše šest položaja.</p>
<h3>Protokol interakcije</h3>
<p>Interakcija se sastoji od najviše $100$ igara. Na početku svake igre trebaš s ulaza pročitati redak koji sadrži riječ „<code>GAME</code>” i cijeli broj $n$, redni broj igre (igre se broje od $1$).</p>
<p>Kad pokušavaš pogoditi položaj, ispiši niz od $8$ znakova koji opisuje raspored bijelih figura. Kralj se označava znakom „<code>K</code>”, dama znakom „<code>Q</code>”, top znakom „<code>R</code>”, lovac znakom „<code>B</code>”, a skakač znakom „<code>N</code>”. Kao odgovor pročitaj s ulaza redak koji sadrži cijeli broj od $0$ do $8$: broj ispravno postavljenih bijelih figura. Igra završava kad pročitaš broj $8$ (sve su figure postavljene ispravno) ili kad je prekoračen dopušteni broj pokušaja (u tom će slučaju ishod biti „Wrong Answer” ako rješenje odmah završi, a ako rješenje pokuša čitati još ulaza, ishod može biti bilo koji osim OK).</p>
<p>Na kraju interakcije pročitaj s ulaza redak koji sadrži riječ „<code>END</code>”.</p>
<p>Nakon ispisa svakog položaja ne zaboravi ispisati znak novog retka i isprazniti (<em>flush</em>) odgovarajući izlazni međuspremnik, inače će ishod biti „Idleness Limit Exceeded”. Međuspremnik se prazni, primjerice, pozivom <code>fflush (stdout)</code> u jeziku C ili C++, <code>System.out.flush ()</code> u Javi, <code>flush (output)</code> u Pascalu ili <code>sys.stdout.flush ()</code> u Pythonu.</p>
<p>U svakoj je igri permutacija (skriveni položaj) određena unaprijed i ne mijenja se.</p>
<h3>Primjer</h3>
<p>Standardni ulaz (odgovori suca):</p>
<pre>GAME 1
4
3
5
8
END</pre>
<p>Standardni izlaz (pokušaji rješenja):</p>
<pre>RQKBBNRN
RQKNBRNB
RKRNBBQN
RKRBBQNN</pre>
<p>Redoslijed razgovora: sudac ispiše <code>GAME 1</code>; rješenje postavi <code>RQKBBNRN</code> i dobije odgovor $4$; postavi <code>RQKNBRNB</code> i dobije $3$; postavi <code>RKRNBBQN</code> i dobije $5$; postavi <code>RKRBBQNN</code> i dobije $8$, čime je igra gotova; na kraju sudac ispiše <code>END</code>.</p>
''',
    'hints': [
        r'''
<p>Dopuštenih položaja ima samo $960$. Nakon nekoliko odgovora promatraj skup svih položaja koji su još mogući, tj. koji bi na svaki dosadašnji pokušaj dali upravo onaj odgovor koji si dobio. Što jedan pokušaj napravi s tim skupom?</p>
''',
        r'''
<p>Pokušaj $g$ dijeli moguće položaje u „pretince” prema odgovoru koji bi Jill dala da je skriveni položaj baš taj. Nakon odgovora ostaje ti točno jedan pretinac, a koji – to ne biraš ti. Kakav pokušaj želiš ako se pripremaš za najgori slučaj?</p>
''',
        r'''
<p>Isprobaj <em>svih</em> $960$ položaja kao pokušaj (i one koji više nisu mogući!) i uzmi onaj kojemu je najveći pretinac najmanji. Je li to dovoljno za $6$ pokušaja ne treba dokazivati na papiru: strategija je deterministička, pa je na svojem računalu odigraj protiv svih $960$ skrivenih položaja.</p>
''',
    ],
    'tips': [
        r'''Kad je prostor mogućih odgovora malen (ovdje $960$), u igrama pogađanja (Mastermind, Wordle, „bikovi i krave”) održavaj skup kandidata suglasnih s dosadašnjim odgovorima i biraj upit koji ga najbolje dijeli; pohlepno „minimiziraj najveći pretinac” gotovo je uvijek prvo što vrijedi isprobati.''',
        r'''Upit ne mora biti jedan od preostalih kandidata: položaj za koji znaš da nije rješenje često bolje razdvaja kandidate. Kandidatu daj prednost tek kad je izjednačeno – to ujedno jamči da se skup kandidata u svakom koraku strogo smanji.''',
        r'''Heuristiku ne moraš dokazivati ako je možeš iscrpno provjeriti: uz determinističku strategiju i neprilagodljivog suca dovoljno je lokalno odigrati igru za svaki mogući skriveni odgovor i pogledati najveći broj upita.''',
        r'''Brojanje daje brzu donju ogradu: ako upit ima najviše $r$ različitih odgovora, $t$ upita razlikuje najviše oko $r^t$ mogućnosti. Ako je ograničenje iz zadatka tik iznad te ograde, treba (gotovo) optimalna strategija; ako je daleko iznad, i gruba pohlepna strategija ima izgleda.''',
    ],
    'solution': r'''
<p>Koristimo pohlepni algoritam. Neka je trenutno stanje skup položaja koji još mogu biti točan odgovor.</p>
<p>Pretpostavimo da smo kao pokušaj postavili položaj $g$. Rasporedimo položaje iz trenutnog stanja u $9$ pretinaca: položaj $h$ ide u pretinac s brojem jednakim odgovoru koji bi Jill dala da je točan odgovor upravo $h$.</p>
<p>Pohlepni korak: prođemo po svim mogućim položajima $g$ i odaberemo onaj koji minimizira veličinu najpunijeg pretinca. Nakon Jillina odgovora novo stanje je odgovarajući pretinac.</p>
<p>Iscrpna pretraga pokazuje da $5$ poteza nije dovoljno, a opisana pohlepna strategija svaki položaj pogodi u najviše $6$ pokušaja.</p>
''',
    'detailed': r'''
<h3>1. Što točno igramo</h3>
<p>Položaj je niz od $8$ znakova s točno jednim <code>K</code>, jednim <code>Q</code>, dva <code>R</code>, dva <code>B</code> i dva <code>N</code>, u kojem je kralj između topova, a lovci su na mjestima različite parnosti. Za dva položaja $g$ i $h$ neka je $f(g, h)$ broj mjesta $i$ na kojima je $g_i = h_i$. Ako je skriveni položaj $h$, a mi postavimo $g$, Jill odgovara upravo $f(g, h)$. Očito je $f(g, h) = f(h, g)$ i $f(g, h) = 8$ točno kad je $g = h$.</p>
<p><strong>Zašto položaja ima $960$.</strong> Lovci: jedno od $4$ parna i jedno od $4$ neparna mjesta, $4 \cdot 4 = 16$ načina. Dama: bilo koje od preostalih $6$ mjesta. Skakači: dva od preostalih $5$ mjesta, $\binom{5}{2} = 10$ načina. Ostaju tri mjesta za dva topa i kralja, a uvjet „kralj između topova” ostavlja jedini raspored top–kralj–top. Ukupno $16 \cdot 6 \cdot 10 = 960$. Toliko je malo da sve položaje možemo držati u memoriji i za svaki par unaprijed izračunati $f$.</p>
<p><strong>Odgovor $7$ nije moguć.</strong> Ako se $g$ i $h$ slažu na $7$ mjesta, tada na osmom mjestu u oba niza mora stajati ista figura, jer oba niza sadrže isti skup figura. Zato su mogući odgovori samo $0, 1, \ldots, 6$ i $8$.</p>
<h3>2. Skup kandidata</h3>
<p>Sudac je položaj odabrao unaprijed i ne mijenja ga (nije prilagodljiv). Zato u svakom trenutku ima smisla skup <em>kandidata</em> $S$: svi položaji $h$ koji su suglasni sa svim dosadašnjim odgovorima, tj. za svaki dosadašnji pokušaj $g_j$ s odgovorom $a_j$ vrijedi $f(g_j, h) = a_j$. Skriveni položaj je sigurno u $S$, a o njemu ne znamo ništa više od toga. Na početku je $S$ skup svih $960$ položaja.</p>
<p>Postavimo li pokušaj $g$, skup $S$ se raspada u pretince</p>
$$S_a(g) = \{\, h \in S : f(g, h) = a \,\}, \qquad a = 0, 1, \ldots, 8.$$
<p>Nakon odgovora $a$ novi skup kandidata je točno $S_a(g)$: iz $S$ izbacujemo sve položaje koji bi dali drugačiji odgovor. Jedan pokušaj dakle <em>ne biramo</em> prema tome što bi mogao pogoditi, nego prema tome kako dijeli $S$.</p>
<h3>3. Pohlepni izbor pokušaja</h3>
<p>Ne znamo koji će pretinac ostati, pa se pripremamo za najgori: želimo da i najveći pretinac bude što manji. Za svaki od $960$ položaja $g$ izračunamo</p>
$$m(g) = \max_{0 \le a \le 8} |S_a(g)|$$
<p>i postavimo $g$ s najmanjim $m(g)$. To je pohlepni (engl. <em>greedy</em>) algoritam: u svakom koraku biramo ono što je trenutačno najbolje, bez gledanja više koraka unaprijed. Poznat je i kao Knuthova „minimaks” strategija za igru Mastermind.</p>
<p>Dvije su pojedinosti važne.</p>
<ul>
<li><strong>Pokušaj ne mora biti kandidat.</strong> Kao $g$ isprobavamo svih $960$ položaja, i one koji više nisu u $S$. Takav pokušaj sigurno neće dobiti odgovor $8$, ali može bolje razdvojiti kandidate. U primjeru iz teksta zadatka treći pokušaj <code>RKRNBBQN</code> nije kandidat: nakon prva dva odgovora preostaje $20$ kandidata, najbolji kandidat ima najveći pretinac $6$, a taj položaj $4$.</li>
<li><strong>Izjednačenja.</strong> Među pokušajima s istim $m(g)$ prednost dajemo kandidatu (jer on može i pogoditi), a zatim onome koji je raniji u nekom čvrstom poretku položaja. U kodu je poredak leksikografski uz abecedu <code>K</code>, <code>R</code>, <code>B</code>, <code>Q</code>, <code>N</code>; uz taj izbor strategija na službenom primjeru postavlja upravo položaje iz teksta zadatka, ali bitno je samo da je pravilo čvrsto (determinističko).</li>
</ul>
<p><strong>Tvrdnja 1 (strategija uvijek završi).</strong> Ako je $|S| \ge 2$, nakon pohlepnog pokušaja novi skup kandidata je strogo manji od $S$. Ako je $|S| = 1$, pohlepni pokušaj je baš taj jedini kandidat.</p>
<p><em>Dokaz.</em> Uzmimo bilo koji kandidat $c \in S$ kao pokušaj. U pretincu $S_8(c)$ je samo $c$, a svi ostali kandidati su u pretincima $0, \ldots, 6$, pa je $m(c) \le \max(1, |S| - 1)$. Za $|S| \ge 2$ to je najviše $|S| - 1$, pa i odabrani pokušaj (koji ima najmanji $m$) ima $m(g) \le |S| - 1$: koji god odgovor stigao, kandidata je manje. Za $|S| = 1$ svaki položaj ima $m(g) = 1$, pa odlučuje pravilo o izjednačenjima, koje bira kandidata – a to je skriveni položaj. $\square$</p>
<p>Bez prednosti kandidatu program bi kod $|S| = 1$ mogao zauvijek postavljati isti „prvi po redu” položaj koji nije rješenje; to je najčešća pogreška u implementaciji.</p>
<h3>4. Zašto je $6$ pokušaja dovoljno</h3>
<p>Tvrdnja 1 jamči samo da igra završi, ne i da završi u šest pokušaja. Pohlepni izbor je heuristika i ne postoji kratak „papirnati” dokaz da je dovoljno dobar. Dokaz je računalni, ali potpun:</p>
<p><strong>Tvrdnja 2.</strong> Opisana strategija svaki od $960$ položaja pogodi u najviše $6$ pokušaja.</p>
<p><em>Dokaz.</em> Strategija je deterministička: sljedeći pokušaj ovisi samo o dosadašnjim pokušajima i odgovorima. Skriveni položaj je čvrst, pa je za svaki skriveni položaj $h$ cijeli tijek igre jednoznačno određen. Dovoljno je zato igru odigrati $960$ puta, po jednom za svaki $h$, i pogledati najveći broj pokušaja. Ta provjera (napravljena lokalno, vidi dolje) daje najviše $6$. $\square$</p>
<p>Brojevi iz te provjere pokazuju i koliko brzo skup kandidata pada. Prvi pokušaj je <code>RQKBBNRN</code>; pretinci za odgovore $0, 1, \ldots, 6$ imaju redom $139, 261, 261, 173, 87, 26, 12$ položaja, a pretinac $8$ jedan. Najveći mogući broj kandidata prije $1., 2., \ldots, 6.$ pokušaja je</p>
$$960 \;\to\; 261 \;\to\; 66 \;\to\; 14 \;\to\; 3 \;\to\; 1.$$
<p>Prije šestog pokušaja uvijek preostaje točno jedan kandidat, pa šesti pokušaj sigurno pogađa. Broj skrivenih položaja pogođenih u $1, 2, \ldots, 6$ pokušaja je redom $1, 2, 26, 178, 550, 203$.</p>
<p><strong>Može li s manje?</strong> Brojanje daje grubu ogradu. Neka je $N(t)$ najveći broj kandidata koji se uopće može razriješiti s $t$ pokušaja. S jednim pokušajem moramo pogoditi, pa je $N(1) = 1$. Inače odgovor $8$ pokriva najviše jednog kandidata, a svaki od preostalih $7$ mogućih odgovora ($0$ do $6$) ostavlja pretinac koji treba razriješiti s $t - 1$ pokušaja:</p>
$$N(t) \le 1 + 7 \cdot N(t - 1).$$
<p>Odatle $N(2) \le 8$, $N(3) \le 57$, $N(4) \le 400$, $N(5) \le 2801$. Četiri pokušaja sigurno nisu dovoljna ($400 \lt 960$), a za pet brojanje ne govori ništa ($2801 \ge 960$). Autori zadatka navode da su iscrpnom pretragom provjerili da ni pet pokušaja nije dovoljno; ograničenje $6$ iz zadatka je dakle najbolje moguće, a pohlepna strategija ga postiže.</p>
<h3>5. Primjer iz zadatka</h3>
<p>Skriveni položaj je <code>RKRBBQNN</code>.</p>
<ol>
<li>$|S| = 960$. Pokušaj <code>RQKBBNRN</code>, odgovor $4$ (slažu se mjesta $1, 4, 5, 8$). Ostaje pretinac od $87$ kandidata.</li>
<li>Pokušaj <code>RQKNBRNB</code> ima najveći pretinac $21$; odgovor $3$. Ostaje $20$ kandidata.</li>
<li>Pokušaj <code>RKRNBBQN</code> (nije kandidat) ima najveći pretinac $4$; odgovor $5$. Ostaju $3$ kandidata.</li>
<li>Svaki od triju kandidata (<code>RKRBBQNN</code>, <code>RKNBBRQN</code>, <code>RNKRBBQN</code>) razdvaja ostala dva, pa svi imaju $m = 1$; među njima je <code>RKRBBQNN</code> prvi u poretku. Odgovor $8$ – pogođeno u četiri pokušaja (da nije pogodio, peti bi pokušaj već znao jedinog preostalog kandidata).</li>
</ol>
<h3>6. Implementacija</h3>
<ul>
<li>Na početku generiramo svih $960$ položaja (prolazom kroz sve razmještaje niza <code>BBKNNQRR</code> i provjerom dvaju uvjeta) i tablicu $f(i, j)$ za sve parove: $960^2 \cdot 8 \approx 7{,}4 \cdot 10^6$ usporedbi znakova.</li>
<li>Izbor pokušaja za skup $S$: za svaki $g$ prebrojimo pretince jednim prolazom kroz $S$, ukupno $960 \cdot |S|$ čitanja tablice.</li>
<li>Prvi pokušaj ne ovisi o igri, pa ga računamo jednom prije prve igre.</li>
<li>Nakon odgovora $a \ne 8$ zadržimo samo kandidate s $f(g, h) = a$.</li>
</ul>
<p><strong>Protokol.</strong> Čitamo riječ: ako je <code>END</code>, završavamo; inače je to <code>GAME</code> i slijedi broj igre. Nakon svakog ispisanog položaja ispisujemo novi redak i praznimo izlazni međuspremnik (<code>fflush(stdout)</code>), jer inače sudac ne vidi naš pokušaj i obje strane čekaju. Kad pročitamo $8$, u toj igri više ništa ne ispisujemo, nego čitamo sljedeću riječ (<code>GAME</code> ili <code>END</code>).</p>
<h3>7. Složenost</h3>
<p>Neka je $P = 960$. Priprema stoji $O(8 P^2)$. U jednoj igri zbroj veličina skupova kandidata prije 2. do 6. pokušaja je najviše $261 + 66 + 14 + 3 + 1 = 345$, pa igra stoji najviše $P \cdot 345 \approx 3{,}3 \cdot 10^5$ jednostavnih operacija (prvi pokušaj je unaprijed izračunat). Za $100$ igara to je oko $3 \cdot 10^7$ operacija – stotinke sekunde. Memorija: tablica od $P^2$ cijelih brojeva, oko $3{,}5$ MiB.</p>
<h3>8. Zamke</h3>
<ul>
<li>Pokušaj mora biti <em>dopušten</em> položaj; proizvoljan niz od $8$ figura nije dopušten.</li>
<li>Kod izjednačenja prednost dati kandidatu (Tvrdnja 1); inače se program može zavrtjeti kad ostane jedan kandidat.</li>
<li>Ne ograničavati pokušaje na kandidate: pohlepni izbor iz teksta gleda sve položaje, i upravo je takva strategija provjerena na svih $960$ položaja.</li>
<li>Pravilo izjednačenja mora biti determinističko ako želimo da lokalna provjera svih $960$ položaja vrijedi i na sucu (bez slučajnih brojeva u izboru).</li>
<li>Ne zaboraviti pražnjenje izlaza nakon svakog pokušaja i čitanje retka <code>END</code> na kraju.</li>
</ul>
''',
    'verified': r'''zadatak je interaktivan pa je glavna provjera vlastiti lokalni interaktor (<code>interactor.py</code>, pokreće ga <code>run_interactive.py</code>): <code>sol.cpp</code> je odigrao igru protiv svih $960$ skrivenih položaja (10 pokretanja po $96$ igara, jednom redom i jednom izmiješano) – uvijek najviše $6$ pokušaja (raspodjela za $1$–$6$ pokušaja: $1, 2, 26, 178, 550, 203$), protiv skrivenog položaja iz primjera vodi točno razgovor iz teksta zadatka, najsporije pokretanje sa $100$ igara $0.07$ s (ograničenje $2$ s); neovisni referentni igrač u Pythonu (<code>brute.py</code>) na $100$ slučajnih igara postavlja iste pokušaje. Dodatno <code>stress.py</code> nad unaprijed zapisanim odgovorima suca (stvara ih <code>gen.py</code> igrajući referentnom strategijom, a <code>check.py</code> provjerava dopuštenost položaja, najviše $6$ pokušaja i suglasnost svih odgovora sa skrivenim položajem): uzorci 1/1, 300 slučajnih malih testova protiv referentnog igrača, 3 velika testa sa $100$ igara (najviše $0.05$ s).''',
}
