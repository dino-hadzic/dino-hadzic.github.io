# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 5: Northern – K "Text Editor"."""

PROBLEM = {
    'letter': 'K',
    'title': 'Text Editor',
    'title_hr': 'Uređivač teksta',
    'slug': 'K_text_editor',
    'tl': '1 s',
    'ml': '150 MiB',
    'statement': r'''
<p><strong>Ovo je zadatak s dvostrukim pokretanjem</strong> (<em>run-twice</em>): tvoje će se rješenje na svakom testu izvesti dvaput. Pojedinosti su u nastavku teksta i u opisu ulaza.</p>
<p>Tvoj je zadatak napisati jednostavan uređivač teksta koji radi s nizovima znakova čiji su kodovi u rasponu $33$–$126$ i koji podržava sučelje opisano u nastavku. Zajamčeno je da je duljina niza u svakom trenutku najviše $2^{63} - 1$. Svi parametri naredbi indeksirani su od $0$, a svi intervali su poluotvoreni (dakle, kad naredba prima $\ell$ i $r$, položaj $\ell$ je uključen, a $r$ nije) i zajamčeno neprazni. Svi položaji i intervali su unutar granica. Međuspremnik (<em>clipboard</em>) je na početku prazan.</p>
<ul>
<li><code>insert p str</code>. Naredba umeće niz <code>str</code> na $p$-ti položaj datoteke. Zajamčeno je da je ukupna duljina svih <code>str</code> najviše $10^6$.</li>
<li><code>erase ℓ r</code>. Naredba briše sadržaj datoteke od $\ell$-tog do $r$-tog znaka.</li>
<li><code>print ℓ r</code>. Nakon ove naredbe trebaš ispisati sadržaj datoteke od $\ell$-tog do $r$-tog znaka. Zajamčeno je da ukupna duljina ispisa svih naredbi <code>print</code> nije veća od $10^6$.</li>
<li><code>copy ℓ r</code>. Naredba kopira sadržaj datoteke od $\ell$-tog do $r$-tog znaka u međuspremnik.</li>
<li><code>cut ℓ r</code>. Naredba izrezuje sadržaj datoteke od $\ell$-tog do $r$-tog znaka u međuspremnik.</li>
<li><code>paste p</code>. Naredba umeće sadržaj međuspremnika na $p$-ti položaj datoteke. Zajamčeno je da se prazan međuspremnik nikad ne lijepi.</li>
<li><code>serialize</code>. Nakon ove naredbe trebaš ispisati sadržaj datoteke (ali ne i međuspremnika), pri čemu ispis ne smije imati više od $10^7$ znakova i smije koristiti samo znakove iz raspona $33$–$126$. Ispisani niz ne mora doslovno predstavljati sadržaj datoteke, ali tvoj program mora moći ponovno stvoriti datoteku iz njega kao odgovor na naredbu <code>deserialize</code>. Također moraš ispisati barem jedan znak. Ova se naredba zadaje samo jednom, kao posljednja naredba prvog pokretanja.</li>
<li><code>deserialize str</code>. Ovdje je <code>str</code> zajamčeno točno onaj niz koji je ispisan kao odgovor na naredbu <code>serialize</code>. Ova se naredba zadaje samo jednom, kao prva naredba drugog pokretanja.</li>
<li><code>undo</code>. Nakon ove naredbe trebaš poništiti promjene koje je napravila posljednja naredba koja mijenja sadržaj datoteke (dakle <code>insert</code>, <code>erase</code>, <code>cut</code>, <code>paste</code> ili <code>deserialize</code>), a stanje međuspremnika ostaje netaknuto. Ako prethodna verzija ne postoji, naredba ne radi ništa.</li>
<li><code>redo</code>. Poništava posljednji <code>undo</code> koji još nije poništen. Ako sljedeća verzija ne postoji, naredba ne radi ništa. Primijeti da, kao u većini uređivača teksta, naredbe koje mijenjaju stanje datoteke ujedno „brišu” sve sljedeće verzije, a ostale naredbe (na primjer <code>copy</code>) to ne čine.</li>
</ul>
<h3>Ulaz</h3>
<p>Format ulaza jednak je za oba pokretanja.</p>
<p>U prvom je retku jedini cijeli broj $n$ ($1 \le n \le 10^4$) – broj naredbi uređivaču teksta.</p>
<p>U sljedećih $n$ redaka su naredbe u gore opisanom formatu.</p>
<h3>Izlaz</h3>
<p>Ispiši odgovore na sve naredbe <code>print</code> i <code>serialize</code>, svaki u svom retku.</p>
<h3>Primjeri</h3>
<p>Prvo pokretanje – ulaz:</p>
<pre>17
insert 0 abcdef
print 0 6
erase 4 5
print 0 5
copy 0 3
paste 1
print 0 8
cut 2 4
print 0 6
undo
print 0 8
paste 6
print 0 10
redo
redo
print 0 10
serialize</pre>
<p>Izlaz:</p>
<pre>abcdef
abcdf
aabcbcdf
aabcdf
aabcbcdf
aabcbcbcdf
aabcbcbcdf
serialize:aabcbcbcdf</pre>
<p>Drugo pokretanje – ulaz:</p>
<pre>2
deserialize serialize:aabcbcbcdf
print 0 10</pre>
<p>Izlaz:</p>
<pre>aabcbcbcdf</pre>
<h3>Napomena</h3>
<p>Posljednji redak izlaza prvog primjera samo je jedan mogući odgovor na <code>serialize</code>: format tog niza biraš sam, a u drugom pokretanju dobit ćeš točno ono što je tvoj program ispisao.</p>
''',
    'hints': [
        r'''
<p>Datoteka može imati i $2^{63} - 1$ znakova (kopiraj sve pa zalijepi – duljina se udvostruči), a naredbi je samo $10^4$. Znakove zato ne možeš držati „jedan po jedan”: treba ti struktura u kojoj se isti komad teksta može pojaviti na mnogo mjesta, a spremljen je samo jednom. Koja struktura za nizove podržava razdvajanje i spajanje, a da pritom stare verzije ostanu netaknute (zbog <code>undo</code>/<code>redo</code> i međuspremnika)?</p>
''',
        r'''
<p>Perzistentni treap: <code>razdvoji</code> i <code>spoji</code> ne mijenjaju postojeće čvorove, nego stvaraju nove samo duž jednog puta. Verzija datoteke je tada samo korijen, <code>undo</code>/<code>redo</code> je pomicanje po popisu korijena, a <code>copy</code> je pamćenje korijena izdvojenog komada. No čvor po znaku je preskup ($10^6$ upisanih znakova i mali ML). Mora li čvor uopće sadržavati znakove?</p>
''',
        r'''
<p>Sve upisane nizove nadoveži u jedan spremnik, a u čvor stavi samo „pogled” (pomak i duljinu) u taj spremnik; jedan <code>insert</code> je jedan čvor, a rez kroz sredinu pogleda samo ga podijeli na dva kraća. Za <code>serialize</code> razmisli što sve <em>jednoznačno određuje</em> sadržaj datoteke, a zauzima malo mjesta – ne moraš ispisivati ni tekst (može biti predug) ni stablo.</p>
''',
    ],
    'tips': [
        r'''Perzistentna struktura (čvorovi se nikad ne mijenjaju, promjena stvara nove čvorove samo duž puta) daje <code>undo</code>/<code>redo</code>, kopiranje i lijepljenje „besplatno”: verzija je korijen, a kopija je dijeljenje podstabla. Zato niz može biti eksponencijalno dulji od broja čvorova.''',
        r'''Kod perzistentnog treapa u kojem se podstabla kopiraju ne koristi spremljene prioritete (kopije bi imale jednake prioritete i stablo bi se izrodilo); umjesto toga pri spajanju biraj korijen slučajno, s vjerojatnošću razmjernom veličinama podstabala.''',
        r'''Kad su elementi sitni, a zaglavlje čvora veliko, neka čvor predstavlja cijeli blok: ovdje „pogled” (pomak, duljina) u zajednički spremnik. Razdvajanje bloka je promjena dvaju brojeva, bez kopiranja znakova.''',
        r'''Kad stanje treba prenijeti u malo znakova, a nastalo je iz malog broja operacija, često je najkraći i najsigurniji zapis sam popis tih operacija (dnevnik), koji se pri učitavanju ponovno izvede.''',
    ],
    'solution': r'''
<p>Prijevod službenog rješenja (SPb SU LOUD Enough Contest 2). Treba napraviti jednostavan uređivač teksta s operacijama učitavanja, spremanja, ispisa, kopiranja, izrezivanja, lijepljenja, umetanja te <code>undo</code> i <code>redo</code>.</p>
<p>Naivno rješenje je držati nizove u perzistentnom treapu (čvor po znaku) i svaki upit obraditi u logaritamskom vremenu. To bi sigurno radilo, ali se ne očekuje da stane u memorijsko ograničenje ni u ograničenje duljine serijalizacije.</p>
<p>Sljedeći korak je učiniti svaki čvor „širokim” i u njemu držati kratak niz, slično strukturama poput B-stabala. To možda i prolazi, ali postoji nešto elegantnije rješenje.</p>
<p>Nadovezane nizove svih upita možemo držati zasebno u jednom nizu, a čvorovi treapa neka sadrže samo <em>poglede</em> (pomak i duljinu) u taj niz. Sada se više ne moramo brinuti da će nam sitni čvorovi pojesti svu memoriju. To je autorsko rješenje.</p>
<p><em>Dopuna prevoditelja.</em> Službeni tekst ne opisuje kako se točno radi <code>serialize</code>. U našem kodu ispisuje se sažeti dnevnik svih naredbi koje mijenjaju datoteku, povijest ili međuspremnik (najviše oko $1.4 \cdot 10^6$ znakova), a <code>deserialize</code> taj dnevnik ponovno izvede nad istim perzistentnim treapom s pogledima. Svaka naredba stoji $O(\log L)$ očekivano, gdje je $L \le 2^{63}$ duljina datoteke, plus duljina ispisa.</p>
''',
    'detailed': r'''
<h3>1. Što zadatak zapravo traži</h3>
<p>Naredbi je najviše $10^4$, upisanih znakova najviše $10^6$, ali datoteka može biti golema: <code>copy 0 L</code> pa <code>paste L</code> udvostruči duljinu, pa nakon šezdesetak takvih parova datoteka ima oko $2^{62}$ znakova. Odmah slijedi:</p>
<ul>
<li>sadržaj ne možemo držati kao običan niz znakova – trebamo strukturu u kojoj se isti komad može pojaviti na mnogo mjesta, a u memoriji postoji jednom;</li>
<li>zbog <code>undo</code>/<code>redo</code> i međuspremnika stare verzije moraju ostati dostupne;</li>
<li>položaji i duljine ne stanu u $32$ bita (koristimo <code>unsigned long long</code>);</li>
<li>odgovor na <code>serialize</code> smije imati najviše $10^7$ znakova, dakle ni on ne može biti sam tekst.</li>
</ul>
<h3>2. Perzistentni treap nad nizom</h3>
<p><strong>Stablo nad nizom.</strong> Niz držimo u binarnom stablu u kojem obilazak „lijevo podstablo, čvor, desno podstablo” (<em>inorder</em>) daje znakove redom. Svaki čvor pamti ukupan broj znakova u svom podstablu, $\text{vel}$, pa se do $k$-tog znaka spuštamo uspoređujući $k$ s veličinom lijevog podstabla.</p>
<p><strong>Dvije osnovne operacije.</strong></p>
<ul>
<li>$\text{razdvoji}(t, k)$ vraća dva stabla: prvih $k$ znakova i ostatak. Spuštamo se od korijena: ako je rez u lijevom podstablu, rekurzivno razdvojimo lijevo dijete na $(a, x)$, a korijen s lijevim djetetom $x$ postaje korijen desnog dijela; simetrično za desno.</li>
<li>$\text{spoji}(a, b)$ vraća stablo čiji je niz „$a$ pa $b$”. Korijen rezultata je ili korijen od $a$ (tada mu je desno dijete $\text{spoji}(a.\text{desno}, b)$) ili korijen od $b$ (tada mu je lijevo dijete $\text{spoji}(a, b.\text{lijevo})$).</li>
</ul>
<p><strong>Perzistentnost.</strong> Struktura je <em>perzistentna</em> ako nakon promjene i dalje postoje sve stare verzije. Postižemo je tako da postojeće čvorove nikad ne mijenjamo: kad bi operacija promijenila čvor, napravi njegovu kopiju s novim djetetom. Obje operacije dotiču samo čvorove na jednom putu od korijena, pa stvaraju onoliko novih čvorova koliko je taj put dug, a sva podstabla sa strane <em>dijele</em> se između stare i nove verzije. Stablo je zapravo usmjereni aciklički graf: isti čvor može biti dijete mnogo roditelja. Zato $\text{spoji}(t, t)$ daje niz dvostruke duljine uz samo nekoliko novih čvorova – upravo to omogućuje duljine do $2^{63}$.</p>
<p><strong>Ravnoteža bez prioriteta.</strong> Obični treap svakom čvoru dodijeli slučajan prioritet i u $\text{spoji}$ za korijen uzima čvor većeg prioriteta. To se kod kopiranja podstabala kvari: zalijepljene kopije imaju iste prioritete, pa odluke više nisu neovisne i stablo se može izroditi u lanac. Standardni lijek je odluku donositi slučajno pri svakom spajanju:</p>
$$P(\text{korijen je iz } a) = \frac{\text{vel}(a)}{\text{vel}(a) + \text{vel}(b)}.$$
<p>Zašto baš tako? U slučajnom binarnom stablu pretraživanja svaki je element korijen s jednakom vjerojatnošću, pa korijen dolazi iz dijela $a$ s vjerojatnošću razmjernom njegovoj veličini. Ovo pravilo oponaša tu raspodjelu, a slučajna stabla imaju očekivanu dubinu $O(\log L)$ (oko $2 \ln L$ za čvor na slučajnom položaju). Napomena o strogosti: za perzistentna stabla s kopiranjem i čvorove koji predstavljaju više znakova (odjeljak 3) ovo je heuristički argument, a ne potpun dokaz, pa smo dubinu i izmjerili: na datotekama duljine oko $2^{62}$, uključujući niz od jednog znaka udvostručen $62$ puta i zatim tisuće izrezivanja i lijepljenja, najveća dubina rekurzije bila je oko $110$. Ispravnost odgovora o dubini ne ovisi – ona utječe samo na vrijeme i memoriju.</p>
<p>U kodu: <code>rnd() % (vel(a) + vel(b)) &lt; vel(a)</code>. Zbroj je najviše $2^{63} - 1$ jer je to uvijek duljina (dijela) neke valjane datoteke, pa nema preljeva.</p>
<h3>3. Pogledi umjesto znakova</h3>
<p>Kad bi svaki čvor držao jedan znak, već bi $10^6$ upisanih znakova značilo $10^6$ čvorova prije ijedne operacije, a svaki čvor nosi dva pokazivača i veličinu ($16$–$24$ bajta za jedan bajt teksta). Autorska ideja: sve nizove iz naredbi <code>insert</code> nadovežemo u jedan <em>spremnik</em>, a čvor pamti samo <strong>pogled</strong> – par (pomak, duljina) koji kaže „ovdje stoje znakovi spremnik[pomak .. pomak + duljina)”. Čvor tako ima polja: lijevo, desno, pomak, duljina, vel – $24$ bajta, neovisno o tome koliko znakova predstavlja.</p>
<ul>
<li><code>insert</code> stvara <em>jedan</em> čvor za cijeli upisani niz.</li>
<li>Jedina nova situacija je rez koji prolazi kroz sredinu pogleda. Neka čvor ima lijevo podstablo veličine $s$ i pogled duljine $d$, a režemo na položaju $k$ uz $s \lt k \lt s + d$. Tada za $j = k - s$ napravimo dva čvora: (staro lijevo dijete, pogled (pomak, $j$), prazno) i (prazno, pogled (pomak $+ j$, $d - j$), staro desno dijete). Prvi je cijeli lijevi dio, drugi cijeli desni dio – znakovi se ne kopiraju, mijenjaju se samo brojevi.</li>
<li>Ostali slučajevi u $\text{razdvoji}$: $k \le s$ (rez je u lijevom podstablu) i $k \ge s + d$ (rez je u desnom, tražimo $k - s - d$). Rubovi $k = 0$ i $k = \text{vel}(t)$ vraćaju (prazno, $t$) odnosno ($t$, prazno) bez ijednog novog čvora.</li>
</ul>
<p>Veličina podstabla je</p>
$$\text{vel} = \text{vel}(\text{lijevo}) + \text{duljina} + \text{vel}(\text{desno}),$$
<p>i ona je ujedno težina u slučajnom spajanju.</p>
<h3>4. Naredbe</h3>
<p>Neka je $T$ korijen trenutne verzije. Prazno stablo je čvor $0$ veličine $0$.</p>
<ul>
<li><code>insert p str</code>: $(a, b) = \text{razdvoji}(T, p)$, novi čvor $x$ s pogledom na upravo dopisani <code>str</code>; nova verzija je $\text{spoji}(\text{spoji}(a, x), b)$.</li>
<li><code>erase ℓ r</code>: $(x, b) = \text{razdvoji}(T, r)$, $(a, y) = \text{razdvoji}(x, \ell)$; nova verzija je $\text{spoji}(a, b)$.</li>
<li><code>copy ℓ r</code>: ista dva razdvajanja, međuspremnik postaje $y$; datoteka se ne mijenja (stari $T$ je netaknut jer ništa ne mijenjamo na mjestu).</li>
<li><code>cut ℓ r</code>: <code>copy</code> i <code>erase</code> zajedno – jedna nova verzija.</li>
<li><code>paste p</code>: $(a, b) = \text{razdvoji}(T, p)$; nova verzija je $\text{spoji}(\text{spoji}(a, M), b)$, gdje je $M$ korijen međuspremnika. $M$ se pritom ne troši, pa se može lijepiti više puta.</li>
<li><code>print ℓ r</code>: rekurzivni spust koji posjećuje samo podstabla koja sijeku $[\ell, r)$ i dopisuje odgovarajući dio svakog pogleda. Ne stvara čvorove; posjećuje $O(\text{dubina})$ čvorova izvan ispisanog dijela i najviše onoliko čvorova koliko ima ispisanih znakova unutar njega.</li>
</ul>
<p><strong>Povijest.</strong> Držimo niz korijena <code>povijest</code> (na početku samo prazno stablo) i indeks trenutne verzije <code>tren</code>. Naredba koja mijenja datoteku odreže sve iza <code>tren</code>, doda novi korijen i poveća <code>tren</code> – time su „sljedeće verzije” izbrisane, točno kako tekst traži. <code>undo</code> smanji <code>tren</code> ako je veći od $0$, <code>redo</code> ga poveća ako nije na kraju niza. <code>copy</code> i <code>print</code> ne diraju povijest, pa nakon njih <code>redo</code> i dalje radi; <code>undo</code> ne dira međuspremnik jer je on zaseban korijen.</p>
<h3>5. Serijalizacija</h3>
<p>Službeno rješenje ovaj dio ne razrađuje, pa ga ovdje opisujemo onako kako je napravljen u našem kodu.</p>
<p><strong>Zašto ne ispisati stablo?</strong> Prirodna pomisao je ispisati spremnik i sve čvorove dohvatljive iz trenutnog korijena. No svaka naredba stvori reda veličine $200$ čvorova (nekoliko putova duljine do $\approx 80$), a kod goleme datoteke stari čvorovi ostaju dohvatljivi kroz druge kopije istog komada. U našim najgorim testovima nastane više od $2 \cdot 10^6$ čvorova; uz barem desetak znakova po čvoru (dva indeksa djece, pomak, duljina) to prelazi $10^7$ znakova.</p>
<p><strong>Dnevnik naredbi.</strong> Sadržaj datoteke potpuno je određen nizom naredbi koje su do njega dovele, a taj je niz kratak. Zato kao odgovor na <code>serialize</code> ispisujemo sažeti zapis svih naredbi osim <code>print</code>:</p>
<ul>
<li><code>i</code>$p$<code>,</code>$d$<code>,</code>$\text{str}$ – <code>insert</code>, gdje je $d$ duljina niza;</li>
<li><code>e</code>$\ell$<code>,</code>$r$, <code>c</code>$\ell$<code>,</code>$r$, <code>x</code>$\ell$<code>,</code>$r$ – <code>erase</code>, <code>copy</code>, <code>cut</code>;</li>
<li><code>p</code>$p$ – <code>paste</code>; <code>u</code> – <code>undo</code>; <code>r</code> – <code>redo</code>;</li>
<li>na početku stoji slovo <code>S</code>, pa ispis nikad nije prazan (tekst traži barem jedan znak).</li>
</ul>
<p>Za prvi primjer dnevnik glasi <code>Si0,6,abcdefe4,5c0,3p1x2,4up6rr</code>.</p>
<p><strong>Jednoznačno čitanje.</strong> Zapis ne sadrži razmake (znak $32$ nije dopušten, a i <code>deserialize</code> prima jednu riječ). Brojevi su dekadski i završavaju prvim znakom koji nije znamenka: zarezom ili slovom sljedeće naredbe. Upisani niz smije sadržavati bilo koje znakove, pa i znamenke, zareze i slova naredbi – zato je ispred njega zapisana duljina $d$ i čitač preuzme točno $d$ znakova bez tumačenja. Svaki zapis tako počinje slovom koje određuje koliko brojeva slijedi, pa je rastav jednoznačan.</p>
<p><strong>Duljina.</strong> Broj ima najviše $19$ znamenaka, pa naredba bez niza zauzima najviše $1 + 19 + 1 + 19 = 40$ znakova, a <code>insert</code> najviše $1 + 19 + 1 + 7 + 1$ znakova uz sam niz. Ukupno:</p>
$$1 + 10^6 + 40 \cdot 10^4 \lt 1.5 \cdot 10^6 \le 10^7.$$
<p>Svi znakovi su iz raspona $33$–$126$ (slova, znamenke, zarez i znakovi upisanih nizova).</p>
<p><strong>Dokaz da se datoteka vjerno obnavlja.</strong> Stanje uređivača čine: povijest verzija (kao nizovi znakova), indeks trenutne verzije i sadržaj međuspremnika. Svaka naredba to stanje preslikava u novo na način koji ovisi samo o stanju i argumentima naredbe; slučajni brojevi utječu na <em>oblik</em> stabala, ali ne na nizove koje predstavljaju. <code>print</code> stanje ne mijenja. Indukcijom po broju zapisa: nakon ponovnog izvođenja prvih $k$ zapisa dnevnika stanje je jednako stanju prvog pokretanja nakon odgovarajućih naredbi. Na kraju je trenutna verzija jednaka datoteci u trenutku naredbe <code>serialize</code>. (U dnevniku moraju biti i <code>copy</code>, <code>undo</code>, <code>redo</code>: prve određuju što će kasniji <code>paste</code> zalijepiti, a druge dvije koja je verzija trenutna.)</p>
<h3>6. Deserijalizacija</h3>
<p>Naredba <code>deserialize</code> pročita dnevnik i svaki zapis izvede istim funkcijama kao i obične naredbe; upisani nizovi dopisuju se u spremnik. Zatim treba namjestiti stanje onako kako ga tekst definira:</p>
<ul>
<li><code>deserialize</code> je <em>jedna</em> naredba koja mijenja datoteku. Povijest drugog pokretanja zato postaje (prazna datoteka, učitana datoteka): <code>undo</code> odmah nakon nje daje praznu datoteku, a <code>redo</code> vraća učitanu. Verzije prvog pokretanja se ne prenose.</li>
<li>Međuspremnik se ne serijalizira, pa je na početku drugog pokretanja prazan – postavimo ga na prazno stablo bez obzira na to što je u njemu ostalo nakon ponovnog izvođenja.</li>
</ul>
<p><strong>Čišćenje čvorova.</strong> Ponovno izvođenje stvori sve čvorove prvog pokretanja, a nakon njega živ je samo ono što se dohvaća iz jednog korijena. Da drugo pokretanje ne bi trošilo dvostruku memoriju, odmah počistimo bazen: označimo čvorove dohvatljive iz korijena povijesti i međuspremnika, žive čvorove zbijemo na početak polja i prepišemo indekse. Budući da se čvor uvijek stvara <em>nakon</em> svoje djece, djeca imaju manji indeks od roditelja; zato je za označavanje dovoljan jedan prolaz po indeksima unatrag (kad dođemo do čvora, svi njegovi roditelji već su obrađeni), a za zbijanje jedan prolaz unaprijed (djeca su već dobila nove indekse). Nema rekurzije ni stoga. Isto čišćenje pozivamo i kad god u bazenu ostane premalo mjesta, kao osigurač.</p>
<h3>7. Memorija i vrijeme</h3>
<p>Neka je $h$ dubina stabla ($h \approx 80$–$110$ za $L \approx 2^{62}$). $\text{razdvoji}$ stvara najviše $h + 1$ čvorova, $\text{spoji}$ najviše zbroj duljina desnog ruba prvog i lijevog ruba drugog stabla. Naredba radi najviše dva razdvajanja i dva spajanja, dakle $O(h)$ čvorova. Izmjereno: u najgorem našem testu ($10^4$ naredbi nad datotekom od $\approx 2^{62}$ znakova, naizmjence <code>cut</code> i <code>paste</code>) nastane oko $2.2 \cdot 10^6$ čvorova, tj. $\approx 52$ MiB uz $24$ bajta po čvoru. Bazen ima mjesta za $4.2 \cdot 10^6$ čvorova ($\approx 100$ MiB adresnog prostora, stvarno se zauzme samo korišteni dio), a spremnik, dnevnik i ulaz zajedno imaju nekoliko MiB.</p>
<p>Vrijeme: svaka naredba $O(h) = O(\log L)$ očekivano, <code>print</code> još i duljinu ispisa, a drugo pokretanje dodatno ponovi najviše $10^4$ naredbi iz dnevnika. Ukupno</p>
$$O\big((n_1 + n_2) \log L + S_{\text{ulaz}} + S_{\text{ispis}}\big),$$
<p>što je u praksi ispod $0.1$ s.</p>
<h3>8. Zamke</h3>
<ul>
<li>Položaji do $2^{63} - 1$: čitaj ih i računaj u $64$-bitnom tipu; u pogledu su pomak i duljina $32$-bitni jer je spremnik kratak.</li>
<li>Slučajni broj mora biti $64$-bitni (težine su do $2^{63}$); <code>rand()</code> nije dovoljan.</li>
<li><code>cut</code> je jedna verzija, a ne dvije; <code>copy</code> ne stvara verziju i ne briše mogućnost <code>redo</code>.</li>
<li><code>undo</code> na početnoj verziji i <code>redo</code> na posljednjoj ne rade ništa, ali ih svejedno treba zapisati u dnevnik onako kako su zadani – pri ponovnom izvođenju opet neće napraviti ništa.</li>
<li>Upisani nizovi mogu sadržavati znamenke, zareze i slova naredbi; bez zapisane duljine dnevnik se ne bi mogao jednoznačno pročitati.</li>
<li>Nakon <code>deserialize</code> međuspremnik je prazan, a povijest ima točno dvije verzije.</li>
<li>Dubina rekurzije u $\text{razdvoji}$, $\text{spoji}$ i ispisu je dubina stabla (stotinjak), pa stog nije problem; čišćenje je namjerno iterativno jer čvorova ima milijune.</li>
</ul>
''',
    'verified': r'''uzorci 2/2 (u drugom je uzorku službeni niz <code>serialize:aabcbcbcdf</code> zamijenjen ispisom našeg rješenja, jer svako rješenje čita samo vlastiti format; checker prihvaća bilo koji valjani odgovor na <code>serialize</code>); 300 slučajnih malih testova (prva i druga pokretanja, duljine i do $2^{63} - 1$) protiv sporog modela s nebalansiranim užetom; <code>run_twice.py</code>: 300 pravih dvostrukih pokretanja (ispis prvog pokretanja ulazi u <code>deserialize</code> drugog, a rezultat se uspoređuje s modelom koji nastavlja iz stvarnog stanja datoteke) i 4 velika para pokretanja ($n = 10^4$, datoteka $\approx 2^{62}$ znakova): najviše $0.07$ s i $37$ MiB, serijalizacija najviše $1.2 \cdot 10^6$ znakova; 6 velikih testova u <code>stress.py</code> najviše $0.07$ s (ograničenje $1$ s, $150$ MiB).''',
}
