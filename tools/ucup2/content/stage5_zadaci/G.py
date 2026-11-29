# -*- coding: utf-8 -*-
PROBLEM = {
    'letter': 'G',
    'title': 'Good and Lucky Matrices',
    'title_hr': 'Dobre i sretne matrice',
    'slug': 'G_good_and_lucky_matrices',
    'tl': '2 s',
    'ml': '1024 MiB',
    'statement': r'''
<p><strong>Ovo je zadatak s dva pokretanja:</strong> tvoje će se rješenje na svakom testu izvršiti dvaput. Pojedinosti su u nastavku teksta i u opisu ulaza.</p>
<p>Kvadratna binarna matrica je <em>dobra</em> ako i samo ako joj je determinanta neparna.</p>
<p>Binarna matrica veličine $n \times n$ je <em>sretna</em> ako i samo ako dolje opisani pohlepni algoritam sparivanja uspješno pronađe sparivanje veličine $n$. Algoritam čita matricu redak po redak, odozgo prema dolje. U svakom retku, ako postoji jedinica u stupcu koji dosad nije bio odabran, algoritam pohlepno odabire najljeviji takav stupac.</p>
<p>Tvoj je zadatak usporediti broj dobrih i broj sretnih matrica veličine $n \times n$. Da bi to učinio, moraš konstruirati bijekciju između manjeg skupa i jednakobrojnog podskupa većeg skupa.</p>
<h3>Ulaz</h3>
<p>Pri svakom pokretanju prvi redak sadrži cijeli broj $t$: broj testnih primjera. Slijede testni primjeri.</p>
<p>Prvi redak svakog testnog primjera sadrži niz znakova „<code>good</code>” ili „<code>lucky</code>” koji označava vrstu matrice (dobra, odnosno sretna).</p>
<p>Sljedeći redak sadrži jedan cijeli broj $n$ ($1 \le n \le 2000$): veličinu matrice.</p>
<p>Zatim slijedi $n$ redaka: $i$-ti od njih sadrži binarni niz duljine točno $n$ koji opisuje $i$-ti redak matrice.</p>
<p>Matrice koje tvoj program dobije pri drugom pokretanju bit će točno one matrice koje je tvoj program ispisao pri prvom pokretanju, istim redoslijedom.</p>
<p>Zajamčeno je da zbroj vrijednosti $n$ po svim testnim primjerima nije veći od $2000$.</p>
<h3>Izlaz</h3>
<p>Pri svakom pokretanju moraš ispisati $t$ odgovora. Svaki odgovor je ili jedan cijeli broj $-1$ ispisan u zasebnom retku ili matrica suprotne vrste, zapisana slično kao na ulazu: redak s veličinom $n$, a zatim $n$ redaka koji opisuju retke matrice.</p>
<p>Preslikavanje koje tvoj program ostvaruje mora biti bijekcija. Drugim riječima, svaka matrica ispisana pri drugom pokretanju mora biti praslika odgovarajuće matrice iz prvog pokretanja. Osim toga, broj odgovora $-1$ ne smije biti veći od razlike veličina skupova.</p>
<p>Formalno: ako je pri prvom pokretanju tvoj odgovor za matricu $A$ neke vrste bila matrica $B$, a pri drugom pokretanju tvoj odgovor za matricu $B$ suprotne vrste bila matrica $C$, tada mora vrijediti $A = C$. Dodatno, za svaki $n$ i svaku vrstu matrice neka je $U$ skup svih matrica $n \times n$ te vrste, a $V$ skup matrica $n \times n$ druge vrste. Tada smiješ odgovoriti $-1$ za najviše $\max(|U| - |V|, 0)$ različitih matrica iz $U$.</p>
<h3>Primjeri</h3>
<p>Prvo pokretanje – ulaz:</p>
<pre>3
lucky
2
11
11
good
2
11
01
lucky
2
01
10</pre>
<p>Prvo pokretanje – izlaz:</p>
<pre>2
11
10
2
11
01
2
01
10</pre>
<p>Drugo pokretanje – ulaz:</p>
<pre>3
good
2
11
10
lucky
2
11
01
good
2
01
10</pre>
<p>Drugo pokretanje – izlaz:</p>
<pre>2
11
11
2
11
01
2
01
10</pre>
''',
    'hints': [
        r'''
<p>Prvo prebroji obje vrste matrica. Dobru matricu gradi redak po redak: koliko izbora ima $i$-ti redak ako mora biti linearno nezavisan od prethodnih? Sretnu matricu također gradi redak po redak: koliko izbora ima $i$-ti redak ako među još slobodnim stupcima mora imati barem jednu jedinicu? Usporedi dva umnoška – hoće li ti odgovor $-1$ ikad trebati?</p>
''',
        r'''
<p>Pohlepno sparivanje „redak $i$ uzima prvi slobodni stupac s jedinicom” jako podsjeća na odabir pivota u Gaussovoj eliminaciji. Pokreni eliminaciju nad dobrom matricom <em>bez zamjene redaka</em>: pivot retka $i$ neka bude prvi još neiskorišteni stupac u kojem (trenutni) redak $i$ ima jedinicu. Zašto takav stupac uvijek postoji?</p>
''',
        r'''
<p>Sama eliminacija uništava informaciju, pa odgovor ne može biti njezin završni rezultat. Umjesto toga, svaku ćeliju „zamrzni” u odgovor u trenutku kad je posljednji put zanimljiva: u koraku $i$ zapiši redak $i$ na slobodnim stupcima i cijeli pivotni stupac od retka $i$ nadolje – i to <em>prije</em> nego što ga eliminacija poništi. Uvjeri se da je svaka ćelija zapisana točno jednom, da je dobivena matrica sretna s istim sparivanjem te da iz zapisanog pivotnog stupca možeš pročitati koje si retke xor-ao, pa postupak odmotati unatrag.</p>
''',
    ],
    'tips': [
        r'''Kad zadatak traži bijekciju između dva skupa, najprije ih prebroji „korak po korak”. Ako oba brojanja daju umnožak s istim faktorima u istom redoslijedu, bijekcija se obično dobije tako da se $i$-ti izbor jedne konstrukcije preslika u $i$-ti izbor druge.''',
        r'''Injektivno preslikavanje između dva konačna skupa jednake veličine automatski je bijekcija. Zato je često dovoljno dokazati da se postupak može odmotati unatrag (lijevi inverz), a surjektivnost dolazi „besplatno” iz brojanja.''',
        r'''Postupak koji gubi informaciju (ovdje eliminacija koja poništava stupac) postaje reverzibilan ako vrijednost zapišeš <em>prije</em> nego što je prebrišeš – zapisani bit ujedno govori je li operacija uopće izvedena.''',
        r'''Gaussova eliminacija nad $GF(2)$ s recima spremljenima kao nizovi 64-bitnih riječi (ili <code>bitset</code>) košta $O(n^3/64)$, što za $n = 2000$ iznosi tek nekoliko desetaka milijuna operacija.''',
    ],
    'solution': r'''
<p><strong>Brojanje.</strong> Dobrih i sretnih matrica $n \times n$ uvijek ima jednako mnogo. Dobru matricu gradimo redak po redak: svaki novi redak ne smije ležati u linearnom prostoru razapetom prethodnim recima, pa je dobrih matrica</p>
$$(2^n - 2^0)(2^n - 2^1) \cdots (2^n - 2^{n-1}).$$
<p>Sretna matrica: u prvom retku mora biti barem jedna jedinica, a stupac sparen s prvim retkom ispod toga može biti proizvoljan; isto ponovimo na preostaloj matrici $(n-1) \times (n-1)$. Sretnih matrica je</p>
$$(2^n - 1) \cdot 2^{n-1} \cdot (2^{n-1} - 1) \cdot 2^{n-2} \cdots (2 - 1) \cdot 2^0,$$
<p>što je isti broj. Dakle odgovor $-1$ nikad nije potreban.</p>
<p><strong>Kako riješiti zadatak?</strong> „Ružniji” način: dobre matrice $\leftrightarrow$ nizovi binarnih blokova $\leftrightarrow$ sretne matrice; traži četiri pretvorbe, ali radi. Zamišljeno rješenje pretvara dobre matrice u sretne (i obratno) izravno, pa su potrebna samo dva postupka.</p>
<p><strong>Dobra $\to$ sretna.</strong> Pokrenemo Gaussovu eliminaciju, ali ne zamjenjujemo retke. Umjesto toga, za svaki redak $i$ nađemo prvi još neiskorišteni stupac $j$ s $A_{i,j} = 1$. Sada u odgovor „zamrznemo” sljedeće vrijednosti: $A_{i,k}$ za svaki neiskorišteni stupac $k$ i $A_{r,j}$ za svaki $r \ge i$. Zatim nastavimo uobičajenim korakom eliminacije: osiguramo da su nove vrijednosti $A_{r,j}$ jednake nuli za sve $r \gt i$. Uoči da smo te elemente matrice već zamrznuli u odgovor. Rezultat je sretna matrica u kojoj je $i \to j$ upravo pohlepno sparivanje.</p>
<p><strong>Sretna $\to$ dobra.</strong> Rekonstruiramo pohlepno sparivanje i zatim gornji postupak izvedemo unatrag, počevši od donjih redaka prema gornjima. Postupak je namjerno napravljen tako da bude reverzibilan: pamtimo $A_{r,j}$ prije xor-operacija nad recima, pa znamo jesmo li ih tijekom eliminacije doista izveli.</p>
<p>S recima spremljenima kao bitovne maske složenost je $O(n^3/64)$.</p>
''',
    'detailed': r'''
<h3>1. Što se zapravo traži</h3>
<p>Program dobiva matricu jedne vrste i mora ispisati matricu druge vrste. Pri drugom pokretanju dobiva točno ono što je ispisao i mora vratiti polaznu matricu. Program ne zna (i ne treba znati) koje je pokretanje u tijeku: dovoljno je napisati dvije funkcije, $G$: dobre $\to$ sretne i $H$: sretne $\to$ dobre, koje su jedna drugoj inverzne u oba smjera ($H(G(A)) = A$ za svaku dobru $A$ i $G(H(B)) = B$ za svaku sretnu $B$), i primijeniti onu koju traži riječ <code>good</code>/<code>lucky</code> na ulazu.</p>
<p>Sve računamo nad poljem $GF(2)$, tj. s bitovima u kojima je zbrajanje operacija xor. Determinanta cjelobrojne $0/1$ matrice je neparna točno onda kad je determinanta iste matrice nad $GF(2)$ jednaka $1$, a to vrijedi točno onda kad su retci linearno nezavisni nad $GF(2)$ (nijedan neprazan podskup redaka nema xor jednak nul-retku). Takvu matricu zovemo <em>regularnom</em>. Dakle: dobra $=$ regularna nad $GF(2)$.</p>
<h3>2. Dobrih i sretnih matrica ima jednako</h3>
<p><strong>Dobre.</strong> Biramo retke redom. Prvih $i-1$ redaka je linearno nezavisno, pa razapinju prostor od $2^{i-1}$ vektora (svaki podskup redaka daje drugačiji xor). Redak $i$ smije biti bilo koji od $2^n$ vektora osim tih $2^{i-1}$. Broj dobrih matrica je</p>
$$\prod_{i=1}^{n} \left(2^n - 2^{i-1}\right).$$
<p><strong>Sretne.</strong> Opet biramo retke redom. Prije retka $i$ pohlepni algoritam je iskoristio točno $i-1$ stupaca (inače je već propao), pa je slobodnih $n-i+1$. Redak $i$ na slobodnim stupcima smije imati bilo što osim samih nula ($2^{n-i+1} - 1$ mogućnosti), a na $i-1$ iskorištenih stupaca bilo što ($2^{i-1}$ mogućnosti). Koji će stupac biti uzet ovisi samo o dosad odabranim recima, pa se izbori množe:</p>
$$\prod_{i=1}^{n} \left(2^{n-i+1} - 1\right) \cdot 2^{i-1} = \prod_{i=1}^{n} \left(2^n - 2^{i-1}\right).$$
<p>Faktori se podudaraju član po član. Zato je $\max(|U| - |V|, 0) = 0$ za obje vrste: odgovor $-1$ nikad nije dopušten i moramo konstruirati pravu bijekciju između svih dobrih i svih sretnih matrica. Podudaranje faktora ujedno sugerira kako: $i$-ti redak dobre matrice „izvan prostora prethodnih redaka” treba prevesti u $i$-ti redak sretne matrice „ne-nula na slobodnim stupcima”. Upravo to radi Gaussova eliminacija.</p>
<h3>3. Preslikavanje $G$: dobra $\to$ sretna</h3>
<p>Neka je $A$ dobra matrica. Održavamo radnu kopiju (i dalje je zovemo $A$), skup iskorištenih stupaca (na početku prazan) i matricu odgovora $B$. Za $i = 1, 2, \dots, n$:</p>
<ol>
<li><strong>Pivot.</strong> Neka je $j_i$ najljeviji neiskorišteni stupac u kojem trenutni redak $i$ ima jedinicu.</li>
<li><strong>Zamrzavanje.</strong> Zapišemo $B_{i,k} = A_{i,k}$ za svaki neiskorišteni stupac $k$ (uključujući $k = j_i$) i $B_{r,j_i} = A_{r,j_i}$ za svaki $r \gt i$.</li>
<li><strong>Eliminacija.</strong> Za svaki $r \gt i$ s $A_{r,j_i} = 1$ redak $r$ zamijenimo s (redak $r$) xor (redak $i$). Nakon toga je $A_{r,j_i} = 0$ za sve $r \gt i$.</li>
<li>Stupac $j_i$ proglasimo iskorištenim.</li>
</ol>
<p>To je obična Gaussova eliminacija u kojoj se retci ne zamjenjuju, nego pivot „šeta” po stupcima. Označimo s $A^{(s)}$ radnu matricu nakon $s$ koraka ($A^{(0)}$ je ulaz) i s $U_i = \{j_1, \dots, j_{i-1}\}$ skup stupaca iskorištenih prije koraka $i$.</p>
<p><strong>Tvrdnja 1 (pivot uvijek postoji).</strong> Prije koraka $i$ svi retci $r \ge i$ imaju nule u svim stupcima iz $U_i$: korak $s \lt i$ poništio je stupac $j_s$ u svim recima ispod $s$, a kasniji koraci $s' \gt s$ tim recima dodaju samo retke $s' \gt s$, koji u stupcu $j_s$ već imaju nulu. Nadalje, xor jednog retka u drugi ne mijenja linearnu nezavisnost redaka, pa je radna matrica cijelo vrijeme regularna i redak $i$ nije nul-redak. Kako su mu svi iskorišteni stupci nula, ima jedinicu u nekom neiskorištenom stupcu. $\blacksquare$</p>
<p><strong>Tvrdnja 2 (svaka ćelija $B$ zapisana je točno jednom).</strong> Stupci $j_1, \dots, j_n$ su različiti, pa je svaki stupac $c$ pivot točno jednog retka; označimo ga $p(c)$. Ćelija $(r, c)$ s $r \ge p(c)$ zapisuje se u koraku $p(c)$ (kao dio pivotnog stupca, odnosno pivotnog retka kad je $r = p(c)$). Ćelija s $r \lt p(c)$ zapisuje se u koraku $r$, jer je tada stupac $c$ još neiskorišten. U drugim koracima se ta ćelija ne zapisuje: korak $r$ zapisuje redak $r$ samo na stupcima slobodnim u tom trenutku, a korak $p(c)$ stupac $c$ samo od retka $p(c)$ nadolje. $\blacksquare$</p>
<p><strong>Tvrdnja 3 ($B$ je sretna, s istim sparivanjem $i \to j_i$).</strong> Indukcijom po $i$ pokazujemo da pohlepni algoritam na $B$ u retku $i$ odabire stupac $j_i$. Ako je u prethodnim recima odabrao $j_1, \dots, j_{i-1}$, slobodni stupci su mu upravo oni izvan $U_i$. Na tim stupcima je $B_{i,k} = A^{(i-1)}_{i,k}$ (zapisano u koraku $i$), a najljevija jedinica retka $i$ matrice $A^{(i-1)}$ među slobodnim stupcima je po definiciji u stupcu $j_i$. Pohlepni algoritam zato u svakom retku nalazi stupac i sparivanje ima veličinu $n$. $\blacksquare$</p>
<h3>4. Preslikavanje $H$: sretna $\to$ dobra</h3>
<p>Neka je $B = G(A)$. Želimo iz same matrice $B$ vratiti $A$. Ključno je uočiti što sve iz $B$ možemo pročitati:</p>
<ul>
<li><strong>Pivote.</strong> Po tvrdnji 3, $j_1, \dots, j_n$ su upravo pohlepno sparivanje matrice $B$, a time znamo i skupove $U_i$.</li>
<li><strong>Završnu matricu eliminacije $T = A^{(n)}$.</strong> Korak $s$ mijenja samo retke ispod $s$, pa se redak $i$ nakon koraka $i-1$ više ne mijenja: $T_i = A^{(i-1)}_i$. Taj redak na stupcima iz $U_i$ ima nule (tvrdnja 1), a na ostalima je upravo ono što je zamrznuto: $T_{i,k} = B_{i,k}$ za $k \notin U_i$.</li>
<li><strong>Koje su xor-operacije izvedene.</strong> U koraku $i$ redak $r \gt i$ je xor-an s retkom $i$ točno onda kad je $A^{(i-1)}_{r,j_i} = 1$, a ta je vrijednost zamrznuta kao $B_{r,j_i}$.</li>
</ul>
<p>Xor je sam sebi inverz, pa korak $i$ poništavamo tako da ponovno xor-amo iste retke istim retkom $i$. Postupak $H$:</p>
<ol>
<li>Pohlepnim sparivanjem na $B$ odredi $j_1, \dots, j_n$ i pritom složi $T$: redak $i$ je redak $i$ matrice $B$ u kojem su stupci iz $U_i$ postavljeni na nulu.</li>
<li>Za $i = n, n-1, \dots, 1$: za svaki $r \gt i$ s $B_{r,j_i} = 1$ redak $r$ zamijeni s (redak $r$) xor (redak $i$).</li>
</ol>
<p><strong>Tvrdnja 4 ($H(G(A)) = A$).</strong> Silaznom indukcijom pokazujemo da nakon obrade indeksa $i$ radna matrica postupka $H$ glasi $A^{(i-1)}$. Na početku je to $T = A^{(n)}$. Neka je prije obrade indeksa $i$ radna matrica $A^{(i)}$. Njezin redak $i$ jednak je $A^{(i-1)}_i$ (korak $i$ eliminacije ne dira redak $i$), a to je upravo redak kojim je eliminacija xor-ala. Za $r \gt i$ vrijedi $A^{(i)}_r = A^{(i-1)}_r \oplus B_{r,j_i} \cdot A^{(i-1)}_i$, pa ponovni xor istim retkom pod istim uvjetom daje $A^{(i-1)}_r$. Retci $r \le i$ se u koraku $i$ nisu mijenjali. Nakon obrade $i = 1$ dobivamo $A^{(0)} = A$. $\blacksquare$</p>
<h3>5. Zašto je to bijekcija u oba smjera</h3>
<p>Pri prvom pokretanju program može dobiti i sretnu matricu $B$ koju nikad prije nije „vidio”, pa moramo znati da je $H(B)$ dobra i da je $G(H(B)) = B$ za <em>svaku</em> sretnu $B$, ne samo za one oblika $G(A)$.</p>
<p>Po tvrdnji 4 preslikavanje $G$ ima lijevi inverz, pa je injektivno: različite dobre matrice daju različite sretne. Po odjeljku 2 skup dobrih i skup sretnih matrica su konačni i jednako veliki, a injekcija između dva konačna skupa iste veličine je bijekcija. Dakle svaka sretna matrica $B$ jest $G(A)$ za točno jednu dobru $A$; tada je $H(B) = H(G(A)) = A$ dobra i $G(H(B)) = G(A) = B$. Time su $G$ i $H$ međusobno inverzne bijekcije i oba pokretanja daju traženo, bez ijednog odgovora $-1$.</p>
<p>(Izravna provjera da je $H(B)$ regularna: u $T$ redak $i$ ima jedinicu u stupcu $j_i$ i nule u stupcima $j_1, \dots, j_{i-1}$, pa je nakon preslagivanja stupaca u poredak $j_1, \dots, j_n$ matrica gornjetrokutasta s jedinicama na dijagonali; xor-anje redaka regularnost ne kvari.)</p>
<h3>6. Primjer</h3>
<p>Neka je $A$ dobra matrica s recima $011$, $111$, $110$.</p>
<ul>
<li><strong>Korak 1.</strong> Redak 1 je $011$, prvi slobodni stupac s jedinicom je $j_1 = 2$. Zamrzavamo redak 1: $B_1 = 011$ i stupac 2 ispod njega: $B_{2,2} = 1$, $B_{3,2} = 1$. Eliminacija: redak 2 postaje $111 \oplus 011 = 100$, redak 3 postaje $110 \oplus 011 = 101$.</li>
<li><strong>Korak 2.</strong> Redak 2 je $100$, slobodni stupci su 1 i 3, pa je $j_2 = 1$. Zamrzavamo $B_{2,1} = 1$, $B_{2,3} = 0$ i $B_{3,1} = 1$. Eliminacija: redak 3 postaje $101 \oplus 100 = 001$.</li>
<li><strong>Korak 3.</strong> Redak 3 je $001$, slobodan je samo stupac 3: $j_3 = 3$, $B_{3,3} = 1$.</li>
</ul>
<p>Dobivamo $B$ s recima $011$, $110$, $111$. Pohlepno sparivanje na $B$: redak 1 uzima stupac 2, redak 2 stupac 1, redak 3 stupac 3 – isti pivoti.</p>
<p>Obrat: $T$ ima retke $011$ (ništa nije iskorišteno), $100$ (iz $110$ brišemo stupac 2) i $001$ (iz $111$ brišemo stupce 1 i 2). Za $i = 3$ nema redaka ispod. Za $i = 2$ ($j_2 = 1$): $B_{3,1} = 1$, pa redak 3 postaje $001 \oplus 100 = 101$. Za $i = 1$ ($j_1 = 2$): $B_{2,2} = 1$, redak 2 postaje $100 \oplus 011 = 111$; $B_{3,2} = 1$, redak 3 postaje $101 \oplus 011 = 110$. Dobili smo natrag $011$, $111$, $110$.</p>
<h3>7. Implementacija i složenost</h3>
<ul>
<li>Svaki redak spremamo kao $\lceil n/64 \rceil$ 64-bitnih riječi, a skup neiskorištenih stupaca kao još jednu takvu masku. Prvi slobodni stupac s jedinicom nalazimo operacijom „i” nad retkom i maskom te brojanjem nula na početku prve ne-nul riječi; zamrzavanje retka je $B_i \mathrel{|}= A_i \mathbin{\&} \text{maska}$.</li>
<li>U smjeru $G$ pivotni stupac zamrzavamo u istoj petlji u kojoj eliminiramo: ako je $A_{r,j} = 1$, postavimo $B_{r,j} = 1$ i xor-amo redak (nule su u $B$ već upisane inicijalizacijom).</li>
<li>U smjeru $H$ matricu $T$ gradimo tijekom pohlepnog sparivanja, a zatim idemo od $i = n$ prema $1$. Redoslijed je bitan: redak $i$ smije se koristiti tek dok je još jednak $T_i$, a mijenjaju ga tek obrade indeksa manjih od $i$.</li>
<li>Oba smjera izvode najviše $n(n-1)/2$ xor-ova redaka, svaki u $n/64$ operacija nad riječima: ukupno $O(n^3/64)$, za $n = 2000$ oko $6 \cdot 10^7$ operacija. Memorija je $O(n^2/8)$ bajtova. Ograničenje na zbroj $n$ znači da je najgori slučaj jedna matrica $2000 \times 2000$.</li>
<li>Rubni slučaj $n = 1$: jedina dobra i jedina sretna matrica je $(1)$ i preslikava se u samu sebe.</li>
<li>Ulaz čitaj brzo (redak je niz od $n$ znakova), a izlaz sastavi u jednom nizu znakova; ukupno se ispisuje do $4 \cdot 10^6$ znakova.</li>
</ul>
''',
    'verified': r'''uzorci 2/2 (oba pokretanja); 300 slučajnih malih testova ($t \le 4$, $n \le 70$, obje vrste matrica) protiv naivne $O(n^3)$ izvedbe u Pythonu, pri čemu <code>check.py</code> dodatno provjerava da je ispisana matrica suprotne vrste i da drugo pokretanje <code>sol.cpp</code> na ispisanom vraća polaznu matricu; iscrpna provjera <code>bijection.py</code> za $n \le 4$ (svih $20160$ dobrih i $20160$ sretnih matrica $4 \times 4$: odgovori su ispravne vrste, međusobno različiti i drugo pokretanje vraća polaznu matricu); 3 velika testa s $n = 2000$ (slučajna dobra, slučajna sretna, matrica samih jedinica; najviše $0.09$ s uz ograničenje $2$ s), za koje je provjereno i drugo pokretanje.''',
}
