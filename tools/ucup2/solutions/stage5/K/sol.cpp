// 2nd Universal Cup, Stage 5: Northern – K "Text Editor"
// Perzistentni treap (slučajno spajanje razmjerno veličinama) čiji čvorovi ne drže znakove,
// nego "pogled" (pomak, duljina) u jedan zajednički spremnik svih upisanih nizova.
// Serijalizacija: sažeti dnevnik naredbi koje mijenjaju datoteku ili međuspremnik;
// deserijalizacija ga ponovno izvede i zatim počisti nedohvatljive čvorove.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;

const int MAXN = 4200000;      // kapacitet bazena čvorova (24 B po čvoru)
const int REZERVA = 20000;     // slobodnih čvorova koje tražimo prije svake naredbe

struct Cvor {
    int l, r;      // lijevo i desno dijete (0 = prazno stablo)
    int pom, dulj; // pogled: znakovi spremnik[pom .. pom+dulj)
    ull vel;       // ukupan broj znakova u podstablu
};
static Cvor c[MAXN];
int brCvorova = 1;             // čvor 0 je prazno stablo, vel = 0
string spremnik;               // svi upisani nizovi, jedan za drugim
string dnevnik;                // sažeti zapis naredbi za serialize
vector<int> povijest;          // korijeni verzija datoteke
int tren = 0;                  // indeks trenutne verzije u povijesti
int medju = 0;                 // korijen međuspremnika

ull stanjeRng = 0x9E3779B97F4A7C15ULL;
ull rnd() {                    // xorshift64
    stanjeRng ^= stanjeRng << 13;
    stanjeRng ^= stanjeRng >> 7;
    stanjeRng ^= stanjeRng << 17;
    return stanjeRng;
}

// Novi čvor; djeca su uvijek stvorena prije roditelja, pa imaju manji indeks.
int novi(int l, int pom, int dulj, int r) {
    Cvor &x = c[brCvorova];
    x.l = l; x.r = r; x.pom = pom; x.dulj = dulj;
    x.vel = c[l].vel + (ull)dulj + c[r].vel;
    return brCvorova++;
}

// Razdvoji stablo t na prvih k znakova (a) i ostatak (b); stari čvorovi se ne mijenjaju.
void razdvoji(int t, ull k, int &a, int &b) {
    if (k == 0) { a = 0; b = t; return; }
    if (k == c[t].vel) { a = t; b = 0; return; }
    ull lijevo = c[c[t].l].vel;
    if (k <= lijevo) {
        int x; razdvoji(c[t].l, k, a, x);
        b = novi(x, c[t].pom, c[t].dulj, c[t].r);
    } else if (k >= lijevo + (ull)c[t].dulj) {
        int x; razdvoji(c[t].r, k - lijevo - c[t].dulj, x, b);
        a = novi(c[t].l, c[t].pom, c[t].dulj, x);
    } else {
        // rez prolazi kroz pogled ovog čvora: pogled se podijeli na dva kraća
        int j = (int)(k - lijevo);
        a = novi(c[t].l, c[t].pom, j, 0);
        b = novi(0, c[t].pom + j, c[t].dulj - j, c[t].r);
    }
}

// Spoji a i b (svi znakovi iz a ispred b). Korijen je iz a s vjerojatnošću vel(a)/(vel(a)+vel(b)).
int spoji(int a, int b) {
    if (!a) return b;
    if (!b) return a;
    if (rnd() % (c[a].vel + c[b].vel) < c[a].vel) {
        int x = spoji(c[a].r, b);
        return novi(c[a].l, c[a].pom, c[a].dulj, x);
    }
    int x = spoji(a, c[b].l);
    return novi(x, c[b].pom, c[b].dulj, c[b].r);
}

// Dopiši znakove [l, r) stabla t u izlaz.
void ispisi(int t, ull l, ull r, string &izlaz) {
    if (!t || l >= r) return;
    ull lijevo = c[c[t].l].vel, kraj = lijevo + (ull)c[t].dulj;
    if (l < lijevo) ispisi(c[t].l, l, min(r, lijevo), izlaz);
    ull od = max(l, lijevo), dok = min(r, kraj);
    if (od < dok) izlaz.append(spremnik, c[t].pom + (od - lijevo), dok - od);
    if (r > kraj) ispisi(c[t].r, max(l, kraj) - kraj, r - kraj, izlaz);
}

// Čišćenje: zadrži samo čvorove dohvatljive iz verzija i međuspremnika.
// Budući da djeca imaju manji indeks od roditelja, dovoljan je jedan prolaz unatrag.
void pocisti() {
    vector<char> ziv(brCvorova, 0);
    for (int x : povijest) ziv[x] = 1;
    ziv[medju] = 1;
    for (int i = brCvorova - 1; i >= 1; i--)
        if (ziv[i]) { ziv[c[i].l] = 1; ziv[c[i].r] = 1; }
    vector<int> noviIndeks(brCvorova, 0);
    int m = 1;
    for (int i = 1; i < brCvorova; i++)
        if (ziv[i]) {
            noviIndeks[i] = m;
            c[m] = c[i];
            c[m].l = noviIndeks[c[m].l];
            c[m].r = noviIndeks[c[m].r];
            m++;
        }
    for (int &x : povijest) x = noviIndeks[x];
    medju = noviIndeks[medju];
    brCvorova = m;
}

