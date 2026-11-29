# -*- coding: utf-8 -*-
PROBLEM = {
    'letter': 'G',
    'title': 'Graph Cuts',
    'title_hr': 'Rezovi grafa',
    'slug': 'G_graph_cuts',
    'tl': '4 s',
    'ml': '1024 MiB',
    'statement': r'''
<p>Zadan je neusmjeren graf bez višestrukih bridova i petlji. Imaš i skup njegovih vrhova $U$ koji je na početku prazan. Tvoj je zadatak odgovarati na upite sljedećeg oblika.</p>
<ol>
<li>„<code>+ v</code>”. Dodaj vrh $v$ u $U$. Zajamčeno je da $v \notin U$.</li>
<li>„<code>- v</code>”. Ukloni vrh $v$ iz $U$. Zajamčeno je da $v \in U$.</li>
<li>„<code>?</code>”. Pronađi brid kojem je točno jedan kraj u $U$ i ukloni ga iz grafa, ili utvrdi da takvih bridova nema. Ako postoji više bridova s tim svojstvom, možeš odabrati bilo koji od njih.</li>
</ol>
<h3>Ulaz</h3>
<p>U prvom su retku dva cijela broja $n$ i $m$: redom broj vrhova i broj bridova grafa ($0 \le n, m \le 10^5$). Svaki od sljedećih $m$ redaka sadrži dva cijela broja $u$ i $v$: krajeve dvosmjernog brida ($1 \le u, v \le n$). Zajamčeno je da u grafu nema višestrukih bridova ni petlji.</p>
<p>U sljedećem je retku jedan cijeli broj $q$, broj upita ($0 \le q \le 10^5$). Sljedećih $q$ redaka sadrži upite u gore opisanom obliku (u upitima vrijedi $1 \le v \le n$).</p>
<h3>Izlaz</h3>
<p>Za svaki upit treće vrste program treba ispisati ili redni broj pronađenog brida prema redoslijedu kojim su bridovi zadani u ulazu, ili $0$ ako takav brid ne postoji.</p>
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>4 5
1 2
1 3
1 4
2 3
2 4
10
+ 1
+ 2
?
?
?
?
?
- 2
?
?</pre>
<p>Izlaz:</p>
<pre>5
4
3
2
0
1
0</pre>
''',
    'hints': [
        r'''
<p>Zovimo vrhove iz $U$ „crnima”, a ostale „bijelima”; tražimo brid s krajevima različite boje. Promjena boje vrha $v$ mijenja stanje svih $\deg(v)$ njegovih bridova – to je previše za vrh velikog stupnja. Ali koliko vrhova uopće može imati velik stupanj? Zbroj svih stupnjeva je samo $2m$. Pokušaj vrhove podijeliti na „lake” i „teške” s pragom oko $\sqrt{m}$.</p>
''',
        r'''
<p>Okreni odgovornost: neka svaki teški vrh sam pamti dva popisa svojih susjeda – one iste boje i one suprotne boje. Kad neki vrh promijeni boju, o tome treba obavijestiti samo njegove teške susjede (kojih je $O(\sqrt{m})$), a ako je on sam težak, njegova dva popisa samo zamijene uloge. Bridovi između dvaju lakih vrhova mogu ići u jedan zajednički „lijeni” red kandidata: brid se doda u red kad možda postane dio reza, a je li to još uvijek, provjerava se tek kad dođe na red.</p>
''',
        r'''
<p>Može i bez posebnog slučaja za lake vrhove: svaki brid dodijeli onom kraju koji ima veći početni stupanj. Vrh pamti samo „svoje” bridove, razvrstane po boji drugog kraja. Dokaži da je svaki vrh „drugi kraj” za najviše $\sqrt{2m}$ bridova, pa promjena boje dira najviše toliko popisa. Vrhove čiji popis „suprotne boje” nije prazan drži na lijenom stogu ili u lijenom redu.</p>
''',
    ],
    'tips': [
        r'''Kad operacija nad vrhom košta $\deg(v)$, pomisli na korijensku dekompoziciju po stupnju: vrhova stupnja barem $\sqrt{m}$ ima najviše $2\sqrt{m}$, pa svaki vrh ima malo „teških” susjeda.''',
        r'''Usmjeravanje svakog brida od kraja s većim stupnjem prema kraju s manjim (izjednačenja po indeksu) daje ulazni stupanj najviše $\sqrt{2m}$ za svaki vrh. Isti trik služi za brojanje trokuta u $O(m\sqrt{m})$ i zamjenjuje podjelu na lake i teške vrhove bez ikakvog praga.''',
        r'''Lijeni red (ili stog) kandidata: element se doda kad <em>možda</em> postane zanimljiv, a provjeri se tek kad dođe na vrh. Dovoljna je invarijanta „svaki zanimljiv element je u redu”; broj izbacivanja ograničen je brojem ubacivanja, pa je trošak amortiziran.''',
        r'''Ako se pri promjeni stanja jednog objekta dva njegova popisa samo zamijene, nemoj ih fizički mijenjati: popise indeksiraj apsolutnim svojstvom (ovdje bojom drugog kraja), a „koji je suprotan” izračunaj iz trenutnog stanja.''',
    ],
    'solution': r'''
<p>Zadan je graf; treba održavati skup $U$ i odgovarati na upite: pronađi i obriši neki brid između $U$ i njegova komplementa ili javi da takav ne postoji. Vrhove iz $U$ zovemo crnima, ostale bijelima. Postoje dva pristupa: korijenska dekompozicija (koja vodi do dva različita rješenja) i bitsetovi.</p>
<p><strong>Prvo rješenje (naivno).</strong> Vrhove podijelimo na lake i teške prema stupnju u početnom grafu. Za svaki teški vrh eksplicitno i odvojeno pamtimo sve njegove susjede iste boje i sve susjede suprotne boje. Da bismo to održavali, pri promjeni boje bilo kojeg vrha treba najviše $O(\sqrt{m})$ dodavanja i brisanja te najviše jedna zamjena dvaju popisa (ako je prebojani vrh težak). Time su riješeni bridovi kojima je barem jedan kraj težak; ostaju bridovi između lakih vrhova. Sve njih možemo dodavati u jedan veliki lijeni red lakih bridova, jer prebojavanje lakog vrha utječe na najviše $O(\sqrt{m})$ bridova.</p>
<p><strong>Drugo rješenje (kratko i bez konstanti).</strong> Riješimo se reda lakih bridova: sve vrhove tretiramo kao teške, ali svaki pamti samo bridove prema vrhovima manjeg ili jednakog početnog stupnja. Jedini je problem to što je „teških” vrhova sada mnogo; rješavamo ga tako da vrhove s nepraznim popisom susjeda suprotne boje držimo u lijenom redu.</p>
<p>Oba rješenja rade u $O(m + q\sqrt{m})$ (uz pretpostavku $n \le m$ i $q \gt 0$).</p>
<p><strong>Pristup s bitsetovima.</strong> Matricu incidencije pamtimo kao vektor bitsetova (redak vrha = skup njegovih bridova) i održavamo skup svih bridova u rezu, također kao bitset. Dodavanje ili uklanjanje vrha je XOR odgovarajućeg retka matrice s trenutnim skupom, a upit „?” je traženje postavljenog bita i njegovo gašenje. Teži je dio izbjeći prekoračenje memorije: matricu treba sažeti, npr. svaki redak pamtiti kao popis parova (indeks riječi, maska). Složenost je $O(m/w)$ po upitu; za prolaz mogu zatrebati dodatne sitne optimizacije.</p>
''',
    'detailed': r'''
<p>Razrađujemo <strong>drugo službeno rješenje</strong> (korijenska dekompozicija bez praga); ono je implementirano u priloženom kodu. Usput objašnjavamo i prvo rješenje, jer drugo nastaje njegovim pojednostavljenjem.</p>
<h3>1. Preformulacija</h3>
<p>Svakom vrhu pridružimo boju $c(v) \in \{0, 1\}$: $c(v) = 1$ ako je $v \in U$ (crn), inače $0$ (bijel). Na početku su svi bijeli. Upiti „<code>+ v</code>” i „<code>- v</code>” rade isto: mijenjaju boju vrha $v$ (zajamčeno je da su valjani, pa znak ne moramo ni gledati). Skup bridova kojima su krajevi različite boje zove se <em>rez</em> između $U$ i ostatka grafa. Upit „<code>?</code>” traži bilo koji brid reza i briše ga iz grafa; obrisani se brid više nikad ne smije ispisati.</p>
<p>Zašto je to teško? Promjena boje vrha $v$ mijenja pripadnost rezu <em>svih</em> njegovih bridova: oni koji su bili u rezu izlaze, ostali ulaze. Ako bismo skup bridova reza održavali eksplicitno, jedan upit koštao bi $\deg(v)$, što je za zvijezdu $10^5$ po upitu, tj. $10^{10}$ ukupno.</p>
<h3>2. Ideja: laki i teški vrhovi (prvo rješenje)</h3>
<p>Zbroj stupnjeva svih vrhova je $2m$. Zato vrhova stupnja barem $B$ ima najviše $2m / B$. Uz prag $B = \sqrt{m}$ vrh zovemo <em>teškim</em> ako mu je stupanj barem $B$, inače <em>lakim</em>; teških je najviše $2\sqrt{m}$. To je standardna <em>korijenska dekompozicija po stupnju</em>: lak vrh ima malo bridova, a teških vrhova ima malo.</p>
<p>Svaki teški vrh $w$ pamti dva popisa susjeda: iste i suprotne boje. Kad vrh $v$ promijeni boju, kod svakog njegovog teškog susjeda (najviše $2\sqrt{m}$ njih) $v$ prelazi iz jednog popisa u drugi, a ako je sam $v$ težak, njegova dva popisa zamijene uloge. Bridovi s teškim krajem tako su pokriveni: brid reza postoji čim neki teški vrh ima neprazan popis „suprotnih”. Bridove između dvaju lakih vrhova obrađujemo lijenim redom: pri promjeni boje lakog vrha u red ubacimo njegovih manje od $\sqrt{m}$ bridova, a kad brid dođe na red, provjerimo je li još u rezu.</p>
<p>To radi, ali ima dva odvojena mehanizma i prag koji treba birati. Drugo rješenje ih stapa u jedan.</p>
<h3>3. Drugo rješenje: svaki brid ima vlasnika</h3>
<p>Neka je $d(v)$ stupanj vrha $v$ u <em>početnom</em> grafu (ne mijenja se brisanjem bridova). Vrhove usporedimo po paru $(d(v), v)$. Za svaki brid $\{a, b\}$ kraj s većim parom proglasimo <strong>vlasnikom</strong>, a drugi kraj <strong>nižim krajem</strong> brida. Svaki brid ima točno jednog vlasnika.</p>
<p><strong>Lema.</strong> Svaki vrh $v$ niži je kraj najviše $\sqrt{2m}$ bridova.</p>
<p><em>Dokaz.</em> Neka je $k$ broj bridova kojima je $v$ niži kraj. Vlasnici tih bridova su $k$ različitih susjeda vrha $v$ (nema višestrukih bridova), pa je $k \le d(v)$. Svaki od tih vlasnika $w$ ima $d(w) \ge d(v)$, pa je zbroj njihovih stupnjeva barem $k \cdot d(v)$, a ne može biti veći od zbroja svih stupnjeva, $2m$. Dakle $k \cdot d(v) \le 2m$. Množenjem dviju nejednakosti: $k^2 \le k \cdot d(v) \le 2m$, tj. $k \le \sqrt{2m}$. $\blacksquare$</p>
<p>Za $m = 10^5$ to je najviše $447$. Uoči da nikakav prag nismo birali: vrh golemog stupnja vlasnik je gotovo svih svojih bridova, a list u zvijezdi vlasnik nijednog.</p>
<h3>4. Što vlasnik pamti</h3>
<p>Vlasnik $w$ drži svoje (još neobrisane) bridove podijeljene u dva popisa prema <em>boji nižeg kraja</em>:</p>
<ul>
<li>$L_w[0]$: bridovi vlasnika $w$ čiji je niži kraj bijel;</li>
<li>$L_w[1]$: bridovi vlasnika $w$ čiji je niži kraj crn.</li>
</ul>
<p>Brid vlasnika $w$ s nižim krajem $x$ je u rezu točno kad je $c(x) \ne c(w)$, dakle bridovi reza koje posjeduje $w$ su upravo popis $L_w[1 - c(w)]$ („popis suprotne boje”). Kažemo da je $w$ <em>aktivan</em> ako je taj popis neprazan. Budući da svaki brid ima vlasnika, vrijedi: <strong>rez je neprazan ako i samo ako postoji aktivan vrh</strong>.</p>
<p>Ključna prednost indeksiranja popisa <em>bojom nižeg kraja</em> (a ne „ista/suprotna”): kad sam $w$ promijeni boju, njegovi se popisi uopće ne mijenjaju – promijeni se samo to koji od njih smatramo suprotnim. Službena „zamjena dvaju popisa” time postaje besplatna.</p>
<p><strong>Promjena boje vrha $v$.</strong></p>
<ol>
<li>$c(v) \leftarrow 1 - c(v)$.</li>
<li>Za svaki neobrisani brid $e$ kojem je $v$ niži kraj (po lemi najviše $\sqrt{2m}$ njih), s vlasnikom $w$: premjesti $e$ iz $L_w[\text{stara boja}]$ u $L_w[\text{nova boja}]$.</li>
<li>Bridovima kojima je $v$ vlasnik ne treba ništa raditi.</li>
</ol>
<p><strong>Upit „?”.</strong> Nađi neki aktivan vrh $w$, uzmi bilo koji brid iz $L_w[1 - c(w)]$, obriši ga iz popisa i ispiši. Ako aktivnog vrha nema, ispiši $0$.</p>
<h3>5. Kako brzo naći aktivan vrh: lijeni stog</h3>
<p>Vrhova je do $10^5$, pa ih ne smijemo pregledavati pri svakom upitu. Držimo <em>lijenu</em> strukturu kandidata (službeno rješenje govori o redu; mi koristimo stog, redoslijed nije bitan) i zastavicu „vrh je u strukturi” da nijedan vrh ne bude u njoj dvaput. Održavamo invarijantu:</p>
<p style="text-align:center"><strong>(I)</strong> svaki aktivan vrh nalazi se na stogu.</p>
<p>Obrnuto ne mora vrijediti – na stogu smiju biti i vrhovi koji više nisu aktivni; njih izbacujemo tek kad isplivaju na vrh.</p>
<ul>
<li>Pri promjeni boje vrha $v$ aktivnim mogu <em>postati</em> samo vrhovi kojima se promijenio popis suprotne boje: vlasnici bridova iz koraka 2 i sam $v$ (njemu se promijenilo koji je popis suprotan). Svakoga od njih, ako je sada aktivan i nije na stogu, stavimo na stog. Svi ostali vrhovi imaju iste popise i istu boju kao prije, pa (I) ostaje vrijediti.</li>
<li>Brisanje brida popise samo smanjuje, pa nijedan vrh time ne postaje aktivan.</li>
<li>Pri upitu „?” gledamo vrh stoga: ako nije aktivan, skinemo ga (i spustimo zastavicu) i nastavimo; ako jest, uzmemo jedan njegov brid, a vrh ostavimo na stogu (možda ima još bridova reza). Ako se stog isprazni, po (I) aktivnih vrhova nema, pa je rez prazan i odgovor je $0$.</li>
</ul>
<p>Točnost: ispisani brid je u popisu suprotne boje svog vlasnika, dakle neobrisan je i u rezu; $0$ ispisujemo samo kad je rez dokazano prazan.</p>
<h3>6. Popisi u jednom polju</h3>
<p>Da premještanje i brisanje budu $O(1)$ bez povezanih lista, bridove vlasnika $w$ držimo u uzastopnom odsječku jednog globalnog polja duljine $m$. Odsječak ima trenutnu duljinu $s_w$, a prvih $z_w$ elemenata čini $L_w[0]$, ostatak $L_w[1]$. Za svaki brid pamtimo njegovu poziciju u polju.</p>
<ul>
<li>Premještaj $0 \to 1$: zamijeni brid s posljednjim elementom dijela $L_w[0]$ i smanji $z_w$. Premještaj $1 \to 0$: zamijeni ga s prvim elementom dijela $L_w[1]$ i povećaj $z_w$.</li>
<li>Brisanje iz $L_w[1]$: uzmi posljednji element odsječka i smanji $s_w$. Brisanje iz $L_w[0]$: uzmi posljednji element dijela $L_w[0]$, na njegovo mjesto dovedi posljednji element odsječka, pa smanji $z_w$ i $s_w$.</li>
<li>$w$ je aktivan ako je $c(w) = 0$ i $s_w - z_w \gt 0$, ili $c(w) = 1$ i $z_w \gt 0$.</li>
</ul>
<p>Na početku su svi vrhovi bijeli, pa je $z_w = s_w$ i stog je prazan. Popis bridova kojima je $v$ niži kraj statičan je (drugo polje, također u odsječcima); obrisane bridove u njemu samo preskačemo pomoću zastavice „obrisan”, što ne kvari ocjenu jer je popis ionako kratak.</p>
<h3>7. Primjer</h3>
<p>U primjeru su stupnjevi $d = (3, 3, 2, 2)$. Vlasnici: brid 1 $\{1,2\}$ pripada vrhu $2$ (izjednačenje, veći indeks), bridovi 2 i 3 vrhu $1$, bridovi 4 i 5 vrhu $2$. Nakon „<code>+ 1</code>” brid 1 prelazi u $L_2[1]$; vrhovi $2$ (bijel, $L_2[1] \ne \emptyset$) i $1$ (crn, $L_1[0] = \{2, 3\}$) idu na stog. Nakon „<code>+ 2</code>” nitko ne mijenja popise, ali suprotan popis vrha $2$ sada je $L_2[0] = \{4, 5\}$, a brid 1 (oba kraja crna) više nije u rezu. Četiri upita „?” isprazne $L_1[0]$ i $L_2[0]$ (naš program ispiše $3, 2, 4, 5$; službeni izlaz $5, 4, 3, 2$ jednako je valjan), peti skine oba vrha sa stoga i ispiše $0$. Nakon „<code>- 2</code>” vrh $2$ je bijel i $L_2[1] = \{1\}$, pa se vraća na stog: sljedeći upit ispiše $1$, a zadnji $0$.</p>
<h3>8. Složenost</h3>
<ul>
<li>Priprema: $O(n + m)$ (stupnjevi, vlasnici, dva polja s odsječcima).</li>
<li>Promjena boje: najviše $\sqrt{2m}$ premještaja po $O(1)$ i najviše $\sqrt{2m} + 1$ stavljanja na stog.</li>
<li>Upit „?”: svaki korak petlje ili skida vrh sa stoga ili završava upit. Skidanja ukupno ne može biti više nego stavljanja, a njih je najviše $q(\sqrt{2m} + 1)$. Trošak upita je dakle <em>amortiziran</em>: pojedini upit može biti spor, ali zbroj svih je ograničen.</li>
</ul>
<p>Ukupno $O(n + m + q\sqrt{m})$, što je za $m = q = 10^5$ oko $4.5 \cdot 10^7$ jednostavnih operacija. Memorija je $O(n + m)$.</p>
<h3>9. Rubni slučajevi i zamke</h3>
<ul>
<li>$n$, $m$ i $q$ mogu biti $0$; uz $n = 0$ mogući su samo upiti „?” s odgovorom $0$.</li>
<li>Vlasnika treba odrediti po <em>početnom</em> stupnju i uz dosljedno razrješavanje izjednačenja (npr. po indeksu). Ako bi se stupnjevi ažurirali nakon brisanja, lema više ne bi vrijedila za fiksnu podjelu.</li>
<li>Obrisani brid treba nestati iz popisa vlasnika, ali i biti preskočen u popisu nižeg kraja – inače bi se pri promjeni boje „premještao” brid koji više nije u odsječku.</li>
<li>Nakon pronađenog brida vlasnika ne skidaj sa stoga, a neaktivan vrh na vrhu stoga ne preskači nego ga skini i spusti mu zastavicu, inače se kasnije ne bi mogao vratiti.</li>
<li>Odgovora može biti više, pa se izlaz ne mora poklapati s primjerom; valjanost provjerava checker.</li>
</ul>
<h3>10. Napomena o bitsetovima</h3>
<p>Treći službeni pristup pamti rez kao bitset nad bridovima i pri promjeni boje vrha XOR-a ga s retkom tog vrha u matrici incidencije; to je $O(m / w)$ po upitu uz $w = 64$ i traži sažeto spremanje redaka. Korijenska dekompozicija je asimptotski bolja i jednostavnija za dokazati, pa je ovdje nismo implementirali.</p>
''',
    'verified': r'''uzorak 1/1 (checkerom, jer je odgovora više); 300 slučajnih malih testova ($n \le 8$, do $30$ upita) uz brute force i checker koji simulira upite i provjerava da je svaki ispisani brid živ i u rezu te da je $0$ ispisana samo kad je rez prazan; dodatno 300 srednjih testova ($n \le 40$, do $600$ upita) samo checkerom; 6 velikih testova s $m = q = 10^5$ (klika na 447 vrhova, potpun bipartitan graf $316 \times 316$, zvijezda s klikom, 300 središta s listovima, slučajan rijedak graf): najviše $0.12$ s uz ograničenje $4$ s.''',
}
