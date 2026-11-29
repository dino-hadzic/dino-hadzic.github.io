// UCup 2, Stage 3 (Binjiang), F. Flying Ship Story
// Robu gledamo kao točke (x, y) s cijenom w. Upit (x, y) traži najskuplju robu kojoj su
// OBJE koordinate različite od upita. Dovoljno je pamtiti najviše 4 "korisne" robe:
// idemo po robama od najskuplje prema najjeftinijoj i pratimo skup Z polja (x, y) koja još
// nemaju odgovor (svaka dosadašnja roba dijeli s poljem x ili y). Roba (a, b) je korisna
// samo ako smanji Z, a Z se može smanjiti najviše 4 puta:
//   sve -> križ -> pravac -> jedno polje -> prazno   ili   sve -> križ -> dva polja -> jedno -> prazno.
// Memorija je O(1) (ograničenje je 4 MB), pa ulaz čitamo i izlaz pišemo kroz male međuspremnike.
#include <cstdio>
#include <algorithm>
using namespace std;

struct Roba {
    unsigned x, y, w;
};

// Skup Z polja bez odgovora.
enum Oblik { SVE, KRIZ, OKOMITI, VODORAVNI, POLJA };
struct Skup {
    Oblik oblik;
    unsigned a, b;          // KRIZ: x = a ili y = b; OKOMITI: x = a; VODORAVNI: y = b
    int br;                 // POLJA: broj polja (0, 1 ili 2)
    unsigned px[2], py[2];  // POLJA: koordinate polja
};

// Iz Z izbaci sva polja koja s robom (c, d) ne dijele nijednu koordinatu, tj. Z := Z presjek križ(c, d).
// Vraća true ako se Z pritom smanjio (roba je korisna).
static bool presijeci(Skup &z, unsigned c, unsigned d) {
    switch (z.oblik) {
    case SVE:
        z.oblik = KRIZ; z.a = c; z.b = d;
        return true;
    case KRIZ:
        if (z.a == c && z.b == d) return false;            // isti križ
        if (z.a == c) { z.oblik = OKOMITI; return true; }  // (x=a ili y=b) i (x=a ili y=d) = (x=a)
        if (z.b == d) { z.oblik = VODORAVNI; return true; }
        z.oblik = POLJA; z.br = 2;                         // dva križa sijeku se u dva polja
        z.px[0] = z.a; z.py[0] = d;
        z.px[1] = c;   z.py[1] = z.b;
        return true;
    case OKOMITI:
        if (z.a == c) return false;
        z.oblik = POLJA; z.br = 1; z.px[0] = z.a; z.py[0] = d;
        return true;
    case VODORAVNI:
        if (z.b == d) return false;
        z.oblik = POLJA; z.br = 1; z.px[0] = c; z.py[0] = z.b;
        return true;
    case POLJA: {
        int novi = 0;
        for (int i = 0; i < z.br; i++)
            if (z.px[i] == c || z.py[i] == d) {
                z.px[novi] = z.px[i]; z.py[novi] = z.py[i]; novi++;
            }
        bool smanjen = novi < z.br;
        z.br = novi;
        return smanjen;
    }
    }
    return false;
}

static Roba korisne[5];   // korisne robe, silazno po cijeni; nakon čišćenja ih je najviše 4
static int brKorisnih = 0;

static void dodaj(Roba nova) {
    // umetni novu robu na pravo mjesto (silazno po cijeni)
    int p = brKorisnih++;
    while (p > 0 && korisne[p - 1].w < nova.w) {
        korisne[p] = korisne[p - 1];
        p--;
    }
    korisne[p] = nova;
    // ponovno prođi od najskuplje i zadrži samo robe koje smanjuju Z
    Skup z;
    z.oblik = SVE; z.a = z.b = 0; z.br = 0;
    int zadrzano = 0;
    for (int i = 0; i < brKorisnih; i++)
        if (presijeci(z, korisne[i].x, korisne[i].y))
            korisne[zadrzano++] = korisne[i];
    brKorisnih = zadrzano;
}

static unsigned upit(unsigned x, unsigned y) {
    for (int i = 0; i < brKorisnih; i++)   // robe su silazno po cijeni: prva koja odgovara je najskuplja
        if (korisne[i].x != x && korisne[i].y != y) return korisne[i].w;
    return 0;
}

// ---- brzi ulaz/izlaz s malim međuspremnicima ----
static char ulazBuf[1 << 15], izlazBuf[1 << 15];
static size_t ulazDuljina = 0, ulazPoz = 0, izlazPoz = 0;

static int citajZnak() {
    if (ulazPoz == ulazDuljina) {
        ulazDuljina = fread(ulazBuf, 1, sizeof ulazBuf, stdin);
        ulazPoz = 0;
        if (ulazDuljina == 0) return -1;
    }
    return ulazBuf[ulazPoz++];
}

static unsigned citajBroj() {
    int c = citajZnak();
    while (c != -1 && (c < '0' || c > '9')) c = citajZnak();
    unsigned v = 0;
    while (c >= '0' && c <= '9') {
        v = v * 10 + (unsigned)(c - '0');
        c = citajZnak();
    }
    return v;
}

static void pisiBroj(unsigned v) {
    if (izlazPoz + 12 > sizeof izlazBuf) {
        fwrite(izlazBuf, 1, izlazPoz, stdout);
        izlazPoz = 0;
    }
    char t[12];
    int n = 0;
    do { t[n++] = (char)('0' + v % 10); v /= 10; } while (v);
    while (n) izlazBuf[izlazPoz++] = t[--n];
    izlazBuf[izlazPoz++] = '\n';
}

int main() {
    unsigned q = citajBroj();
    unsigned zadnji = 0;   // posljednji ispisani odgovor (ključ za dešifriranje)
    while (q--) {
        unsigned tip = citajBroj();
        unsigned x = citajBroj() ^ zadnji;
        unsigned y = citajBroj() ^ zadnji;
        if (tip == 1) {
            unsigned w = citajBroj() ^ zadnji;
            dodaj({x, y, w});
        } else {
            zadnji = upit(x, y);
            pisiBroj(zadnji);
        }
    }
    fwrite(izlazBuf, 1, izlazPoz, stdout);
    return 0;
}