// Nova verzija datoteke: briše sve "buduće" verzije (redo više nije moguć).
void novaVerzija(int korijen) {
    povijest.resize(tren + 1);
    povijest.push_back(korijen);
    tren++;
}

void umetni(ull p, const char *s, int n) {
    int pom = (int)spremnik.size();
    spremnik.append(s, n);
    int a, b;
    razdvoji(povijest[tren], p, a, b);
    novaVerzija(spoji(spoji(a, novi(0, pom, n, 0)), b));
}
// Vrati podstablo znakova [l, r); ako je izrezi = true, stvori i verziju bez njih.
int izdvoji(ull l, ull r, bool izrezi) {
    int a, b, x, y;
    razdvoji(povijest[tren], r, x, b);
    razdvoji(x, l, a, y);
    if (izrezi) novaVerzija(spoji(a, b));
    return y;
}
void zalijepi(ull p) {
    int a, b;
    razdvoji(povijest[tren], p, a, b);
    novaVerzija(spoji(spoji(a, medju), b));
}
void ponisti() { if (tren > 0) tren--; }
void ponovi() { if (tren + 1 < (int)povijest.size()) tren++; }

// Ponovno izvedi dnevnik prvog pokretanja (format je opisan kod zapisivanja u main).
void izvediDnevnik(const string &s) {
    size_t i = 1; // s[0] je zaglavlje 'S'
    auto broj = [&]() {
        ull v = 0;
        while (i < s.size() && isdigit((unsigned char)s[i])) v = v * 10 + (s[i++] - '0');
        return v;
    };
    while (i < s.size()) {
        if (brCvorova + REZERVA > MAXN) pocisti();
        char op = s[i++];
        if (op == 'u') { ponisti(); continue; }
        if (op == 'r') { ponovi(); continue; }
        ull x = broj();
        if (op == 'p') { zalijepi(x); continue; }
        i++; // zarez
        ull y = broj();
        if (op == 'i') {
            i++; // zarez
            umetni(x, s.data() + i, (int)y);
            i += y;
        } else if (op == 'e') izdvoji(x, y, true);
        else if (op == 'c') medju = izdvoji(x, y, false);
        else medju = izdvoji(x, y, true); // 'x' = cut
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    povijest.push_back(0);
    dnevnik = "S"; // zaglavlje: ispis nikad nije prazan
    string izlaz, naredba, str;
    for (int q = 0; q < n; q++) {
        if (brCvorova + REZERVA > MAXN) pocisti();
        cin >> naredba;
        ull x, y;
        if (naredba == "insert") {
            cin >> x >> str;
            umetni(x, str.data(), (int)str.size());
            // 'i' p ',' duljina ',' niz  (duljina omogućuje da niz sadrži bilo koje znakove)
            dnevnik += 'i'; dnevnik += to_string(x); dnevnik += ','; dnevnik += to_string(str.size());
            dnevnik += ','; dnevnik += str;
        } else if (naredba == "erase" || naredba == "copy" || naredba == "cut") {
            cin >> x >> y;
            if (naredba == "erase") izdvoji(x, y, true);
            else medju = izdvoji(x, y, naredba == "cut");
            dnevnik += (naredba == "erase" ? 'e' : naredba == "copy" ? 'c' : 'x');
            dnevnik += to_string(x); dnevnik += ','; dnevnik += to_string(y);
        } else if (naredba == "print") {
            cin >> x >> y;
            ispisi(povijest[tren], x, y, izlaz);
            izlaz += '\n';
        } else if (naredba == "paste") {
            cin >> x;
            zalijepi(x);
            dnevnik += 'p'; dnevnik += to_string(x);
        } else if (naredba == "undo") {
            ponisti(); dnevnik += 'u';
        } else if (naredba == "redo") {
            ponovi(); dnevnik += 'r';
        } else if (naredba == "serialize") {
            izlaz += dnevnik;
            izlaz += '\n';
        } else { // deserialize
            cin >> str;
            izvediDnevnik(str);
            // deserialize je jedna promjena: prije nje prazna datoteka, poslije učitana;
            // međuspremnik i stara povijest prvog pokretanja se ne prenose
            int korijen = povijest[tren];
            povijest.assign(1, 0);
            tren = 0;
            medju = 0;
            novaVerzija(korijen);
            pocisti();
        }
    }
    fputs(izlaz.c_str(), stdout);
    return 0;
}
