// 2nd Universal Cup, Stage 2 (SPb), zadatak L: "Memo" Game With a Hint
//
// Ideja (službeno "mehaničko" rješenje): 50 zakretanja karata je 50 bitova informacije.
// Saša u te bitove upiše broj N koji kodira 9 parova:
//   - uzmi najljeviju još neiskorištenu kartu i zapiši koja joj je po redu (među preostalima)
//     karta-par: 49 mogućnosti, zatim 47, 45, ..., 33;
//   - 49*47*...*33 = 304 513 870 485 825 < 2^50, pa N stane u 50 bitova.
// Vasilisa iz bitova pročita N, otvori tih 9 parova bez ijednog promašaja, a preostale
// 32 karte (16 parova) igra osnovnom strategijom (očekivano oko 9.31 promašaja).
#include <bits/stdc++.h>
using namespace std;

const int N_CARDS = 50;   // broj karata
const int HINTED = 9;     // broj parova koje stignemo zapisati u 50 bitova

// ---------- prvo pokretanje: Saša ----------
string encode(const string &s) {
    vector<int> rem(N_CARDS);              // pozicije koje još nisu iskorištene, uzlazno
    iota(rem.begin(), rem.end(), 0);
    unsigned long long code = 0;
    for (int i = 0; i < HINTED; i++) {
        int m = rem.size();                // m = 50, 48, ..., 34
        int j = 1;
        while (s[rem[j]] != s[rem[0]]) j++;    // rem[j] je par najljevije karte
        code = code * (m - 1) + (j - 1);       // znamenka j-1 u bazi m-1
        rem.erase(rem.begin() + j);
        rem.erase(rem.begin());
    }
    string bits(N_CARDS, '0');
    for (int i = 0; i < N_CARDS; i++)      // najznačajniji bit je na poziciji 1
        if (code >> (N_CARDS - 1 - i) & 1) bits[i] = '1';
    return bits;
}

// ---------- drugo pokretanje: Vasilisa ----------
// Otvori kartu na poziciji p (0-indeksirano); vrati odgovor suca (dva znaka).
string openCard(int p) {
    printf("%d\n", p + 1);
    fflush(stdout);
    char buf[16];
    if (scanf("%15s", buf) != 1 || buf[0] == '#') exit(0);   // "##": odmah završi
    return string(buf);
}

void playGame(const string &bits) {
    unsigned long long code = 0;
    for (char c : bits) code = code * 2 + (c - '0');

    // znamenke su zapisivane od prve prema zadnjoj, pa ih vadimo od zadnje prema prvoj
    int digit[HINTED];
    for (int i = HINTED - 1; i >= 0; i--) {
        int radix = N_CARDS - 1 - 2 * i;   // 49, 47, ..., 33
        digit[i] = code % radix;
        code /= radix;
    }

    vector<int> rem(N_CARDS);
    iota(rem.begin(), rem.end(), 0);
    for (int i = 0; i < HINTED; i++) {     // 9 parova bez promašaja
        int a = rem[0], b = rem[digit[i] + 1];
        openCard(a);
        openCard(b);
        rem.erase(rem.begin() + digit[i] + 1);
        rem.erase(rem.begin());
    }

    // Osnovna strategija na preostale 32 karte.
    // seen[p] = slika na poziciji p ako smo je već vidjeli (inače 0); up[p] = karta je trajno otvorena.
    vector<char> seen(N_CARDS, 0);
    vector<bool> up(N_CARDS, true);
    for (int p : rem) up[p] = false;
    int where[26];                         // where[slika] = pozicija viđene, a još nesparene karte
    fill(where, where + 26, -1);
    int knownA = -1, knownB = -1;          // poznati par koji još leži licem prema dolje
    int left = rem.size() / 2;             // broj neotvorenih parova

    while (left > 0) {
        if (knownA != -1) {                // 1) poznati par: otvori ga (sigurno pogodak)
            openCard(knownA);
            openCard(knownB);
            up[knownA] = up[knownB] = true;
            knownA = knownB = -1;
            left--;
            continue;
        }
        int x = 0;                         // 2) najljevija nepoznata karta
        while (up[x] || seen[x]) x++;
        char cx = openCard(x)[0];
        seen[x] = cx;
        if (where[cx - 'A'] != -1) {       // njezin par već znamo: pogodak
            int y = where[cx - 'A'];
            openCard(y);
            up[x] = up[y] = true;
            where[cx - 'A'] = -1;
            left--;
            continue;
        }
        int z = x + 1;                     // 3) inače otvori još jednu nepoznatu kartu
        while (up[z] || seen[z]) z++;      //    (postoji: par karte x još nije viđen)
        string r = openCard(z);
        char cz = r[0];
        seen[z] = cz;
        if (cz == cx) {                    // sretan pogodak
            up[x] = up[z] = true;
            left--;
            continue;
        }
        where[cx - 'A'] = x;               // promašaj: zapamti obje karte
        if (where[cz - 'A'] != -1) {       // z je par neke otprije poznate karte
            knownA = where[cz - 'A'];
            knownB = z;
            where[cz - 'A'] = -1;
        } else {
            where[cz - 'A'] = z;
        }
    }
}

int main() {
    char mode[16];
    int t;
    if (scanf("%15s %d", mode, &t) != 2) return 0;
    char buf[64];
    if (string(mode) == "prepare") {
        for (int i = 0; i < t; i++) {
            if (scanf("%63s", buf) != 1) return 0;
            printf("%s\n", encode(buf).c_str());
        }
        fflush(stdout);
    } else {
        for (int i = 0; i < t; i++) {
            if (scanf("%63s", buf) != 1) return 0;
            playGame(buf);
        }
    }
    return 0;
}
