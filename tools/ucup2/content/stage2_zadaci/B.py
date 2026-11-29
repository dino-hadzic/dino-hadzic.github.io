# -*- coding: utf-8 -*-
"""2nd Universal Cup – Stage 2: SPb – zadatak B (I Flipped The Calendar...)."""

PROBLEM = {
    'letter': 'B',
    'title': 'I Flipped The Calendar...',
    'title_hr': 'Listao sam kalendar...',
    'slug': 'B_i_flipped_the_calendar',
    'tl': '2 s',
    'ml': '512 MiB',
    'statement': r'''
<p>Listajući kalendar, Nikolaj se zapitao: koliko redaka ima kalendar za određenu godinu?</p>
<p>Kalendar se sastoji od $12$ listova, od kojih svaki odgovara jednom mjesecu, od siječnja do prosinca. Na svakom su listu ispisani svi dani dotičnog mjeseca. Dani su na svakom listu raspoređeni u retke po tjednima: dani istog tjedna nalaze se u istom retku, a dani različitih tjedana u različitim recima. U ovom kalendaru tjedan počinje ponedjeljkom.</p>
<p>Na primjer, ako mjesec ima $31$ dan i prvi dan mjeseca je nedjelja (kao u siječnju 2023.), tada će na listu kalendara za taj mjesec biti šest redaka:</p>
<pre>
                   1
 2  3  4  5  6  7  8
 9 10 11 12 13 14 15
16 17 18 19 20 21 22
23 24 25 26 27 28 29
30 31
</pre>
<p>Podsjetimo: u prijestupnoj godini veljača ima $29$ dana, a u neprijestupnoj $28$ dana. Godina je prijestupna ako je njezin broj djeljiv s $400$ ili je djeljiv s $4$, ali nije djeljiv sa $100$. Na primjer, godine $2000$, $2004$ i $2040$ su prijestupne, a $1900$, $1982$ i $2039$ nisu.</p>
<h3>Ulaz</h3>
<p>U prvom retku nalazi se broj godine $y$ ($1970 \le y \le 2037$).</p>
<h3>Izlaz</h3>
<p>Ispiši broj redaka u kalendaru za zadanu godinu.</p>
<h3>Primjer</h3>
<p>Ulaz:</p>
<pre>
2023
</pre>
<p>Izlaz:</p>
<pre>
63
</pre>
''',
    'hints': [
        r'''
<p>Nemoj brojiti retke, nego nešto što se s recima podudara jedan-na-jedan. Svaki redak ima svoj prvi (krajnje lijevi) dan. Koji dani u godini mogu biti prvi u svom retku?</p>
''',
        r'''
<p>Redak počinje ili ponedjeljkom (početak tjedna) ili prvim danom mjeseca (početak lista). Dakle treba prebrojiti dane koji su ponedjeljak <em>ili</em> prvi u mjesecu – pazi da dan koji je oboje brojiš samo jednom.</p>
''',
        r'''
<p>Preostaje saznati koji je dan u tjednu 1. siječnja godine $y$. Ograničenje $1970 \le y \le 2037$ nije slučajno: ili upotrijebi ugrađene funkcije za datume, ili kreni od poznatog datuma (1. siječnja 1970. bio je četvrtak) i pomiči se godinu po godinu za $365$ ili $366$ dana modulo $7$.</p>
''',
    ],
    'tips': [
        r'''Umjesto da brojiš objekte (retke), nađi u svakom objektu jednog jedinstvenog „predstavnika” (ovdje prvi dan retka) i broji predstavnike – bijekcija često pretvori nezgodno prebrojavanje u jednostavan uvjet po elementu.''',
        r'''Kad su ograničenja sićušna (ovdje najviše $68$ godina po $366$ dana), simuliraj dan po dan umjesto da izvodiš zatvorenu formulu – manje je mjesta za pogrešku za jedan.''',
        r'''Dan u tjednu je samo broj dana od nekog poznatog datuma modulo $7$: obična godina pomiče dan u tjednu za $365 \bmod 7 = 1$, prijestupna za $366 \bmod 7 = 2$. Polazni datum uvijek možeš provjeriti na primjeru iz teksta zadatka.''',
        r'''Neobične granice u ulazu često nešto poručuju: $1970$ i $2037$ su granice 32-bitnog Unixova vremena, što znači da ugrađene funkcije za datume ovdje sigurno rade.''',
    ],
    'solution': r'''
<p>Prema službenom rješenju. Zanima nas broj dana u godini koji su ponedjeljak ili prvi dan u mjesecu. Ako za neki dan vrijedi oboje, i dalje ga brojimo točno jednom.</p>
<p>Mogu se upotrijebiti ugrađene funkcije za datum i vrijeme; autori su bili ljubazni pa su ograničenjem $y \le 2037$ isključili „problem 2038. godine”. Druga mogućnost je brojiti dane od 1. siječnja: treba samo odrediti na koji dan u tjednu pada 1. siječnja zadane godine.</p>
''',
    'detailed': r'''
<h3>1. Što zapravo brojimo</h3>
<p>Kalendar ima $12$ listova, a na svakom listu dani mjeseca stoje u recima tako da je svaki redak jedan tjedan od ponedjeljka do nedjelje (prvi i zadnji redak lista mogu biti nepotpuni). Traži se zbroj brojeva redaka svih $12$ listova. Retke bismo mogli brojiti izravno, ali lakše je naći nešto jednostavnije što se s recima podudara jedan-na-jedan.</p>
<p><strong>Tvrdnja.</strong> Broj redaka kalendara jednak je broju dana u godini koji su <em>ponedjeljak ili prvi dan u mjesecu</em> (dan koji je oboje broji se jednom).</p>
<p><em>Dokaz.</em> Svaki redak je neprazan, pa ima svoj krajnje lijevi dan; nazovimo ga <em>početkom retka</em>. Svaki dan leži u točno jednom retku, pa različiti reci imaju različite početke. Dovoljno je zato pokazati da je dan početak retka točno onda kad je ponedjeljak ili prvi u mjesecu.</p>
<ul>
<li>Neka je dan $D$ početak retka. Ako $D$ nije ponedjeljak, onda dan prije njega pripada istom tjednu. Da je taj prethodni dan u istom mjesecu, bio bi na istom listu i u istom retku, lijevo od $D$ – a to je nemoguće jer je $D$ krajnje lijevi. Zato je prethodni dan u prošlom mjesecu, tj. $D$ je prvi dan mjeseca.</li>
<li>Obratno, ako je $D$ ponedjeljak, svi raniji dani pripadaju ranijim tjednima, dakle drugim recima, pa je $D$ prvi u svom retku. Ako je $D$ prvi dan mjeseca, na njegovu listu nema ranijih dana, pa je opet prvi u svom retku.</li>
</ul>
<p>Reci i njihovi počeci su dakle u bijekciji (podudaranju jedan-na-jedan), a počeci su upravo dani iz tvrdnje. $\square$</p>
<p>Napomena o dvostrukom brojanju: ako je prvi dan mjeseca ujedno ponedjeljak, on otvara samo jedan redak (prvi redak lista je tada potpun). Zato u kodu stoji jedan uvjet „prvi u mjesecu <em>ili</em> ponedjeljak”, a ne dva odvojena brojača.</p>
<h3>2. Dan u tjednu za 1. siječnja</h3>
<p>Da bismo za svaki dan godine znali je li ponedjeljak, dovoljno je znati dan u tjednu za 1. siječnja godine $y$; svaki sljedeći dan je jednostavno sljedeći dan u tjednu. Dane u tjednu označimo brojevima $0, 1, \ldots, 6$, gdje je $0$ ponedjeljak, a $6$ nedjelja. „Sljedeći dan” je tada zbrajanje jedinice modulo $7$ (ostatak pri dijeljenju sa $7$), a pomak za $k$ dana je zbrajanje $k$ modulo $7$.</p>
<p>Krenemo od poznatog datuma: 1. siječnja 1970. bio je četvrtak, tj. broj $3$. Od 1. siječnja godine $g$ do 1. siječnja godine $g+1$ prođe cijela godina $g$, dakle $365$ ili $366$ dana, ovisno o tome je li $g$ prijestupna. Budući da je $365 = 52 \cdot 7 + 1$ i $366 = 52 \cdot 7 + 2$, obična godina pomakne dan u tjednu za jedan, a prijestupna za dva. Petljom po godinama $g = 1970, \ldots, y - 1$ dobijemo dan u tjednu za 1. siječnja godine $y$.</p>
<p>Prijestupnost se provjerava točno kako piše u zadatku:</p>
$$g \bmod 400 = 0 \ \text{ ili } \ (g \bmod 4 = 0 \ \text{ i } \ g \bmod 100 \ne 0).$$
<p>U rasponu $1970$–$2037$ jedina godina djeljiva sa $100$ je $2000$, a ona je djeljiva i s $400$, pa bi ovdje prošao i uvjet „djeljiva s $4$” – no puno pravilo nije ništa teže napisati.</p>
<p><em>Kako provjeriti polazni datum ako ga ne znaš napamet?</em> Tekst zadatka kaže da je 1. siječnja 2023. bila nedjelja (broj $6$). Od 1970. do 2023. prođu $53$ godine, od kojih je $13$ prijestupnih ($1972, 1976, \ldots, 2020$). Ukupan pomak je $53 + 13 = 66$, a $66 \bmod 7 = 3$. Dakle 1. siječnja 1970. bio je $6 - 3 = 3$, četvrtak. Jednako dobro možemo krenuti izravno od 2023. i ići unatrag ili unaprijed.</p>
<h3>3. Brojanje</h3>
<p>Pripremimo duljine mjeseci $31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31$ i veljači stavimo $29$ ako je $y$ prijestupna. Zatim prođemo sve dane godine redom, mjesec po mjesec, držeći u varijabli trenutni dan u tjednu:</p>
<ul>
<li>ako je dan prvi u mjesecu ili je dan u tjednu $0$ (ponedjeljak), povećamo odgovor za $1$;</li>
<li>dan u tjednu povećamo za $1$ modulo $7$.</li>
</ul>
<p>Važno je da se dan u tjednu <em>ne</em> vraća na početak pri prelasku u novi mjesec – tjedni teku neprekidno kroz cijelu godinu.</p>
<h3>4. Primjer: $y = 2023$</h3>
<p>1. siječnja 2023. je nedjelja. Godina ima $365 = 52 \cdot 7 + 1$ dana, pa se svaki dan u tjednu pojavi $52$ puta, osim onoga kojim godina počinje (nedjelja), koji se pojavi $53$ puta. Ponedjeljaka je dakle $52$. Prvih dana u mjesecu je $12$. Prvi dani mjeseci redom padaju na: nedjelju, srijedu, srijedu, subotu, ponedjeljak, četvrtak, subotu, utorak, petak, nedjelju, srijedu, petak. Samo je 1. svibnja ponedjeljak, pa je odgovor</p>
$$52 + 12 - 1 = 63,$$
<p>što se slaže s primjerom. Po mjesecima to izgleda ovako: $6, 5, 5, 5, 5, 5, 6, 5, 5, 6, 5, 5$ redaka (siječanj ima šest redaka, kao na slici u zadatku).</p>
<h3>5. Druga mogućnost: formula po mjesecu</h3>
<p>Isti broj može se dobiti i bez prolaska po danima. Neka mjesec ima $d$ dana i neka je $w \in \{0, \ldots, 6\}$ dan u tjednu njegova prvog dana. Zamislimo da ispred prvog dana stoji $w$ praznih polja; tada je ukupno $w + d$ polja koja se slažu po $7$ u redak, pa je broj redaka</p>
$$\left\lceil \frac{w + d}{7} \right\rceil.$$
<p>Za siječanj 2023. to je $\lceil (6 + 31)/7 \rceil = 6$. Iz formule se vidi i da mjesec ima između $4$ i $6$ redaka: četiri samo kad veljača od $28$ dana počinje ponedjeljkom (npr. veljača 2010.). Dan u tjednu prvog dana sljedećeg mjeseca je $(w + d) \bmod 7$. Ovo je ekvivalentno brojanju iz tvrdnje, ali kod koji ide dan po dan teže je pogriješiti.</p>
<h3>6. Ugrađene funkcije i „problem 2038. godine”</h3>
<p>Dan u tjednu može se dobiti i iz standardne biblioteke: u Pythonu <code>datetime.date(y, 1, 1).weekday()</code> vraća upravo $0$ za ponedjeljak, a u C/C++-u <code>mktime</code> popuni polje <code>tm_wday</code> ($0$ je nedjelja). Te se funkcije oslanjaju na Unixovo vrijeme – broj sekundi od ponoći 1. siječnja 1970. Kad se taj broj čuva u 32-bitnom cijelom broju s predznakom, on prelazi najveću vrijednost $2^{31} - 1$ u siječnju 2038. („problem 2038. godine”), pa na takvim sustavima kasniji datumi daju pogrešne rezultate. Ograničenje $1970 \le y \le 2037$ odabrano je upravo tako da cijela zadana godina stane u taj raspon, tj. da ugrađene funkcije sigurno rade. U našem kodu ih ne koristimo, pa ta opasnost ni ne postoji.</p>
<h3>7. Rubni slučajevi i složenost</h3>
<ul>
<li>$y = 1970$: petlja po prethodnim godinama se ne izvrši nijednom, a dan u tjednu ostaje četvrtak.</li>
<li>Prijestupnost se koristi na dva mjesta: za pomak dana u tjednu kroz prethodne godine i za duljinu veljače u godini $y$. Lako je zaboraviti jedno od toga.</li>
<li>Prvi dan mjeseca koji je ponedjeljak broji se jednom (jedan uvjet s „ili”).</li>
<li>Odgovor je uvijek između $61$ i $64$, pa je ispis koji jako odstupa od toga siguran znak pogreške.</li>
</ul>
<p>Radimo najviše $67$ koraka po godinama i $366$ koraka po danima, dakle $O(y - 1970 + 366)$ operacija i $O(1)$ memorije – zanemarivo u odnosu na ograničenja.</p>
''',
    'verified': r'''uzorci 1/1; 300 slučajnih testova protiv brute forcea koji retke broji Pythonovim modulom <code>calendar</code> – prvih $68$ testova pokriva sve dopuštene godine $1970$–$2037$, pa je rješenje provjereno na svakom mogućem ulazu; 3 „velika” testa (godine $1970$, $2036$, $2037$) traju manje od $0.01$ s uz ograničenje $2$ s.''',
}
